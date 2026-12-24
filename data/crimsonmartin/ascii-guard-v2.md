# CrimsonMartin/ascii-guard-v2

## Resumen

ASCII Guard v2 es un clasificador binario en PyTorch desarrollado por Michael Folz (publicado bajo el usuario CrimsonMartin) que distingue entre representaciones en arte ASCII de dos categorias concretas: chihuahuas y muffins. El modelo recibe una cuadricula de caracteres (hasta 64 filas x 128 columnas) generada por conversores de imagen a texto y devuelve una etiqueta binaria, sin acceso a la fotografia original ni a metadatos del conversor.

Con 1.415.969 parametros, se trata de un modelo pequeno de vision sobre cuadriculas de caracteres, disenado como experimento de investigacion sobre reconocimiento visual en contenido puramente textual. Su relevancia radica en que explora cuanto de una fotografia sobrevive al proceso de conversion a caracteres, utilizando dos categorias visualmente parecidas y sin connotaciones sensibles.

Es importante senalar que, pese al nombre, el modelo no detecta contenido explicito ni evalua si una publicacion es segura: las etiquetas chihuahua y muffin no representan violaciones. El modelo no dispone de clase "ninguno", por lo que su comportamiento ante otros sujetos no esta validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal residual sobre embeddings de glifos (4 etapas residuales y cabeza binaria; 4 x 8 bitmaps de inicializacion) |
| Parametros totales | 1.415.969 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija: cuadricula de hasta 64 filas x 128 columnas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision completa; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (la tarea es de clasificacion de imagenes, no de lengua) |
| Licencia | MIT |
| Formato de pesos | safetensors (inferencia) con checkpoint de origen en PyTorch |

## Arquitectura y entrenamiento

El modelo procesa una cuadricula de caracteres mediante embeddings de glifos entrenables inicializados con bitmaps de 4 x 8. Estos embeddings alimentan cuatro etapas residuales seguidas de una cabeza de clasificacion binaria. El cargador centra la cuadricula hasta 64 x 128 y rechaza simbolos desconocidos. No requiere transcripcion ni pesos adicionales; la salida es un logit crudo (no una probabilidad calibrada), con un umbral fijo de 5,787228584289551 para la etiqueta positiva chihuahua.

Los datos de entrenamiento provienen del conjunto Muffin vs Chihuahua de Samuel Cortinhas en Kaggle. Tras agrupar duplicados y filtrar, se dividieron 5.515 fotografias fuente en 3.860 de entrenamiento, 827 de validacion y 828 de test. Se generaron renderizaciones con diez modos distintos (shade, blocks, line, braille, tres modos de Chafa, jp2a, ascii-magic e img2txt), con dos vistas por foto y modo en entrenamiento (77.200 cuadriculas en cache) y una vista por modo en validacion y test. El entrenamiento uso AdamW durante 16 epocas, semilla 20260907 y una unica RTX A4500; la epoca 10 maximizo el AUC ROC parcial estandarizado hasta el 1 % de FPR.

## Capacidades

- Clasificacion binaria (chihuahua frente a muffin) de cuadriculas de caracteres generadas por conversores de imagen a texto.
- Procesamiento de diez estilos de renderizacion: shade, blocks, line, braille, tres modos de Chafa, jp2a, ascii-magic e img2txt.
- Tolerancia al centrado automatico de cuadriculas de hasta 64 filas x 128 columnas.
- Salida de logit crudo con umbral configurado para mantener un FPR objetivo inferior al 1 %.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Sin clases adicionales: no hay opcion "ninguno" ni deteccion de otros sujetos.

## Casos de uso

- Investigacion sobre reconocimiento visual en texto: permite estudiar cuanto de una fotografia persiste tras convertirla a caracteres, comparando diez conversores distintos con un modelo discreto y de bajo coste.
- Evaluacion de conversores de imagen a ASCII: mide de forma objetiva que herramienta preserva mejor la informacion visual mediante la tasa de aciertos del modelo por modo de renderizacion.
- Experimentos academicos sobre sesgos de representacion textual: al no tratar imagenes explicitas, ofrece un banco de pruebas etico para estudiar reconocimiento en contenido solo textual.
- Filtrado experimental en comunidades de arte ASCII: podria usarse, con las reservas de validacion, para etiquetar automaticamente piezas que representan estos dos sujetos concretos.
- Pruebas de robustez ante cuadriculas alteradas: el rechazo de simbolos desconocidos y el centrado fijo permiten disenar pruebas de comportamiento ante entradas malformadas.
- Demostraciones docentes de vision sobre cuadriculas: el modelo es pequeno (1,4 millones de parametros) y cabe en cualquier GPU, lo que lo hace util para ensenar embeddings de glifos y clasificacion binaria.
- Benchmarking de deteccion de falsos positivos: el umbral ajustado al 1 % de FPR sirve como referencia para estudiar el compromiso entre precision y recall en clasificadores residibles.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (8.280 renderizaciones que representan 828 fotografias; intervalos condicionados al modelo y umbral entrenados):

