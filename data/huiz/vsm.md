# HuiZ/vsm

## Resumen

VSM (Vertical Structure Model) es un modelo de aprendizaje profundo desarrollado por Hui Zhang y colaboradores (Universidad de Copenhague, entre otras instituciones) que predice la estructura vertical de la vegetación de la Tierra a partir de imagenes Sentinel-2. En concreto, estima las metricas de altura relativa GEDI RH0 a RH100 para cada pixel a 10 metros de resolucion, cada una con tres cuantiles predictivos (0,95, 0,5 y 0,05), ademas de una clase de cobertura del suelo.

El modelo resuelve un problema clasico de teledeteccion: GEDI proporciona mediciones lidas de estructura vegetal pero solo en huellas dispersas, mientras que Sentinel-2 ofrece cobertura global frecuente pero sin informacion vertical. VSM aprende la relacion entre ambas fuentes y permite extrapolar la estructura 3D de la vegetacion a escala global. Es relevante para monitorizacion de bosques, calculo de biomasa y carbono, y seguimiento de la degradacion de ecosistemas.

Se trata de un modelo compacto (4.337.211 parametros) basado en una red convolucional que procesa 12 bandas de Sentinel-2 L2A junto con canales de latitud y longitud, y produce 303 canales de salida (RH0-RH100 x 3 cuantiles) mas una clasificacion de cobertura. La prediccion de cada pixel depende de un vecindario de 15 x 15 pixeles. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) con canales de latitud/longitud y contexto de 15 x 15 pixeles |
| Parametros totales | 4.337.211 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen por teselas; vecindario de 15 x 15 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Entrada | 12 bandas Sentinel-2 L2A a 10 m + coordenadas x/y y CRS |
| Salida | 303 canales RH<n>_Q<q> (metros) + clase de cobertura del suelo |
| Resolucion espacial | 10 m |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

VSM es una red convolucional que toma imagenes Sentinel-2 L2A de 12 bandas (B01, B04, B03, B02, B05, B06, B07, B08, B8A, B09, B11, B12) a 10 metros de resolucion, las normaliza con medias y desviaciones por banda almacenadas en `config.json`, anade canales de latitud y longitud derivados de las coordenadas proyectadas y procesa la imagen por teselas. La prediccion de cada pixel depende de su vecindario de 15 x 15 pixeles, lo que aporta contexto espacial local.

El entrenamiento se realizo con imagenes Sentinel-2 L2A y huellas GEDI, segun el articulo "A vertical vegetation structure model of the Earth" (preprint en EarthArXiv, 2026). El modelo predice las metricas RH0 a RH100 de GEDI con tres cuantiles por metrica (Q0 = 0,95, Q1 = 0,5, Q2 = 0,05) y una clase de cobertura del suelo de 11 categorias. La ejecucion de entrenamiento identificada es `cg11fpjr`; el sesgo de la ultima capa se corrige con el error medio en el conjunto de entrenamiento (`me_gradual_slope_veg`), igual que en la prediccion global. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se empleo RLHF/DPO (no procede en un modelo de regresion por pixel).

## Capacidades

- Prediccion de metricas de altura relativa GEDI RH0 a RH100 (101 metricas) con tres cuantiles cada una, en metros.
- Clasificacion de cobertura del suelo en 11 clases: desconocido, bosque, matorral, pastizal, cultivo, zona construida, vegetacion escasa, nieve y hielo, agua permanente, humedal herbaceo y manglares, musgo y liquen.
- Procesamiento por teselas de imagenes Sentinel-2 L2A a 10 m, con normalizacion automatica y anadido de canales de latitud/longitud.
- Funcion `composite()` para fusionar predicciones de varias imagenes de la misma zona mediante mediana por pixel, con enmascaramiento segun la clasificacion de escena Sentinel-2 (SCL) y las clases predichas.
- Prediccion por pixel de cualquier imagen, incluida bajo nubes y sobre agua (aunque luego se enmascare en el compuesto).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Monitorizacion global de altura de dosel: el modelo genera mapas de RH98 (altura dominante) a 10 m a partir de imagenes Sentinel-2, permitiendo estimar la estructura vertical de bosques en regiones sin cobertura GEDI densa.
- Estimacion de biomasa y carbono forestal: las metricas RH combinadas con modelos alometricos permiten derivar biomasa aerea y stocks de carbono a escala de paisaje, usando los cuantiles para cuantificar la incertidumbre.
- Seguimiento de degradacion y deforestacion: al procesar series temporales de Sentinel-2 (hasta 20 imagenes por tesela en la temporada de crecimiento), se pueden detectar cambios en la estructura vertical asociados a tala, incendios o perturbaciones.
- Cartografia de cobertura del suelo: la salida `land_cover` proporciona una clasificacion de 11 clases util para inventarios de uso del suelo y planificacion territorial.
- Restauracion de ecosistemas: comparar la estructura predicha con la esperada en zonas reforestadas permite evaluar la recuperacion de la vegetacion a lo largo del tiempo.
- Investigacion climatica: los mapas globales de estructura vegetal alimentan modelos climaticos y estudios de ciclo del carbono, con resolucion de 10 m y cuantiles de incertidumbre.
- Agricultura de precision y gestion de cultivos: la clase cropland y las metricas de altura permiten monitorizar el desarrollo de la vegetacion agricola y estimar rendimientos potenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene solo 4,3 millones de parametros, por lo que cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por teselas.
- VRAM estimada para inferencia: muy reducida (del orden de cientos de MB a pocos GB, dependiendo del tamano de tesela y del lote de imagenes); no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; para procesamiento global a gran escala se recomienda A100 o H100 por throughput, aunque no es imprescindible.
- Despliegue: el paquete oficial `vsm-model` (v1.1.0) sobre PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de estructura vegetal a partir de Sentinel-2 con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La prediccion depende de la calidad de la imagen Sentinel-2 y de la mascara de nubes; bajo nubes el modelo predice igualmente, pero esos pixeles deben descartarse en el compuesto.
- Las imagenes de Sentinel-2 con baseline >= 04.00 requieren recorte en 1000 y resta de 1000 (BOA_ADD_OFFSET) antes de la inferencia; usar la escala incorrecta degrada las predicciones.
- El modelo se entreno con huellas GEDI, cuya cobertura es limitada en latitud (principalmente entre 51,6 grados N y S), lo que puede introducir sesgos geograficos en latitudes altas o en ecosistemas poco representados.
- Riesgo de error en zonas con estructura vegetal atipica, agua, zonas construidas o nieve; el compuesto enmascara agua y zonas construidas, pero la prediccion bruta no.
- La resolucion de 10 m y el vecindario de 15 x 15 pixeles limitan la captura de estructuras verticales muy heterogeneas a escalas menores.
- No es un modelo de lenguaje ni soporta texto, tool calling ni agentes; no debe evaluarse con benchmarks de NLP.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda citar el articulo y revisar los terminos de las fuentes de datos (Sentinel-2 y GEDI) para uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuiZ/vsm
- Codigo de inferencia: https://github.com/huizhml/vsm-model
- Codigo de entrenamiento: https://github.com/huizhml/global-vegetation-structure
- Articulo (preprint EarthArXiv): https://doi.org/10.31223/X5M22F
- Tutorial (notebook): https://github.com/huizhml/vsm-model/blob/main/notebooks/tutorial.ipynb
- Tutorial en Colab: https://colab.research.google.com/github/huizhml/vsm-model/blob/main/notebooks/tutorial.ipynb
