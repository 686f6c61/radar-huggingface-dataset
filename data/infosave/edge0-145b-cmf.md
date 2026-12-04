# infosave/Edge0-145B-cmf

## Resumen

Edge0-145B-cmf es una distribución cuantizada del modelo Edge0-145B de Edge0, un modelo de mezcla de expertos (MoE) latente construido sobre Qwen3.8-Flash-Next. El paquete lo publica el usuario infosave en formato CMF (un contenedor único de 110,2 GB) para `cortiq`, un motor de inferencia escrito en Rust que soporta los backends CUDA y Vulkan. Cada capa contiene 512 expertos que operan en 1792 dimensiones y conservan el entrenamiento de 4 bits original: los pesos NVFP4 se copian bit a bit desde el modelo base Edge0/Edge0-145B-NVFP4.

El interés de esta ficha reside en que combina un modelo MoE de gran tamaño con un formato de empaquetado y un runtime poco habituales. Frente a las distribuciones GGUF o safetensors al uso, el CMF integra pesos, perfil de enrutamiento y checksum en un solo fichero, y el motor `cortiq` gestiona de forma automática cuánto del modelo cabe en la VRAM disponible, derivando el resto de expertos a RAM. Esto permite ejecutar un modelo de 145B parámetros en tarjetas de 24 GB o incluso de 12 GB a costa de latencia.

