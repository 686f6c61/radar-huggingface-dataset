# litert-community/Falcon-H1-0.5B-Instruct

## Resumen

Falcon-H1-0.5B-Instruct en formato LiteRT-LM es la conversion del modelo instructivo de 0,5B parametros de TII (Technology Innovation Institute) a la libreria LiteRT-LM de Google, pensada para inferencia on-device en moviles y dispositivos edge. El modelo original combina en cada una de sus 36 capas un bloque de atencion grouped-query (GQA) y un bloque Mamba2 de escaneo selectivo que se ejecutan en paralelo y se suman, lo que le da un perfil hibrido attention + SSM poco comun en este rango de tamano.

El artefacto distribuido pesa 650 MB y usa cuantizacion int8 dinamica en las capas lineales y el embedding, dejando convoluciones y scan en float; las activaciones se declaran en fp32 para la ruta GPU. Incluye el tokenizer y la plantilla de chat ChatML de Falcon-H1, con firmas de prefill multitud (1-1024 tokens) para elegir chunks ajustados en tiempo de ejecucion.

Su relevancia ahora es practica: es, segun la model card del autor, la primera arquitectura totalmente hibrida (atencion + Mamba2 en todas las capas) servida por el runtime LiteRT-LM, y permite ejecutar un modelo instructivo razonablemente capaz en un telefono moderno con delegacion completa a GPU via Metal u OpenCL, requisito litert-lm >= 0.15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GQA + Mamba2 selective-scan en paralelo en cada una de las 36 capas, suma de ambas ramas |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Firmas de prefill exportadas de 1 a 1024 tokens |
| Tipos de cuantizacion | int8 dinamico en lineales y embedding; convs y scan en float; activaciones fp32 para GPU |
| Idiomas soportados | no disponible |
| Licencia | Falcon LLM License (other) |
| Formato de pesos | LiteRT-LM (`.litertlm`), 650 MB; base en Hugging Face en safetensors |

## Arquitectura y entrenamiento

El modelo base es `tiiuae/Falcon-H1-0.5B-Instruct`, un transformer hibrido de TII en el que las 36 capas ejecutan simultaneamente una rama de grouped-query attention y una rama de Mamba2 selective-scan sobre la misma entrada. Como consecuencia, cada capa mantiene tanto una KV cache como un estado recurrente de tamano constante (conv + SSM), lo que reduce el crecimiento de memoria con el contexto frente a un transformer puro y explica por que el runtime debe gestionar la longitud de prefill en chunks.

La conversion a LiteRT-LM aplica cuantizacion int8 dinamica a las capas lineales y al embedding, mantiene las convoluciones y el scan en punto flotante y declara activaciones fp32 para la ruta GPU. La model card del autor reporta una verificacion de fidelidad contra PyTorch sobre 8 posiciones de decodificacion: diferencia maxima de logits de 7,6e-05, correlacion 1,000000 e identidad de top-1 y top-5 en todas las posiciones. No hay datos disponibles sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Falcon-H1 (formato de content-parts heredado de la version 0.18).
- Razonamiento y matematicas basicas a nivel de 0,5B: en la comprobacion de 8 preguntas del autor acierta 6/8; falla "merci" y 8x7, errores que tambien comete el grafo float sin cuantizar.
- Multilingue: no disponible (la informacion no detalla idiomas soportados; el test de sanity incluye una respuesta en frances fallida).
- Tool calling / function calling: no disponible explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma declarada.
- Ejecucion on-device con delegacion completa de subgrafos a GPU (Metal en Apple, OpenCL en Mali/Adreno) y backend CPU.
- Firma de prefill multitud (1-1024) para reducir TTFT en entradas largas.

## Casos de uso

- Asistente conversacional on-device en moviles: un asistente personal que responde sin conexion en iPhone o Android, aprovechando el prefill de hasta 1024 tokens y la delegacion a GPU para TTFT bajo (0,46 s en iPhone 17 Pro).
- Clasificacion y extraccion de texto en edge: procesar notas, correos o formularios localmente en un telefono o un dispositivo embebido, sin enviar datos a la nube, con memoria pico de 0,66 GB en CPU.
- Generacion de respuestas cortas en aplicaciones offline: el modelo soporta respuestas concisas; encaja en apps de notas, recetas o ayuda contextual para las que basta un 0,5B.
- Prototipado de agentes ligeros en local: integrar el `.litertlm` en una app nativa con litert-lm >= 0.15 para validar flujos multi-turno antes de pasar a modelos mayores.
- Asistente de voz con modelo local: combinado con STT/TTS on-device, usar la rama hibrida para mantener memoria acotada mientras se concatenan transcripciones de hasta ~1k tokens.
- Evaluacion de arquitecturas hibridas: utilizar esta conversion como referencia reproducible para medir el comportamiento de Mamba2 + GQA en dispositivos frente a transformers puros del mismo tamano.
- Demos educativas y de divulgacion: ejecutar un modelo instructivo en hardware de consumo (Apple M4 Max, iPhone, Pixel 8a) sin servidores, con mediciones de throughput publicadas (127,5 tok/s decode en GPU en M4 Max).

## Benchmarks y rendimiento

La model card del autor no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) ni cuadros comparativos frente a modelos similares. Se ofrecen, en cambio, mediciones de runtime y de calidad:

