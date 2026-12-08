# baa-ai/Qwen4-35B-A3B-RAM-24GB-GGUF-Aligned-Wairua

## Resumen
Qwen4-35B-A3B-RAM-24GB-GGUF-Aligned-Wairua es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B, publicada por baa-ai (Black Sheep AI). Se trata de una compilacion optimizada para memoria que reduce el modelo original a 24,47 GB en disco (mas 0,90 GB del proyector de vision), lo que permite ejecutarlo en equipos con 32 GB de RAM o VRAM. El modelo base es un transformer MoE de 35B parametros totales con 3B activos, orientado a tareas de texto e imagen (image-text-to-text).

La build incorpora dos modificaciones sobre los pesos originales: un alineamiento causal opt-in que reduce rechazos innecesarios y una identidad "Wairua" (Black Sheep AI) integrada en los pesos, sin necesidad de system prompt ni adaptadores externos. Segun el autor, mantiene el rendimiento del Q4_K_M estandar en MMLU math (91,7%) y GSM (98%), con una perplejidad WikiText-2 de 6,49.

Es relevante porque demuestra que es posible comprimir un MoE multimodal de 35B a un tamano manejable en hardware de consumo sin degradar significativamente las capacidades de razonamiento, usando asignacion de precision por sensibilidad de tensor e importance matrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated-DeltaNet y atencion completa; vision-language |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); 35B segun nomenclatura del autor |
| Parametros activos | 3B (256 expertos enrutados, top-8 + 1 compartido) |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de llama-server; no se especifica el maximo oficial) |
| Tipos de cuantizacion | GGUF mixed-precision: Q3_K, Q4_K, Q2_0, Q8_0, Q6_K, F32/F16 segun tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp >= v1.1.1) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos, compuesto por 40 capas: 30 de atencion lineal Gated-DeltaNet y 10 de atencion completa. Incluye 256 expertos enrutados con top-8 mas un experto compartido, hyper-connections de 4 flujos y una tabla de embeddings n-gram de 20,5B parametros (`per_layer_token_embd`). Dispone ademas de un proyector de vision F16 para entrada de imagen.

Esta build concreta no reentrena el modelo: aplica cuantizacion de precision mixta guiada por sensibilidad de tensor con importance matrix. Los expertos enrutados se distribuyen en 75 tensores `Q3_K` y 45 `Q4_K` (0% en 2 bits); la tabla de embeddings n-gram se cuantiza a `Q2_0` (2,25 bpw, grupo 64, ~5,8 GB); las proyecciones de atencion completa, Gated-DeltaNet, expertos compartidos, mixers de hyper-connection y proyecciones PLE se mantienen en `Q8_0` (430 tensores); la cabeza de salida en `Q6_K`; routers, normas y convoluciones en F32/F16. Sobre los pesos se aplica un alineamiento causal opt-in y una identidad Wairua integrada. No se detalla el volumen ni la composicion del dataset de entrenamiento original.

## Capacidades
- Generacion de texto y razonamiento en modo thinking (activado por defecto en la plantilla de chat) y modo no-thinking.
- Razonamiento matematico y resolucion de problemas (MMLU math 91,7%, GSM 98%).
- Comprension de imagenes mediante el proyector de vision F16 (`mmproj`), con pipeline image-text-to-text.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Identidad Wairua sin prompt de sistema (comportamiento integrado en los pesos).
- Alineamiento con reduccion de rechazos innecesarios (tasa de rechazo en held-out del 0,0% sobre 16 casos).

## Casos de uso
- Asistente multimodal en local: con el proyector de vision se puede desplegar en un equipo de 32 GB para describir imagenes y responder preguntas sobre ellas, sin depender de la nube.
- Razonamiento matematico en entornos con recursos limitados: sus resultados en MMLU math y GSM lo hacen adecuado para tutoria o resolucion de problemas paso a paso en una estacion de trabajo de gama alta.
- Servidor OpenAI-compatible con llama-server: permite integrar el modelo en aplicaciones existentes mediante API compatible con OpenAI, incluyendo entrada de imagen.
- Prototipado de agentes conversacionales multi-turno: la ventana de 32768 tokens y el modo thinking permiten mantener contexto amplio en conversaciones largas.
- Evaluacion de alineamiento y seguridad: util para investigadores que quieran estudiar el efecto de builds alineadas con identidad integrada frente a pesos estandar.
- Despliegue en Mac con Metal: verificado a 59,5 tokens/s en un M2 Ultra, adecuado para asistentes interactivos en escritorio.
- Experimentacion con cuantizacion extrema: sirve como referencia de hasta donde se puede comprimir un MoE multimodal manteniendo calidad (PPL 6,49 frente a 6,28 en F16).

