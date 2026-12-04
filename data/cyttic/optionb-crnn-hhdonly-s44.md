# cyttic/optionb-crnn-hhdonly-s44

## Resumen

optionb-crnn-hhdonly-s44 es un modelo de reconocimiento optico de caracteres (OCR) de lineas de texto manuscrito, desarrollado por el autor cyttic y publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. No es un modelo de lenguaje generativo, sino un modelo discriminativo entrenado especificamente para transcribir imagenes de lineas manuscritas a texto.

El modelo fue entrenado desde cero sobre el conjunto de datos HHD con el particionado Option-B (referencia `cyttic/hhd-optionb-split`), en la ejecucion identificada como `crnn_hhdonly_s44` con semilla 44. El entrenamiento se realizo en dos fases: una primera con el 80 por ciento de los escritores del conjunto de entrenamiento, seleccionando la mejor epoca (26) sobre el 20 por ciento restante, y una segunda fase de 26 epocas sobre la totalidad de las 4821 lineas de entrenamiento.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para tareas de reconocimiento de escritura manuscrita en el marco del benchmark HHD, con metricas publicadas (CER 0.0755 y WER 0.3233 sobre 955 lineas de test en decodificacion greedy) y artefactos completos (pesos, resultados, predicciones de test y registros de entrenamiento). Con 5.329.926 parametros, es un modelo ligero orientado a inferencia en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa imagenes de lineas, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para OCR de lineas: una pila de cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de entrada, seguida de una BiLSTM de tres capas que modela la secuencia de caracteristicas en el eje horizontal, y una capa de salida con funcion de perdida CTC que permite alinear secuencias sin segmentacion previa a nivel de caracter. Es el diseno habitual de PyLaia para reconocimiento de texto manuscrito.

El entrenamiento se realizo desde cero sobre el conjunto HHD con el particionado Option-B. La fase 1 utilizo el 80 por ciento de los escritores del conjunto de entrenamiento y selecciono la mejor epoca (26) evaluando sobre el 20 por ciento restante de escritores; la fase 2 continuo durante 26 epocas sobre las 4821 lineas de entrenamiento completas. La evaluacion en test se realizo con decodificacion greedy y entrada con estiramiento de contraste (contrast-stretched input). No se dispone de informacion sobre el numero total de tokens, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas completas (transcripcion linea a imagen).
- Modelado de secuencia con CTC, lo que permite transcribir sin segmentacion previa de caracteres.
- Extraccion de caracteristicas visuales mediante bloques convolucionales y modelado contextual bidireccional con BiLSTM.
- Inferencia ligera: con 5,3 millones de parametros, el modelo es adecuado para CPU y GPUs de gama baja.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifica el idioma del corpus HHD en la informacion proporcionada).
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de archivos manuscritos: el modelo transcribe lineas de texto manuscrito procedentes de escaneos, adecuado para proyectos de preservacion documental donde se dispone de imagenes de lineas segmentadas.
- Reconocimiento de formularios y documentos historicos: al estar entrenado sobre el corpus HHD, puede emplearse como referencia en pipelines de OCR para documentos con escritura manuscrita, integrado tras un modulo de deteccion y segmentacion de lineas.
- Benchmark y evaluacion de pipelines OCR: sus metricas publicadas (CER 0.0755, WER 0.3233) permiten usarlo como linea base reproducible al comparar nuevos modelos sobre el mismo particionado Option-B.
- Investigacion en reconocimiento de escritura: sirve como punto de partida para experimentos de aumento de datos, cambio de arquitectura o ajuste fino sobre otros corpus manuscritos.
- Despliegue en entornos con recursos limitados: su tamano reducido (5,3 M de parametros) permite ejecutarlo en CPU o en GPUs de consumo para tareas de transcripcion por lotes.
- Prototipado rapido de sistemas de lectura de lineas: al incluir pesos en safetensors y predicciones de test, facilita la validacion de integraciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (Character Error Rate) | 0.0755 | Test HHD Option-B, 955 lineas, greedy, contrast-stretched |
| WER (Word Error Rate) | 0.3233 | Test HHD Option-B, 955 lineas, greedy, contrast-stretched |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; con 5,3 millones de parametros el modelo cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales y en la mayoria de iGPUs.
- Opciones de despliegue: el formato safetensors requiere cargar los pesos con PyTorch; no se dispone de versiones GGUF ni de integracion directa con llama.cpp u Ollama. Para servir el modelo es necesario implementar un wrapper de inferencia propio (por ejemplo, con FastAPI o TorchServe).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos CRNN comparables sobre el mismo benchmark, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza reconocimiento de lineas manuscritas; no es un modelo de lenguaje ni un OCR de documentos completos.
- Dependencia del corpus HHD: su rendimiento fuera de la distribucion de entrenamiento (otros idiomas, estilos de escritura o tipos de documento) no esta documentado y podria degradarse notablemente.
- El WER de 0.3233 indica que aproximadamente uno de cada tres palabras del test contiene algun error, lo que limita su uso en produccion sin revision humana.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres propias de los modelos CTC; no aplica el concepto de alucinacion generativa.
- Sesgos conocidos: no disponibles; al entrenarse sobre un corpus concreto, puede heredar sesgos de los escritores y estilos presentes en HHD.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, conviene verificar las condiciones del corpus HHD subyacente.
- No se especifican los idiomas soportados, lo que impide garantizar su validez para textos en castellano u otras lenguas sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad sobre su comportamiento en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s44
- Particionado de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
