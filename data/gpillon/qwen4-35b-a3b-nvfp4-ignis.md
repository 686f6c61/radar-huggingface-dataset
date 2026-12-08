# gpillon/Qwen4-35B-A3B-NVFP4-ignis

## Resumen

Qwen4-35B-A3B-NVFP4-ignis es un artefacto de inferencia empaquetado por gpillon a partir del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, que incluye torre de vision y cabeza MTP. El paquete no es un checkpoint de Transformers, safetensors ni GGUF: es un unico fichero de 33,6 GB en formato propietario que solo lee ignis, un servidor compatible con la API de OpenAI disenado para ejecutarse en una sola tarjeta NVIDIA RTX.

La aportacion principal es la cuantizacion de los 10.240 expertos enrutados a NVFP4, el formato de 4 bits que las tarjetas Blackwell multiplican directamente en sus tensor cores FP4. El resto de pesos (atencion, embeddings, torre de vision, cabeza MTP) se mantiene en 8 bits, y se anaden una tabla n-gram de 11,52 GB y un drafter DFlash2 para decodificacion especulativa. El objetivo es que todos los expertos quepan en la memoria de una GPU de 32 GB, como la RTX 5090, sin descargar expertos a RAM.

Es relevante porque demuestra inferencia MoE de gran escala en hardware de consumo: con el MTP head cargado, el contexto alcanza 983.040 tokens y el pool de KV admite aproximadamente 1,04 millones de tokens, con una velocidad de decodificacion de hasta 790 tok/s en generacion de codigo gracias al drafter DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabeza MTP; empaquetado NVFP4 para ignis |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 983.040 tokens (con MTP head cargado); pool KV de ~1,04 millones de tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; 8 bits en el resto de pesos; activaciones en 4 bits |
| Idiomas soportados | no disponible (la model card reporta evaluacion en ingles, italiano, chino, aleman y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero unico `.ignis` (no es safetensors, GGUF ni checkpoint de Transformers) |
| Tamano del artefacto | 33,6 GB |
| Desglose interno | texto 21,05 GB; tabla n-gram 11,52 GB; MTP 0,36 GB; vision 0,48 GB; DFlash2 0,22 GB; registro 0,7 MB |
| Hardware objetivo | NVIDIA Blackwell de 32 GB o mas (RTX 5090 y superiores) |
| Servidor de inferencia | ignis (API compatible con OpenAI) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 10.240 expertos enrutados, de los cuales se activa un subconjunto pequeno por token (3.000 millones de parametros activos sobre 35.000 millones totales). Incorpora una torre de vision para entrada image-text-to-text, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram que acelera la generacion mediante prediccion de secuencias frecuentes. El paquete anade ademas un drafter DFlash2 independiente, tambien para decodificacion especulativa.

Los pesos proceden de tres fuentes: los expertos enrutados son los pesos NVFP4 de RadixArk/Qwen4-35B-A3B-NVFP4 en la revision 7d83fac3, verificados cada uno contra los pesos dequantizados del checkpoint original durante la conversion; el resto de pesos (8 bits, tabla n-gram, cabeza MTP y torre de vision) proviene byte a byte del fichero gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis en la revision d3144f02; y el drafter DFlash2 es el publicado por RadixArk/Qwen4-35B-A3B-Dflash2 en la revision cb9d9b2, convertido a NVFP4 conservando su config.json sin cambios. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de atencion del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 983.040 tokens).
- Generacion de codigo en varios lenguajes, con velocidad especialmente alta en este dominio (790 tok/s con DFlash2).
- Generacion de JSON estructurado (732 tok/s con DFlash2).
- Razonamiento matematico (evaluado en la comparacion de fidelidad con 93,1% de coincidencia en el token superior).
- Vision e image-text-to-text: la torre de vision (0,48 GB) permite introducir imagenes en la conversacion.
- Capacidades multilingues: la model card evalua fidelidad en ingles, italiano, chino, aleman y japones.
- Decodificacion especulativa mediante dos mecanismos: cabeza MTP integrada y drafter DFlash2 opcional.
- Servido a traves de una API compatible con OpenAI (`/v1`) con Playground web (`/ui/`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso.

## Casos de uso

- Asistente conversacional local con contexto largo: el pool KV de ~1,04 millones de tokens permite mantener historiales extensos o documentos completos en memoria sin truncar, adecuado para despliegues en una unica RTX 5090.
- Generacion de codigo en estacion de trabajo: con 790 tok/s en decodificacion de codigo y 96,7% de coincidencia en el token superior en Python, es viable como copiloto local integrado en el editor o en scripts de generacion masiva.
- Produccion de JSON estructurado para pipelines: la velocidad de 732 tok/s en JSON y la fidelidad de 0,042 nats de divergencia KL lo hacen apto para extraccion de datos y rellenado de esquemas en lote.
- Procesamiento de imagenes en conversacion: la torre de vision permite tareas de descripcion, respuesta sobre capturas o documents escaneados dentro de un chat servido por la API compatible con OpenAI.
- Evaluacion de cuantizacion e investigacion: el registro de conversion (0,7 MB) y las tablas de divergencia KL por dominio permiten estudiar el impacto de NVFP4 frente a BF16 en distintos tipos de texto.
- Servicio multi-usuario en una sola GPU: con 4 peticiones simultaneas alcanza 865 tok/s agregados con MTP, suficiente para un equipo pequeno o un entorno de pruebas de agentes.
- Traduccion y generacion multilingue: la fidelidad medida en italiano, aleman, chino y japones (86-89% de coincidencia en el token superior) respalda su uso en tareas de traduccion no critica.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido con `ignis-bench qwen4-compare` el 2026-12-08 en una RTX 5090 (host PCIe Gen 3), cache KV hq-e8-2b, tabla n-gram en RAM y todos los expertos en memoria de la tarjeta:

| Escenario | Sin drafting (tok/s) | MTP head (tok/s) | DFlash2 (tok/s) |
|---|---:|---:|---:|
| Codigo, 1 peticion | 320 | 533 | 790 |
| JSON, 1 peticion | 321 | 512 | 732 |
| Conversacion, 1 peticion | 320 | 439 | 439 |
| Prosa, 1 peticion | 322 | 381 | 360 |
| 4 peticiones simultaneas | 751 | 865 | 802 |

Latencia del primer token: aproximadamente 0,48 s para un prompt de 8.192 tokens y 3,8 s para uno de 65.536 tokens.

Fidelidad frente a los pesos BF16 originales (4 peticiones simultaneas, cache KV hq-e8-2b):

| Texto | Divergencia KL (nats) | Mismo token superior |
|---|---:|---:|
| Chat | 0,024 | 95,6% |
| Codigo | 0,042 | 92,6% |
| Python | 0,045 | 96,7% |
| Prosa en ingles | 0,066 | 88,4% |
| Italiano | 0,067 | 89,3% |
| Chino | 0,065 | 86,1% |
| Matematicas | 0,075 | 93,1% |
| Aleman | 0,079 | 89,2% |
| Japones | 0,081 | 87,3% |
| Conjunto | 0,053 | 91,2% |

Las activaciones de prompt en 4 bits producen una divergencia de 0,072 nats (89,9% de coincidencia en el token superior) sobre los tokens del propio prompt. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB o mas; el artefacto completo ocupa 33,6 GB, pero la tabla n-gram (11,52 GB) puede residir en RAM del sistema, dejando el modelo de texto (21,05 GB) y el resto en la GPU.
- GPU recomendadas: NVIDIA Blackwell de 32 GB o superior, como la RTX 5090; el formato NVFP4 depende de los tensor cores FP4 de Blackwell.
- No cabe en GPUs consumer anteriores (Ada Lovelace, Ampere) por la dependencia del formato FP4 y por capacidad de memoria.
- Despliegue: exclusivamente mediante ignis (`ignis-server --model-artifact <dir>/qwen4_35b_a3b_nvfp4.ignis`), que expone la API de OpenAI en `http://127.0.0.1:8000/v1` y un Playground en `/ui/`. No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: primer token en ~0,48 s (prompt de 8.192 tokens) y ~3,8 s (65.536 tokens); decodificacion de 320 a 790 tok/s segun modo de drafting y dominio; 865 tok/s agregados con 4 peticiones concurrentes y MTP.
- La lectura del drafter DFlash2 es opcional: un arranque que no lo solicita nunca lee su parte del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-ignis (este) | 35B totales / 3B activos | 983.040 tokens | NVFP4 expertos + 8 bits resto | Apache 2.0 | ignis, RTX 5090 32 GB |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Transformers y ecosistema estandar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | checkpoint NVFP4 de referencia |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis | 35B totales / 3B activos | no disponible | 3 bits por peso (trellis) | Apache 2.0 | ignis, menor huella de memoria |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- El artefacto solo lo lee ignis; no es utilizable con Transformers, llama.cpp, vLLM ni otras herramientas estandar.
- Dependencia estricta de hardware Blackwell: no funciona en GPUs sin tensor cores FP4.
- La cuantizacion introduce divergencia respecto a BF16: 0,053 nats de KL en el conjunto y hasta 0,081 nats en japones, con solo 86,1% de coincidencia en el token superior en chino. En tareas de alta precision puede ser insuficiente.
- Las activaciones en 4 bits anaden divergencia adicional en la lectura del prompt (0,072 nats, 89,9% de coincidencia).
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las limitaciones del modelo base Qwen4-35B-A3B.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no declarados formalmente; la evaluacion de fidelidad cubre solo cinco idiomas.
- No se documenta soporte de tool calling ni de flujos agenticos multi-paso, lo que limita su uso en pipelines de agentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del checkpoint NVFP4 de origen.
- El rendimiento medido corresponde a una configuracion concreta (RTX 5090, host PCIe Gen 3, cache hq-e8-2b); otros equipos pueden variar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Paquete trellis 3bpw (gpillon): https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis/tree/d3144f025312f89092fb8e43b1a87eb8016a0223
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de ignis: https://github.com/gpillon/ignis
- Guia para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
