# Asher-1/multi_view_recon

## Resumen

`Asher-1/multi_view_recon` no es un modelo de lenguaje, sino un repositorio de pesos en formato GGUF para **MultiViewRecon**, un runtime en C++ orientado a reconstruccion 3D multi-vista. El repositorio agrupa 32 archivos GGUF que corresponden a nueve arquitecturas de reconstruccion geometrica (entre ellas `vggt-omega-1b`, `vggt-1b`, `pi3`, `pi3x`, `pi4`, `mapanything`, `dust3r`, `moge2` y `moge3`), mas tres GGUF del proyecto hermano `loopmap-ggml`. El codigo fuente, los conversores, el CLI y el tooling de benchmarks viven en el repositorio de GitHub del autor.

El problema que resuelve es la inferencia local y portatil de modelos de reconstruccion 3D multi-vista (estimacion de profundidad, poses de camara y geometria a partir de varias imagenes) sin depender de PyTorch en produccion: los pesos se convierten a GGUF y se ejecutan sobre `ggml` v0.27.0 con parches especificos para CUDA, Vulkan y CPU. La relevancia actual radica en que permite desplegar modelos de vision geometrica de hasta ~1.000 millones de parametros en hardware de consumo y en CPU, con cuantizaciones f16, q8_0 y K-quant (q6_K / q5_K).

Los metadatos del Hub indican 571.170.440 parametros de pesos completos, un tamano de repositorio de 98,8 GB, 8.192 descargas y 0 likes. No hay pipeline, licencia ni idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LLM: conjunto de 9 arquitecturas de reconstruccion 3D multi-vista (VGGT-omega, VGGT, Pi3, Pi3X, Pi4, MapAnything, DUSt3R, MoGe2, MoGe3) ejecutadas sobre `ggml` v0.27.0 |
| Parametros totales | 571.170.440 (metadatos del Hub, agregado del repo); por modelo individual no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (entrada basada en imagenes, no en tokens de texto) |
| Tipos de cuantizacion | f16, q8_0, q6_K, q5_K (segun modelo); f32 retirado el 2026-11-28 |
| Idiomas soportados | No disponible (modelo de vision geometrica; `vggt-omega-1b-256-text-*` sugiere algun componente de texto, sin detalle) |
| Licencia | No disponible |
| Formato de pesos | GGUF (32 archivos en el Hub; checkpoints PyTorch solo para conversion en el arbol fuente) |

## Arquitectura y entrenamiento

MultiViewRecon no entrena modelos propios: empaqueta y adapta arquitecturas de reconstruccion 3D multi-vista de terceros para su ejecucion en `ggml`. Las nueve familias incluidas son VGGT-omega (1B, variantes 512/416/256), VGGT-1B, Pi3, Pi3X, Pi4, MapAnything, DUSt3R, MoGe2 y MoGe3. Varias de ellas (Pi3X y MapAnything) son arquitecturas multimodales que aceptan priors geometricos oficiales de forma nativa en C++: rayos, profundidad a lo largo del rayo, poses de camara (cuaterniones y traslaciones), escala metrica e intrinsecos de pixel. Los demas modelos solo aceptan imagenes.

La innovacion tecnica principal es el runtime: `ggml` v0.27.0 con cuatro parches por backend (`0001-ggml-generic`, `0002-ggml-cuda`, `0003-ggml-vulkan`, `0004-ggml-cpu`), consolidados el 2026-12-15. Desde el 2026-10-17 el runtime almacena los pesos F16 como F32, de modo que f16 es el nivel de maxima precision en todos los modelos. MoGe3 incorpora desde el 2026-12-22 un refinador Sparse3DUNet de 3 pasos (Stage B/C, 700 tensores), y Pi3X y MapAnything incorporan codificadores multimodales de prior geometrico desde el 2026-12-21. No se dispone de datos sobre datasets de entrenamiento, numero de tokens ni uso de RLHF/DPO, ya que el autor no entrena estos modelos.

## Capacidades

