# kingjones777/Granite-4.1-3B-ROCmFP4-GGUF

## Resumen

Granite-4.1-3B-ROCmFP4-GGUF es una cuantización en formato GGUF de 4 bits del modelo base ibm-granite/granite-4.1-3b, publicada por el usuario kingjones777. Su particularidad es que emplea el tipo de cuantización ROCmFP4, definido en el fork charlie12345/ROCmFPX de llama.cpp, y una variante de tipo ftype 102 etiquetada como `Q4_0_ROCMFP4_COHERENT`, orientada específicamente a las GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo).

El archivo pesa 1,985 GB, unos 5,5 % menos que una cuantización Q4_K_M equivalente (2,100 GB), con 4,66 bits por peso de media. El modelo se cuantizó directamente desde el GGUF BF16 del modelo base (6,81 GB), no desde una build de menor precisión, y su licencia heredada es Apache 2.0.

Es relevante porque ofrece una alternativa de menor tamaño para ejecutar Granite-4.1-3B en hardware AMD integrado con memoria unificada. Sin embargo, no es cargable en stock llama.cpp: requiere una build que incluya los tipos ROCmFP4 del fork ROCmFPX. El repositorio apenas ha sido validado (114 descargas, sin evaluación de perplejidad ni de tool calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Granite; sin SSM ni MoE según la model card) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, tipo 100), Q6_K en embeddings, FP32 en normas y escalas; ftype `Q4_0_ROCMFP4_COHERENT` (102) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de una cuantización de Granite-4.1-3B, un modelo de arquitectura transformer denso de aproximadamente 3,4 mil millones de parámetros. La model card del repositorio cuantizado no documenta el proceso de entrenamiento original del modelo base, por lo que no hay datos sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF, DPO o post-entrenamiento específico.

En cuanto a la cuantización en sí, el proceso parte del GGUF BF16 (6,81 GB) del modelo base y produce un archivo de 1,985 GB con 4,66 bits por peso de media. La distribución por tensores auditada en el archivo final es: 280 tensores `Q4_0_ROCMFP4` (tipo 100) para capas feed-forward y atención a 4,5 bits por peso (1,77 GB), el embedding `token_embd` en Q6_K a 6,56 bits por peso (0,21 GB) y 81 tensores de normas en F32 (1 MB). ROCmFP4 es un formato de 4 bits con dos escalas cada 32 pesos, diseñado para GPU AMD. El autor indica que la etiqueta automática de Hugging Face puede mostrar un número distinto, ya que la plataforma aún no reconoce estos tipos de tensor.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, etiqueta conversational).
- Resolución de operaciones aritméticas y consultas de conocimiento verificadas en la propia model card (por ejemplo, 17x23 = 391, capital de Japón = Tokio, 366 días en 2024).
- Capacidad de razonamiento básico y respuesta a preguntas factuales según las pruebas del autor; no hay evaluaciones más amplias.
- Soporte de tool calling o function calling: no evaluado en la model card; debe validarse de forma independiente.
- Soporte de agentes y razonamiento multi-paso: no disponible ni evaluado.
- Capacidades multilingües: únicamente inglés según los metadatos.
- Modo pensamiento o capacidades de visión/audio: no disponibles.
- Ejecución en llama.cpp con soporte de tipos ROCmFP4 (fork ROCmFPX), por lo que hereda el ecosistema de inferencia de llama.cpp cuando se compila con soporte ROCm.

## Casos de uso

- Ejecución local en Ryzen AI MAX+ 395: el archivo de 1,985 GB cabe cómodamente en la memoria unificada de 128 GB del Strix Halo, permitiendo servir el modelo en local con llama.cpp compilado con ROCmFP4 y dejando espacio para el resto del sistema.
- Prototipado de asistentes conversacionales en inglés: el modelo maneja generación de texto conversacional y respuestas factuales verificadas en pruebas informales, adecuado para pruebas rápidas antes de desplegar en producción.
- Consultas aritméticas y de conocimiento sencillas: las pruebas del autor muestran aciertos en operaciones como 17x23 o preguntas de geografía, lo que lo hace útil para tareas de preguntas y respuestas de baja complejidad.
- Ahorro de memoria en hardware AMD limitado: al ocupar un 5,5 % menos que Q4_K_M con decodificación dentro del margen de ruido, permite ajustar la memoria disponible en entornos donde el espacio es crítico, como workloads combinados con otros procesos.
- Evaluación de cuantizaciones ROCmFP4 en estudios de compresión: investigadores que analicen el impacto de formatos de 4 bits con doble escala cada 32 pesos en GPU AMD pueden usar este repositorio como referencia comparativa.
- Integración en pipelines de llama.cpp sobre ROCm: al usar el formato GGUF, puede integrarse en flujos de generación de texto basados en llama.cpp siempre que se emplee el fork ROCmFPX para cargar el tipo ftype 102.

