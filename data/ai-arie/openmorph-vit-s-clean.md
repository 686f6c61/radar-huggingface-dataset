# ai-arie/openmorph-vit-s-clean

## Resumen

OpenMorph ViT-S/16 clean CHAMMI-75 es un vision transformer de tipo ViT-S/16 entrenado con DINO (aprendizaje autosupervisado) sobre el conjunto de entrenamiento de CHAMMI-75, una vez eliminadas todas las imagenes que tambien aparecen en los conjuntos de test de los benchmarks de CHAMMI-75, ademas de los duplicados exactos. Lo desarrolla el usuario ai-arie y su proposito es servir como linea base limpia para tareas de extraccion de caracteristicas en imagenes de microscopia y cell painting.

El modelo sigue la arquitectura, la receta de entrenamiento y el diseno de ficheros de MorphEm (CaicedoLab), de modo que el codigo de carga de MorphEm funciona sin cambios. Cada canal de la imagen se embebe por separado y los tokens CLS por canal se concatenan (esquema bag-of-channels), lo que permite procesar imagenes multiespectrales de microscopia con un backbone de un solo canal de entrada. Con 43,8 millones de parametros y un repositorio de 0,2 GB, es un modelo ligero pensado para inferencia de caracteristicas, no para generacion.

Su relevancia actual radica en la transparencia metodologica: la lista de claves de entrenamiento esta publicada, de modo que cualquiera puede verificar que imagenes vio el modelo. Sobre IDR0017, JUMP-CP1, CellPHIE y RBC-MC puntua de forma comparable a MorphEm, mientras que en HPAv23 queda unos 3 puntos de AP por debajo y en CHAMMI unos 10 puntos por debajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (384 dimensiones, 12 bloques, 6 cabezas), un canal de entrada |
| Parametros totales | 43.821.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16 con 384 dimensiones de embedding, 12 bloques y 6 cabezas de atencion, con un unico canal de entrada. Se usa en modo bag of channels: cada canal de la imagen se embebe por separado y los tokens CLS por canal se concatenan, produciendo un vector de 384 dimensiones por canal tras la LayerNorm final. Los pesos corresponden al backbone teacher de DINO tras 100 epocas, incluyendo la cabeza DINO, igual que en MorphEm. El diseno de ficheros replica los nombres de parametros y el `config.json` de MorphEm.

El entrenamiento emplea la receta de DINO v1 con crops guiados del repositorio CHAMMI-75 (`models/dinov1`), con un data loader y bucle de entrenamiento reimplementados para datos shardeados. Se usaron batch global de 3.584, learning rate de 7e-4 (5e-5 x batch / 256), 100 epocas (204.000 iteraciones), precision bf16, 4 muestras por imagen decodificada, temperatura del teacher de 0,04, momentum de 0,996 a 1, weight decay de 0,04 a 0,4, 2 crops globales y 8 locales, inyeccion de ruido de saturacion y gradient clip de 3,0. Se entrenaron cuatro semillas: una colapso en la epoca 37 y fue reemplazada; las tres completadas puntuan 38,53, 37,14 y 37,00 en CHAMMI. El conjunto de entrenamiento de CHAMMI-75 tenia 8.029.583 ficheros de 74 estudios; se eliminaron 716.584 (solapamiento train/benchmark y duplicados exactos), quedando 7.312.999 ficheros de los mismos 74 estudios. Se excluyen grupos completos para las unidades de split (anticuerpos held-out de HPAv23, imagenes HEK 293 y ficheros HPA identificados solo por UUID). Dos diferencias respecto al codigo publico: se salta la primera entrada de cada lista de centroides (es un punto de fondo) y los ficheros sin centroides (6,1 %) reciben un crop aleatorio del tamano de crop del estudio en lugar de la imagen completa.

## Capacidades

- Extraccion de caracteristicas de imagenes de microscopia y cell painting mediante embeddings de 384 dimensiones por canal.
- Procesamiento de imagenes multiespectrales mediante el esquema bag of channels (embebe cada canal por separado y concatena los tokens CLS).
- Aprendizaje autosupervisado con DINO, lo que permite representaciones utiles sin etiquetas.
- Compatibilidad directa con el codigo de carga y el `config.json` de MorphEm.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni multilingues.

## Casos de uso

- Evaluacion de modelos en benchmarks CHAMMI-75: usar este modelo cuando se necesite una linea base que no haya visto las imagenes de test de los benchmarks, gracias a la lista de claves de entrenamiento publicada y verificable.
- Recuperacion de imagenes por similitud en estudios de microscopia: extraer el embedding de 384 dimensiones por canal y usar busqueda vectorial para agrupar imagenes morfologicamente parecidas.
- Clasificacion de fenotipos celulares: entrenar un clasificador ligero sobre los embeddings por canal para tareas de perfilado fenotipico en cell painting.
- Control de calidad de datasets de microscopia: detectar duplicados exactos o imagenes solapadas entre particiones mediante la comparacion de embeddings, apoyandose en las listas de exclusion publicadas.
- Analisis comparativo de estudios: procesar imagenes de distintos estudios (74 en el conjunto de entrenamiento) y comparar sus representaciones en un espacio comun.
- Investigacion reproducible en aprendizaje autosupervisado: usar la receta, las semillas y las listas de exclusion publicadas como referencia para reproducir o auditar experimentos DINO en datos de microscopia.

