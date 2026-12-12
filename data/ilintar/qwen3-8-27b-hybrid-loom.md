# ilintar/Qwen3.8-27B-hybrid-loom

## Resumen

Qwen3.8-27B-hybrid-loom es un paquete de despliegue publicado por el usuario ilintar para el checkpoint GGUF Qwen3.8-27B en cuantizacion Q4_K_M, originalmente generado por bartowski. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del checkpoint base sin modificar, y lo que aporta este repositorio es una configuracion de ejecucion hibrida GPU/NPU para el runtime Loom, orientada al APU AMD Ryzen AI Max+ 395 "Strix Halo" con GPU Radeon 8060S (gfx1151) y NPU XDNA2.

La innovacion principal es la distribucion del prefill entre la GPU y la NPU: las primeras columnas de salida de las proyecciones gate/up de cada FFN se ejecutan en la NPU en formato i8 x i8 a i32, mientras la GPU aplica las escalas de columna en un merge/SwiGLU fusionado, calcula el resto de columnas, la proyeccion down y toda la atencion y la fase de decode. El autor reporta una mejora medida en prefill de 615,0 frente a 453,5 tok/s a 8k de contexto (1,36x) sobre el mismo runtime en modo solo GPU, con decode equivalente.

El interes practico es acotado pero especifico: demuestra una via para aprovechar la NPU integrada en APUs Strix Halo para acelerar la fase de prefill de modelos de 27B en cuantizacion Q4_K_M, algo relevante para despliegues locales en hardware consumer de gama alta. El paquete incluye tambien decodificacion especulativa mediante DFlash con profundidad de borrador 4 y soporte de ventana completa de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B base), ejecucion hibrida GPU/NPU mediante runtime Loom |
| Parametros totales | 27B (segun denominacion del checkpoint base; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (ventana completa del modelo, segun el preset `chat`) |
| Tipos de cuantizacion | Q4_K_M para pesos principales; mmproj en f16; paneles NPU derivados en i8 con escalas de columna |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.8-27B-Q4_K_M.gguf, mmproj-Qwen3.8-27B-f16.gguf, Qwen3.8-27B-DFlash2-Q4_K_M.gguf) mas artefactos `.loom`, `model.json`, `deployment.json` y `devices.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros del que esta ficha no tiene detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) porque la model card del paquete no los incluye. Lo que si documenta el autor es la capa de ejecucion: un runtime Loom que reparte el prefill entre la NPU XDNA2 y la GPU Radeon 8060S.

En concreto, la NPU ejecuta las primeras columnas de salida de gate/up de cada FFN como kernel `bqv` en i8 x i8 a i32 sin escalar, cubriendo 8.192 columnas antes de la posicion 2.048 y 9.216 a partir de ahi; ese calendario esta compilado en `program/control.loom`. La GPU aplica despues las escalas de columna en un merge/SwiGLU fusionado, calcula las columnas restantes y la proyeccion down, y ejecuta atencion, control y todo el decode. El esquema `two_bank` empareja dos bancos de prefill de 1.024 filas para solapar el trabajo de la NPU con el de la GPU. Los pesos de la NPU no se distribuyen: se derivan en la primera carga desde el GGUF (6,88 GB de paneles i8 y 5,4 MB de escalas de columna) y se cachean en `parameter/derived-cache-raw/`. El paquete incorpora ademas decodificacion especulativa DFlash con profundidad de borrador 4 (las mediciones de prefill se tomaron con profundidad 0 y las de decode con profundidad 3).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante endpoint compatible con `/v1/chat/completions`.
- Ventana de contexto completa de 262.144 tokens, con un prefijo retenido y sin cache de sesion en el preset por defecto.
- Procesamiento de imagenes: el paquete incluye `mmproj-Qwen3.8-27B-f16.gguf`, proyector multimodal del checkpoint base.
- Decodificacion especulativa DFlash con profundidad de borrador configurable (4 en el preset, 3 en las mediciones de decode).
- Ejecucion hibrida GPU/NPU para acelerar el prefill en hardware Strix Halo.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada; dependen del checkpoint Qwen3.8-27B base, no documentado aqui.

## Casos de uso

- Despliegue local de un modelo de 27B en un APU Strix Halo: el paquete permite servir Qwen3.8-27B en Q4_K_M aprovechando los 123,5 GiB de memoria del host y el pool GPU de 52 GB, sin necesidad de GPU dedicada.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden ingerir informes, expedientes o bases de codigo completas en una sola peticion; el autor verifico una respuesta a un prompt de 66.035 tokens en el host de medicion.
- Investigacion sobre computacion heterogenea: sirve como referencia reproducible para medir el reparto de cargas entre GPU y NPU en cargas de prefill, con cifras concretas de comparacion (615,0 frente a 453,5 tok/s a 8k).
- Evaluacion de decodificacion especulativa: el uso de DFlash con profundidad de borrador permite estudiar el equilibrio entre tasa de aceptacion y coste de verificacion en decode.
- Prototipado de asistentes conversacionales con contexto largo: el endpoint OpenAI-compatible facilita la integracion con clientes existentes sin adaptadores propios.
- Benchmarking de runtimes alternativos: util para comparar Loom con vLLM, llama.cpp u Ollama sobre el mismo checkpoint GGUF en hardware AMD.

## Benchmarks y rendimiento

| Metrica | Hibrido GPU/NPU | Solo GPU (mismo runtime) | Mejora |
|---|---|---|---|
| Prefill a 8k de contexto | 615,0 tok/s | 453,5 tok/s | 1,36x |
| Decode | Equivalente al camino GPU | Referencia | Sin cambios |

Tiempos de carga medidos por el autor:

| Carga | Tiempo hasta primera respuesta | Detalle |
|---|---|---|
| Primera | 183 s | 179 s dedicados a derivar y hashear la cache NPU |
| Posteriores | 4,4 s | Reutilizacion por identidad de stat, 0,05 s de validacion |
| Con `LOOM_DERIVE_VERIFY=1` | 63 s | Fuerza hashes completos de GGUF y payload |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- APU: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); Strix Halo es requisito explicito.
- NPU: XDNA2 (`1022:17f0` rev 11), con 8 columnas (`xdna://0?columns=8`).
- Memoria: 123,5 GiB medidos en el host (MemTotal 129.461.956 kB); el pool GPU tiene un techo de 52.000.000.000 B declarado en `devices.json`.
- Disco: 19,5 GB de GGUFs mas 6,88 GB escribibles para la cache derivada de la NPU.
- Sistema: Ubuntu 26.04.1 LTS, Linux 7.0.0-43-generic (lectura del 2026-11-12, no registrada en el momento de la medicion).
- VRAM estimada para inferencia: no disponible como cifra aislada; el modelo reside en el pool GPU de 52 GB y comparte memoria con el host.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que esta atado a gfx1151 y XDNA2.
- Opciones de despliegue: `loom-serve` con `deployment.json` y `devices.json` del bundle, o `loom-launch` (Rust) en modo `serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI tal como se publica.
- Latencia y throughput: prefill de 615,0 tok/s a 8k y decode equivalente al camino GPU; no se detalla la cifra absoluta de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hybrid-loom | 27B | 262.144 | Prefill hibrido GPU/NPU, 1,36x a 8k | Apache 2.0 | Hugging Face, requiere runtime Loom parcheado |
| bartowski/Qwen3.8-27B-GGUF | 27B | No disponible | Solo GPU/CPU | Apache 2.0 (heredada) | Hugging Face, ampliamente usado |
| Qwen3.8-27B-DFlash2-GGUF (z-lab) | 27B | No disponible | Decodificacion especulativa DFlash | No disponible | Hugging Face |

La comparacion con otras familias de 27B (por ejemplo, Gemma o Mistral en ese rango) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime Loom parcheado del checkout HRX: despacho multi-dispositivo, lifetimes NPU residentes descriptor-v4 y la transformacion de carga `i8-panel` (`i8_panel.c`). En el momento de la publicacion esos cambios no estan en ninguna release de `hrx-loom`.
- La model card usa `schema_version: 2`; `hrx-loom 0.1.0` de PyPI la rechaza con `unsupported model-card version; supported: 1`.
- `loom-launch serve` no puede ejecutar este perfil segun el propio autor.
- La instalacion completa con `loom-fetch` falla con `i8-panel derivation belongs to the native runtime loader`; hay que instalar a mano descargando los GGUF y verificando tamanos y sha256 contra `parameter/*.gguf.json`.
- Hardware muy restrictivo: solo Strix Halo con gfx1151 y XDNA2 de 8 columnas. No es portable a GPU dedicadas ni a otras NPU.
- La primera carga tarda 183 s por la derivacion de la cache NPU; se necesitan 6,88 GB escribibles adicionales.
- El preset sirve 1 fila, sin cache de sesion y con un unico prefijo retenido, lo que limita el despliegue multiusuario concurrente.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de calidad del checkpoint base en la informacion disponible; deben consultarse en la model card de Qwen3.8-27B.
- Idiomas soportados no documentados en este paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilintar/Qwen3.8-27B-hybrid-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Runtime Loom (ROCm HRX): https://github.com/ROCm/hrx-system
- Modelo de decodificacion especulativa: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
