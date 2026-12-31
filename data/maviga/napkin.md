# maviga/napkin

## Resumen

NAPKIN no es un modelo de pesos, sino un motor de inferencia de codigo abierto publicado en el repositorio `maviga/napkin` de Hugging Face y desarrollado por el autor maviga (el codigo vive en GitHub, en `mavizao/napkin`). Su proposito es ejecutar modelos de lenguaje de gran tamano en local sobre un unico chip: el AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S con 128 GB de memoria compartida y NPU XDNA 2), tanto en Windows 11 como en Linux nativo.

El motor expone una API compatible con OpenAI y Anthropic, un chat web en el puerto 8080 y un panel de monitorizacion en vivo. Incluye kernels HIP propios compilados para `gfx1151` (no envuelve llama.cpp, vLLM ni PyTorch), pipelines NPU de capa completa, decodificacion especulativa con MTP y cache de prefijo. La version de referencia es la v2.9.0, con licencia Apache 2.0 para el codigo, mientras que cada modelo descargado conserva su licencia original.

Es relevante ahora porque la ficha de Hugging Face no aloja pesos: actua como punto de entrada a un stack de inferencia optimizado para hardware AMD de consumo con memoria unificada de 128 GB, con cifras publicadas de hasta 4.596 tokens/s de prefill y 188,7 tokens/s de decode en Qwen4-35B-A3B a 93 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (kernels HIP propios para `gfx1151`, pipelines XDNA 2 NPU y decodificacion especulativa con MTP); no es un modelo de lenguaje |
| Parametros totales | No aplica (motor); los modelos soportados van de 35B-A3B a 95B-A7B y Qwen3.8-Flash-Next |
| Parametros activos | No aplica (motor) |
| Longitud de contexto | Depende del modelo cargado; benchmarks publicados hasta 256k tokens de prompt |
| Tipos de cuantizacion | MXFP4 (Quark), PLEFP8, INT8 en modo Normal y 4-bit para capas densas en modo `--fast`; importacion desde safetensors, GGUF, NVFP4, AWQ y MLX |
| Idiomas soportados | Ingles (`en` como idioma declarado en la metadata) |
| Licencia | Apache 2.0 (codigo del motor); cada modelo descargado mantiene su propia licencia |
| Formato de pesos | El repositorio no contiene pesos; el motor descarga y convierte formatos safetensors, GGUF, NVFP4, AWQ y MLX |

## Arquitectura y entrenamiento

NAPKIN es un motor de inferencia escrito en C++/HIP con kernels propios para la arquitectura `gfx1151` de la GPU Radeon 8060S, compilados de forma anticipada (*ahead-of-time*). Combina GPU y NPU XDNA 2 en el mismo prompt mediante pipelines NPU de capa completa y sin drenaje (*zero-drain*), activos tanto en Windows 11 como en Linux nativo. No existe un modo solo-GPU: la NPU y su driver `amdxdna` son requisito obligatorio para los tres modelos soportados.

Entre sus innovaciones tecnicas destaca el modo ECO (`--eco-mode`), que limita la potencia del paquete a 36 W (35 W sostenidos, un 62 % menos) y desvia mas prefill hacia la NPU (~0,5 W), logrando temperaturas de GPU 27-30 °C mas bajas (56-57 °C) y un ventilador mas silencioso. Ademas incorpora decodificacion especulativa con *prompt lookup* y las capas MTP del modelo, cache de prefijo por turno y soporte de hasta cuatro peticiones simultaneas en un mismo motor. El modo `--fast` convierte parte de las capas densas a un formato 4-bit, mientras que el modo Normal las mantiene en INT8. No hay datos de entrenamiento propios porque no se trata de un modelo entrenado, sino de infraestructura de ejecucion.

## Capacidades

- Servidor HTTP compatible con las API de OpenAI y Anthropic.
- Chat web integrado (`http://127.0.0.1:8080/chat`) y panel de monitorizacion en vivo.
- Descarga y gestion de modelos mediante `napkin pull`, con conversion a formato interno mediante `napkin import <owner>/<model>`.
- Importacion de fine-tunes, merges y LoRA desde safetensors, GGUF, NVFP4, AWQ y MLX.
- Decodificacion especulativa con MTP y *prompt lookup* para acelerar la generacion.
- Cache de prefijo: cada turno de conversacion solo procesa los tokens nuevos.
- Hasta cuatro peticiones concurrentes en el mismo motor.
- Modo ECO de bajo consumo (<40 W) con mayor descarga de prefills en NPU.
- Comprobacion del entorno con `napkin doctor`.
- Los modelos servidos (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Mistral 5 Nano) leen texto, imagenes y PDF escaneados, y soportan *tool calls* y modo de razonamiento (*thinking*).
- Plataformas soportadas: Windows 11, Linux nativo (Ubuntu 24.04.5, kernel 7.4, ROCm 10.3) y WSL2.

