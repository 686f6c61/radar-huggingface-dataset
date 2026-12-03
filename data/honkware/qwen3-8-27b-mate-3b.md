# Honkware/Qwen3.8-27B-MATE-3b

## Resumen

Qwen3.8-27B-MATE-3b es una cuantización de 3 bits del modelo Qwen/Qwen3.8-27B, publicada por Honkware bajo el formato propietario MATE (CPTC-TQIR trellis). El modelo base es un transformer híbrido de 26,9 mil millones de parámetros que combina 48 capas Gated DeltaNet (GDN, atención recurrente de estado constante) con 16 capas de atención completa. La cuantización reduce el peso de los pesos a 3,00 bits por peso, dejando el checkpoint en 13,67 GB, lo que permite ejecutar un modelo de 27B en GPUs de 16-24 GB de VRAM con contexto de 32K.

El problema que resuelve es el de desplegar un modelo grande en hardware de gama media (L4, RTX 4090) sin renunciar a una ventana de contexto amplia. La combinación de estado recurrente de tamaño fijo en las capas GDN y una caché KV rotada a 4 bits (R4KV) en las 16 capas de atención completa mantiene el coste de memoria del contexto bajo control: a 32K tokens el total pesos + KV es de 14,27 GB, frente a 15,71 GB con KV en FP16.

Es relevante ahora porque demuestra que la cuantización extrema (3 bpw) sobre arquitecturas híbridas es viable con una degradación de perplejidad contenida (WT-2 PPL 6,922 frente a 6,763 en BF16, +0,160) y un Top-1 del 90,03 %. El ecosistema es, sin embargo, cerrado: requiere la librería `mate-llm` y el runtime C++20 `mate-serve`, no compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet (GDN) + 16 capas de atención completa |
| Parametros totales | 26,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K recomendado; el autor indica margen para 128K+ en GPUs de 16-24 GB |
| Tipos de cuantizacion | 3-bit CPTC-TQIR trellis (3,00 bpw); variantes 4b (4,00 bpw) y 2b (2,00 bpw) del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MATE (formato propietario de Honkware); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 48 capas Gated DeltaNet, un mecanismo recurrente con estado de tamaño constante, y 16 capas de atención completa. Esta mezcla reduce el coste de memoria del contexto porque las capas GDN no acumulan caché KV lineal con la longitud de secuencia. La cuantización MATE aplica precisión mixta selectiva: `lm_head`, embeddings y normas permanecen en BF16/FP16, mientras que las proyecciones lineales usan transformada 2D-FWHT con bloque B=64 y CPTC-TQIR con `trellis_depth=10`, junto con GPTAQ asimétrico secuencial (LDLQ), refinamiento JARQ, plegado Hadamard V-O por cabeza (R2), suavizado AWQ en el MLP y destilación de escala KL pura.

En el lado de la ejecución, las 48 capas GDN corren con `conv1d+GDN` fusionado, persistencia de estado L2, corrección `corrx0`, estado H2-FP8 de tamaño constante y rollback especulativo O(1) mediante plegado de cinta ReplaySSM (`gdn_treewy_commit`). Las 16 capas de atención completa usan caché KV rotada a 4 bits (R4KV) con decodificación `trellis_gemv_v3` capturada en CUDA Graph. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento con modo thinking explícito (etiquetas think) y modo no-thinking (`/no_think`) para chat general, código y llamadas a herramientas.
- Generación de código: el ejemplo de la model card incluye la escritura de un ring buffer lock-free en C++20.
- Tool calling / function calling: el runtime `mate serve` parsea de forma nativa las etiquetas think y tool_call.
- Soporte de agentes y razonamiento multi-paso mediante el modo thinking y el parseo nativo de llamadas a herramientas.
- Decodificación especulativa con rollback O(1) en las capas GDN, lo que acelera la generación en modo especulativo.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistencia de código en estación de trabajo: con 13,67 GB de pesos cabe en una RTX 4090 (24 GB) y permite generar y revisar código C++ o Python con contexto de 32K, útil para trabajar sobre repositorios medianos en local.
- Servicio de chat en GPU de inference económica: en una NVIDIA L4 (24 GB) el checkpoint 3b deja margen para 32K de contexto y batches moderados, adecuado para desplegar un asistente conversacional en inglés o chino con coste de VRAM contenido.
- Agentes con tool calling: el modo no-thinking con temperatura 0,7 y el parseo nativo de tool_call permiten construir pipelines de agente que invocan APIs externas en varios pasos.
- Razonamiento con thinking mode: tareas de matemáticas o análisis que se benefician de cadenas de razonamiento largas, usando temperatura 0,6 y top-p 0,95 para evitar bucles de repetición.
- Procesamiento de documentos largos en chino e inglés: la ventana de 32K y el estado recurrente de tamaño fijo permiten resumir o extraer información de contratos o informes sin que la caché KV crezca de forma lineal.
- Despliegue en CPU x86-64 o ARM64: el runtime incluye rutas Mojo/MAX con AVX-512 VNNI, AVX2 y NEON, lo que permite servir el modelo sin GPU para cargas de baja concurrencia.
- Evaluación comparativa de cuantizaciones: las variantes 2b, 3b y 4b del mismo autor permiten medir el impacto de la cuantización sobre la perplejidad y el Top-1 en un mismo modelo base.

