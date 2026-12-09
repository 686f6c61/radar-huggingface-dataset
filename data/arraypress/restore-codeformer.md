# arraypress/restore-codeformer

## Resumen

CodeFormer es un modelo de restauracion facial ciega (blind face restoration) publicado en NeurIPS 2022 por Shangchen Zhou, Kelvin C.K. Chan, Chongyi Li y Chen Change Loy, del S-Lab de la Nanyang Technological University. Resuelve el problema de recuperar rostros de alta calidad a partir de imagenes degradadas (baja resolucion, desenfoque, ruido, compresion JPEG o artefactos de generacion), combinando un transformer con una consulta a un codebook de rostros aprendido. La ficha que nos ocupa, `arraypress/restore-codeformer`, no es la publicacion original sino una conversion de los pesos oficiales (v0.1.0) a formato Core AI para ejecucion en Apple Silicon.

La entrada es un recorte facial de 512x512 pixeles RGB alineado segun la plantilla de cinco puntos de FFHQ, junto con un peso de fidelidad `w` en el rango [0, 1] que controla el equilibrio entre el rostro sintetizado por el codebook (w=0) y la maxima fidelidad a la entrada (w=1); los autores recomiendan 0.5-0.7. La salida es otra imagen de 512x512 en coma flotante de 16 bits. El repositorio ocupa 0.2 GB y esta pensado para integrarse en las herramientas de linea de comandos de arraypress mediante el subcomando `img restore --face-model codeformer`.

Su relevancia actual es doble: por un lado, sigue siendo una referencia solida en restauracion facial casi una decada despues de su publicacion; por otro, esta conversion demuestra la viabilidad de ejecutar modelos de vision en el ecosistema Core AI de Apple sin depender de PyTorch en tiempo de inferencia. La licencia S-Lab 1.0 restringe el uso a fines no comerciales, lo que condiciona cualquier despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codebook lookup (CodeFormer: encoder, transformer con consulta a codebook y decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija de 512x512) |
| Tipos de cuantizacion | float16 (unico formato documentado en la conversion) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | S-Lab License 1.0 (solo uso no comercial) |
| Formato de pesos | Core AI (`.coreai`/grafo compilado para Apple Silicon); pesos originales en `.pth` |

## Arquitectura y entrenamiento

CodeFormer es un transformer de restauracion facial que combina un encoder convolucional, un modulo transformer con atencion y un mecanismo de consulta a un codebook de rostros aprendido, seguido de un decoder. La innovacion principal del paper es el transformer de consulta a codebook (codebook lookup transformer), que permite reconstruir detalles faciales realistas incluso cuando la entrada apenas contiene informacion, aprendiendo una representacion discreta de rostros de alta calidad. El peso de fidelidad `w` permite interpolar entre la salida del codebook y la reconstruccion fiel a la entrada, lo que da control explicito sobre el trade-off entre realismo y fidelidad.

El entrenamiento original se realizo sobre datos de rostros de alta calidad (FFHQ y conjuntos similares) con degradaciones sinteticas de baja calidad, segun el paper de NeurIPS 2022. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplicable en un modelo de vision de este tipo). La conversion a Core AI mantiene la misma aritmetica que el modelo original: la busqueda en el codebook se reescribe como argmax mas producto one-hot (equivalente al softmax + top-1 del original) y la fusion siempre se ejecuta escalada por `w`. La paridad medida frente a PyTorch en float32 con w=0.7 es de 44.1 dB de PSNR minimo y 57.1 dB de media sobre 8 rostros alineados.

## Capacidades