## Benchmarks y rendimiento

| Build | Tamaño | Decode (mediana) | Rango |
|---|---:|---:|---:|
| Esta build (ROCmFP4 COHERENT) | 1,985 GB | 62,08 tok/s | [61,17 - 63,84] |
| Q4_K_M | 2,100 GB | 59,37 tok/s | [58,18 - 61,70] |

Mediciones realizadas en Ryzen AI MAX+ 395 (gfx1151, 128 GB unificada, ROCm 7.2.4), mediana de 3 o más ejecuciones y descartando el warm-up. El autor advierte explícitamente de que los rangos de decodificación se solapan y no reclama mejora de velocidad; el beneficio real es el ahorro de tamaño.

Correctitud verificada: 17x23 -> 391, capital de Japón -> Tokio, días en 2024 -> 366.

No se publicaron benchmarks de estandar (MMLU, HumanEval, GSM8K, etc.) ni perplejidad en la información disponible. Tampoco hay A/B de calidad contra el modelo base ni pruebas de contexto largo o de tool calling.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 1,985 GB de pesos en 4 bits; con overhead de KV cache y buffers, cabe en configuraciones de cómodamente más de 4 GB.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) con ROCm 7.2.4; es el hardware sobre el que se midió.
- No cabe en GPU estándar con stock llama.cpp: el tipo de cuantización ftype 102 solo existe en el fork charlie12345/ROCmFPX; sin él, llama.cpp estándar no carga el archivo.
- Opciones de despliegue: llama.cpp compilado con soporte ROCm y los tipos ROCmFP4 del fork ROCmFPX; vLLM, Ollama y TGI no se indican en la información disponible.
- Latencia y throughput: 62,08 tok/s de decodificación en Ryzen AI MAX+ 395 (mediana de 3+ ejecuciones); no hay datos de prompts/prefill ni de latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.1-3B-ROCmFP4-GGUF (este) | 3,4 mil millones (dense) | ROCmFP4 4,66 bpw | 1,985 GB | Apache 2.0 | Requiere fork ROCmFPX |
| Granite-4.1-3B Q4_K_M | 3,4 mil millones (dense) | Q4_K_M 4 bits | 2,100 GB | Apache 2.0 | llama.cpp estándar |
| ibm-granite/granite-4.1-3b (base) | 3,4 mil millones (dense) | BF16 / FP16 | ~6,81 GB | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada más allá de las mediciones de decodificación y las pruebas de correctitud del autor. No se conocen resultados de perplejidad para contrastar con el resto de cuantizaciones.

## Limitaciones y advertencias

- Dependencia crítica del fork ROCmFPX: el archivo no carga en llama.cpp stock; si el fork no se mantiene o cambia, el modelo queda inservible en futuras builds.
- Sin evaluación de perplejidad ni de A/B de calidad: las pruebas realizadas son preguntas memorizadas de conocimiento general, que un modelo dañado puede superar; calidad no garantizada.
- Sin pruebas de contexto largo: no hay datos sobre el comportamiento más allá de contextos cortos.
- Sin evaluación de tool calling: no se recomienda para flujos basados en llamadas a herramientas sin validación previa.
- Idioma restringido al inglés: no hay soporte multilingüe en los metadatos.
- Riesgo de alucinación: modelo pequeño de 3,4 mil millones de parámetros y cuantizado a 4 bits; esperable menor robustez que en versiones de mayor precisión.
- Sin sesgos documentados: la model card no detalla sesgos conocidos del modelo base.
- Sin datos de despliegue en vLLM, Ollama o TGI: la información disponible solo cubre llama.cpp con ROCmFPX.
- Licencia Apache 2.0 heredada del modelo base: permissive para uso comercial, pero sujeta a los términos de la licencia del autor original de Granite-4.1-3B.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Granite-4.1-3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Fork de llama.cpp con tipos ROCmFP4: https://github.com/charlie12345/ROCmFPX