## Benchmarks y rendimiento

| Benchmark | Este modelo | MorphEm ViT-S | Media de 3 semillas |
|---|---|---|---|
| CHAMMI (media de 3 subconjuntos) | 38,53 | 48,76 | 37,56 |
| WTC (macro-F1) | 45,18 [42,85; 47,36] | 61,72 | 41,75 |
| HPA (macro-F1) | 42,31 [39,78; 44,34] | 55,84 | 42,31 |
| CP (macro-F1) | 28,09 [21,68; 33,51] | 28,72 | 28,61 |
| HPAv23 macro AP (todas / challenge) | 41,46 / 56,09 | 44,03 / 59,16 | 41,45 / 56,12 |
| IDR0017 AUROC | 75,81 [72,96; 78,42] | 75,47 | 75,52 |
| JUMP-CP1 mAP | 78,51 [75,45; 81,59] | 76,32 | 77,82 |

Los corchetes indican intervalos de confianza bootstrap pareados al 95 % sobre las unidades de test del benchmark. La evaluacion se ejecuto con los scripts de CHAMMI-75 con una correccion en HPAv23: el `evaluate.py` del repositorio pasa un nombre de conjunto de etiquetas que el script de puntuacion no reconoce y puntua dos veces las 19 categorias del challenge; se usa el nombre que selecciona las 31 categorias, tambien para MorphEm. El mismo pipeline reproduce las puntuaciones publicadas de MorphEm (CHAMMI 48,76).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 43,8 millones de parametros y un repositorio de 0,2 GB, la huella de pesos en fp32 ronda los 0,18 GB y en bf16/fp16 los 0,09 GB, mas el coste de activaciones segun el tamano de imagen y el numero de canales.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en GPU consumer, aunque el autor no especifica modelos concretos.
- Cabe en GPU consumer: si, por el tamano de parametros (no se indican modelos concretos).
- Opciones de despliegue: PyTorch con `safetensors` y `custom_code`; el pipeline es `image-feature-extraction`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican a este modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CHAMMI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMorph ViT-S/16 clean | 43,8 M | no disponible | 38,53 | MIT | Hugging Face (ai-arie) |
| MorphEm ViT-S | no disponible | no disponible | 48,76 | MIT | Hugging Face (CaicedoLab) |
| OpenMorph ViT-B/16 clean | no disponible (aprox. 4x compute) | no disponible | 43,3 | no disponible | Hugging Face (ai-arie) |

Segun el autor, para las mejores puntuaciones en tareas tipo CHAMMI conviene MorphEm; este modelo es preferible cuando se evalua en los benchmarks de CHAMMI-75 y se necesita un modelo que no haya visto sus imagenes de test, o como linea base limpia. La variante ViT-B/16 entrenada con los mismos datos (openmorph-vit-b-clean) obtiene 43,3 en CHAMMI con aproximadamente cuatro veces mas computo.

## Limitaciones y advertencias

- En HPAv23 el modelo queda unos 3 puntos de AP por debajo de MorphEm y en CHAMMI unos 10 puntos por debajo (subconjuntos WTC y HPA); el solapamiento train/benchmark no explica la brecha de CHAMMI y el autor no ha identificado su causa.
- Una de las cuatro semillas de entrenamiento colapso en la epoca 37 (bf16, learning rate 5,5e-4) y fue reemplazada; las tres semillas completadas muestran una dispersion de 38,53, 37,14 y 37,00 en CHAMMI.
- La licencia del modelo es MIT, pero las imagenes de entrenamiento conservan sus propias licencias, lo que puede afectar al uso comercial de modelos derivados.
- El modelo no tiene capacidades linguisticas ni de generacion; su unico uso es la extraccion de caracteristicas de imagenes de microscopia.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni cuantizacion.
- El modelo tiene solo 2 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-arie/openmorph-vit-s-clean
- MorphEm (CaicedoLab): https://huggingface.co/CaicedoLab/MorphEm
- Variante ViT-B/16 clean: https://huggingface.co/ai-arie/openmorph-vit-b-clean
- Coleccion OpenMorph: https://huggingface.co/collections/ai-arie/openmorph-6b1e9e16d7e04aa1162218c6
- Dataset de resultados y listas de claves: https://huggingface.co/datasets/ai-arie/openmorph-chammi75-clean-results
- Codigo de entrenamiento: https://github.com/ai-arie/openmorph
- Paper de referencia (Agrawal et al., CHAMMI-75, ICLR 2026): arXiv 2512.20833