## Benchmarks y rendimiento

Calidad medida sobre `wikitext-2-raw-v1:test` con `seq_len=2048`; referencia BF16 con PPL 6,763.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 16,50 GB | 6,714 (-0,049) | 0,0245 | 94,25% |
| 3b (este repo) | 3,00 | 13,67 GB | 6,922 (+0,160) | 0,0662 | 90,03% |
| 2b | 2,00 | 10,84 GB | 7,923 (+1,161) | 0,2392 | 81,29% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,27 GB a 32K de contexto con R4KV (13,71 GB de pesos + 0,56 GB de KV); 15,71 GB si la caché KV se mantiene en FP16.
- VRAM mínima indicada por el autor: 16-24 GB para contexto de 32K.
- GPUs recomendadas: NVIDIA L4 (24 GB) y RTX 4090 (24 GB) para la variante 3b; RTX 5090 o RTX PRO 6000 para la variante 4b.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB; la variante 2b (10,84 GB) cabe en GPUs de 12-16 GB.
- Backends soportados: CUDA nativo en Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86); CPU x86-64 y ARM64 vía Mojo 1.2 / MAX 26.7.
- Opciones de despliegue: `mate run` (CLI), servidor `mate-serve` en C++20 con API compatible con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), y API Python (`HybridFastDecodeRunner`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona decodificación especulativa y CUDA Graph, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MATE-3b | 26,9B (hibrido GDN + atencion) | 32K (128K+ con margen) | 3,00 bpw, formato MATE | apache-2.0 | HF, runtime `mate-llm` |
| Qwen/Qwen3.8-27B (base) | 26,9B | no disponible | BF16 | apache-2.0 | HF |
| Qwen3.8-27B-MATE-4b | 26,9B | 32K | 4,00 bpw, formato MATE | apache-2.0 | HF |
| Qwen3.8-27B-MATE-2b | 26,9B | 32K | 2,00 bpw, formato MATE | apache-2.0 | HF |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bpw introduce una degradación medible: +0,160 de perplejidad en WT-2, KLD de 0,0662 y Top-1 del 90,03 % frente al 94,25 % de la variante 4b. Para tareas sensibles a la fidelidad token a token conviene usar la variante 4b.
- El formato MATE es propietario y requiere la librería `mate-llm` y el runtime `mate-serve`; no es portable a llama.cpp, vLLM, Ollama ni TGI, lo que limita la integración en stacks existentes.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- En modo thinking, el autor advierte de bucles de repetición si se usa decodificación greedy (temperatura 0,0); hay que usar temperatura 0,6 y top-p 0,95.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del runtime MATE por separado.
- No se dispone de cifras de latencia ni throughput publicadas, lo que dificulta estimar el coste de producción antes de desplegar.
- El checkpoint tiene 437 descargas y 0 likes en el momento de la consulta, con una única actualización dos días después de su creación; la madurez y el soporte del ecosistema MATE son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-3b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-4b
- Variante 2b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-2b
