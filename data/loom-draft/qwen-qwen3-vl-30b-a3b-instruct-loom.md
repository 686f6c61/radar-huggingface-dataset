# loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom` es un paquete Loom (programas `.loom` y tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3VL-30B-A3B-Instruct-Q4_K_M.gguf` de `Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF`, generado con la herramienta `loom-port`. El autor del repositorio es la organizacion `loom-draft`, dentro del ecosistema Loom (ROCm/hrx-system), orientado a ejecutar modelos en GPUs AMD, en concreto en Strix Halo.

El modelo subyacente es Qwen3-VL-30B-A3B-Instruct, un modelo multimodal de Qwen con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura estandar de la familia. Este repositorio no aporta pesos nuevos: es un envoltorio de ejecucion con cuantizacion Q4_K_M que permite servirlo mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero practica: el modelo base es ampliamente conocido, y lo diferencial aqui es la ruta de despliegue en AMD Strix Halo con medidas de rendimiento publicadas frente a llama.cpp ROCm. Se trata, no obstante, de un runtime en estado de borrador (draft): versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF); el paquete Loom no la modifica |
| Parametros totales | 30B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el contexto maximo del modelo base no se detalla en la ficha |
| Tipos de cuantizacion | Q4_K_M (GGUF) exclusivamente en este paquete |
| Idiomas soportados | No disponible en la informacion del repositorio |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3VL-30B-A3B-Instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El repositorio no modifica el modelo: empaqueta el GGUF Q4_K_M de Qwen3-VL-30B-A3B-Instruct. La arquitectura corresponde, por tanto, a la del modelo base de Qwen: un transformer con mezcla de expertos de 30B totales y unos 3B activos, con capacidad de entrada de imagen en el modelo original (Loom, en cambio, no soporta entrada de imagen).

El paquete se genera con `loom-port` en el commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime de loom-port. Incluye parametros de preset relevantes: `context size` de 40.960 tokens por peticion, `max_tokens` de 4.096 en salida y 1 peticion concurrente. El soporte de tool calling y de muestreo personalizado figura como "no determinado" en la matriz de funcionalidades. El repositorio no detalla datos de entrenamiento, tokens vistos ni proceso de ajuste (RLHF/DPO), por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad multimodal del modelo base: el GGUF original admite imagen, pero Loom no soporta entrada de imagen en este paquete.
- Razonamiento y modo thinking: no aplica segun la matriz de funcionalidades del repositorio.
- Tool calling / function calling: no determinado.
- Muestreo personalizado: no determinado.
- Contexto de hasta 40.960 tokens por peticion, con un unico slot de concurrencia.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Audio: no aplica.

## Casos de uso

- Despliegue local en AMD Strix Halo: el paquete esta optimizado para `loom-serve` sobre `amdgpu://` en runners Strix Halo con limite de 85 W; util para prototipar inferencia MoE de 30B en hardware integrado AMD sin depender de CUDA.
- Servidor de chat compatible con OpenAI: la API `/v1/chat/completions` permite sustituir un endpoint OpenAI en herramientas existentes; adecuado para entornos de desarrollo donde se quiere un LLM local con este formato.
- Procesamiento de documentos largos de hasta 32k tokens: las medidas de prefill del paquete (641,5 tok/s a 32k) y el contexto de 40.960 tokens lo hacen util para resumir o analizar documentos extensos en un entorno de una sola peticion.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye tablas de rendimiento frente a llama.cpp ROCm y los scripts de agregacion, por lo que sirve como banco de pruebas para medir el avance de Loom frente a llama.cpp en el mismo GGUF.
- Integracion en pipelines CI/CD de pruebas de rendimiento: los datos de `decode_2k`, prefill por tamanos y margen frente a llama.cpp permiten monitorizar regresiones de runtime en runners AMD.
- Experimentacion academica con MoE cuantizado en Q4_K_M: permite estudiar el comportamiento de la cuantizacion Q4_K_M en un modelo de 30B con 3B activos en GPUs AMD, usando como referencia la implementacion de llama.cpp.

## Benchmarks y rendimiento

Rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1419`), mismo GGUF y mismo runner AMD Strix Halo (DevLab Dispatch, 85 W):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,7 | +13 % |
| Decode tok/s, contexto 2k | 75,5 | +6 % |
| Decode tok/s, contexto 32k | 26,0 | -29 % |
| Prefill tok/s, documento 1k | 1593,5 | -1 % |
| Prefill tok/s, documento 2k | 1649,1 | +3 % |
| Prefill tok/s, documento 8k | 1430,6 | +1 % |
| Prefill tok/s, documento 16k | 1003,1 | -10 % |
| Prefill tok/s, documento 32k | 641,5 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: medianas de 3 sesiones (mediana de las muestras de cada sesion), medidas el 2026-12-27 en un runner X2-LA03-S04-D06 con hrx-loom `loom-serve` desde loom-port `85a695125d`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Los margenes de +-3 % se consideran empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco hay roofline calculado ni evidencia publicada de pruebas de correctitud (`kernel_tests`, `golden`, `compare`, `kl` figuran como "no evidence").

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; el GGUF Q4_K_M de un modelo de 30B suele rondar los 18-20 GB de pesos mas overhead, pero este dato no esta confirmado en el repositorio.
- Hardware objetivo declarado: GPU AMD Strix Halo (APU con memoria unificada), servido como `amdgpu://` con `--pool_backing=fixed`.
- GPU recomendadas: ninguna lista explicita; el paquete esta orientado a AMD Strix Halo en entorno Linux. No se mencionan A100, H100 ni RTX 4090.
- Uso en GPU consumer: no disponible de forma explicita; el runner de referencia es un Strix Halo con limite de 85 W.
- Despliegue: `loom-serve` (requiere compilar desde loom-port `85a695125d` mientras no salga una release de hrx-loom que lo incluya). Tambien se menciona Lemonade (`lemonade pull`), pero la version publicada no puede servir estos programas todavia. El GGUF original es compatible con llama.cpp en otras plataformas.
- Latencia y throughput: 86,7 tok/s de decode con prompt corto y 1649,1 tok/s de prefill a 2k en Strix Halo a 85 W (ver tabla de benchmarks).
- Concurrencia: 1 peticion simultanea; los datos de 4 streams no estan medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-30B-A3B-Instruct-loom (este) | 30B MoE (~3B activos) | 40.960 tokens (preset Loom) | Sin benchmarks de calidad; decode 86,7 tok/s en Strix Halo | MIT | Repo HF; runtime en estado draft |
| Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF (base) | 30B MoE | contexto del modelo base no disponible | Mismo modelo; benchmarks de calidad no consultados | MIT (segun este repo) | GGUF en HF; ampliamente usable con llama.cpp |
| llama.cpp ROCm `llamacpp-rocm/b1419` con el mismo GGUF | 30B MoE | 65.536 configurado en benchmark | Decode hasta -13 % frente a Loom, prefill hasta +19 % mejor a 32k | MIT | Distribucion estándar |

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Plataforma muy restringida: el paquete solo se ha probado en Strix Halo Linux con ROCm; no hay datos para GPUs NVIDIA ni para otras AMD.
- Rendimiento irregular frente a llama.cpp: gana en decode corto y contexto 2k, pero pierde de forma notable en contexto largo (-29 % en decode a 32k, -19 % en prefill a 32k).
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantia publicada de equivalencia numerica con la implementacion de referencia.
- Simple entrada de imagen en Loom pese a que el modelo base es multimodal.
- Concurrencia de 1 peticion y salida limitada a 4.096 tokens: no adecuado para cargas de alto paralelismo.
- Tool calling y muestreo "no determinados": no conviene asumir su comportamiento en produccion.
- El repositorio no documenta datos de sesgo, datos de entrenamiento ni idiomas; el tamaño reportado del repo es 0,0 GB en el momento de la consulta, lo que indica que los artefactos pueden no estar completos.
- La licencia MIT declarada aplica al paquete; conviene verificar la licencia del modelo base de Qwen antes de uso comercial.
- La busqueda web devuelve resultados de Loom (la plataforma de grabacion de video) y Loom (marca de ropa), no relacionados con el proyecto; no se han localizado fuentes adicionales del ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct-GGUF
- Proyecto ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencias (DevLab Dispatch run 52067701918): https://github.com/loom-fun/loom-port/actions/runs/52067701918
