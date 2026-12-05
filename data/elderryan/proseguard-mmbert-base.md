# ElderRyan/ProseGuard-mmBERT-base

## Resumen

ProseGuard-mmBERT-base es un detector multilingue de texto generado por IA y un modelo de atribucion de autoria mixta a nivel de token. Lo desarrolla ElderRyan como fine-tuning del encoder preentrenado jhu-clsp/mmBERT-base (Marone et al., 2025, Johns Hopkins University CLSP). Resuelve un problema concreto: distinguir prosa humana de prosa asistida o generada por IA en articulos largos, incluyendo el caso dificil de inserciones cortas de IA dentro de textos mayoritariamente humanos, que los promedios a nivel de documento suelen diluir.

El modelo parte de un encoder ModernBERT multilingue de 309 millones de parametros con atencion bidireccional alterna local/global, RoPE y un vocabulario de 256.000 tokens, con una ventana de 8.192 tokens. Sobre esa base anade tres cabezas: una clasificacion ternaria a nivel de documento (humano, asistido por IA, nativo de IA) con prediccion continua de intensidad de edicion, una atribucion token a token con ventana deslizante de 64 tokens, y un objetivo de entrenamiento orientado a baja tasa de falsos positivos.

Su relevancia actual es doble: por un lado, cubre deteccion de generadores de 2026 con resultados altos en un split propio (0,996 ROC-AUC y 96,4% TPR@1%FPR en OOD-2026 Modern), aunque con intervalos de confianza amplios por el tamano muestral; por otro, se distribuye en dos formatos practicos, pesos PyTorch FP32 y un grafo ONNX INT8 de 295,9 MB que corre en CPU sin runtime de PyTorch. La licencia MIT y el entrenamiento sobre datos comercialmente limpios facilitan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT/mmBERT) con atencion alterna local/global y RoPE, mas cabezas de clasificacion y atribucion |
| Parametros totales | 309.010.950 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenado/inferido con truncamiento a 2.048 en el ejemplo de la model card) |
| Tipos de cuantizacion | FP32 (pesos PyTorch) e INT8 dinamica (ONNX) |
| Idiomas soportados | en, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors (1,2 GB) y ONNX (onnx/model_int8.onnx, 295,9 MB) |

## Arquitectura y entrenamiento

La base es mmBERT-base, un encoder ModernBERT multilingue con 8.192 tokens de contexto via RoPE, atencion bidireccional alternando capas locales y globales, y vocabulario multilingue de 256.000 tokens. Sobre el encoder, ProseGuard anade tres extensiones. La primera es una cabeza ternaria a nivel de documento que concatena pooling por atencion, pooling de saliencia de IA y pooling medio para predecir P(Humano), P(Asistido por IA) y P(Nativo de IA), junto con una intensidad de edicion continua en [0, 1]. La segunda es una cabeza de atribucion token a token con ventana deslizante de 64 tokens y maximo de ventana, pensada para que inserciones breves de IA en articulos humanos largos no queden diluidas por el promedio documental. La tercera es un objetivo de entrenamiento de baja tasa de falsos positivos.

El entrenamiento usa exclusivamente datasets multilingues con licencias comercialmente limpias (MIT, Apache-2.0, CC-BY-SA), con splicing de parrafos SpanMix en linea, tecnicas de de-shortcutting sobre Markdown y puntuacion, y una penalizacion asimetrica de falsos positivos de 12x sobre prosa tecnica y academica humana minada como casos dificiles. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un clasificador, el paradigma es supervision con etiquetas, no alineamiento generativo.

## Capacidades

- Clasificacion ternaria a nivel de documento: humano, asistido por IA y nativo de IA, con probabilidades calibradas mediante un fichero calibration.json (temperatura y window_blend).
- Prediccion continua de intensidad de edicion en el rango [0, 1], util para graduar cuanto de un texto ha sido modificado.
- Atribucion de autoria a nivel de token: probabilidad de IA por token y maximo de ventana deslizante de 64 tokens para detectar inserciones cortas.
- Deteccion multilingue en ingles, chino, japones y otros idiomas cubiertos por el vocabulario de mmBERT.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, con latencia declarada de aproximadamente 247 ms por articulo en Apple M1 Max.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, segun los tags del repositorio.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su funcion es de verificador y profesor de destilacion dentro de la familia ProseGuard.

## Casos de uso

