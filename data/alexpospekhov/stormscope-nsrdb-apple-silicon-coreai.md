# alexpospekhov/StormScope-NSRDB-Apple-Silicon-CoreAI

## Resumen

StormScope-NSRDB-Apple-Silicon-CoreAI es una conversión nativa al runtime Core AI de Apple del modelo nvidia/StormScope-NSRDB, un regresor determinista de irradiancia solar desarrollado por el equipo NVIDIA Earth-2. El modelo original es una U-Net de tipo StormCastUNet con 6,65 millones de parámetros que predice irradiancia global horizontal (GHI) a 3 km de resolución sobre una rejilla de 1024x1792 píxeles que cubre los Estados Unidos continentales (CONUS). Esta conversión, obra del desarrollador independiente alexpospekhov, empaqueta el modelo para ejecutarse en la GPU Metal de los chips Apple Silicon mediante compilación ahead-of-time, sin dependencia de PyTorch en tiempo de inferencia.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar modelos científicos de predicción meteorológica y solar a hardware de consumo. El paquete incluye tres variantes compiladas (FP16 full-CONUS, FP32 full-CONUS y FP16 por teselas de 256x256) con paridad numérica verificada frente a un oráculo FP64 independiente, y benchmarks medidos en un M3 Max. Es un caso práctico de despliegue on-device para aplicaciones de energía solar, agroindustria o investigación climática que necesiten inferencia local sin GPU de datacenter.

El modelo no es un LLM: no genera texto ni razona, sino que produce mapas de irradiancia a partir de un tensor de entrada de 15 canales (observaciones GOES). Su licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StormCastUNet (U-Net con bloques residuales SongUNet, skip_scale = sqrt(0.5)) |
| Parametros totales | 6,65 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/regresion espacial, no secuencial) |
| Tipos de cuantizacion | FP16 y FP32 compilados; no se distribuyen pesos en otros formatos |
| Idiomas soportados | en (etiqueta del repo; el modelo no procesa lenguaje) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | paquetes compilados Core AI `.h15c.aimodelc` (sin pickles) |
| Resolucion de salida | 1024x1792 px (full-CONUS) o 256x256 px (tesela) |
| Canales de entrada | 15 (`goes_cond`) |
| Salida | `ghi_pred` (irradiancia global horizontal, W/m2) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es una U-Net determinista de tipo StormCastUNet con 6,65 M de parámetros, diseñada para regresión de irradiancia solar a 3 km sobre CONUS. La conversión preserva el factor de escalado residual `skip_scale = sqrt(0.5)` en cada bloque SongUNet; según el autor, omitirlo degrada la paridad por debajo de 15 dB de SNR. Los grafos estáticos (1024x1792 completo y tesela 256x256) se exportaron con coreai-torch 0.4.4 y se compilaron ahead-of-time con coreai-build 3610.5.4 para macOS 27.3, con especialización en GPU Metal.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo ajuste por RLHF/DPO en la información proporcionada; el modelo original es de NVIDIA Earth-2 y esta conversión no altera los pesos entrenados, solo su representación y empaquetado. La innovación técnica destacable es la verificación de paridad numérica sobre los 1.835.008 píxeles de salida de la rejilla completa contra un oráculo IEEE-754 de doble precisión (FP64) independiente, con similitud coseno de 0,9999999 en FP16 y 1,0000000 en FP32.

## Capacidades

- Predicción determinista de irradiancia solar global horizontal (GHI) a 3 km de resolución sobre CONUS.
- Entrada de 15 canales de observaciones GOES (`goes_cond`) y salida de mapa de irradiancia `ghi_pred`.
- Inferencia full-frame de 1024x1792 píxeles o por teselas de 256x256 píxeles.
- Ejecución on-device en GPU Metal de Apple Silicon (especialización GPU compilada en menos de 2 s).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión general, audio ni otras modalidades fuera de la regresión espacial.
- Empaquetado sin archivos pickle, solo paquetes compilados `.aimodelc`.

## Casos de uso

- Predicción solar local para instalaciones fotovoltaicas: el modelo genera mapas de GHI a 3 km sobre CONUS, útiles para estimar generación en plantas solares y planificar despacho energético con resolución espacial alta.
- Investigación climática y meteorológica on-device: un investigador puede ejecutar la predicción full-CONUS en un Mac con M3 Max sin acceso a GPU de datacenter, facilitando reproducibilidad y experimentación local.
- Aplicaciones agroindustriales: estimación de radiación incidente sobre cultivos para modelos de evapotranspiración y planificación de riego, con inferencia local en portátiles Apple.
- Validación y benchmarking de portes: el paquete sirve como referencia de paridad numérica (SNR hasta 129,46 dB en FP32) para verificar conversiones de modelos científicos a Core AI.
- Prototipado de productos energéticos en el borde: desarrolladores pueden integrar la inferencia en apps macOS que necesiten estimaciones solares sin enviar datos a la nube, usando la variante por teselas en equipos de 16-24 GB.
- Análisis de eventos extremos: el ejemplo del huracán Milton (Categoría 5) muestra cómo el modelo captura la atenuación de irradiancia bajo el escudo nuboso (809,0 W/m2 en Austin frente a 322,1 W/m2 en Tampa), útil para estudios de impacto en redes eléctricas.
- Educación y demostraciones: ejecutar un modelo Earth-2 real en hardware de consumo para docencia o divulgación sobre predicción solar y meteorología computacional.

