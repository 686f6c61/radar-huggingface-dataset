# AXERA-TECH/Pi0.5-Base-AX8860-llama.cpp

## Resumen

Pi0.5-Base-AX8860-llama.cpp es una redistribucion en formato GGUF del modelo Pi0.5-Base (3.353.433.872 parametros), una politica visual-lenguaje-accion (VLA) desarrollada originalmente por Physical Intelligence y publicada en LeRobot, adaptada por AXERA-TECH para ejecutarse integramente en la NPU de los SoC AX8860 y AX8860P mediante el backend generico `ggml-axera` de llama.cpp. El modelo recibe tres imagenes de camara (3x SigLIP-So400m a 224x224) junto con instrucciones en lenguaje natural y produce chunks de acciones roboticas de 50 pasos con dimension 32.

La relevancia de esta ficha radica en que demuestra inferencia VLA completa a 5,23-5,64 Hz en una unica placa embebida de 4 nucleos NPU a 1,0 GHz con 48 GiB de CMM, sin ninguna caida a CPU, manteniendo una similitud coseno de las acciones de 0,99953-0,99963 frente a la referencia PyTorch FP32. El repositorio incluye pesos GGUF preconvertidos, binario ARM64 precompilado, scripts de ejecucion y utilidades de conversion desde safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA en tres etapas: 3x SigLIP-So400m (27 capas, 224x224, 256 patches por vista) + proyector multimodal; PaliGemma-2B (18 capas, prefijo bidireccional T=832 con KV Cache persistente); Gemma-300M Action Expert (18 capas, AdaRMSNorm, Flow Matching Euler de 10 pasos) |
| Parametros totales | 3.353.433.872 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Prefijo multimodal T=832; chunk de accion T=50 (chunk_size=50, action_dim=32) |
| Tipos de cuantizacion | Q8_0/BF16 (version q8_0), mixta: Q4_K en 10 capas FFN del prefijo PaliGemma + MXFP8 en SigLIP y Action Expert (version mixed) |
| Idiomas soportados | zh, en |
| Licencia | gemma (Gemma Terms of Use, heredada de lerobot/pi05_base) |
| Formato de pesos | GGUF (safetensors disponible en el modelo base lerobot/pi05_base) |

## Arquitectura y entrenamiento

Pi0.5 es una politica VLA compuesta por tres modulos ejecutados en secuencia: primero, tres codificadores SigLIP-So400m de 27 capas procesan las tres vistas de camara a 224x224 (256 patches cada una) y un proyector multimodal alinea las representaciones visuales; despues, PaliGemma-2B de 18 capas construye un prefijo multimodal bidireccional de longitud T=832 cuyo KV Cache permanece residente; por ultimo, un Action Expert derivado de Gemma-300M (18 capas con AdaRMSNorm) genera acciones mediante Flow Matching con 10 pasos Euler (chunk_size=50, action_dim=32).

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO; esa informacion no aparece en la model card. Como innovacion practica, esta redistribucion emplea una receta de cuantizacion mixta sensible al modulo: solo 30 tensores FFN de 10 capas concretas del prefijo (`blk.{4,8,9,10,12,13,14,15,16,17}.ffn_*`) se cuantizan a Q4_K (ejecutado como NVFP4 en NPU), mientras SigLIP y el Action Expert mantienen MXFP8, lo que reduce el tamano a 3,32 GiB con una perdida de similitud coseno inferior a 0,0001 en las acciones.

## Capacidades

- Generacion de acciones roboticas condicionadas por instruccion en lenguaje natural y tres vistas de camara (politica VLA).
- Codificacion visual con 3x SigLIP-So400m a 224x224, 256 patches por imagen.
- Razonamiento multimodal mediante prefijo PaliGemma-2B bidireccional de T=832 con KV Cache persistente.
- Generacion de chunks de 50 acciones con 32 dimensiones por paso mediante Flow Matching Euler de 10 pasos.
- Comprension multilingue limitada a chino e ingles.
- Ejecucion 100% en NPU (AX8860/AX8860P) sin fallback a CPU, con cache de grafo compilado en `AXERA_CACHE_DIR`.
- Conversiones reproducibles desde safetensors a GGUF Q8_0, BF16 y mixta mediante scripts incluidos.
- No dispone de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Manipulacion robotica en placa embebida: ejecutar la politica Pi0.5 a 5,2-5,6 Hz directamente sobre el controlador AX8860P sin GPU ni servidor externo, adecuado para brazos y pinzas de hasta 32 dimensiones de accion.
- Control visual de robots moviles de bajo coste: al consumir solo 3,32-3,79 GiB de CMM sobre el SoC, deja recursos libres para el resto de la pila robotica (planificacion, percepcion auxiliar, comunicaciones) en placas de 48 o 112 GiB de CMM.
- Evaluacion offline de politicas VLA: comparar la salida del modelo en GGUF contra referencias PyTorch FP32 con `run.sh --ref-dir`, obteniendo similitud coseno de acciones de 0,99953-0,99963 y RMSE de 0,00489-0,00572.
- Integracion en stacks LeRobot: el pipeline de entrada (3 imagenes, tokens, ruido) coincide con el formato de lerobot/pi05_base, lo que permite sustituir el checkpoint PyTorch por GGUF en pruebas de laboratorio.
- Prototipado de tareas de picking guiado por lenguaje: instrucciones cortas en ingles o chino sobre escenas de tres camaras para generar trayectorias de 50 pasos reutilizables como `chunk` en control de horizonte corto.
- Despliegue en fabricas o laboratorios con restricciones de red: la ejecucion local en NPU con binario ARM64 precompilado (`llama-pi05-cli`) evita depender de APIs en la nube, manteniendo el codigo y los pesos bajo control del operador.
- Reentrenamiento o adaptacion de dominio: el modelo permite partir de `lerobot/pi05_base`, reentrenar con datos propios y reconvertir a GGUF con `convert/`, manteniendo el mismo runtime en el borde.