- Moderacion de contenido editorial: clasificar articulos enviados por colaboradores en humano, asistido o nativo de IA antes de publicacion, usando la cabeza ternaria y la intensidad de edicion para decidir si se requiere revision manual.
- Verificacion academica de integridad: detectar inserciones de IA en secciones concretas de trabajos largos gracias a la atribucion token a token y al maximo de ventana de 64 tokens, que evita que un parrafo generado quede enmascarado por el resto del documento.
- Triaje en plataformas de publicacion: puntuar automaticamente miles de envios diarios en CPU con el grafo ONNX INT8, sin coste de GPU, y derivar solo los casos con puntuacion intermedia a revision humana.
- Destilacion de un detector mas ligero: el modelo actua como profesor en la familia ProseGuard para entrenar variantes como ProseGuard-mmBERT-small, generando etiquetas y probabilidades token a token sobre grandes corpus.
- Analisis forense de autoria mixta: cuantificar que proporcion de un documento ha sido editada con asistencia de IA, con la intensidad de edicion como metrica continua para informes.
- Filtrado de datos de entrenamiento: descartar o etiquetar texto generado por IA en corpus recolectados de la web antes de usarlo para entrenar otros modelos, aprovechando el objetivo de baja tasa de falsos positivos para no eliminar prosa humana tecnica.
- Monitorizacion de integridad en soporte y documentacion: detectar respuestas generadas automaticamente en tickets o documentacion tecnica multilingue (ingles, chino, japones) donde se exige autoria humana verificada.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| OOD-2026 Modern (338 humanos vs 56 IA, generadores de 2026) | ROC-AUC (ONNX INT8) | 0,996 |
| OOD-2026 Modern | TPR@1%FPR (ONNX INT8) | 96,4% (IC 95%: 46-100%) |
| OOD-2026 Modern | Deteccion Claude Opus 5 | 10 de 12 pasajes |
| OOD-2026 Modern | Falsos positivos en PubMed no nativo (umbral 0,5) | 4,4% (8 de 183) |
| OOD-2026 Modern | Comparativa Oxidane/TMR | 50,0% TPR@1%FPR |
| OOD-2026 Modern | Comparativa e5-small-lora | 25,0% TPR@1%FPR |
| NLPCC-2025 chino (N=1.400, pesos PyTorch) | TPR@1%FPR | 90,3% (81,6% a 0,1% FPR) |
| C-ReD (N=1.400) | TPR@1%FPR | 97,5% |
| AnxForever light-polish (N=1.400) | TPR@1%FPR | 74,2% |
| RAID+MAGE ataques en ingles (N=1.400) | TPR@1%FPR | 50,7% |

El propio autor advierte que el intervalo de confianza del 96,4% es muy amplio porque el umbral del 1% descansa sobre unos tres pasajes humanos. En parafraseo adversarial en ingles, entradas del leaderboard RAID como GPTZero (92,9%) y Desklib v1.01 (76,5%) reportan cifras superiores, pero sobre un split distinto. Las APIs comerciales (GPTZero, Originality.ai, Pangram, ZeroGPT) no se han evaluado en este split.

## Requisitos de hardware

- Pesos PyTorch FP32: aproximadamente 1,2 GB en disco; en memoria, alrededor de 1,3-1,5 GB para inferencia en FP32.
- ONNX INT8: 295,9 MB en disco, ejecutable en CPU con ONNX Runtime sin GPU ni PyTorch. Latencia declarada de unos 247 ms por articulo en Apple M1 Max.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, 4060, 4090) e incluso en CPU de portatil para el grafo INT8.
- Despliegue: ONNX Runtime (CPUExecutionProvider), transformers con PyTorch, Text Embeddings Inference y endpoints compatibles segun los tags del repositorio. No se mencionan vLLM ni llama.cpp, que no aplican a un encoder de clasificacion.
- Throughput: no disponible de forma agregada; solo se documenta la latencia por articulo en M1 Max para el grafo INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TPR@1%FPR (OOD-2026 Modern) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseGuard-mmBERT-base | 309 M | 8.192 | 96,4% | MIT | Hugging Face, ONNX incluido |
| Oxidane/TMR | no disponible | no disponible | 50,0% | no disponible | Hugging Face |
| e5-small-lora | no disponible | no disponible | 25,0% | no disponible | Hugging Face |
| GPTZero (API comercial) | no disponible | no disponible | 92,9% (split RAID distinto) | propietaria | API de pago |

La comparativa directa solo existe para el split OOD-2026 Modern; las cifras de GPTZero y Desklib corresponden a otro split y no son directamente comparables. No se dispone de datos de parametros ni contexto de Oxidane/TMR y e5-small-lora en la informacion proporcionada.

## Limitaciones y advertencias

- El intervalo de confianza del TPR@1%FPR en OOD-2026 Modern es muy amplio (46-100%) por el reducido numero de pasajes humanos en el umbral del 1%; no debe interpretarse como una precision estable.
- Rendimiento modesto en ataques adversariales de parafraseo en ingles (50,7% TPR@1%FPR en RAID+MAGE): un texto generado por IA y reescrito deliberadamente puede pasar desapercibido.
- Tasa de falsos positivos del 4,4% en articulos de PubMed de autores no nativos al umbral 0,5, lo que supone un riesgo de acusacion erronea en contextos academicos y de ESL.
- El modelo es un clasificador, no un generador: no admite tool calling, agentes ni razonamiento multi-paso, y su salida debe calibrarse con calibration.json para que las probabilidades sean interpretables.
- Cobertura limitada a los idiomas del vocabulario de mmBERT; el autor solo documenta evaluacion solida en ingles y chino, con japones y otros idiomas sin benchmarks publicados en la informacion disponible.
- No se han comparado las APIs comerciales en el mismo split, por lo que las afirmaciones de superioridad frente a GPTZero u Originality.ai no estan respaldadas por una evaluacion comun.
- Aunque la licencia es MIT, la deteccion de IA tiene implicaciones legales y eticas (decisiones disciplinarias, rechazo de envios) que exigen revision humana y no deben automatizarse sin umbrales conservadores.
- El repositorio tiene solo 36 descargas y 0 likes en el momento de la ficha, lo que indica poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-base
- Model card principal de la familia ProseGuard: https://huggingface.co/ElderRyan/proseguard
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante ProseGuard-ML: https://huggingface.co/ElderRyan/ProseGuard-ML
- Variante ProseGuard-mmBERT-small: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-small
- Paper de mmBERT: arXiv:2509.06888 (Marone et al., 2025)
- DOI del modelo: 10.57967/hf/12152
