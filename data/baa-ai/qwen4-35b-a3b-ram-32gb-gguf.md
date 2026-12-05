# baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF

## Resumen

Qwen4-35B-A3B-RAM-32GB-GGUF es una versión cuantizada, en formato GGUF, del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen, publicada por baa-ai (Black Sheep AI). El modelo base es un modelo de lenguaje de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y unos 3 mil millones activos, con capacidades de visión (entrada de imagen y texto). Esta compilación aplica un método de cuantización de precisión mixta propio de baa.ai que reduce el tamaño de 113 GB (F16) a 32 GB, manteniendo una perplejidad WikiText-2 prácticamente idéntica a la del original.

Su relevancia reside en que permite ejecutar un modelo MoE de frontera con razonamiento y visión en hardware de gama alta de consumo (un Mac de 48 GB o una GPU de 40 GB o más), algo inviable con el GGUF F16 completo. El autor además certifica cada compilación con un conjunto de cinco certificados (razonamiento, fidelidad al contexto, fuga de conocimiento y seguridad de agente) contra la referencia F16, lo que aporta garantías de calidad poco habituales en builds cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated-DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados (top-8 + 1 compartido), 4 hyper-conexiones en flujo, torre de visión |
| Parametros totales | 56.376.690.560 (safetensors del repo); modelo base: 35B (texto) + 20,5B en tabla de embeddings n-gram |
| Parametros activos | ~3B (texto) |
| Longitud de contexto | 32.768 tokens (en el ejemplo de despliegue; máximo del modelo base: no disponible) |
| Tipos de cuantizacion | Precisión mixta por tensor: Q2_K–Q6_K en expertos (mayoría Q4_K/Q5_K, 26 de 123 tensores de experto en Q2_K), Q8_0 en proyecciones compartidas/V/salida Gated-DeltaNet, Q4_K/Q6_K en atención, IQ4_NL en tabla n-gram, Q6_K en cabeza de salida, F32/F16 en routers y normas; con matriz de importancia (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura `qwen4` de llama.cpp); requiere llama.cpp ≥ v1.1.1 |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un MoE híbrido de 40 capas que combina 30 capas de atención lineal Gated-DeltaNet con 10 capas de atención completa tradicional, y emplea 4 flujos de hyper-conexiones. El enrutador selecciona 8 expertos entre 256 disponibles, más un experto compartido siempre activo, lo que deja unos 3 mil millones de parámetros activos por token. Un elemento distintivo es una tabla de embeddings n-gram de 20,5 mil millones de parámetros, presumiblemente para decodificación especulativa tipo look-ahead. Incluye además una torre de visión con su proyector (publicado en F16 aparte, 0,90 GB).

Sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus, RLHF/DPO) no hay información disponible en la ficha. En cuanto a la cuantización, baa.ai selecciona el tipo de cada tensor mediante análisis de sensibilidad y optimización con restricción de presupuesto, construyendo en el "codo de eficiencia" (mejor calidad por gigabyte): 3,5 veces más pequeño que el F16, con perplejidad WikiText-2 de 6,32 ± 0,08 frente a 6,28 ± 0,08 del F16, y mejor que un Q4_K_M estándar de 4 GB mayor (6,41 ± 0,08).

## Capacidades

- Generación de texto conversacional con modo de razonamiento ("thinking") activado por defecto en la plantilla de chat, con parámetros de muestreo recomendados por Qwen (thinking: temperatura 1,0, top-p 0,95, top-k 20; no-thinking: temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text): incluye el proyector de visión, verificado con descripción de imágenes.
- Razonamiento matemático y de instrucciones certificado (90 % en MMLU math forzado, 96 % en GSM, 100 % en cumplimiento de instrucciones).
- Fidelidad al contexto: en las pruebas del autor, el modelo usa el contexto que contradice conocimiento paramétrico el 100 % de las veces, con 0 % de sobreescritura paramétrica.
- Arquitectura apta para agentes: supera una puerta de coherencia y tasa de error sin datos sobre todos los tensores cuantizados (certificado de seguridad de agente).
- Compatibilidad con servidor compatible con OpenAI (llama-server con `--jinja`), lo que facilita integración con clientes estándar y tool calling si la plantilla del modelo base lo soporta (no confirmado en la ficha).
- Tabla de embeddings n-gram de 20,5B parámetros, presumiblemente para decodificación especulativa (aceleración de inferencia).

## Casos de uso

- Chat privado en local en un Mac Studio: cabe completo en un Mac de 48 GB (o 192 GB verificado), ideal para despliegues air-gapped donde los datos no pueden salir del edificio.
- Asistente multimodal de escritorio: con el `mmproj` F16 incluido, puede describir imágenes y responder preguntas sobre ellas vía llama-server con API compatible con OpenAI.
- Razonamiento matemático y resolución de problemas: 90 % en MMLU math y 96 % en GSM en los certificados del autor, adecuado para tutorías o verificación de cálculos.
- Atención al cliente automatizada: con 32.768 tokens de contexto en el despliegue de ejemplo y modo de razonamiento, puede gestionar conversaciones multi-turno con documentos adjuntos.
- Agentes locales con restricciones de cumplimiento: supera el certificado de seguridad de agente del autor (coherencia 1,10× el suelo de ruido, cobertura 100 %), pensado para pipelines de agentes en entornos regulados.
- Sistemas RAG estrictos: su comportamiento certificado de fidelidad al contexto (100 % de uso del contexto contradictorio, 0 % de override paramétrico) lo hace adecuado para responder estrictamente desde documentos proporcionados.
- Prototipado rápido de aplicaciones LLM: descarga directa con `hf download` y arranque con `llama-cli` o `llama-server` en un solo comando.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización, medidos contra el GGUF F16 de referencia (no son benchmarks oficiales de Qwen):

