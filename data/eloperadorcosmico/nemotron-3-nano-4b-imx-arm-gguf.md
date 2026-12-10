# eloperadorcosmico/Nemotron-3-Nano-4B-IMX-ARM.gguf

## Resumen

Nemotron-3-Nano-4B-IMX-ARM.gguf es una cuantizacion dinamica del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, empaquetada por eloperadorcosmico para inferencia local en CPU ARM64. El modelo base lo desarrolla NVIDIA y pertenece a la familia Nemotron 3, orientada a razonamiento agentico, generacion de codigo y conversacion bilingue. Esta variante concreta no introduce pesos nuevos: aplica una calibracion con matriz de importancia (imatrix) bilingue y una mezcla de cuantizacion Q8_0 en capas criticas y Q4 en capas feed-forward, Mamba y embeddings.

La arquitectura del modelo base es hibrida: combina capas de espacio de estados Mamba-2 con capas de atencion y MLP, lo que reduce de forma notable la huella de cache KV en contextos largos frente a un transformer puro. La model card declara una ventana de contexto de hasta 262K tokens, aunque las configuraciones de ejemplo en llama.cpp usan 8K y 16K por limitaciones de memoria en el dispositivo.

Su relevancia practica esta en el despliegue en el borde: con 3.973.556.832 parametros y un unico archivo GGUF de 2,83 GB, cabe en hardware ARM64 con memoria limitada (Snapdragon, MediaTek, Apple Silicon) y se ejecuta con llama.cpp aprovechando instrucciones SIMD nativas (NEON, dotprod, i8mm). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + transformer (capas Mamba-2, MLP y atencion) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | hasta 262.144 tokens segun model card; ejemplos de uso con 8.192 y 16.384 |
| Tipos de cuantizacion | dinamica hibrida Q8_0 (atencion y proyecciones de salida) + Q4_0/Q4_K_M (ffn, Mamba, embeddings), calibrada con imatrix |
| Idiomas soportados | espanol e ingles |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como "other") |
| Formato de pesos | GGUF (un unico archivo de 2,83 GB) |

## Arquitectura y entrenamiento

El modelo base es un hibrido que intercala capas Mamba-2 (modelo de espacio de estados) con capas MLP y capas de atencion situadas de forma estrategica. Esta disposicion permite generacion sostenida y un consumo de cache KV muy inferior al de un transformer denso equivalente en contextos largos, lo que explica que la model card declare soporte hasta 262K tokens. El modelo es de tipo instruct con razonamiento paso a paso y plantilla de chat nativa, invocable mediante `--jinja` en llama.cpp.

Esta publicacion concreta no entrena el modelo: parte de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 y aplica cuantizacion. La calibracion imatrix se realizo con datos bilingues en espanol e ingles para proteger los pesos mas sensibles. La estrategia de cuantizacion es no uniforme: las capas de atencion y las proyecciones de salida se mantienen en Q8_0 para evitar deriva semantica, mientras que las capas feed-forward, Mamba y los embeddings se comprimen a Q4 guiados por la matriz de importancia. Ademas, los bloques de tensores estan reempaquetados para ejecucion SIMD nativa en ARM (NEON, dotprod, i8mm) sin conversion en tiempo de carga. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en espanol e ingles.
- Razonamiento paso a paso (modo de razonamiento estructurado del modelo base).
- Generacion y asistencia en programacion, segun declara la model card.
- Razonamiento agentico y flujos de varios pasos.
- Plantilla de chat nativa compatible con `--jinja` en llama.cpp.
- Contexto largo (hasta 262K tokens teoricos) con cache KV reducida por la componente Mamba-2.
- Inferencia local en CPU ARM64 con instrucciones SIMD nativas.
- Servidor local compatible con la API de OpenAI mediante `llama-server`.
- No se declara soporte de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivos moviles: el modelo cabe en 2,83 GB y se ejecuta en CPU ARM64, por lo que puede integrarse en aplicaciones Android o iOS con llama.cpp para conversaciones multi-turno sin conexion.
- Razonamiento agentico en el borde: con contexto declarado de hasta 262K tokens y cache KV reducida, puede mantener historiales largos de herramientas y observaciones en un agente local sin agotar la RAM del dispositivo.
- Generacion de codigo en portatiles Apple Silicon: el binario GGUF optimizado para NEON permite usarlo como asistente de programacion en local, con privacidad total al no enviar codigo a la nube.
- Servidor de inferencia en mini-PC y placas ARM: `llama-server` expone una API compatible con OpenAI para integrar el modelo en aplicaciones existentes en redes locales o entornos sin GPU.
- Procesamiento de documentos largos en espanol e ingles: la ventana de contexto extendida permite resumir o extraer informacion de contratos, informes o transcripciones en una sola pasada, siempre que la memoria del dispositivo lo permita.
- Prototipado y evaluacion de modelos en entornos con recursos limitados: al ser un GGUF ligero y calibrado, sirve para probar flujos de razonamiento y agentes antes de escalar a variantes mayores.
- Educacion y demostraciones offline: despliegue en aulas o entornos aislados sin acceso a internet, con inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. Tampoco se aportan datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/RAM: el archivo GGUF ocupa 2,83 GB; se recomienda al menos 4 GB de memoria libre para el modelo mas la cache KV, que crece con el contexto.
- GPU: no se menciona soporte GPU especifico; la variante esta optimizada para CPU ARM64. En GPU se podria usar llama.cpp con backend CUDA o Metal, pero no es el objetivo declarado.
- CPU: procesadores ARM64 con NEON, dotprod e i8mm (Snapdragon, MediaTek, Apple Silicon). El rendimiento mejora en nucleos que soportan i8mm.
- Cabe en hardware consumer: si, en moviles de gama alta, placas SBC ARM y portatiles Apple Silicon.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), con `--jinja` para la plantilla de chat. No se declara compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Dependen del numero de hilos (`-t 4` en los ejemplos), del ancho de banda de memoria y del soporte SIMD del SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-IMX-ARM (esta ficha) | 3.973.556.832 | hasta 262K (declarado) | GGUF Q8+Q4 imatrix | nvidia-nemotron-open-model-license | Edge CPU ARM64, hibrido Mamba-2 |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | hasta 262K (declarado) | safetensors BF16 | nvidia-nemotron-open-model-license | Modelo base, precision completa |
| Alternativas de ~4B en GGUF para CPU | no disponible | no disponible | GGUF | variable | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- La cuantizacion Q4 en capas feed-forward, Mamba y embeddings puede degradar la precision en tareas sensibles, aunque la calibracion imatrix mitiga parte del efecto.
- El contexto maximo de 262K es teorico: en la practica, la RAM del dispositivo limita la ventana util (los ejemplos usan 8K y 16K).
- Riesgo de alucinacion inherente a los modelos de ~4B; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para esta variante ni para el modelo base en la informacion disponible.
- Idiomas: solo se declaran espanol e ingles; el rendimiento en otras lenguas no esta garantizado.
- Licencia: nvidia-nemotron-open-model-license, con terminos propios distintos de las licencias open source estandar; es necesario revisar las condiciones antes de un uso comercial.
- Soporte limitado a llama.cpp; no se declara compatibilidad con otros runners.
- El modelo base es de NVIDIA; esta variante es una modificacion de terceros y no cuenta con aval oficial de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eloperadorcosmico/Nemotron-3-Nano-4B-IMX-ARM.gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- llama.cpp (repositorio del runner): https://github.com/ggml-org/llama.cpp
