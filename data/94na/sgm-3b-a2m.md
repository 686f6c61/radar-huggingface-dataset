# 94na/SGM-3B-A2M

## Resumen
SGM-3B-A2M (Synthetic Green Model) es un modelo de 3.000.013.826 parametros desarrollado por el usuario 94na, publicado en Hugging Face bajo licencia MIT. Su proposito no es la generacion de texto, sino la reconstruccion espectral: estima la banda verde ausente en el sensor ABI (Advanced Baseline Imager) de la constelacion GOES-16 a GOES-19 a partir de observaciones en azul, rojo e infrarrojo cercano, permitiendo generar imagenes en color durante el dia.

El modelo resuelve un problema concreto de teledeteccion: el ABI no dispone de canal verde nativo, por lo que las imagenes RGB de satelite geoestacionario requieren sintetizar esa banda. SGM-3B-A2M predice el factor de reflectancia verde en el techo de la atmosfera (equivalente a AHI B02) y se integra en un pipeline de renderizado que, al amanecer y al atardecer, combina la imagen diurna con nubes infrarrojas y luces nocturnas de NASA Black Marble.

La relevancia actual radica en que permite generar productos de imagen en color de resolucion completa (2712 x 2712 a 4 km y 10848 x 10848 a 1 km) a partir de datos GOES L1b, sin necesidad de datos VIIRS en tiempo de inferencia, y con validacion publicada frente a referencias Himawari-9 AHI y GOES-VIIRS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion de reflectancia espectral; no se detalla en la model card) |
| Parametros totales | 3.000.013.826 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es un vector N x 6 de reflectancias y medias locales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; 16 shards de ~375 MB, repo de 6,1 GB) |
| Idiomas soportados | en, zh (documentacion y model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards + model.safetensors.index.json + SHA256SUMS) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo (tipo de red, capas, atencion o convoluciones). Lo que si se especifica es la interfaz: la entrada es un array float de tamano N x 6 con los factores de reflectancia de azul, rojo e infrarrojo cercano seguidos de la media local de cada banda en el mismo orden. El vecindario es de 5 x 5 pixeles a 4 km y de 21 x 21 pixeles a 1 km. La salida es el factor de reflectancia verde estimado en el techo de la atmosfera, equivalente a AHI B02.

El entrenamiento utilizo reflectancias y objetivos de color de AHI procedentes de 72 escaneos, junto con observaciones emparejadas de GOES y NOAA-20 VIIRS. Los 20 escenarios emparejados se dividieron en 11 de entrenamiento, 5 de validacion y 4 de test. El modelo liberado funciona sin datos VIIRS. La version FT7 introdujo mejoras de continuidad de color entre pixeles vecinos: en una muestra fija de 120.673 pares sobre vegetacion densa, el numero de pares con diferencia absoluta de G de al menos 25 niveles cayo de 1.132 a cero respecto a FT2. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Prediccion de reflectancia verde (banda sintetica) a partir de azul, rojo e infrarrojo cercano en la escala de calibracion de GOES-19.
- Renderizado de imagenes en color de disco completo GOES a 4 km (2712 x 2712) y 1 km (10848 x 10848) desde datos L1b.
- Composicion diurna y crepuscular: mezcla imagen de dia con nubes infrarrojas y luces nocturnas de NASA Black Marble.
- Soporte de las cuatro plataformas GOES-16, GOES-17, GOES-18 y GOES-19, con perfiles de ganancia cruzada entre satelites (por ejemplo, conversion G17 via G16).
- Procesado regional offline a partir de ficheros ABI-L2-MCMIPF (infer_regional.py).
- Verificacion de integridad de pesos mediante hashes SHA-256 y comprobacion de indice de shards.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agentes: es un modelo especializado en teledeteccion.

## Casos de uso
- Generacion de imagenes RGB de disco completo para boletines meteorologicos: a partir de un escaneo L1b de GOES se renderiza un PNG de 2712 x 2712 a 4 km, util para publicacion operativa con latencia baja y sin depender de VIIRS.
- Composicion crepuscular y nocturna: el renderer combina la prediccion diurna con nubes infrarrojas (C13) y el mapa de luces nocturnas, cubriendo el amanecer y el atardecer donde la banda verde sintetica no es fiable.
- Monitorizacion de vegetacion y superficie terrestre: la validacion sobre vegetacion densa (120.673 pares) y la reduccion de discontinuidades de color en FT7 lo hacen adecuado para productos de indice relativo verde en estudios de cobertura vegetal.
- Investigacion sobre transferencia entre satelites: los perfiles de ganancia (gains.json, gains_via_g16.json) permiten convertir la salida de un satelite GOES a la calibracion de otro, util para series temporales homogeneas entre G16, G17, G18 y G19.
- Procesado regional offline: infer_regional.py procesa ficheros ABI-L2-MCMIPF locales, permitiendo generar productos en entornos sin acceso a la red ni al archivo de NOAA.
- Validacion y control de calidad de pipelines de teledeteccion: los ficheros evaluation.json y checks.json documentan MAE y verificacion pixel a pixel (44.129.664 pixeles RGB coincidentes), utiles como referencia para auditar otros renderizadores.
- Docencia y prototipado de vision por satelite: el ejemplo de predict_factor con un array N x 6 permite integrar el modelo en cuadernos de investigacion con dependencias minimas.