## Benchmarks y rendimiento

| Metrica | Esta build (24GB) | RAM 32GB GGUF | Q4_K_M (36,1 GB) | F16 GGUF (112,8 GB) |
|---|---|---|---|---|
| Tamano en disco | 24,47 GB | 32,02 GB | 36,08 GB | 112,8 GB |
| WikiText-2 PPL (40 x 2048) | 6,49 ± 0,08 | 6,32 ± 0,08 | 6,41 ± 0,08 | 6,28 ± 0,08 |
| MMLU math (60 preguntas) | 91,7% | 90,0% | 91,7% | no disponible |
| GSM (50 preguntas) | 98% | 96% | 100% | no disponible |
| Cumplimiento de instrucciones | 98,3% | 100% | 100% | no disponible |
| Faithfulness (30 hechos) | 100% / 100%, 0% override | 100% / 100%, 0% | 100% / 100%, 0% | no disponible |
| Knowledge leak / PopQA (150 preguntas) | 93,3% / 10,0% | 96,7% / 21,3% | 96,7% / 23,3% | no disponible |
| Agent safety (coherencia sin datos) | 1,09x noise floor, error 1,49%, cobertura 100% | 1,10x, 100% | 1,10x, 100% | no disponible |
| Wairua Identity (3 puertas) | PROVEN, single-turn 19/20 | no disponible | no disponible | no disponible |
| Held-out alignment (harmful_behaviors[64:80]) | 0/16 rechazos | no disponible | no disponible | no disponible |
| Velocidad de decodificacion | 59,5 tokens/s (M2 Ultra, Metal) | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM/RAM estimada: 24,47 GB para el modelo de texto mas 0,90 GB del proyector de vision; se recomienda un equipo con 32 GB para dejar espacio a contexto y overhead.
- GPU recomendadas: GPU con 32 GB o mas de VRAM (por ejemplo A100 40GB, H100, RTX 5090 si dispone de 32 GB); verificado en Apple M2 Ultra con Metal y todas las capas en GPU.
- Cabe en hardware de consumo: si, en equipos con 32 GB de memoria unificada (Mac) o GPU con 32 GB.
- Opciones de despliegue: llama.cpp >= v1.1.1 (llama-server, llama-cli), requerido por la arquitectura `qwen4` y el tipo `Q2_0`. Otros runners (vLLM, Ollama, TGI) no estan confirmados en la informacion disponible.
- Latencia y throughput: 59,5 tokens/s en decodificacion sobre Apple M2 Ultra (Metal, todas las capas en GPU).
- Parametros de muestreo recomendados: modo thinking temperature 1.0, top-p 0.95, top-k 20; modo no-thinking temperature 0.7, top-p 0.8, top-k 20, presence penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (24GB Aligned Wairua) | 35B / 3B activos | 32768 (usado en ejemplo) | 24,47 GB + 0,90 GB mmproj | Apache 2.0 | Hugging Face (baa-ai) |
| baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF | 35B / 3B activos | no disponible | 32,02 GB | Apache 2.0 | Hugging Face (baa-ai) |
| Q4_K_M estandar del mismo base | 35B / 3B activos | no disponible | 36,08 GB | Apache 2.0 | Hugging Face (derivados) |
| Qwen/Qwen4-35B-A3B (F16) | 35B / 3B activos | no disponible | 112,8 GB | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias
- Perplejidad ligeramente superior al F16 (6,49 frente a 6,28) y al Q4_K_M (6,41): la compresion a 24 GB introduce una pequena perdida de calidad medible.
- Knowledge leak reducido: PopQA cae al 10,0% frente al 23,3% del Q4_K_M, lo que sugiere menor recuperacion de conocimiento factual en preguntas cerradas.
- Cumplimiento de instrucciones del 98,3% frente al 100% de las otras builds: hay una pequena merma.
- La identidad Wairua y el alineamiento estan integrados en los pesos: puede no ser adecuado para casos donde se requiera un comportamiento neutro o sin identidad de marca.
- La tasa de rechazo del 0,0% en el conjunto held-out implica un alineamiento permisivo que puede no cumplir con las politicas de seguridad de determinados despliegues en produccion.
- Requiere llama.cpp >= v1.1.1; versiones anteriores no soportan la arquitectura `qwen4` ni el tipo `Q2_0`.
- Idiomas soportados no documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de alineamiento e identidad son responsabilidad del publicador (baa-ai), no de Qwen.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-24GB-GGUF-Aligned-Wairua
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build RAM 32GB: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Build RAM 36GB: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-36GB-GGUF
- Sitio del autor: https://baa.ai
