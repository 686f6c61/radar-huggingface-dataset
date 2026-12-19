# infosave/Edge0-145B-cmf

## Resumen

Edge0-145B-cmf es una cuantización en formato CMF del modelo Edge0-145B-NVFP4, un modelo de lenguaje de tipo mixture-of-experts (MoE) latente construido sobre Qwen3.8-Flash-Next y publicado por el usuario infosave. El modelo se distribuye como un único archivo de 110,2 GB pensado para `cortiq`, un motor de inferencia escrito en Rust que soporta backends CUDA y Vulkan. Cada capa tiene 512 expertos que operan en 1792 dimensiones y conservan los pesos NVFP4 de 4 bits copiados bit a bit desde el modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 145B parámetros en tarjetas de consumo (desde 12 GB de VRAM con parte de los expertos en RAM) y en GPUs profesionales de 80 GB o más, con decodificación especulativa (MTP) activada. El autor reporta 162-167 tok/s en generación de código sobre una RTX PRO 6000 de 96 GB con CUDA, y 78-81 tok/s en una tarjeta de 24 GB. La licencia es la Edge0 Community Model 1.0, de tipo "other", con idiomas soportados inglés, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) latente, 512 expertos por capa a 1792 dimensiones, derivada de Qwen3.8-Flash-Next |
| Parametros totales | 145B (según el nombre del modelo; el desglose exacto no está disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens en los benchmarks reportados (60,2 GB en uso a 32K); máximo no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), pesos copiados bit a bit desde Edge0/Edge0-145B-NVFP4; formato CMF |
| Idiomas soportados | inglés (en), ruso (ru), chino (zh) |
| Licencia | edge0-community-model-1.0 (other) |
| Formato de pesos | CMF (archivo único `edge0-145b.cmf`, 110,2 GB, con checksum SHA-256 y perfil de enrutamiento `.profile`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos latente con 512 expertos por capa que trabajan en un espacio latente de 1792 dimensiones, según la model card. Se construye sobre Qwen3.8-Flash-Next y hereda de Edge0-145B-NVFP4 los pesos NVFP4 de 4 bits sin recuantizar: la cuantización CMF empaqueta el modelo en un único archivo para el motor `cortiq`. La model card menciona entrenamiento en 4 bits por parte de Edge0, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la decodificación especulativa mediante tokens draft (MTP) activada por defecto en las mediciones, junto con un servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/models`). El motor `cortiq` detecta la memoria libre de la GPU al arrancar y decide qué parte del modelo coloca en ella; en tarjetas pequeñas mantiene parte de los expertos en RAM. También se menciona una tabla n-gram de 52 GB fijada en RAM para el backend CUDA.

## Capacidades

- Generación de texto y código: el autor reporta HumanEval pass@1 de 94,5 % en 164 tareas con el modo de razonamiento desactivado.
- Modo de razonamiento opcional: el parámetro `enable_thinking` permite activar o desactivar la cadena de pensamiento (etiquetas think).
- Decodificación especulativa con tokens draft (MTP) para acelerar la generación.
- Servidor HTTP compatible con la API de OpenAI, utilizable desde editores y agentes que hablen dicho protocolo.
- Soporte multilingüe limitado a inglés, ruso y chino.
- Backends CUDA y Vulkan sobre el mismo archivo y la misma API de servidor.
- Ejecución con parte de los expertos en RAM en tarjetas de 12 GB a 80 GB (CUDA) o de 24 GB a 64 GB (Vulkan).
- Tool calling y function calling: no se mencionan explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Generación de código asistida en el editor: el modelo puede conectarse a cualquier cliente que hable la API de OpenAI apuntando a `http://127.0.0.1:8080/v1`; con HumanEval pass@1 del 94,5 % y 162-167 tok/s en CUDA, es adecuado para autocompletado y generación de funciones en tiempo real.
- Agentes de programación multi-paso: el servidor expone `/v1/chat/completions` con `enable_thinking` configurable, lo que permite alternar entre respuestas rápidas y razonamiento extendido según la tarea del agente.
- Despliegue en estaciones de trabajo con GPU de consumo: en tarjetas de 12-32 GB con CUDA y 128 GB de RAM, el modelo funciona con parte de los expertos en RAM a 78-81 tok/s en código, lo que habilita asistentes locales sin depender de la nube.
- Inferencia en GPUs sin CUDA (AMD, Intel, etc.): el backend Vulkan permite ejecutar el modelo con drivers Vulkan en tarjetas de 64 GB o más (107-113 tok/s en código) o de 24-64 GB con expertos en RAM.
- Procesamiento de prompts largos: con lectura de prompt de 4419-5252 tok/s en CUDA (4K-32K tokens), el modelo es apto para tareas de análisis de documentos o repositorios extensos dentro de la ventana de 32K.
- Evaluación de modelos MoE en investigación: al conservar los pesos NVFP4 bit a bit y publicar el perfil de enrutamiento, permite reproducir experimentos de cuantización y enrutamiento de expertos sobre un modelo de 145B.
- Atención multilingüe en inglés, ruso y chino: útil para herramientas internas de soporte o documentación en esos tres idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 | 94,5 % | 164 tareas, thinking off |
| Generación de código (CUDA, RTX PRO 6000 96 GB) | 162-167 tok/s | MTP activado |
| Lectura de prompt (CUDA, 4K-32K tokens) | 4419-5252 tok/s | MTP activado |
| Generación de código (Vulkan, RTX PRO 6000 96 GB) | 107-113 tok/s | MTP activado |
| Lectura de prompt (Vulkan) | 611 tok/s | MTP activado |
| Generación de código (CUDA, tarjeta de 24 GB) | 78-81 tok/s | MTP activado |
| Lectura de prompt (CUDA, tarjeta de 24 GB) | 1838-1855 tok/s | MTP activado |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 60,2 GB en uso a 32K de contexto en CUDA; el archivo pesa 110,2 GB en disco.
- GPU recomendadas: NVIDIA de 80 GB o más (por ejemplo A100 80 GB, H100 80 GB, RTX PRO 6000 96 GB) para cargar el modelo completo; NVIDIA de 12 GB a 80 GB con parte de los expertos en RAM (requiere 128 GB de RAM del sistema).
- Vulkan: tarjetas con driver Vulkan de 64 GB o más para el modelo completo; de 24 GB a 64 GB con expertos en RAM y 128 GB de RAM del sistema.
- Cabe en GPU de consumo: sí, desde 12 GB de VRAM en CUDA (con 128 GB de RAM) y desde 24 GB en Vulkan (con 128 GB de RAM).
- Requisitos adicionales CUDA: driver NVIDIA 570 o posterior, bibliotecas `libnvrtc` y `libcublas` de CUDA 12.8+ en `LD_LIBRARY_PATH`, CPU x86-64 con 8 hilos o más, 96 GB de RAM (tabla n-gram de 52 GB fijada en RAM), 111 GB de disco, Linux.
- Opciones de despliegue: motor `cortiq` (Rust) con servidor compatible con OpenAI; `cortiq-cli` se instala con `cargo install cortiq-cli --locked --features cuda` para CUDA o con binarios precompilados para Vulkan. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162-167 tok/s en generación de código y 4419-5252 tok/s en lectura de prompt sobre RTX PRO 6000 96 GB con CUDA; 78-81 tok/s y 1838-1855 tok/s en tarjeta de 24 GB; 107-113 tok/s y 611 tok/s en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-cmf | 145B (MoE latente, 512 expertos/capa) | hasta 32K en benchmarks | HumanEval pass@1 94,5 %; 162-167 tok/s en CUDA | edge0-community-model-1.0 | Hugging Face, motor cortiq |
| Edge0-145B-NVFP4 | 145B | no disponible | modelo base del CMF | no disponible | Hugging Face (Edge0) |
| Edge0-120B-cmf | 120B | no disponible | recomendado por el autor para tarjetas pequeñas | no disponible | Hugging Face (infosave) |
| Qwen3.8-Flash-Next | no disponible | no disponible | base arquitectónica del modelo | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre Qwen3.8-Flash-Next, puede heredar los sesgos del modelo base, pero no hay datos concretos.
- Riesgo de alucinación: no se reporta una evaluación específica; como todo modelo generativo, requiere verificación en producción.
- Limitaciones de idioma: solo se declaran inglés, ruso y chino; el rendimiento en castellano no está evaluado.
- Contexto: los benchmarks se miden hasta 32K tokens; el máximo real no está documentado.
- Licencia: Edge0 Community Model 1.0 (categoría "other"); no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en producción.
- Dependencia de un motor específico: el formato CMF solo es compatible con `cortiq`, lo que limita las opciones de despliegue frente a formatos estándar como GGUF o safetensors.
- Requisitos de sistema elevados: 96-128 GB de RAM del sistema, 111 GB de disco y, en CUDA, driver 570+ y CUDA 12.8+; el arranque inicial tarda un minuto o más.
- Plataforma: solo Linux está soportado según los requisitos del backend CUDA.
- Tool calling y function calling no se mencionan explícitamente; no debe asumirse su soporte sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Edge0-145B-cmf
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Modelo base arquitectónico: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Alternativa para tarjetas pequeñas: https://huggingface.co/infosave/Edge0-120B-cmf