- Reconstruccion 3D multi-vista a partir de 2, 4, 8 y 16 vistas (protocolo de evaluacion ETH3D).
- Estimacion de profundidad, poses de camara, intrinsecos y escala metrica segun el modelo.
- Entrada de priors geometricos en Pi3X y MapAnything: rayos, profundidad por rayo, poses, escala metrica e intrinsecos de pixel.
- Ejecucion en C++ sin dependencia de PyTorch en inferencia (checkpoints torch solo para conversion).
- Backends CUDA, Vulkan y CPU con parches especificos de `ggml`.
- Cuantizacion selectiva por modelo: f16 y q8_0 en todos; q6_K en omega/pi3x/dust3r; q5_K en pi3/mapanything.
- Capacidad de texto limitada o no documentada (existe una variante `vggt-omega-1b-256-text-*`, sin detalle funcional).
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni dialogo conversacional.

## Casos de uso

- Reconstruccion 3D en local para fotogrametria: ejecutar `dust3r` o `vggt-1b` en GGUF q8_0 sobre una estacion de trabajo con GPU de consumo para obtener nubes de puntos y poses a partir de conjuntos de 2 a 16 imagenes, sin servidor Python.
- Escaneo de interiores con priors de camara: usar `mapanything` o `pi3x` alimentando poses e intrinsecos conocidos (por ejemplo de un SLAM previo) para mejorar la reconstruccion metrica, aprovechando su ruta nativa de priors en C++.
- Integracion en pipelines de robotica o drones: el runtime C++ con backend CUDA o Vulkan permite incrustar la inferencia en un binario nativo con latencias medidas (sesiones CUDA/Vulkan del 2026-11-27), evitando el coste de arranque de PyTorch.
- Procesado por lotes en CPU: los modelos en q8_0 o K-quant corren sobre `ggml-cpu` con palancas AVX2-SGEMM y conv directa (sesion CPU del 2026-11-28), util para servidores sin GPU que reconstruyen muchos conjuntos de imagenes.
- Prototipado y evaluacion comparativa: el repositorio incluye tooling de gate y benchmarks (matriz de gates 69/69 PASS el 2026-12-15) para comparar nueve arquitecturas bajo el mismo protocolo ETH3D multi-vista, util en investigacion de vision geometrica.
- Despliegue en dispositivos con Vulkan: el backend Vulkan (con `NV_coopmat2` desactivado por defecto desde el 2026-12-10) permite ejecutar la reconstruccion en GPUs no NVIDIA o en entornos graficos embebidos.
- Refinado de mallas o mapas de profundidad: `moge2` y `moge3` (con refinador Sparse3DUNet de 3 pasos) sirven para refinar profundidad monocular y reconstruccion densa en etapas posteriores de un pipeline.

## Benchmarks y rendimiento

Los datos disponibles provienen del protocolo TDX-style ETH3D multi-vista (2026-12-21), con sampler random-walk oficial de MapAnything ETH3DWAI, semilla 777, covisibilidad 0,025, vistas 2/4/8/16, 50 conjuntos, parches 512x336 (patch-16) y 518x336 (patch-14), peso igual por numero de vistas, C++ f16. No se han publicado en la informacion disponible las cifras numericas concretas de accuracy por modelo, por lo que no se reproducen valores.

