# asterisk-labs/betaearth-segformer-film-robust

## Resumen

betaearth-segformer-film-robust es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings del modelo cerrado AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2 (L1C y L2A), Sentinel-1 RTC y COP-DEM. Se basa en una arquitectura SegFormer-B2 de 104,8 millones de parametros con acondicionamiento FiLM sobre el dia del ano (DOY), y produce un embedding L2-normalizado de 64 dimensiones por pixel.

Su rasgo distintivo es la robustez ante modalidades ausentes: se entreno con dropout estructurado de modalidades, de modo que acepta cualquier subconjunto de las cuatro entradas (S2 L1C, S2 L2A, S1 RTC y DEM). Es el modelo por defecto del paquete `betaearth` y la variante "flagship" del curriculum SF del proyecto.

La relevancia actual radica en que ofrece una alternativa abierta (CC-BY 4.0) a un producto de embeddings geoespaciales cerrado, con una similitud coseno media de 0,886 frente a los embeddings reales de AEF sobre un conjunto de test de 6.250 celdas Major TOM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con acondicionamiento FiLM por dia del ano (DOY) |
| Parametros totales | 104,8M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por pixel; entrada de tiles con solapamiento de 112 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision geoespacial, sin componente de lenguaje) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (tamano del repo: 0,4 GB; libreria `betaearth`) |

## Arquitectura y entrenamiento

El modelo es un SegFormer-B2 (transformer jerarquico de segmentacion adaptado a extraccion de features) con condicionamiento FiLM sobre el dia del ano de la adquisicion Sentinel-2. Acepta como entrada cualquier subconjunto de: S2 L1C (9 canales), S2 L2A (9 canales), S1 RTC (2 canales, VV y VH) y COP-DEM (1 canal en metros), y devuelve un tensor (H, W, 64) float32 normalizado en L2 por pixel.

El entrenamiento parte de la variante SF frozen+FiLM (reinit) tras un ajuste corto para robustez ante la ausencia de S2-L1C (30% con las cuatro modalidades, 30% con un par aleatorio, 40% solo S2-L2A). Despues se entrenaron 20 epocas con todos los encoders descongelados y dropout simetrico estructurado de modalidades (60% modalidad unica, 20% par, 20% las cuatro). Segun la model card, esta variante obtiene los mejores valores en escenarios solo-S1 y solo-DEM de todas las variantes del proyecto (frente a 0,62 y 0,48-0,49 de las variantes DINOv3). No se detalla el numero total de tokens de entrenamiento ni si hubo tecnicas de RLHF/DPO (no aplicables a un modelo de extraccion de features).

## Capacidades

- Extraccion de embeddings geoespaciales de 64 dimensiones por pixel a partir de imagenes satelitales multiespectrales y radar.
- Acepta cualquier subconjunto de modalidades de entrada: S2 L1C, S2 L2A, S1 RTC y COP-DEM, lo que permite inferencia con datos parciales.
- Condicionamiento temporal mediante dia del ano (DOY), capturando estacionalidad en la vegetacion y la cobertura terrestre.
- Emulacion de embeddings de AlphaEarth Foundations (AEF) con similitud coseno media de 0,886.
- Soporte de procesamiento de tiles completos con solapamiento de 112 pixeles.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes; es exclusivamente un modelo de feature extraction.

## Casos de uso

- Clasificacion de cobertura y uso del suelo (LULC): los embeddings generados alcanzan una precision de 0,831 en un linear probe entrenado sobre IO-LULC, lo que permite sustituir o complementar embeddings cerrados de AEF en pipelines de cartografia tematica.
- Analisis multitemporal y monitorizacion estacional: el acondicionamiento FiLM por dia del ano permite comparar embeddings de la misma zona en distintas epocas del ano con una referencia temporal explicita.
- Procesamiento de zonas con cobertura nubosa: al aceptar solo S1 (radar) con similitud coseno de 0,718 o solo DEM con 0,548, el modelo sigue produciendo embeddings utiles cuando S2 no esta disponible.
- Generacion de features para modelos aguas abajo: los embeddings L2-normalizados de 64 dimensiones sirven como entrada a clasificadores lineales, modelos de segmentacion o busqueda por similitud sobre grandes volumenes de tiles Major TOM.
- Integracion en pipelines de teledeteccion a escala regional: el modelo se distribuye como paquete Python (`betaearth`) con API `predict`, pensado para procesar tiles completos con solapamiento.
- Investigacion sobre destilacion de modelos cerrados: el proyecto documenta el curriculum de entrenamiento y las variantes, lo que lo hace util como referencia reproducible para estudiar la emulacion de embeddings propietarios.
- Relleno de huecos en series de embeddings AEF: donde no se dispone de embeddings reales de AEF, el modelo puede generar aproximaciones con 0,886 de similitud coseno media.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media frente a AEF | 0,886 (desviacion estandar 0,077) |
| Precision LULC (linear probe sobre embeddings predichos) | 0,831 |
| Precision X-probe | 0,686 |
| Parametros entrenables / totales | 104,8M / 104,8M |