## Benchmarks y rendimiento

Medidos de forma síncrona en Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada, macOS 27.3 RC):

| Variante | Tamano (MB) | p10 (ms) | Mediana (ms) | SNR (dB) |
|---|---:|---:|---:|---:|
| Full 1024x1792 GPU FP16 | 12,27 | 660,2 | 747,9 | 66,22 |
| Full 1024x1792 GPU FP32 | 24,38 | 968,5 | 1.020,5 | 129,46 |
| Tile 256x256 GPU FP16 | 12,27 | 24,0 | 53,9 | 63,23 |

Similitud coseno frente a la referencia PyTorch FP32: 0,9999999 en full FP16 y tile FP16, y 1,0000000 en full FP32. Sobre imagen real GOES-16 del huracán Milton (Categoría 5) en 1.045.682 píxeles válidos de tierra CONUS a 3 km, la GPU Core AI FP16 completa una pasada N=1 en 808,9 ms con coseno 0,999998, SNR de 37,89 dB en unidades físicas W/m2 y RMSE de 8,77 W/m2 frente a PyTorch FP32. No se han publicado resultados de benchmarks en la información disponible para métricas estándar de ML (MMLU, HumanEval, GSM8K), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM/unified memory: la inferencia full-frame 1024x1792 en GPU Core AI alcanza un pico de `phys_footprint` de 17 a 22 GB (con 13 GB de swap bajo carga concurrente), pese a que el bundle ocupa solo 12,3 MB.
- GPU recomendadas: Apple M3 Max (40 núcleos de GPU, 48 GB) es la plataforma de referencia medida; para Macs de 16-24 GB se recomienda la variante por teselas de 256x256.
- Cabe en consumer GPU de Apple Silicon: sí, en M3 Max y presumiblemente en otros chips con memoria unificada suficiente; en equipos de 16-24 GB usar el build por teselas.
- Apple Neural Engine: no viable. La compilación full 1024x1792 excede el presupuesto de teselado de 32 MB de SRAM del ANE y falla por timeout de compilación; el bundle ANE de 256x256 falla en carga en tiempo de ejecución (`AIModelError 1`).
- Opciones de despliegue: runtime Core AI (`coreai.runtime`, `coreai-core` 1.0.0) con `USE_OS_COREAI=1` en macOS 27.3 o superior; runners y scripts en el repositorio earth2-apple-silicon. No se distribuyen pesos GGUF ni safetensors, por lo que no aplican llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: mediana de 747,9 ms para full FP16 y 53,9 ms para tesela FP16 en M3 Max; FP32 full en 1.020,5 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormScope-NSRDB (NVIDIA, original) | 6,65 M | 1024x1792 px, 3 km CONUS | Referencia PyTorch FP32 | OpenMDW-1.1 | Hugging Face (nvidia) |
| StormScope-NSRDB-Apple-Silicon-CoreAI (este) | 6,65 M | 1024x1792 px o 256x256 px | SNR hasta 129,46 dB vs FP64; 747,9 ms mediana en M3 Max | OpenMDW-1.1 | Hugging Face (alexpospekhov) |
| Otros portes de la colección Earth-2 en Apple Silicon | no disponible | no disponible | no disponible | no disponible | Colección HF del autor |

No se dispone de datos de modelos alternativos de irradiancia solar comparables en la información proporcionada; la comparación principal es frente al modelo base original de NVIDIA.

## Limitaciones y advertencias

- El modelo es determinista y específico de dominio: solo predice GHI sobre CONUS a partir de 15 canales GOES; no generaliza a otras regiones ni tareas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe error de predicción física: RMSE medido de 8,77 W/m2 frente a PyTorch FP32 en el caso del huracán Milton.
- La variante full-frame requiere 17-22 GB de memoria unificada y puede provocar swap (13 GB observados) bajo carga concurrente; en Macs de 16-24 GB debe usarse el build por teselas.
- El Apple Neural Engine no es una opción de despliegue: falla la compilación full-frame y la carga del bundle 256x256.
- Solo se distribuyen paquetes compilados `.h15c.aimodelc`; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros runtimes y la inspección del modelo.
- Dependencia de versiones concretas: macOS 27.3 o superior, `coreai-core` 1.0.0 y `USE_OS_COREAI=1`; fuera de ese entorno no se garantiza el funcionamiento.
- Licencia OpenMDW-1.1: debe revisarse el texto completo en openmdw.ai para confirmar condiciones de uso comercial, ya que el campo `license: other` remite a dicha licencia.
- Idioma declarado en inglés, aunque el modelo no procesa lenguaje natural; la etiqueta es meramente administrativa.
- No se han publicado datos de entrenamiento, sesgos ni evaluación independiente del modelo base en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alexpospekhov/StormScope-NSRDB-Apple-Silicon-CoreAI
- Modelo base NVIDIA: https://huggingface.co/nvidia/StormScope-NSRDB
- Repositorio de código y scripts: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección HF Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
