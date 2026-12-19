# infosave/Edge0-120B-cmf

## Resumen

Edge0-120B-cmf es un modelo de lenguaje de tipo mezcla de expertos latente (latent MoE) empaquetado en un unico fichero CMF de 95,6 GB para el motor de inferencia `cortiq`, escrito en Rust. Lo publica el usuario infosave y deriva del modelo base Edge0/Edge0-120B-NVFP4, del que copia bit a bit los pesos NVFP4 de sus 512 expertos por capa, que operan en dimensiones de 1280. El modelo esta construido sobre Qwen3.8-Flash-Next y esta orientado a generacion de codigo, con soporte de decodificacion especulativa mediante tokens de borrador (MTP).

Su relevancia radica en el formato de empaquetado y el motor: un unico fichero CMF que integra pesos, checksum y perfil de enrutado, con dos backends (CUDA y Vulkan) y la capacidad de ejecutar el modelo completo en una GPU NVIDIA de 64 GB o mas, o repartir parte de los expertos en RAM del sistema (96 GB) para tarjetas desde 12 GB. El autor reporta 149-178 tok/s de generacion de codigo en CUDA sobre una RTX PRO 6000 de 96 GB y un pass@1 de 93,3 % en HumanEval (164 tareas, sin modo thinking).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos latente (latent MoE) sobre Qwen3.8-Flash-Next; 512 expertos por capa a 1280 dimensiones |
| Parametros totales | 120B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens por defecto (`CMF_MAX_SEQ`); 46,3 GB en uso a 32K |
| Tipos de cuantizacion | NVFP4 (pesos de expertos copiados bit a bit del modelo base) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | edge0-community-model-1.0 (licencia "other" con enlace a LICENSE) |
| Formato de pesos | CMF (fichero unico de 95,6 GB, formato de `cortiq`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos latente: cada capa contiene 512 expertos que trabajan en un espacio latente de 1280 dimensiones. Los pesos de esos expertos se conservan en NVFP4, el formato de 4 bits del entrenamiento original de Edge0, y se copian sin recuantizar desde Edge0/Edge0-120B-NVFP4. El modelo base se apoya en Qwen3.8-Flash-Next, lo que hereda su estructura de transformer con enrutado disperso.

El empaquetado CMF anade un perfil de enrutado (`edge0-120b.profile`) y un checksum SHA-256 junto al fichero de pesos. El motor `cortiq` implementa decodificacion especulativa con tokens de borrador (MTP, activables o desactivables con `CMF_QWEN_MTP=0`) y mantiene en RAM una tabla de n-gramas de 52 GB. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y de codigo, con un pass@1 de 93,3 % en HumanEval (164 tareas, modo thinking desactivado).
- Modo thinking opcional, controlado por el parametro `enable_thinking` en la peticion.
- Decodificacion especulativa con tokens de borrador MTP para acelerar la generacion.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`), lo que permite integrarlo en editores y agentes existentes.
- Soporte multilingue en ingles, ruso y chino.
- Backends CUDA y Vulkan, con reparto de expertos entre GPU y RAM del sistema.
- No se menciona soporte de tool calling, function calling, vision, audio ni razonamiento multi-paso explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en el editor: el servidor expone la API de OpenAI en `http://127.0.0.1:8080/v1`, de modo que cualquier plugin que hable ese protocolo (por ejemplo, extensiones de VS Code o Continue) puede conectarse sin adaptadores y recibir autocompletado y generacion de funciones con 149-178 tok/s en CUDA.
- Generacion de tests y documentacion en pipelines de integracion: la ventana de 32 768 tokens permite pasar un fichero de codigo completo y pedir tests unitarios o docstrings; el modo `temperature: 0` da salidas deterministas utiles para revision en CI.
- Migracion y traduccion de codigo entre idiomas de programacion: con 93,3 % en HumanEval y soporte de ingles, ruso y chino, el modelo puede traducir comentarios y documentacion junto con el codigo en repositorios multilingues.
- Despliegue en estaciones de trabajo con GPU de consumo: en tarjetas de 12-32 GB el motor mantiene parte de los expertos en RAM (96 GB necesarios) y sigue ofreciendo 100-118 tok/s en CUDA, lo que hace viable un asistente local sin depender de la nube.
- Servidor de inferencia en entornos con GPU no NVIDIA: el backend Vulkan funciona con cualquier tarjeta que tenga driver Vulkan, con 108-122 tok/s de generacion, adecuado para equipos con GPUs AMD o Intel de 64 GB o mas.
- Analisis de repositorios de hasta 32K tokens: la lectura de prompt alcanza 4 797-5 924 tok/s en CUDA, lo que permite cargar varios ficheros de contexto y responder preguntas sobre ellos en pocos segundos.
- Prototipado de agentes locales: al exponer una API compatible con OpenAI y aceptar cualquier nombre de modelo, se puede conectar a frameworks de agentes que ya usan ese esquema, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 | 93,3 % | 164 tareas, thinking desactivado |
| Generacion de codigo (CUDA, RTX PRO 6000 96 GB) | 149-178 tok/s | MTP activado |
| Lectura de prompt (CUDA, 4K-32K tokens) | 4 797-5 924 tok/s | MTP activado |
| Generacion de codigo (Vulkan) | 108-122 tok/s | MTP activado |
| Lectura de prompt (Vulkan) | 721-725 tok/s | MTP activado |
| Generacion de codigo (CUDA, tarjeta de 24 GB) | 100-118 tok/s | Parte de expertos en RAM |
| Lectura de prompt (CUDA, tarjeta de 24 GB) | 2 394-2 823 tok/s | Parte de expertos en RAM |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de razonamiento en la informacion disponible.

## Requisitos de hardware

- VRAM: 46,3 GB en uso con contexto de 32K cuando el modelo cabe completo en GPU; en tarjetas de 12-64 GB parte de los expertos se aloja en RAM del sistema.
- GPU recomendadas: NVIDIA con 64 GB o mas (el autor midio sobre una RTX PRO 6000 de 96 GB) para el modelo completo en CUDA; desde 12 GB con reparto a RAM. Cualquier GPU con driver Vulkan y 64 GB o mas para el modelo completo en Vulkan.
- GPU de consumo: si cabe en tarjetas de 12-32 GB con CUDA o Vulkan, siempre que el sistema tenga 96 GB de RAM.
- RAM del sistema: 96 GB, de los cuales 52 GB corresponden a la tabla de n-gramas fijada en memoria.
- CPU: x86-64 con 8 hilos o mas.
- Disco: 96 GB para el fichero CMF, el checksum y el perfil de enrutado.
- Sistema operativo: Linux; driver NVIDIA 570 o posterior y bibliotecas CUDA 12.8+ (`libnvrtc`, `libcublas`) para el backend CUDA.
- Despliegue: motor `cortiq` 0.8.95 o posterior (binarios precompilados para Vulkan; compilacion con `--features cuda` para CUDA). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de tok/s indicados en la tabla de benchmarks; el primer arranque tarda un minuto o mas en leer el fichero y cargar la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-120B-cmf | 120B | 32 768 | CMF (NVFP4) | edge0-community-model-1.0 | Hugging Face (525 descargas, 2 likes) |
| Edge0/Edge0-120B-NVFP4 | 120B | no disponible | NVFP4 | no disponible | Hugging Face (modelo base) |
| infosave/Edge0-145B-cmf | 145B | no disponible | CMF | no disponible | Hugging Face (mencionado por el autor) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo de referencia) |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia edge0-community-model-1.0 es de tipo "other"; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que es imprescindible revisar el fichero LICENSE antes de desplegarlo en produccion.
- El modelo solo declara soporte de ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- No se han publicado resultados de benchmarks de razonamiento, matematicas ni conocimiento general, solo HumanEval; el riesgo de alucinacion en tareas fuera de codigo no esta cuantificado.
- El contexto maximo por defecto es de 32 768 tokens; no se documenta si puede ampliarse ni con que coste de memoria.
- El despliegue exige Linux, 96 GB de RAM y 96 GB de disco, ademas de compilar `cortiq` con Rust 1.88 o posterior para CUDA; no hay binarios precompilados con CUDA.
- El backend Vulkan presenta una lectura de prompt mucho mas lenta que CUDA (721-725 tok/s frente a 4 797-5 924 tok/s), lo que penaliza casos de uso con prompts largos.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos agenticos que dependan de llamadas a funciones.
- El modelo depende de un motor propietario especifico (`cortiq`) y de un formato de pesos propio (CMF), lo que reduce la portabilidad frente a formatos como GGUF o safetensors.
- El numero de descargas (525) y de likes (2) es bajo, por lo que la validacion comunitaria del modelo es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Edge0-120B-cmf
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- Modelo de referencia Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de binarios de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil de infosave en Hugging Face: https://huggingface.co/infosave
- Modelo Edge0-145B-cmf: https://huggingface.co/infosave/Edge0-145B-cmf