## Benchmarks y rendimiento
Evaluacion sobre niveles de visualizacion sin redondear (0-255) antes de correcciones regionales. MAE mas bajo indica mejor acuerdo. El sesgo es prediccion menos referencia, promediado sobre el conjunto de test.

| Datos de evaluacion | Pixeles | G MAE | Relative green MAE | RGB MAE | G bias |
|---|---:|---:|---:|---:|---:|
| Himawari-9 AHI, 18 escaneos | 442.322 | 1,4446 | 1,4663 | 0,6321 | +0,2219 |
| GOES-VIIRS, 4 escenas | 50.156 | 17,9448 | 5,9994 | 20,2365 | -16,2215 |

En el conjunto de test VIIRS, la MAE de verde relativo bajo de 6,1798 a 5,9994 respecto a FT2, mientras que la MAE de G subio de 17,7397 a 17,9448. En una muestra fija de 120.673 pares sobre vegetacion densa, los pares con diferencia absoluta de G de al menos 25 niveles pasaron de 1.132 a cero; seis pares en dos ventanas de los Andes siguieron difiriendo en al menos 20 niveles.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 3.000.013.826 parametros y pesos safetensors de 6,1 GB en total, la carga en precision nativa requiere aproximadamente 6 GB de memoria; en fp16 serian unos 6 GB de pesos mas activaciones.
- GPU recomendadas: no se especifican en la model card. Por tamano de pesos, una GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090) deberia poder cargar el modelo; para renderizado a 1 km (10848 x 10848) se recomienda memoria adicional para las imagenes intermedias.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: el repositorio incluye scripts propios (verify.py, render_goes.py, infer_regional.py, inference.py) con Python 3.11 o superior y requirements.txt. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGM-3B-A2M | 3.000.013.826 | no aplica (entrada N x 6) | G MAE 1,4446 en AHI; 17,9448 en GOES-VIIRS | MIT | Hugging Face (94na/SGM-3B-A2M) |
| Alternativas de sintesis de banda verde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias
- Las cuatro escenas de test VIIRS abarcan solo dos dias; el canal verde tiende a ser mas oscuro respecto a la referencia de visualizacion, con sesgo G de -16,2215.
- La geometria del sensor y el registro de imagenes afectan a los errores; se recomienda validar la reflectancia estimada de forma independiente antes de cualquier uso cuantitativo.
- La calibracion por defecto (gains.json) usa G19 como referencia y G18 como segunda referencia; las conversiones cruzadas pueden introducir desviaciones.
- El modelo no procesa texto ni idiomas: las etiquetas en, zh se refieren a la documentacion, no a capacidades linguisticas.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El modelo requiere ficheros L1b con los canales C01, C02, C03 y C13; C07 es opcional y aporta detalle de nubes nocturnas. El ultimo escaneo de ejemplo carecia de C07.
- No se documentan sesgos eticos ni de dominio mas alla de las limitaciones de calibracion y de los conjuntos de evaluacion.

## Enlaces
- Hugging Face: https://huggingface.co/94na/SGM-3B-A2M
- Model card en chino: README.zh-CN.md (en el repositorio)
- Indice de pesos: model.safetensors.index.json (en el repositorio)
- Sumas de verificacion: SHA256SUMS (en el repositorio)
- Datos de evaluacion: evaluation.json (en el repositorio)
- Verificacion por imagen: examples/checks.json (en el repositorio)
- Calibracion: gains.json y gains_via_g16.json (en el repositorio)
- Imagenes de ejemplo: examples/G16_20250403_1700.png, examples/G17_20220621_1900.png, examples/G18_20250621_1900.png, examples/G19_20250403_1700.png, examples/G19_20250621_1900.png, examples/G19_20250706_1900.png
- Previsualizacion: examples/preview.png y examples/model_card_cover.png
- Archivo NOAA de observaciones GOES: referenciado en la model card para render_goes.py (sin URL explicita)