Similitud coseno por subconjunto de entrada (recorte central de 224x224, n = 6.197 tiles):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,882 | 0,826 | 0,718 | 0,548 | 0,782 |

Comparativa interna del proyecto (variantes BetaEarth):

| Repo HF | Variante | Cos sim | LULC | Entrenables / totales |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8M / 104,8M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3M / 104,8M |
| betaearth-segformer-film-hilr | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3M / 104,8M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8M / 104,8M |
| betaearth-segformer | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8M / 104,8M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1M / 304M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8M / 24M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3M / 26,3M |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 104,8M de parametros en float32 (unos 0,42 GB de pesos) y el tamano del repo de 0,4 GB, un modelo de este tamano cabe con holgura en GPUs consumer; la memoria adicional depende del tamano de tile procesado.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de modelo, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente para tiles individuales.
- Opciones de despliegue: paquete Python `betaearth` (`BetaEarth.from_pretrained` y `model.predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| betaearth-segformer-film-robust | 104,8M | no aplica (vision por pixel) | Cos sim 0,886; LULC 0,831 | CC-BY 4.0 | Hugging Face |
| betaearth-segformer-film (mismo proyecto) | 104,8M (0,3M entrenables) | no aplica | Cos sim 0,897; LULC 0,833 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vitl16 (mismo proyecto) | 304M (2,1M entrenables) | no aplica | Cos sim 0,879; LULC 0,837 | CC-BY 4.0 | Hugging Face |
| AlphaEarth Foundations (AEF) | no disponible | no disponible | objetivo de emulacion (referencia) | cerrado | no disponible publicamente |

Frente a sus hermanos del proyecto, la variante robust pierde aproximadamente 0,01 de similitud coseno global respecto a `betaearth-segformer-film`, pero gana en escenarios con modalidades ausentes (solo S1 y solo DEM). Frente a AEF, no es una comparativa directa: AEF es el modelo cerrado cuyos embeddings se emulan.

## Limitaciones y advertencias

- Similitud coseno de 0,548 cuando solo se dispone de DEM y 0,718 con solo S1: la calidad cae de forma notable con modalidades escasas frente a 0,882 con todas las entradas.
- Sin condicionamiento temporal (DOY=0) la similitud baja a 0,782, por lo que el dia del ano debe proporcionarse siempre que sea posible.
- La precision X-probe (0,686) es sensiblemente inferior a la del linear probe (0,831), lo que indica que los embeddings predichos no reproducen exactamente la geometria del espacio de AEF.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de embeddings poco fiables en zonas o condiciones fuera de la distribucion de los datos Major TOM.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los sesgos de los datasets Major TOM y de las predicciones de AEF usadas como objetivo.
- Licencia CC-BY 4.0: permite uso comercial con atribucion. Es obligatorio incluir la atribucion de datos de entrenamiento: "The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind." y citar AlphaEarth Foundations (arXiv:2507.22291) al usar los embeddings.
- La libreria `betaearth` es especifica del proyecto; no hay soporte documentado en ecosistemas estandar como transformers.
- No se documentan tipos de cuantizacion ni formatos de pesos alternativos, lo que limita opciones de despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Repositorio GitHub del proyecto: https://github.com/asterisk-labs/beta-earth
- Preprint (PDF): https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- Paper de AlphaEarth Foundations: https://arxiv.org/abs/2507.22291
- Variante betaearth-segformer-film: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante betaearth-segformer-film-hilr: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante betaearth-segformer-film-scratch: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante betaearth-segformer: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante betaearth-dinov3-vitl16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante betaearth-dinov3-vits16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante betaearth-rgb-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