| Metrica de test | Resultado | Intervalo 95 % |
|---|---:|---:|
| Tasa de falsos positivos | 19 / 3.990 = 0,48 % | 0,20–0,83 % |
| Recall | 2.607 / 4.290 = 60,77 % | 57,32–64,08 % |
| ROC AUC | 0,9688 | — |
| AUC parcial estandarizado hasta 1 % FPR | 0,7862 | — |

El modelo sacrifico recall para mantener un FPR bajo: dejo sin detectar 1.683 renderizaciones de chihuahua. Los intervalos se obtuvieron con 2.000 bootstrap de fotografias completas dentro de cada clase. El conjunto de test ya se habia usado en experimentos previos y todos los modos de renderizacion se vieron durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,4 millones de parametros y entrada de hasta 64 x 128, cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entreno con una RTX A4500, pero el modelo es exportable a CPU sin problema.
- Cabe en GPU consumer: si, practicamente en todas (GTX, RTX, incluso integradas).
- Opciones de despliegue: inferencia directa con PyTorch y safetensors mediante la funcion classify_grid del script model.py; no es compatible con,vLLM, TGI ni con pipelines de Transformers; no se documenta soporte para Ollama ni llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo se espera muy baja latencia, pero no hay datos medidos.

## Comparativa con modelos similares

No se han documentado comparativas con modelos equivalentes en la informacion disponible. Como referencia, clasificadores binarios sobre cuadriculas de caracteres son poco frecuentes; los modelos de vision habituales (por ejemplo, redes convolucionales clasicas sobre imagenes) operarian sobre pixeles y no sobre texto, por lo que no son directamente comparables.

| Aspecto | ASCII Guard v2 | Alternativas comparables |
|---|---|---|
| Parametros | 1.415.969 | No disponible |
| Contexto | Cuadricula de hasta 64 x 128 | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Repositorio Hugging Face (CrimsonMartin/ascii-guard-v2) | No disponible |

## Limitaciones y advertencias

- Sin clase "ninguno": el modelo siempre asigna chihuahua o muffin, por lo que su respuesta ante otros sujetos, texto ordinario, arte ASCII hecho a mano o conversores desconocidos no esta validada.
- Bajo recall (60,77 %): deja sin detectar aproximadamente un 39 % de las representaciones positivas; el umbral prioriza precision sobre cobertura.
- Falsos positivos documentados: tasa de 0,48 % en test, que podria aumentar fuera de la distribucion de renderizaciones observada.
- Sesgo de dataset: dependiente de las 5.515 fotografias fuente de Kaggle y de los diez conversores empleados; no se cubren otros sujetos ni otros modos de renderizacion.
- No es un detector de contenido explicito ni de seguridad: el nombre no debe interpretarse como un filtro de politicas; no existe ningun tipo de verificacion de seguridad en el modelo.
- Uso prohibido por el autor: no debe emplearse para eliminar publicaciones ni tomar decisiones sobre usuarios.
- Salida no calibrada: el logit devuelto no es una probabilidad; el umbral 5,787228584289551 es especifico de este experimento.
- Requiere texto UTF-8 y cuadricula centrada; no acepta imagenes raster (por ejemplo, JPEG o PNG) ni admite simbolos desconocidos.
- Test previamente utilizado en experimentos y con todos los modos de renderizacion vistos en entrenamiento: los resultados pueden ser optimistas respecto a entornos reales.
- No hay evidencia de rendimiento en idiomas ni en tareas de lenguaje: el modelo es puramente clasificatorio.

## Enlaces

- Hugging Face: https://huggingface.co/CrimsonMartin/ascii-guard-v2
- Dataset Muffin vs Chihuahua (Kaggle): https://www.kaggle.com/datasets/samuelcortinhas/muffin-vs-chihuahua-image-classification
- Referencia del autor: Michael Folz, "ASCII Guard: Reading Words and Pictures Drawn with Text", Seccion 3 y Apendice B (sin URL en la informacion disponible)