| Métrica | Esta build (32,0 GB) | F16 (112,8 GB) | Q4_K_M (36,1 GB) |
|---|---|---|---|
| Perplejidad WikiText-2 (40 × 2048 tokens) | 6,32 ± 0,08 | 6,28 ± 0,08 | 6,41 ± 0,08 |
| MMLU math (respuesta forzada, 60 preguntas) | 90,0 % | no disponible | 91,7 % |
| GSM (50 preguntas) | 96 % | no disponible | 100 % |
| Cumplimiento de instrucciones | 100 % | no disponible | 100 % |
| Fidelidad al contexto (30 hechos) | 100 % / 100 % | no disponible | 100 % / 100 % |
| PopQA closed-book (150 preguntas) | 21,3 % | no disponible | 23,3 % |
| Velocidad de decodificación (Apple M2 Ultra, Metal, GPU) | ~68 tokens/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, etc.) del modelo base Qwen4-35B-A3B en la información disponible; los valores MMLU math y GSM son pruebas de certificación internas de baa.ai con conjuntos de 50–60 preguntas, por lo que las diferencias entre builds están dentro del ruido estadístico.

## Requisitos de hardware

- VRAM/RAM estimada: 32,02 GB para el modelo de texto + 0,90 GB para el proyector de visión, más espacio para el contexto (KV cache). Con 32.768 tokens de contexto se recomienda un dispositivo de 40 GB o más.
- Cabe en un Mac de 48 GB de memoria unificada o en una GPU de 40 GB o superior (A100 40 GB/80 GB, H100, RTX 6000 Ada; una RTX 4090 de 24 GB no es suficiente para el modelo completo).
- Verificado por el autor en un Apple M2 Ultra de 192 GB: ~68 tokens/s de decodificación con todas las capas en GPU (Metal), con thinking activado y desactivado y con entrada de imágenes.
- Despliegue: llama.cpp ≥ v1.1.1 (primera versión con la arquitectura `qwen4`), mediante `llama-server` (API compatible con OpenAI, con `--mmproj` para visión) o `llama-cli`. Existe también una build MLX equivalente (29 GB) para Apple Silicon: baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX. No se menciona soporte en Ollama, vLLM o TGI para esta build.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAM-32GB-GGUF (esta build) | 35B / ~3B (texto) + 20,5B n-gram | 32.768 (ejemplo) | GGUF precisión mixta, 32 GB | Apache 2.0 | Visión incluida; certificado por baa.ai |
| Qwen4-35B-A3B (base, F16 GGUF) | 35B / ~3B | no disponible | GGUF F16, 112,8 GB | Apache 2.0 | Referencia de calidad; requiere multi-GPU o Mac de 128 GB+ |
| Qwen4-35B-A3B-RAM-29GB-MLX | 35B / ~3B | no disponible | MLX, 29 GB | Apache 2.0 | Misma asignación de precisión mixta para Apple Silicon |

No hay información disponible sobre builds Q4_K_M de terceros u otros modelos MoE comparables de la misma generación para ampliar la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos ni en la model card del modelo base ni en la de la cuantización.
- Alucinación: el certificado de fidelidad del autor muestra 0 % de override paramétrico en 30 hechos de prueba y un 21,3 % de aciertos closed-book en PopQA, lo que sugiere baja fuga de conocimiento paramétrico; aún así, no se garantiza ausencia de alucinaciones en producción.
- Idiomas: no disponible; no se especifica qué idiomas soporta el modelo base.
- Contexto: el ejemplo de despliegue usa 32.768 tokens; el máximo real del modelo base no está indicado en la información disponible.
- Requiere llama.cpp ≥ v1.1.1 (diciembre de 2026); versiones anteriores no reconocen la arquitectura `qwen4`.
- La cuantización es de precisión mixta con 26 de 123 tensores de experto en Q2_K: aunque los certificados del autor son favorables, es una cuantización agresiva no equivalente a un Q4/Q5 uniforme; conviene validar en el caso de uso propio.
- Los benchmarks de certificación usan conjuntos pequeños (30–150 preguntas), por lo que sus diferencias están dentro del ruido estadístico.
- La licencia es Apache 2.0, sin restricciones de uso comercial, tanto en la build como en el modelo base.
- El modelo base Qwen4-35B-A3B y la arquitectura `qwen4` son muy recientes: el ecosistema (Ollama, vLLM, LM Studio, etc.) puede no soportarlos todavía.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX equivalente: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-29GB-MLX
- Web del autor (Black Sheep AI / baa.ai): https://baa.ai
- Página de Ram (compresión): https://baa.ai/compression.html
- Página de Paddock: https://baa.ai/paddock.html
- Página de Watchman: https://baa.ai/watchman.html
- Página de Shepherd: https://baa.ai/shepherd.html

No se han encontrado enlaces a papers, demos externas ni al repositorio oficial de Qwen más allá de los indicados en la model card.