| Medicion | Valor |
|---|---|
| Fidelidad de logits vs PyTorch (8 posiciones) | max|diff| 7,6e-05, correlacion 1,000000, top-1 y top-5 identicos |
| Sanity check 8 preguntas (int8 = float = GPU) | 6/8 en los tres casos |
| Robustez de prefill (12-60 tokens) | 41/41 sin incidencias |

Rendimiento de runtime (litert-lm 0.16.0, Apple M4 Max, prefill 256 / decode 256, cache deshabilitada):

| Backend | Prefill | Decode | TTFT |
|---|---|---|---|
| GPU (Metal) | 2650 tok/s | 127,5 tok/s | 0,10 s |
| CPU | 473 tok/s | 59,0 tok/s | 0,56 s |

Rendimiento on-device (arranque en frio, prompt compuesto de 145 tokens, herramienta de quality-check):

| Dispositivo | Backend | Prefill | Decode | TTFT | Memoria pico |
|---|---|---|---|---|---|
| iPhone 17 Pro | GPU (Metal) | 365,9 tok/s | 52,7 tok/s | 0,46 s | 2,50 GB |
| iPhone 17 Pro | CPU | 332,3 tok/s | 36,2 tok/s | 0,48 s | 0,66 GB |

## Requisitos de hardware

- Memoria: 650 MB de pesos int8; memoria pico medida de 2,50 GB en iPhone 17 Pro con backend GPU y 0,66 GB con CPU. El manifest recomienda CPU en Android de gama con 8 GB de RAM.
- GPUs/dispositivos verificados: Apple M4 Max y iPhone 17 Pro (Metal), Pixel 8a (Tensor G3, Mali con OpenCL, delegacion completa 5366/5366), Qualcomm Adreno (Galaxy S26). El archivo reempaquetado el 2026-11-09 no se ha probado aun en telefono.
- GPU de escritorio (A100, H100, RTX 4090): no aplica directamente a este formato; la ejecucion es via LiteRT-LM, no via vLLM ni TGI. No hay datos de despliegue en esas GPUs para este artefacto.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run`, `litert-lm benchmark`), version >= 0.15; backend CPU o GPU con `--backend gpu --cache no`. No se proporciona soporte declarado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: en M4 Max, TTFT de 0,10 s (GPU) y 0,56 s (CPU) con prefill de 256 tokens; en Pixel 8a el manifest recomienda CPU; en Android de gama baja la GPU mejora prefill y TTFT pero no decode, que es limitado por ancho de memoria (la CPU lee pesos int8 y la GPU lee pesos expandidos con activaciones fp32).
- En Apple hardware la GPU gana en todos los casos.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible frente a alternativas de 0,5B (por ejemplo Qwen2.5-0.5B-Instruct, SmolLM2-360M-Instruct o Gemma 2 2B). Como referencia de contexto, la propia model card situa a este modelo en un 0,5B instructivo ejecutable on-device; la unica comparacion interna es tecnicamente frente a su grafo float y al original en PyTorch, ambos con 6/8 aciertos en la prueba de 8 preguntas. Cualquier comparacion con modelos de terceros queda fuera de la informacion proporcionada.

## Limitaciones y advertencias

- Calidad propia de un 0,5B: en el sanity check falla 3+3 preguntas triviales ("merci" y 8x7); no es un modelo para tareas de razonamiento complejo.
- Riesgo alto de alucinacion y de respuestas incorrectas en hechos y matematicas por encima de lo trivial.
- Bug conocido del runtime litert-lm 0.18.0: con un mismo Engine, una Conversation nueva reutiliza la KV/recurrent state de la anterior sin reiniciar (reporte de GitHub #3165). En pruebas, el modelo respondio con frases completas pese a pedir una sola palabra. Solucion: crear un Engine nuevo por conversacion. La correccion aterrizo en main el 2026-11-03 (commit e1f86b05) y esta en litert-lm v0.20.0, aunque este modelo no se ha probado con Engine compartido en v0.20.0.
- Cambio de plantilla: desde el 2026-09-21 la plantilla de chat acepta la forma content-parts 0.18; la forma string no cambia.
- Ejecucion GPU: el archivo publicado el 2026-11-09 (reempaquetado) no se ha probado en telefono; la evidencia de GPU es de la version anterior.
- En Android de gama baja, la GPU pierde en decode frente a CPU por ancho de memoria; elegir backend segun carga (prompts largos -> GPU, respuestas largas -> CPU).
- Licencia Falcon LLM License: es "other" y no open source permissiva; revisar los terminos (https://falconllm.tii.ae/falcon-terms-and-conditions.html) antes de usos comerciales.
- Idiomas no especificados; el punto de fallo en frances sugiere cobertura multilingue limitada.
- Requiere litert-lm >= 0.15 y no hay soporte documentado en otros runtimes (llama.cpp, Ollama, vLLM, TGI).

## Enlaces

- Hugging Face (quantizacion LiteRT-LM): https://huggingface.co/litert-community/Falcon-H1-0.5B-Instruct
- Modelo base en Hugging Face: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue reportado sobre reutilizacion de estado entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con la correccion del bug: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release litert-lm v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Terminos de licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
