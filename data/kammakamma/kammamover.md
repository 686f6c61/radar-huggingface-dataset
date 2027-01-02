# kammakamma/KammaMover

## Resumen

KammaMover (`KAMMA-AST-01`) es un modelo de clasificacion de imagenes desarrollado por KammaKamma para detectar cuerpos menores en movimiento (asteroides, cometas) en alertas del Zwicky Transient Facility (ZTF). No es un modelo de lenguaje, sino un pipeline hibrido compuesto por una red convolucional que opera sobre los tres recortes de imagen de cada alerta (science, reference y difference) y un conjunto de arboles potenciados que procesa 15 mediciones fotometricas y morfologicas del propio alerta.

El modelo se entrena con alertas ZTF de noches de noviembre de 2026, etiquetadas a partir del cruce con el Minor Planet Center o con fuentes fijas, y se evalua en una noche no vista durante el entrenamiento. El autor reporta una AUC de 0,9995 y una tasa de reconocimiento del 93,2 % de asteroides conocidos con un 0,1 % de falsas alarmas, frente al 82,3 % de un modelo anterior.

Su relevancia es acotada pero concreta: se trata de un clasificador binario de baja latencia, ejecutable en CPU, pensado para filtrar alertas de surveys astronomicos antes del seguimiento orbital. La version es la 1.0 y el repositorio tiene un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: red convolucional sobre 3 recortes de imagen (63x63) + arboles potenciados sobre 15 mediciones del alerta |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes; entrada fija de 3x63x63 mas 15 campos) |
| Tipos de cuantizacion | No disponible (el autor indica ejecucion en CPU con safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el codigo |
| Formato de pesos | Safetensors (sin ficheros pickle) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes: una red convolucional que consume tres recortes de 63x63 pixeles por alerta (science, reference y difference), promediando 8 transformaciones de rotacion y volteo (test-time augmentation), y un modelo de arboles potenciados alimentado con 15 mediciones del alerta ZTF: `magpsf`, `sigmapsf`, `fwhm`, `elong`, `sharpnr`, `chinr`, `scorr`, `classtar`, `distpsnr1`, `sgscore1`, `nbad`, `diffmaglim`, `distnr`, `magnr` y `fid`. Los valores ausentes estan permitidos. Las salidas de ambos componentes se combinan: el promedio de las dos probabilidades se usa para las cifras de test publicadas, mientras que el codigo y la busqueda nocturna promedian los dos logits.

El entrenamiento utiliza alertas ZTF de noches de noviembre de 2026. La etiqueta positiva proviene del cruce del alerta con el Minor Planet Center (cuerpo menor conocido); la etiqueta negativa corresponde a fuente fija. Las puntuaciones real/bogus propias de ZTF y el cruce con el MPC no se emplean como entradas del modelo. La evaluacion se realiza sobre una noche no incluida en el entrenamiento. No se especifica el numero de alertas de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Clasificacion binaria de alertas ZTF para identificar cuerpos menores en movimiento (asteroides y cometas) frente a fuentes fijas.
- Procesamiento conjunto de imagen (tres recortes de 63x63) y de mediciones tabulares del alerta, con tolerancia a valores faltantes.
- Robustez declarada ante escenarios dificiles: objetos mas debiles, superpuestos a estrellas o con mediciones incompletas (91,7 % de acierto con un 1 % de falsas alarmas en el nivel artificial mas dificil, frente al 0 % del modelo anterior).
- Inferencia en CPU sin dependencias de GPU y sin ficheros pickle, usando `numpy`, `torch`, `safetensors` y `huggingface_hub`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision general, tool calling, agentes, capacidades multilingues ni modo de "thinking".
- Estado de version 1.0. El autor menciona un modelo posterior de la misma serie que no fue comparado en este test.

## Casos de uso

- Filtrado de alertas ZTF en produccion: el modelo recibe cada alerta entrante del broker (tres recortes y 15 campos) y devuelve una probabilidad de cuerpo menor, reduciendo el volumen que llega al seguimiento orbital. Es adecuado porque opera en CPU y su coste es bajo frente a la tasa de alertas.
- Priorizacion en pipelines de broker astronomico: integrar `predict` como etapa previa a la vinculacion orbital para ordenar alertas candidatas por probabilidad. Ajustar el umbral de decision por noche segun la distribucion observada de puntuaciones.
- Deteccion de asteroides debiles o contaminados por estrellas: la robustez frente a objetos superpuestos a estrellas y mediciones faltantes lo hace util para alertas de baja relacion senal-ruido que antes descartaban los modelos anteriores.
- Control de calidad de alertas en estaciones de survey: usar el score como indicador de alertas con probable movimiento y no como sentencia definitiva, por ejemplo para auditar discrepancias con el cruce del MPC.
- Investigacion comparativa de metodologias: base reproducible bajo licencias CC BY 4.0 y MIT para comparar clasificadores de alertas astronomicas con metricas definidas (AUC y tasa de acierto a 0,1 % y 1 % de falsas alarmas).
- Prototipado y ensenanza: pipeline autocontenido con descarga facilitada por `huggingface_hub`, ejecutable en un portatil para demostrar casos de uso de clasificacion de imagenes y datos tabulares combinados en un dominio cientifico.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia anterior | Notas |
|---|---|---|---|
| AUC (noche de test) | 0,9995 | No disponible | Medido con el promedio de ambas probabilidades |
| Tasa de reconocimiento a 0,1 % de falsas alarmas | 93,2 % | 82,3 % | Asteroides conocidos |
| Nivel artificial mas dificil a 1 % de falsas alarmas | 91,7 % | 0 % | Mas debil, sobre estrella y con mediciones faltantes |
| AUC en noches posteriores (diciembre de 2026) | 0,998 o superior | No disponible | A 0,1 % de falsas alarmas varian entre 47 % y 95 % por noche |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras; el autor indica ejecucion en CPU con `numpy`, `torch` y `safetensors`, lo que implica un footprint reducido, pero no se publica el numero exacto de parametros.
- GPU recomendadas: no disponible; el modelo no las requiere. Cualquier GPU con soporte de PyTorch puede acelerar la inferencia, pero no se documentan mediciones.
- Cabida en GPU de consumo: el autor afirma que funciona en CPU, por lo que la necesidad de GPU es nula; no se especifican requisitos de VRAM.
- Opciones de despliegue: llamada directa desde Python con `huggingface_hub.snapshot_download` y la funcion `kamma_models.load("KAMMA-AST-01", folder=folder)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KammaMover `KAMMA-AST-01` | CNN + arboles potenciados sobre alertas ZTF | No disponible | Entrada fija 3x63x63 + 15 campos | AUC 0,9995; 93,2 % a 0,1 % FA | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face y GitHub del autor |
| Modelo anterior de la serie KAMMA | No especificado | No disponible | No disponible | 82,3 % a 0,1 % FA; 0 % en nivel artificial dificil | No disponible | No disponible |
| Clasificador real/bogus de ZTF | No especificado | No disponible | Alertas ZTF | No disponible en esta ficha | No disponible | No disponible |

No se han identificado en la informacion disponible otros modelos comparables de la misma tarea con datos publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Una sola alerta nunca constituye un descubrimiento: el autor exige que varias detecciones se vinculen a una orbita plausible y se comprueben contra objetos conocidos.
- La tasa de acierto a falsas alarmas fijas se degrada notablemente en noches posteriores: AUC de 0,998 o superior, pero entre el 47 % y el 95 % de reconocimiento a 0,1 % de falsas alarmas en diciembre de 2026. Es necesario calibrar el umbral noche a noche.
- Diferencia entre la metrica de test (promedio de probabilidades) y la usada en el codigo y la busqueda nocturna (promedio de logits): solo se documento que esta ultima "al menos igual de bien" en una prueba separada.
- El modelo se entreno con alertas de noviembre de 2026; la distribucion de datos, la instrumentacion o los criterios de etiquetado podrian variar en campanas futuras.
- Un modelo posterior de la misma serie no fue comparado en este test, por lo que no hay garantia de que esta version sea la mejor disponible de la serie.
- No se publican numero de parametros, tamano del conjunto de entrenamiento, ni semillas o protocolos de reproducibilidad.
- Licencia CC BY 4.0 en pesos y textos con obligacion de atribucion; el codigo es MIT. El autor solicita una linea de credito concreta ("Found with the help of KammaMover v1.0...").
- El modelo fue elaborado con ayuda de IA (Claude), segun declara el autor.
- No se documentan sesgos, pero el dominio es astronomico y el rendimiento fuera de alertas ZTF no ha sido evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaMover
- Repositorio de codigo, tests y lista de exclusiones: https://github.com/KammaKamma/kamma-models
- Zwicky Transient Facility (Palomar Observatory, Caltech/IPAC): https://www.ztf.caltech.edu/
- Minor Planet Center: https://www.minorplanetcenter.net/