## Benchmarks y rendimiento

Datos publicados en la model card sobre AX8860P (4 nucleos NPU a 1,0 GHz, 48 GiB CMM, build `72c2dc2c7`, tres camaras, prefijo T=832, 10 pasos de expert T=50, `--fast-prefix --bench 6`):

| Version | Tamano | Frecuencia | Tiempo por ciclo | 3xSigLIP | Prefijo | 10xExpert | CMM | Cos acciones | RMSE | Max Abs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mixed | 3,32 GiB | 5,64 Hz | 177,5 ms | 53,5-53,8 ms | ~88 ms | 35,8 ms (3,6 ms/paso) | ~5,72 GiB | 0,99953 | 0,00572 | 0,0303 |
| q8_0 | 3,79 GiB | 5,23 Hz | 191,3 ms | 53,8 ms | 101,4 ms | 35,9 ms (3,6 ms/paso) | ~6,19 GiB | 0,99963 | 0,00489 | 0,0358 |

Precision adicional frente a PyTorch FP32: `img_embs` con similitud coseno de 0,99967 en ambas versiones; `v_0` en paso 0 con 0,99990 (mixed) y 0,99995 (q8_0). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: placa AX8860 o AX8860P con 4 nucleos NPU a 1,0 GHz y 48 GiB de CMM (tambien funciona con 112 GiB).
- VRAM/CMM estimada: 5,72 GiB con la version mixed y 6,19 GiB con la version q8_0.
- Almacenamiento: 3,32-3,79 GiB por fichero GGUF, en eMMC o NVMe SSD.
- Cabe en GPU de consumo: no disponible (el binario precompilado es ARM64 para NPU AX8860P; no se documenta ejecucion en RTX 4090, A100 u H100).
- Despliegue: llama.cpp con backend `ggml-axera` mediante `bin/llama-pi05-cli`, `run.sh` o `bench.sh`; preparacion de pesos en x86 con `convert_hf_to_gguf.py` y `llama-quantize`.
- Latencia y throughput medidos: 177,5 ms y 5,64 Hz (mixed); 191,3 ms y 5,23 Hz (q8_0), en regimen estable tras compilar el grafo NPU en `AXERA_CACHE_DIR`.
- Dependencias: solo bibliotecas `/opt/lib` y `/soc/lib`, sin variables de entorno NPU adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prefijo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi0.5-Base-AX8860-llama.cpp (esta ficha) | 3,35B | T=832 prefijo, T=50 accion | GGUF | gemma | Hugging Face, AXERA-TECH |
| lerobot/pi05_base | 3,35B (referencia PyTorch) | misma arquitectura | safetensors | gemma | Hugging Face, LeRobot |
| Otras politicas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida disponible en la informacion proporcionada es con el checkpoint original `lerobot/pi05_base`, del que este repositorio es una cuantizacion para NPU AX8860P, con similitud coseno de acciones de 0,99953-0,99963 frente a la referencia FP32.

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: hay que revisar las restricciones de uso comercial y redistribucion antes de desplegar en producto.
- El binario precompilado solo funciona en AX8860/AX8860P ARM64; no se documenta ejecucion en GPU NVIDIA ni en otras NPU.
- La primera ejecucion compila el grafo NPU y no alcanza los 5,2-5,6 Hz de regimen estable hasta que se genera la cache en `AXERA_CACHE_DIR`.
- Idiomas limitados a chino e ingles; el modelo es una politica VLA, no un LLM de proposito general, por lo que no sirve para chat, generacion abierta de texto o codigo.
- Riesgo de alucinacion de acciones o planes: la model card no reporta metricas de exito en tareas reales ni de seguridad de las trayectorias generadas; conviene validar con controladores de bajo nivel y limites fisicos.
- No se documentan sesgos del dataset de entrenamiento ni composicion del mismo.
- La precision reportada depende de `--fast-prefix --bench 6`; otros parametros de ejecucion pueden alterar la similitud coseno.
- El repositorio es una redistribucion comunitaria del checkpoint base: posibles errores de conversion no estan cubiertos por Physical Intelligence, salvo validacion propia con `--ref-dir`.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Pi0.5-Base-AX8860-llama.cpp
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper Pi0.5: https://huggingface.co/papers/2504.16054