| Aspecto | Dato disponible |
|---|---|
| Protocolo de accuracy | ETH3D multi-vista TDX-style, 50 conjuntos, vistas 2/4/8/16, C++ f16 |
| Accuracy por modelo | No disponible (cifras no incluidas en la informacion proporcionada) |
| Paridad 2-vista | 130 conjuntos, medida el 2026-11-27 (mapanything q5_K 2026-11-28) |
| Matriz de gates | 69/69 PASS sobre binarios ggml 0.27.0 (2026-12-15) |
| Latencia CUDA / Vulkan | Medida el 2026-11-27 (mapanything 2026-11-28; modo prior mapanything/pi3x 2026-12-21) |
| Latencia CPU | Medida el 2026-11-28 para toda la flota |
| Paridad oraculo FoV conocido (MoGe) | 2026-12-22 |
| Refinador MoGe3 | 6/6 PASS en gates (2026-12-22) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repo completo ocupa 98,8 GB y los modelos son de hasta ~1B de parametros; en f16 un modelo de 1B ronda los 2 GB de pesos, en q8_0 ~1 GB y en q5_K/q6_K entre ~0,7 y ~0,9 GB, mas activaciones y buffers de imagen (no cuantificados en la informacion).
- GPU recomendadas: no disponibles en la informacion. El runtime soporta CUDA y Vulkan, por lo que cabria esperar compatibilidad con GPUs NVIDIA (CUDA) y GPUs con Vulkan; no se citan modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: por tamano de pesos (1B en q8_0 ~1 GB), es plausible que quepa en GPUs de consumo, pero la informacion no lo confirma ni indica cuales.
- Opciones de despliegue: runtime C++ propio de MultiViewRecon sobre `ggml` v0.27.0 con backends CUDA, Vulkan y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision geometrica).
- Latencia y throughput: se han medido sesiones de latencia CUDA/Vulkan (2026-11-27) y CPU (2026-11-28), pero las cifras no se incluyen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiViewRecon (este repo) | 571.170.440 agregados en el Hub; por modelo no disponible | No aplica | Accuracy ETH3D multi-vista medida, cifras no disponibles | No disponible | GGUF en Hugging Face; codigo en GitHub |
| VGGT-1B (incluido en el repo) | ~1B (por nombre) | No aplica | Medido dentro del mismo protocolo | No disponible | GGUF f16/q8_0 en este repo |
| DUSt3R (incluido en el repo) | No disponible | No aplica | Medido dentro del mismo protocolo | No disponible | GGUF f16/q8_0/q6_K en este repo |
| MapAnything (incluido en el repo) | No disponible | No aplica | Medido con priors nativos | No disponible | GGUF f16/q8_0/q5_K en este repo |

No se dispone de comparativas con modelos externos al repositorio (por ejemplo, alternativas de reconstruccion 3D fuera de MultiViewRecon) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso como LLM es incorrecto.
- Licencia no declarada en el Hub: no se puede asumir uso comercial sin consultar el repositorio de GitHub y las licencias de las arquitecturas originales (VGGT, DUSt3R, MoGe, Pi3, MapAnything), que no se detallan.
- Los modelos individuales tienen capacidades distintas: solo Pi3X y MapAnything aceptan priors geometricos; el resto son solo imagenes.
- Las cuantizaciones K-quant no estan disponibles para todos los modelos (Pi4, VGGT-1B, MoGe2 y MoGe3 se quedan en q8_0).
- El backend Vulkan tiene `NV_coopmat2` desactivado por defecto desde el 2026-12-10, lo que obligo a recalibrar umbrales de MoGe2/MoGe3.
- El runtime almacena F16 como F32, por lo que el consumo de memoria en inferencia es mayor que el tamano nominal de los pesos f16.
- Los archivos GGUF se han reemplazado in-place en el Hub en varias fechas (2026-12-21 y 2026-12-22), lo que puede romper la reproducibilidad de descargas antiguas.
- No hay datos de sesgos, alucinacion ni cobertura geografica o de dominios de escena; la evaluacion se limita a ETH3D.
- El repositorio incluye tres GGUF del proyecto hermano `loopmap-ggml` que no forman parte de los nueve modelos de MultiViewRecon y pueden confundir el despliegue.
- El resultado de la busqueda web proporcionado (una resena de restaurante en TripAdvisor) no guarda relacion con el modelo y no aporta informacion util.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-1/multi_view_recon
- GitHub (codigo fuente, CLI C++, conversores, benchmarks): https://github.com/Asher-1/MultiViewRecon
- Proyecto hermano `loopmap-ggml`: https://github.com/Asher-1/loopmap-ggml