## Casos de uso

- Inferencia local privada en estaciones de trabajo AMD: desplegar Qwen4-35B-A3B o Mistral 5 Nano en un Ryzen AI Max+ 395 permite mantener datos dentro del equipo sin depender de la nube, gracias a los 128 GB de memoria unificada (64 GB asignados a GPU).
- Asistente de codigo en IDE mediante API compatible con OpenAI: los clientes existentes (extensiones, agentes, scripts) apuntan a `127.0.0.1:8080` y el motor sirve decodificacion de codigo a 77-182 tokens/s segun modelo.
- Analisis de documentos escaneados y PDF: los tres modelos soportados procesan texto e imagenes, con prompts de hasta 256k tokens medidos en prefill (1.777-3.392 tokens/s), adecuado para extraccion y resumen de documentacion extensa.
- Atencion al cliente multi-turno: la cache de prefijo evita reprocesar la historia previa y el motor admite cuatro peticiones concurrentes, lo que permite varias conversaciones simultaneas sobre el mismo servidor local.
- Orquestacion de agentes con *tool calling*: los modelos del catalogo soportan llamadas a herramientas y razonamiento por pasos, y la API compatible con OpenAI/Anthropic facilita integrarlos en frameworks de agentes existentes.
- Despliegue en entornos con restriccion termica o energetica: `--eco-mode` limita el consumo a 36 W con temperaturas de 56-57 °C, util para puestos de trabajo peque os, laboratorios o instalaciones con refrigeracion limitada.
- Evaluacion de fine-tunes y LoRA propios: `napkin import` convierte pesos en safetensors, GGUF, AWQ o MLX al formato del motor para probar modelos derivados sin depender del modelo oficial.
- Prototipado de pipelines con API Anthropic: aplicaciones construidas contra la API de Anthropic pueden apuntarse a NAPKIN sin reescritura, gracias a la compatibilidad declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el propio autor lo confirma: "We have not published accuracy benchmarks of the models on NAPKIN." Los datos publicados son unicamente de rendimiento del motor (tokens/s), medidos de extremo a extremo en el cliente HTTP, en Linux nativo a 93 W, temperatura 0, sin thinking:

| Metrica (tokens/s) | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Mistral 5 Nano |
| :--- | ---: | ---: | ---: |
| Prefill 4k | 2.004 | 4.505 | 3.107 |
| Prefill 8k | 2.168 | 4.596 | 3.043 |
| Prefill 32k | 2.094 | 4.333 | 2.934 |
| Prefill 256k | 1.777 | 3.392 | 2.218 |
| Decode JSON | 111,4 | 188,7 | 137,1 |
| Decode codigo | 77,9 | 182,7 | 106,2 |
| Decode prosa | 51,8 | 92,7 | 87,1 |
| Cuatro peticiones simultaneas (salida total) | 103,3 | 222,4 | 152,2 |

En modo ECO (<40 W) con Qwen4-35B-A3B se alcanzan 2.429 tokens/s de prefill y 130 tokens/s de decode de codigo a 56-57 °C de GPU. Entorno de medida: Ryzen AI Max+ 395 a 93 W, Ubuntu 24.04.5, kernel 7.4, ROCm 10.3, firmware `amdxdna` 1.1.2.65, flag `--fast`, prefill NPU de capa completa, cache Engram caliente; mediana de tres peticiones y una sola peticion a partir de 64k.

## Requisitos de hardware

- Chip exclusivo: AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S) con 128 GB de memoria y 64 GB asignados a la GPU. El motor no funciona en otra plataforma.
- NPU XDNA 2 accesible con driver `amdxdna` operativo: requisito obligatorio para todos los modelos; no hay modo solo-GPU.
- Python 3.12 requerido para la instalacion.
- BIOS: configuracion de 64 GB de memoria asignada a la GPU.
- Consumo y termica: 93 W en modo por defecto; <40 W con `--eco-mode` (paquete limitado a 36 W, 35 W sostenidos).
- Espacio en disco por modelo: 42 GB (Qwen4-35B-A3B), 123 GB (Qwen3.8-Flash-Next), 60 GB (Mistral 5 Nano).
- No cabe en GPU de consumo convencional: la plataforma objetivo no tiene VRAM discreta, sino memoria unificada del APU.
- Sistemas operativos: Windows 11, Linux nativo (probado en Ubuntu 24.04.5) y WSL2.
- Despliegue: instalador PowerShell (`install.ps1`), `napkin doctor`, `napkin pull`, `napkin serve`; no requiere vLLM, llama.cpp, Ollama ni PyTorch.
- Throughput estimado: 1.777-4.596 tokens/s de prefill y 51,8-188,7 tokens/s de decode segun modelo y tarea (ver tabla anterior).

