# alexpospekhov/StormScope-NSRDB-Apple-Silicon-CoreAI

## Resumen

StormScope-NSRDB-Apple-Silicon-CoreAI es una conversión nativa a Apple Core AI del modelo nvidia/StormScope-NSRDB, un regresor determinista de irradiancia solar de 6,65 millones de parámetros basado en StormCastUNet. El modelo original, desarrollado por el equipo NVIDIA Earth-2, predice irradiancia solar global (GHI) sobre una rejilla de 1024x1792 píxeles que cubre los Estados Unidos continentales (CONUS) a 3 km de resolución espacial, usando 15 canales de entrada procedentes de observaciones GOES.

La conversión, realizada por alexpospekhov, compila el grafo por adelantado para la GPU Metal de Apple Silicon en tres variantes: CONUS completo en FP16, CONUS completo en FP32 y un mosaico de 256x256 en FP16. Es relevante porque permite ejecutar inferencia meteorológica de alta resolución completamente en local sobre hardware Apple, sin depender de GPU de centro de datos, con paridad numérica verificada frente a un oráculo FP64 independiente y frente a la referencia PyTorch FP32.

El modelo no es un modelo de lenguaje: es un modelo de visión/regresión espacial con etiqueta de pipeline "other", orientado a predicción de irradiancia solar y aplicaciones de energía solar y meteorología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StormCastUNet (U-Net con bloques residuales SongUNet, factor de escala de skip `sqrt(0.5)`) |
| Parametros totales | 6,65 millones (6.65M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen/regresión espacial; entrada 15x1024x1792) |
| Tipos de cuantizacion | FP16 y FP32 (variantes compiladas; no se documentan cuantizaciones INT8/INT4) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc` (con `SHA256SUMS`); repo de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es StormCastUNet, una U-Net determinista con bloques residuales SongUNet. La entrada es un tensor de 15 canales de observaciones GOES con forma (1, 15, 1024, 1792) y la salida es una predicción de irradiancia solar global (`ghi_pred`) sobre la misma rejilla de 1024x1792 píxeles, equivalente a 1.835.008 píxeles de salida en la rejilla completa. Durante el port se preservó explícitamente el factor de escala de los saltos residuales `skip_scale = sqrt(0.5)` dentro de cada bloque residual SongUNet; según la model card, omitir esta escala reduce la paridad por debajo de 15 dB SNR.

Los pesos originales fueron entrenados por NVIDIA Corporation y publicados en nvidia/StormScope-NSRDB. La model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica a un regresor). La información disponible sobre el proceso de conversión indica que los grafos estáticos se exportaron con coreai-torch 0.4.4 y se compilaron ahead-of-time con coreai-build 3610.5.4 para macOS 27.3, verificando la paridad numérica de los 1.835.008 píxeles de salida frente a un oráculo IEEE-754 FP64 independiente.

## Capacidades

- Predicción determinista de irradiancia solar global (GHI) sobre CONUS a 3 km de resolución (rejilla 1024x1792).
- Regresión espacial a partir de 15 canales de entrada GOES (`goes_cond`).
- Ejecución on-device en Apple Silicon mediante Core AI sobre GPU Metal.
- Tres variantes compiladas: CONUS completo FP16, CONUS completo FP32 y mosaico 256x256 FP16.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no aplica; el modelo no procesa lenguaje natural.
- No dispone de modo de razonamiento (thinking), visión general ni audio; su única modalidad es la regresión sobre datos satelitales GOES.

## Casos de uso

- Predicción de irradiancia solar para plantas fotovoltaicas: el modelo genera mapas GHI de 3 km sobre CONUS, útiles para estimar producción solar a corto plazo en ubicaciones concretas a partir de observaciones GOES.
- Aplicaciones meteorológicas on-device en Mac: al ejecutarse en GPU Metal con el paquete Core AI, permite prototipar y validar modelos Earth-2 en un portátil Apple sin acceso a GPU de centro de datos.
- Análisis de eventos extremos: la model card muestra el uso del modelo sobre imágenes GOES-16 del huracán Milton de categoría 5, comparando irradiancia en Austin (809,0 W/m2 a mediodía despejado) frente a Tampa (322,1 W/m2 bajo el escudo nuboso), lo que ilustra su uso en estudios de impacto de nubosidad.
- Investigación en energía renovable: integración en pipelines de análisis que necesiten mapas de irradiancia de alta resolución sobre CONUS sin depender de servicios en la nube.
- Desarrollo de apps de monitorización solar en macOS: usando el mosaico 256x256 FP16 (mediana de 53,9 ms) para actualizaciones interactivas en Macs de 16 a 24 GB.
- Validación de portes y paridad numérica: el paquete incluye `SHA256SUMS` y benchmarks de paridad (SNR, similitud coseno) que permiten verificar la fidelidad de la conversión frente a la referencia PyTorch FP32.
- Evaluación comparativa de backends: útil para comparar el rendimiento de Core AI GPU frente a PyTorch en hardware Apple en tareas de regresión espacial.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada, macOS 27.3 RC), según la model card:

| Variante | Tamano (MB) | p10 (ms) | Mediana (ms) | SNR (dB) |
|---|---:|---:|---:|---:|
| Full 1024x1792 GPU FP16 | 12,27 | 660,2 | 747,9 | 66,22 |
| Full 1024x1792 GPU FP32 | 24,38 | 968,5 | 1.020,5 | 129,46 |
| Tile 256x256 GPU FP16 | 12,27 | 24,0 | 53,9 | 63,23 |

Datos adicionales de la model card:

- Similitud coseno frente a la referencia PyTorch FP32: 0,9999999 para FP16 completo y FP16 en mosaico; 1,0000000 para FP32 completo.
- Sobre imágenes reales GOES-16 del huracán Milton (1.045.682 píxeles terrestres válidos de CONUS a 3 km), Core AI GPU FP16 completa una pasada en vivo N=1 en 808,9 ms con similitud coseno 0,999998, SNR de 37,89 dB en unidades físicas W/m2 y RMSE de 8,77 W/m2 frente a PyTorch FP32.

No se han publicado resultados de benchmarks de precisión meteorológica (por ejemplo, métricas de error frente a observaciones de referencia) en la información disponible; los datos anteriores son de paridad numérica y latencia.

## Requisitos de hardware

- VRAM/memoria: el paquete pesa 12,27 MB (FP16) o 24,38 MB (FP32), pero la inferencia a marco completo 1024x1792 en Core AI GPU alcanza un pico de 17 a 22 GB de `phys_footprint`, con 13 GB de swap bajo carga concurrente.
- GPU recomendadas: Apple Silicon con GPU Metal; los benchmarks se midieron en Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada). En Macs de 16 a 24 GB se recomienda el build en mosaico 256x256.
- Cabe en GPU de consumo: sí, en Apple Silicon; no se documenta soporte para GPU NVIDIA/AMD en esta conversión.
- Apple Neural Engine: no viable. La compilación completa 1024x1792 excede el presupuesto de tiling de 32 MB de SRAM del ANE y falla por timeout; el bundle 256x256 falla en carga en tiempo de ejecución (`AIModelError 1`).
- Opciones de despliegue: Core AI (`coreai.runtime`, `AIModel.load`, `coreai-core` 1.0.0, `USE_OS_COREAI=1` en macOS 27.3+); runners y benchmarks en el repositorio earth2-apple-silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: véase la tabla de benchmarks; el mosaico 256x256 FP16 ofrece mediana de 53,9 ms y p10 de 24,0 ms; el marco completo FP16, mediana de 747,9 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormScope-NSRDB-Apple-Silicon-CoreAI | 6,65M | 15x1024x1792 (GOES) | Paridad verificada; 747,9 ms mediana FP16 en M3 Max | OpenMDW-1.1 | Hugging Face (Core AI, Apple Silicon) |
| nvidia/StormScope-NSRDB (base) | 6,65M | 15x1024x1792 (GOES) | Referencia PyTorch FP32 | OpenMDW-1.1 | Hugging Face (pesos originales) |
| Otras variantes Earth-2 en Apple Silicon | no disponible | no disponible | no disponible | no disponible | Colección en Hugging Face del autor |

No se dispone de datos de otros modelos comparables de regresión de irradiancia solar en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un regresor determinista de irradiancia; no genera texto ni mantiene conversaciones, por lo que no debe evaluarse con benchmarks de lenguaje.
- La compilación para Apple Neural Engine falla (timeout en 1024x1792 por exceder el presupuesto de 32 MB de SRAM; error en tiempo de ejecución en 256x256), por lo que solo la GPU Metal es una ruta viable.
- El consumo de memoria en marco completo (17-22 GB de `phys_footprint`, con swap) es muy superior al tamaño del paquete (12,3 MB); en Macs de 16 a 24 GB es necesario usar el build en mosaico 256x256.
- La omisión del factor `skip_scale = sqrt(0.5)` en los bloques residuales degrada la paridad por debajo de 15 dB SNR; cualquier reexportación debe preservarlo.
- La licencia OpenMDW-1.1 es heredada del modelo base NVIDIA; deben revisarse sus términos para uso comercial.
- No se documentan sesgos, tasas de alucinación ni cobertura geográfica fuera de CONUS; la rejilla está definida para los Estados Unidos continentales.
- La información de entrenamiento (datos, número de tokens, ajuste) no está disponible en la model card de esta conversión; debe consultarse la del modelo base.
- El modelo está etiquetado con idioma "en", pero no procesa texto; la etiqueta es administrativa.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/StormScope-NSRDB-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/StormScope-NSRDB
- Repositorio GitHub: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- DOI: 10.57967/hf/12395
