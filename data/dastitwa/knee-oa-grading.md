# Dastitwa/knee-oa-grading

## Resumen

Knee OA Grader es un modelo de clasificacion de imagenes medicas basado en ConvNeXt-Tiny, desarrollado por Dastitwa como proyecto academico, que estima la gravedad de la artrosis de rodilla (osteoartritis, OA) a partir de una radiografia en proyeccion anteroposterior de una articulacion. El modelo reimplementa el enfoque de Belton et al. (2025) y lo mejora mediante un entrenamiento supervisado sobre 5.778 radiografias de rodilla etiquetadas del dataset OAI (Osteoarthritis Initiative).

Su salida no es una clase unica, sino cuatro probabilidades ordinales P(KL > 0), P(KL > 1), P(KL > 2) y P(KL > 3), a partir de las cuales se derivan un grado Kellgren-Lawrence (KL) discreto de 0 a 4 y una puntuacion continua de gravedad de 0 a 4. Ademas, el fichero ONNX incluye internamente el promedio con la imagen espejo y el calculo del mapa de calor Grad-CAM, de modo que puede ejecutarse sin PyTorch.

El modelo es relevante porque demuestra que una red compacta (ConvNeXt-Tiny, ~28 M de parametros) entrenada con etiquetas ordinales puede alcanzar un AUC de 0,954 para OA (KL >= 2) en el conjunto de test de OAI, superando claramente al metodo de referencia del paper (AUC 0,810). No obstante, se trata de un prototipo de investigacion no validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN con bloques ConvNeXt, preentrenada en ImageNet y fine-tuned) |
| Parametros totales | no disponible (ConvNeXt-Tiny estandar, del orden de 28 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; no hay salida textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20), fichero `knee_oa.onnx` de 112 MB |

## Arquitectura y entrenamiento

La red es una ConvNeXt-Tiny preentrenada en ImageNet y ajustada (fine-tuning) sobre 5.778 recortes de rodilla etiquetados del dataset OAI (Chen, 2018, CC BY 4.0). La tarea se formula como regresion ordinal: en lugar de una softmax de 5 clases, el modelo produce 4 logits que, tras aplicar sigmoide, dan las probabilidades P(KL > 0), P(KL > 1), P(KL > 2) y P(KL > 3). El grado KL se obtiene contando cuantas de esas probabilidades superan 0,5, y la puntuacion de gravedad continua es su suma (rango 0 a 4).

El fichero ONNX exportado incorpora dos operaciones adicionales dentro del grafo: el promedio de la imagen de entrada con su version espejo (data augmentation en inferencia) y el calculo del mapa de calor Grad-CAM, que se devuelve como segunda salida. El preprocesado exige recortar un cuadrado centrado alrededor de una articulacion de rodilla (0,85 x la altura en imagenes anchas), convertir a escala de grises de 8 bits y redimensionar a 224 x 224 con normalizacion ImageNet (media 0,485/0,456/0,406; desviacion 0,229/0,224/0,225). No se documentan tecnicas de RLHF/DPO (no aplican) ni detalles sobre el numero de epocas, learning rate o composicion exacta del dataset de entrenamiento.

## Capacidades

- Clasificacion ordinal de gravedad de artrosis de rodilla en 5 niveles (KL 0 a 4) a partir de una radiografia.
- Estimacion de una puntuacion continua de gravedad (0 a 4) sumando las probabilidades ordinales.
- Deteccion binaria de OA relevante (KL >= 2) mediante el umbral sobre las probabilidades.
- Generacion de mapa de calor Grad-CAM (1 x 224 x 224) que indica las regiones de la imagen que mas influyen en la prediccion.
- Inferencia autocontenida en ONNX: el promedio con imagen espejo y el Grad-CAM ya estan integrados en el grafo, sin necesidad de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Triage automatizado en estudios de imagen: el modelo puede priorizar radiografias de rodilla segun la probabilidad de OA (KL >= 2), ayudando a ordenar la cola de lectura radiologica en entornos de investigacion.
- Herramienta de investigacion epidemiologica: permite procesar grandes cohortes de radiografias OAI y estimar la distribucion de gravedad de OA de forma reproducible y a bajo coste computacional.
- Validacion de pipelines de preprocesado: al incluir el preprocesado y el Grad-CAM en el propio ONNX, sirve como referencia para comprobar que un pipeline de recorte, conversion a grises y normalizacion replica el entrenamiento.
- Educacion y formacion: el mapa de calor Grad-CAM permite ilustrar que zonas de la articulacion (espacio articular, osteofitos) influyen en la puntuacion, util como material docente.
- Prototipado de aplicaciones web de bajo coste: el modelo pesa 112 MB y se ejecuta en CPU, por lo que puede desplegarse en un servidor pequeno (la demo del autor tarda unos 2 segundos por imagen).
- Comparacion de metodos: sirve como baseline supervisado frente al enfoque no supervisado de Belton et al. (2025) en experimentos de grading continuo de OA.
- Calibracion por centro: mediante el script `src/calibrate.py` del repositorio, puede recalibrar los umbrales de grado con unas 150 radiografias etiquetadas de un hospital nuevo, mejorando el QWK de 0,679 a 0,824 en el conjunto de India.