- Restauracion facial ciega: recupera rostros degradados por baja resolucion, desenfoque, ruido o compresion, con salida de 512x512.
- Control de fidelidad: el parametro `w` permite ajustar el equilibrio entre realismo (w bajo) y parecido con la entrada (w alto).
- Entrada alineada: requiere un recorte facial alineado con la plantilla FFHQ de cinco puntos; no realiza deteccion ni alineacion por si mismo.
- Inferencia en Apple Silicon: la conversion a Core AI permite ejecutar el modelo en hardware Apple sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de imagen a imagen).
- No incluye modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Restauracion de fotografias antiguas: el modelo recupera detalle facial en retratos escaneados con baja resolucion o artefactos de compresion, ajustando `w` para preservar el parecido con el original.
- Mejora de retratos en aplicaciones de consumo para macOS: al ejecutarse via Core AI en Apple Silicon, puede integrarse en apps nativas de edicion fotografica sin dependencias de PyTorch.
- Preprocesado en pipelines de reconocimiento facial: restaurar rostros degradados antes de pasarlos a un modelo de identificacion mejora la calidad de la entrada, aunque debe evaluarse el sesgo introducido por el codebook.
- Recuperacion de fotogramas en video de vigilancia: aplicar el modelo a recortes faciales de baja calidad para obtener una version legible, siempre con las cautelas legales y eticas del reconocimiento biometrico.
- Restauracion de imagenes generadas: corregir artefactos faciales en salidas de modelos generativos de baja calidad antes de su publicacion.
- Herramientas de linea de comandos para fotografia: integrado en `img restore` de arraypress, permite a fotografos procesar lotes de retratos desde terminal en equipos Apple.
- Investigacion en restauracion facial: servir como baseline reproducible en formato Core AI para comparar con metodos mas recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la paridad de la conversion frente a PyTorch float32: 44.1 dB de PSNR minimo y 57.1 dB de PSNR medio sobre 8 rostros alineados con w=0.7. No se proporcionan cifras de PSNR, SSIM, FID ni LPIPS sobre conjuntos de evaluacion estandar (CelebA-Test, LFW, etc.) en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el modelo opera en float16 sobre entradas de 512x512 y el repositorio pesa 0.2 GB, por lo que la huella de memoria es moderada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 y posteriores) mediante Core AI; no se documenta soporte para GPU NVIDIA en esta conversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama consumer; en NVIDIA no hay confirmacion para esta conversion concreta.
- Opciones de despliegue: Core AI (libreria `coreai`), herramientas `img restore` de arraypress; el modelo original puede ejecutarse con PyTorch siguiendo el repositorio de los autores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeFormer (esta ficha) | no disponible | 512x512 | Transformer + codebook | S-Lab 1.0 (no comercial) | Core AI, Apple Silicon |
| GFPGAN | no disponible | 512x512 | GAN con priors faciales | no disponible en esta ficha | PyTorch |
| RestoreFormer | no disponible | 512x512 | Transformer con codebook | no disponible en esta ficha | PyTorch |
| DMDNet | no disponible | 512x512 | Diccionario de rasgos faciales | no disponible en esta ficha | PyTorch |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la categoria y el enfoque arquitectonico.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la S-Lab License 1.0 prohibe cualquier uso comercial sin permiso expreso de los autores originales; la redistribucion debe conservar licencia, aviso de copyright y disclaimer.
- Conversion no oficial: esta copia no esta hecha ni respaldada por los autores originales; es una conversion de terceros (arraypress) de los pesos oficiales v0.1.0.
- Requiere alineacion previa: la entrada debe ser un recorte facial alineado con la plantilla FFHQ de cinco puntos; el modelo no detecta ni alinea rostros.
- Riesgo de alucinacion facial: el codebook puede generar detalles faciales plausibles pero inexistentes, especialmente con `w` bajo; en contextos forenses o de identificacion esto es critico.
- Sesgos del dataset: al entrenarse sobre rostros de alta calidad de ciertos conjuntos (FFHQ y similares), puede tener peor rendimiento en demografias subrepresentadas.
- Solo ejecucion en Apple Silicon: la conversion Core AI no es portable a otras plataformas sin reconversion.
- Sin soporte de texto, agentes ni tool calling: no es un modelo de lenguaje y no debe usarse como tal.
- Rendimiento no verificado en produccion: no hay datos publicos de latencia, throughput ni estabilidad en cargas reales para esta conversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arraypress/restore-codeformer
- Codigo y pesos originales: https://github.com/sczhou/CodeFormer
- Release v0.1.0 de los pesos originales: https://github.com/sczhou/CodeFormer/releases/tag/v0.1.0
- Paper (arXiv): https://arxiv.org/abs/2206.11253
- Repositorio de la conversion: https://github.com/arraypress/swift-upscale
