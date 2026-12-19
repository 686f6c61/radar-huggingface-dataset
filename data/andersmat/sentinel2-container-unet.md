# AndersMAT/sentinel2-container-unet

## Resumen

`sentinel2-container-unet` es un modelo de segmentación semántica binaria desarrollado por AndersMAT (Anders Baunelin-Eriksen) que identifica pilas de contenedores en parches de imagen Sentinel-2 de 10 m de resolución en puertos de contenedores de gran tamano. Forma parte del pipeline reproducible descrito en el paper *From Orbit to Allocation: A Reproducible Pipeline from Sentinel-2 Port Imagery to Country Equity Portfolios* (2026, enviado a arXiv, q-fin.PM), donde la senal de actividad portuaria extraida de imagenes satelitales se usa como dato alternativo para construir carteras de renta variable por pais.

El modelo es una U-Net de 4 niveles con 31,04 millones de parametros, entrenada sobre 1.143 pares imagen-mascara anotados manualmente entre 2017 y 2023 en 49 grupos portuarios de los 50 mayores puertos de contenedores del mundo. Su relevancia radica en que demuestra que una arquitectura convolucional clasica, con normalizacion independiente del batch y una funcion de perdida combinada BCE + soft Dice, puede extraer una senal medible de actividad economica a partir de imagenes Sentinel-2 de acceso libre, sin necesidad de imagenes de muy alta resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional de 4 niveles (64, 128, 256, 512 canales), GroupNorm con 8 grupos |
| Parametros totales | 31.037.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 512x512 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de segmentacion de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (pesos del modelo); checkpoint completo `best.pt` en el repositorio de codigo via Git LFS |

## Arquitectura y entrenamiento

La arquitectura es una U-Net de 4 niveles con anchos de 64, 128, 256 y 512 canales y normalizacion GroupNorm de 8 grupos. La entrada es un parche RGB de 512x512 px procedente de Sentinel-2 L1C (bandas B4, B3 y B2) escalado por imagen con los percentiles 2 y 98. La salida es un logit por pixel; tras aplicar sigmoid y un umbral tau = 0,4 (elegido sobre el conjunto de validacion) se obtiene la mascara binaria de pilas de contenedores.

El entrenamiento usa perdida de entropia cruzada binaria mas soft Dice con pesos 1:1, optimizador Adam con tasa de aprendizaje 1e-4, batch size 1, 100 epocas, semilla 42 y aumento de datos con volteos y rotaciones de +-10 grados. El checkpoint utilizado es el de la epoca 96 (mejor Dice de validacion). La ablacion del paper muestra que a batch size 1 lo determinante es la normalizacion independiente del batch (GroupNorm o InstanceNorm), no el termino Dice.

Los datos son 1.143 pares imagen-mascara anotados manualmente (2017-2023) de 49 grupos portuarios, divididos cronologicamente 80/10/10 en 914 imagenes de entrenamiento, 114 de validacion y 115 de test. El conjunto de test es un hold-out temporal de observaciones posteriores, no un hold-out de puertos no vistos. El dataset esta publicado como `AndersNBE/sentinel2-container-ports`.

## Capacidades

- Segmentacion semantica binaria de pilas de contenedores en imagenes Sentinel-2 de 10 m de resolucion.
- Entrada RGB de 512x512 px con bandas B4, B3 y B2 de Sentinel-2 L1C y escalado por percentiles 2/98.
- Salida de un logit por pixel; probabilidad de contenedor tras sigmoid y umbral configurable (tau = 0,4 por defecto).
- Funciona con batch size 1 gracias a la normalizacion GroupNorm, lo que facilita la inferencia sobre imagenes individuales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Monitorizacion de actividad portuaria como dato alternativo: el modelo segmenta pilas de contenedores en imagenes Sentinel-2 gratuitas y permite construir series temporales de ocupacion por puerto, que despues se agregan a nivel pais para senales macroeconomicas o de renta variable, tal como plantea el paper asociado.
- Estimacion de flujos comerciales a escala global: al cubrir 49 grupos portuarios de los 50 mayores puertos de contenedores, permite comparar actividad entre puertos y detectar cambios de tendencia sin depender de datos aduaneros privados.
- Investigacion en finanzas cuantitativas: el modelo alimenta pipelines de optimizacion de carteras por pais (q-fin.PM) donde la senal de contenedores se usa como factor alternativo reproducible.
- Analisis de resiliencia logistica: la segmentacion historica 2017-2023 permite estudiar el impacto de disrupciones (por ejemplo, cuellos de botella en cadenas de suministro) sobre la ocupacion de terminales.
- Validacion de pipelines de teledeteccion: al publicarse con codigo, dataset y checkpoint, sirve como referencia reproducible para comparar tecnicas de segmentacion sobre Sentinel-2 con normalizacion independiente del batch.
- Filtrado previo de regiones de interes: la mascara generada puede usarse para recortar terminales portuarias y alimentar modelos posteriores de conteo o clasificacion de infraestructura.
- Docencia y prototipado en vision por satelite: el modelo es ligero (31 M de parametros, repo de 0,1 GB) y se puede ejecutar en una GPU consumer para experimentos de segmentacion binaria.

## Benchmarks y rendimiento

| Split | Dice |
|---|---|
| Test (hold-out cronologico, tau = 0,4) | 0,632 |
| Test con filtro ROI de terminal | 0,635 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31 M de parametros en fp32 los pesos ocupan aproximadamente 124 MB, por lo que la inferencia sobre un parche de 512x512 cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch con `safetensors` (carga directa de pesos) y el `model.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentinel2-container-unet | 31,04 M | Parche 512x512 RGB | Dice 0,632 en test | CC-BY-4.0 | Hugging Face + GitLab |
| Alternativas de segmentacion de Sentinel-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (segmentacion de contenedores en Sentinel-2) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- A 10 m de resolucion el modelo ve textura compatible con contenedores, no contenedores individuales, altura de apilamiento ni throughput.
- Las mascaras son una verdad de referencia practica con fronteras ambiguas y sin estudio de acuerdo entre anotadores.
- El rendimiento varia entre puertos; las terminales de bajo contraste (por ejemplo, Tanjung Perak) son un caso de fallo conocido.
- Entrenado con imagenes de 2017-2023; aplicarlo al mismo periodo solapa con los datos de entrenamiento y puede sobreestimar el rendimiento.
- El conjunto de test es un hold-out temporal, no de puertos no vistos, por lo que la generalizacion a nuevos puertos no esta validada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; incluye datos Copernicus Sentinel modificados (2017-2023), sujetos a su propia atribucion.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni soporte multilingue.
- No se han publicado versiones cuantizadas ni benchmarks de latencia o throughput para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndersMAT/sentinel2-container-unet
- Dataset: https://huggingface.co/datasets/AndersNBE/sentinel2-container-ports
- Codigo (GitLab): https://gitlab.com/AndersNBE/Alternative-data-portfolio-optimization-bachelor
- Paper (enviado a arXiv, q-fin.PM, 2026): enlace pendiente de publicacion segun la model card
- Imagen de ejemplo (Jebel Ali, 2023-06-07): https://huggingface.co/AndersNBE/sentinel2-container-unet/resolve/main/example_jebel_ali.png