## Benchmarks y rendimiento

| Conjunto de test | Rodillas | AUC OA (KL >= 2) | Spearman | QWK |
|---|---|---|---|---|
| OAI test (EE. UU.) | 1.656 | 0,954 | 0,866 | 0,871 [0,855; 0,884] |
| Hospital India (no usado en entrenamiento) | 1.299 | 0,933 | 0,803 | 0,679 |
| India con umbrales calibrados (150 imagenes) | 1.299 | 0,933 | 0,803 | 0,824 [0,806; 0,841] |

Los corchetes indican intervalos de confianza bootstrap del 95 %. El fichero ONNX produce los mismos grados que el modelo PyTorch en todas las imagenes de test de OAI e India. Como referencia, el metodo del paper (entrenado solo con 150 rodillas sanas) reporta AUC 0,810 y Spearman 0,580 en OAI test; el autor advierte que no es una comparacion equivalente porque este modelo usa unas 40 veces mas etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 112 MB y la entrada es de 1 x 3 x 224 x 224, por lo que cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gran memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, Node.js, C++), servidores de inferencia compatibles con ONNX; no se documentan pesos GGUF ni soporte nativo en vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM).
- Latencia y throughput estimados: aproximadamente 2 segundos por imagen en el servidor gratuito de la demo del autor (CPU); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knee OA Grader (este modelo) | ConvNeXt-Tiny (~28 M) | Imagen 224 x 224 | OAI test AUC 0,954; Spearman 0,866; QWK 0,871 | MIT | ONNX en Hugging Face |
| Metodo de Belton et al. (2025) | no disponible | Imagen de rodilla | OAI test AUC 0,810; Spearman 0,580 | no disponible | Paper (AIM 2025); codigo no indicado |
| Otros modelos de grading KL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada; la unica referencia cuantitativa es el metodo de Belton et al. (2025), que el propio autor senala como no equivalente por la diferencia en volumen de etiquetas.

## Limitaciones y advertencias

- Prototipo de investigacion, no dispositivo medico: no ha sido validado clinicamente y no debe usarse para diagnostico ni decisiones de tratamiento.
- Entrenado solo con radiografias OAI (EE. UU., mayoritariamente adultos mayores y unos pocos tipos de escaner); en un hospital nuevo es necesario recalibrar los umbrales de grado con unas 150 radiografias etiquetadas propias.
- El grado KL 1 ("dudoso") es dificil incluso para expertos; la mayoria de errores confunden KL 1 con KL 0 o KL 2.
- Espera una vista frontal de una sola articulacion de rodilla; no se han probado imagenes de pierna completa, vistas laterales, implantes ni rodillas infantiles.
- El mapa de calor Grad-CAM muestra que influyo en la puntuacion, no una localizacion validada de la enfermedad.
- El fichero distribuido usa los umbrales por defecto de 0,5; los umbrales calibrados para India no estan integrados en el modelo y deben generarse con `src/calibrate.py`.
- El preprocesado debe replicarse exactamente (recorte cuadrado, gris de 8 bits, redimensionado a 224 x 224, normalizacion ImageNet); una preparacion distinta degrada las predicciones.
- Licencia MIT: permite uso comercial, pero la advertencia de no dispositivo medico sigue aplicando.
- No se documentan sesgos por sexo, edad o etnia mas alla de la composicion del dataset OAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dastitwa/knee-oa-grading
- Repositorio de codigo, entrenamiento y resultados: https://github.com/Dasti-dev/knee-oa-grading
- Demo en vivo: https://dasti-dev.github.io/knee-oa-grading/
- Dataset OAI (Chen, 2018): https://doi.org/10.17632/56rmx5bjcr.1
- Dataset externo de India (Gornale y Patravali, 2020): https://doi.org/10.17632/t9ndx37v5h.1
- Paper de referencia: N. Belton et al., "An AI system for continuous knee osteoarthritis severity grading", Artificial Intelligence in Medicine, 2025 (sin enlace directo en la informacion disponible)