## Comparativa con modelos similares

| Aspecto | NAPKIN v2.9.0 | llama.cpp | vLLM |
| :--- | :--- | :--- | :--- |
| Tipo | Motor de inferencia | Motor de inferencia | Motor de inferencia |
| Hardware objetivo | Solo Ryzen AI Max+ 395 (GPU + NPU XDNA 2) | Amplio (CPU, GPU mainstream) | GPUs NVIDIA/AMD de datacenter |
| API compatible | OpenAI y Anthropic | OpenAI | OpenAI |
| Soporte de NPU | Si (XDNA 2, capa completa) | no disponible | no disponible |
| Concurrencia | Hasta 4 peticiones | no disponible en la informacion obtenida | Alta |
| Licencia | Apache 2.0 | MIT | Apache 2.0 |
| Uso comercial | Si (codigo); cada modelo con su licencia | Si | Si |

Nota: esta comparativa es sobre motores, no sobre modelos de lenguaje, porque NAPKIN no publica pesos. Los modelos que sirve (Qwen4-35B-A3B, Qwen3.8-Flash-Next, Mistral 5 Nano) son pesos externos cuyos propios benchmarks y licencias corresponden a sus autores.

## Limitaciones y advertencias

- NAPKIN no es un modelo: no genera ni entrena pesos y no contiene ficheros de modelo en su repositorio de Hugging Face.
- Funciona unicamente en el Ryzen AI Max+ 395 (Strix Halo) con 128 GB y 64 GB asignados a GPU; cualquier otro hardware queda descartado.
- Requiere NPU XDNA 2 accesible y funcionando; si falla el driver `amdxdna`, no hay alternativa solo-GPU.
- No se han publicado benchmarks de precision de los modelos servidos en NAPKIN, por lo que no hay evidencia publicada de que la cuantizacion MXFP4 o el modo `--fast` no degrade calidad frente a los pesos originales; hay que validar en cada caso.
- Riesgo de alucinacion: al depender de modelos externos, hereda los sesgos y limites de cada modelo descargado.
- Idioma: la metadata del repositorio declara solo ingles (`en`); no hay soporte multilingue declarado por el motor ni por los pesos citados.
- Licencia: Apache 2.0 aplica al codigo del motor, no a los pesos; cada modelo descargado (Qwen, Mistral, AMD) tiene su propia licencia y debe revisarse para uso comercial.
- Modo `--fast`: convierte parte de las capas densas a 4-bit; el modo Normal mantiene INT8, por lo que para maxima fidelidad habria que usar Normal.
- Concurrencia limitada a cuatro peticiones por motor, insuficiente para cargas de produccion multiusuario de alta demanda.
- El proyecto tiene 0 descargas y 1 like en Hugging Face y un autor individual; el soporte y la madurez del proyecto deben valorarse con cautela antes de usarlo en produccion.
- En Windows los datos termicos citados en la model card proceden principalmente de Linux nativo y modo ECO; consultar las tablas completas del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maviga/napkin
- Codigo fuente en GitHub: https://github.com/mavizao/napkin
- Benchmarks completos: https://github.com/mavizao/napkin/blob/main/BENCHMARKS.md
- Guia Linux y WSL2: https://github.com/mavizao/napkin/blob/main/docs/GUIDE.md
- Incidencias: https://github.com/mavizao/napkin/issues
- Motor hermano para AMD Instinct: https://huggingface.co/maviga/redline
- Qwen4-35B-A3B Quark MXFP4: https://huggingface.co/amd/Qwen4-35B-A3B-Quark-MXFP4
- Qwen/Qwen4-35B-A3B (capas MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen3.8-Flash-Next Quark MXFP4 PLEFP8: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4-PLEFP8
- Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Grafica de throughput: https://raw.githubusercontent.com/mavizao/napkin/main/assets/charts/00_tok_s.png