La relevancia actual es doble: por un lado, demuestra que la cuantización NVFP4 de 4 bits con expertos latentes puede mantener una precisión alta en código (HumanEval pass@1 del 94,5 %); por otro, ofrece decodificación especulativa (MTP) y un servidor compatible con la API de OpenAI, lo que lo hace integrable en editores y agentes sin cambios en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) latente, basada en Qwen3.8-Flash-Next; 512 expertos por capa a 1792 dimensiones |
| Parametros totales | 145B (según el nombre del modelo; no se detalla el desglose en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens por defecto (`CMF_MAX_SEQ`), configurable |
| Tipos de cuantizacion | NVFP4 (4 bits) en los pesos de los expertos, copiados bit a bit del modelo base |
| Idiomas soportados | en, ru, zh |
| Licencia | edge0-community-model-1.0 (licencia "other" con nombre propio) |
| Formato de pesos | CMF (contenedor único de 110,2 GB con pesos, perfil de enrutamiento y checksum) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos latente derivada de Qwen3.8-Flash-Next. La arquitectura mantiene 512 expertos por capa, cada uno operando en un espacio latente de 1792 dimensiones, y conserva la cuantización NVFP4 de 4 bits del entrenamiento original de Edge0 sin recuantizar: los pesos se copian bit a bit desde Edge0/Edge0-145B-NVFP4. El paquete CMF añade un perfil de enrutamiento (`edge0-145b.profile`) que el motor `cortiq` usa para decidir qué expertos residen en VRAM y cuáles en RAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se documenta el uso de decodificación especulativa mediante tokens draft (MTP, Multi-Token Prediction), activada por defecto y desactivable con `CMF_QWEN_MTP=0`, que acelera la generación de código. El motor `cortiq` implementa además un servidor HTTP compatible con la API de OpenAI y un modo de un solo slot (`CMF_SERVE_SLOTS=1`) para maximizar el rendimiento por petición.

## Capacidades

- Generación de texto y código: el modelo está orientado explícitamente a tareas de programación, con un 94,5 % de pass@1 en HumanEval (164 tareas, sin modo thinking).
- Razonamiento con modo thinking: la API acepta el parámetro `enable_thinking` para activar o desactivar el razonamiento extendido.
- Decodificación especulativa con tokens draft (MTP) para reducir la latencia en generación de código.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/models`), integrable en editores y agentes sin cambios de cliente.
- Interfaz de chat web integrada en el servidor (`http://127.0.0.1:8080/`).
- Soporte multilingüe limitado a inglés, ruso y chino.
- Ejecución en dos backends: CUDA (NVIDIA) y Vulkan (cualquier GPU con driver Vulkan).
- Gestión automática de memoria: el motor decide al arrancar cuánto del modelo carga en VRAM y deriva el resto de expertos a RAM.

## Casos de uso

- Asistencia de código en el editor: el modelo se conecta como backend compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, de modo que extensiones tipo Continue o Cursor pueden usarlo sin adaptadores; su HumanEval del 94,5 % y su velocidad de 162–167 tok/s en CUDA lo hacen adecuado para autocompletado y generación de funciones completas.
- Generación de tests y refactorización: con 32K tokens de contexto puede recibir un módulo entero y devolver funciones con pruebas, como muestra el ejemplo de la model card (fusión de listas ordenadas con tests).
- Agentes de programación multi-paso: el servidor expone la API estándar de chat, lo que permite integrarlo en bucles de agente que encadenan lecturas de ficheros, ediciones y ejecución de tests, con la ventaja de que todo el cómputo ocurre en local.
- Despliegue en estaciones de trabajo con GPU de consumo: en tarjetas de 12–32 GB el motor deriva parte de los expertos a RAM (requiere 128 GB de RAM), lo que permite usar el modelo en un equipo de escritorio sin GPU de datacenter.
- Procesamiento por lotes de código en pipelines de CI/CD: el modo `CMF_SERVE_SLOTS=1` ofrece velocidad máxima por petición, útil para tareas de revisión estática, generación de documentación o migración de código en un runner con GPU.
- Entornos con hardware no NVIDIA: el backend Vulkan permite ejecutar el modelo en GPUs AMD o Intel con driver Vulkan, con velocidades de 107–113 tok/s en generación de código y 611 tok/s en lectura de prompt.
- Inferencia local con requisitos de privacidad: al ejecutarse íntegramente en la máquina del usuario y no requerir conexión externa, encaja en escenarios donde el código no puede salir de la red corporativa.
- Uso en ruso y chino: para equipos que trabajan con documentación o código comentado en estos idiomas, el modelo cubre los tres idiomas declarados (en, ru, zh).

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una RTX PRO 6000 de 96 GB con tokens draft (MTP) activados, greedy y thinking desactivado, media de dos ejecuciones:

| Metrica | Resultado |
|---|---|
| HumanEval pass@1 (164 tareas, thinking off) | 94,5 % |
| Generación de código, CUDA, prompt 1K | 175 tok/s |
| Generación de código, CUDA, prompt 4K | 167 tok/s |
| Generación de código, CUDA, prompt 16K | 163 tok/s |
| Lectura de prompt, CUDA, 4K | 5 252 tok/s |
| Lectura de prompt, CUDA, 16K | 4 758 tok/s |
| Generación de código, Vulkan | 107–113 tok/s |
| Lectura de prompt, Vulkan | 611 tok/s |
| Generación de código, tarjeta de 24 GB (CUDA) | 78–81 tok/s |
| Lectura de prompt, tarjeta de 24 GB (CUDA) | 1 838–1 855 tok/s |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el modelo completo ocupa 60,2 GB en uso con contexto de 32K en una GPU de 80 GB o más. En tarjetas de 24 GB o menos, parte de los expertos se deriva a RAM.
- GPU recomendadas: RTX PRO 6000 de 96 GB (referencia de las mediciones), cualquier NVIDIA de 80 GB o más para el modelo completo; desde 12 GB con expertos en RAM; GPUs con driver Vulkan para el backend alternativo.
- RAM: 96 GB en el caso de GPU grande (la tabla de n-gramas de 52 GB se fija en RAM); 128 GB en tarjetas pequeñas.
- CPU: x86-64 con 8 hilos o más.
- Disco: 111 GB.
- Sistema operativo: Linux.
- Driver NVIDIA: 570 o posterior; bibliotecas CUDA 12.8+ (`libnvrtc` y `libcublas`) en `LD_LIBRARY_PATH`.
- Despliegue: motor `cortiq` 0.8.95 o posterior (compilado con `--features cuda` para NVIDIA, o binarios precompilados para Vulkan). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles con el formato CMF.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque tarda un minuto o más en leer el fichero y cargar la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-cmf | 145B (MoE latente, NVFP4) | 32 768 tokens | HumanEval 94,5 %; 162–175 tok/s en CUDA (RTX PRO 6000) | edge0-community-model-1.0 | Hugging Face, formato CMF para `cortiq` |
| Edge0-120B-cmf | 120B (según nombre) | no disponible | no disponible | edge0-community-model-1.0 (presumiblemente) | Hugging Face, recomendado por el autor para tarjetas pequeñas |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de la familia) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al modelo tratado.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés, ruso y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto limitado a 32 768 tokens por defecto; ampliarlo requiere ajustar `CMF_MAX_SEQ` y consume más VRAM.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible; en código puede producir APIs o funciones inexistentes.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- Licencia: `edge0-community-model-1.0` es una licencia "other" con nombre propio; es imprescindible leer el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Dependencia de un runtime específico: el formato CMF solo lo carga `cortiq`, un motor joven (versión 0.8.95+); no hay soporte documentado en vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- Requisitos de memoria exigentes: 96–128 GB de RAM y 111 GB de disco, incluso cuando la GPU es pequeña.
- Solo Linux: no se documenta soporte para Windows ni macOS.
- El rendimiento medido corresponde a una RTX PRO 6000 de 96 GB; en tarjetas de consumo la velocidad cae a 78–81 tok/s (24 GB) y previsiblemente más en 12 GB.
- La model card incluye la nota de que el nombre listado en `/v1/models` es `qwen4_exp-cortiq`, lo que puede confundir en integraciones que validen el nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Edge0-145B-cmf
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Modelo alternativo para tarjetas pequeñas: https://huggingface.co/infosave/Edge0-120B-cmf
- Modelo de referencia de la familia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del formato CMF y del motor cortiq: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
