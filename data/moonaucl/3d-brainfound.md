# Moonaucl/3D-BrainFound

## Resumen

3D-BrainFound es un codificador de representaciones para resonancia magnetica estructural cerebral en tres dimensiones, desarrollado por el usuario Moonaucl y publicado en Hugging Face. Se trata de un ViT3D de tamano medio (105,9 millones de parametros en el codificador, dimension de embedding 720, profundidad 16 y 10 cabezas de atencion) preentrenado con el metodo de auto-supervision DINOv2 sobre volumenes de 160 x 160 x 160 vóxeles con parches de 8 x 8 x 8. El modelo no genera texto ni responde a instrucciones: es un extractor de caracteristicas (features) para imagenes medicas volumetricas.

El problema que aborda es la escasez de codificadores 3D preentrenados de proposito general para neuroimagen estructural. Al ofrecer representaciones globales y a nivel de parche, 3D-BrainFound esta pensado para transferencia de aprendizaje y linear probing en tareas de clasificacion de enfermedades, regresion y segmentacion anatomica, reduciendo la necesidad de entrenar desde cero con datasets etiquetados limitados. El preentrenamiento se realizo sobre datos derivados de FOMO300K y MR-RATE, con nuevas particiones de MR-RATE que excluyen por defecto a los pacientes del conjunto de test oficial.

La relevancia actual del modelo es, sin embargo, limitada y condicionada: el repositorio registra cero descargas y cero likes, la licencia no esta disponible y la redistribucion publica de los pesos esta pendiente de confirmacion segun la propia model card. Ademas, el autor advierte de que la separacion historica a nivel de paciente y la reconstruccion exacta de la poblacion de entrenamiento no estan verificadas, lo que limita su uso en investigacion reproducible sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT3D Medium (Vision Transformer 3D), preentrenamiento DINOv2, red exportada: codificador EMA teacher |
| Parametros totales | 105.924.720 (solo codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de referencia 160 x 160 x 160 vóxeles |
| Tipos de cuantizacion | no disponible (verificada inferencia en FP32 y BF16 en GPU) |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | no disponible; sujeta a requisitos institucionales, de software upstream y de los datasets originales |
| Formato de pesos | no disponible (checkpoints con 373 tensores de estado; checksums SHA-256 en `metadata/`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer tridimensional con parches de 8 x 8 x 8 sobre volumenes de entrada de un unico canal (MRI estructural). La configuracion incluye dimension de embedding de 720, 16 capas de transformer y 10 cabezas de atencion, con un total de 105.924.720 parametros en el codificador. El preentrenamiento sigue el paradigma DINOv2 (auto-supervision sin etiquetas) y la red exportada es el codificador del profesor EMA (exponential moving average), no el estudiante. Se han preparado dos checkpoints: el mejor checkpoint de validacion SSL (epoca 73, 109.500 pasos de optimizacion) y el checkpoint final (epoca 100, 150.000 pasos). Ambos contienen 373 tensores de estado y el autor afirma haber verificado la carga estricta y la igualdad exacta de tensores frente a los codificadores EMA de origen.

Los datos de entrenamiento proceden de MRI cerebral estructural derivado de FOMO300K y MR-RATE. Las nuevas particiones de MR-RATE usan el mapeo oficial paciente-estudio y excluyen por defecto a los pacientes del test oficial. El autor reconoce explicitamente que la separacion historica a nivel de paciente y la reconstruccion exacta de la poblacion de entrenamiento "permanecen sin verificar". El entorno de referencia verificado fue Linux ARM64, Python 3.11.7, PyTorch 2.5.1, runtime CUDA 12.4 y GPUs NVIDIA GH200, con entrenamiento DINOv2 verificado en una y dos GPUs. No se especifica el numero total de tokens ni la composicion detallada del dataset mas alla de las fuentes citadas.

## Capacidades

- Extraccion de caracteristicas globales (embedding de imagen completa) y a nivel de parche (representaciones locales) de volumenes de MRI cerebral.
- Transferencia de aprendizaje y linear probing sobre representaciones congeladas.
- Ajuste fino completo del codificador para tareas downstream.
- Clasificacion de enfermedades a partir de MRI estructural (verificado funcionalmente con datos de NACC).
- Regresion sobre variables clinicas o continuas derivadas de imagen.
- Segmentacion anatomica (verificada funcionalmente como tarea downstream).
- Entrada volumetrica dinamica: admite resoluciones distintas a la de referencia, segun las pruebas funcionales del autor.
- Inferencia en FP32 y BF16 en GPU.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por su naturaleza de modelo de vision.

## Casos de uso

- Investigacion en aprendizaje de representaciones de neuroimagen: usar el codificador congelado para extraer embeddings de cohortes de MRI y entrenar clasificadores lineales ligeros, aprovechando que el modelo ya ha aprendido representaciones estructurales sin etiquetas.
- Clasificacion de enfermedades neurodegenerativas en estudios de investigacion: ajustar una cabeza de clasificacion sobre los embeddings globales para distinguir grupos diagnosticos, con la advertencia de que no sustituye a un dispositivo medico validado.
- Regresion de variables clinicas (edad cerebral, puntuaciones cognitivas): emplear las representaciones de parche y globales como entrada a modelos de regresion, util en estudios longitudinales.
- Segmentacion anatomica asistida: inicializar un decodificador de segmentacion sobre el codificador preentrenado para reducir el volumen de datos etiquetados necesario.
- Preprocesamiento y control de calidad de pipelines de neuroimagen: extraer features de parche para detectar artefactos o anomalias en volumenes antes de analisis posteriores.
- Transferencia a modalidades o protocolos cercanos: reutilizar el codificador como punto de partida en datasets de distintos escaneres, dado que el autor reconoce variabilidad por fabricante y protocolo y recomienda evaluacion independiente.
- Reproduccion de experimentos de preentrenamiento DINOv2 en 3D: el codigo y la configuracion permiten reproducir el entrenamiento en una o dos GPUs, util para grupos que estudian metodos de auto-supervision volumetrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe verificaciones funcionales (equivalencia con el codificador de origen, inferencia FP32/BF16, resoluciones dinamicas, ajuste fino, clasificacion/regresion/segmentacion, preprocesamiento de MRI crudo, entrenamiento DINOv2 en una y dos GPUs, guardado y reanudacion de checkpoints, generacion de particiones MR-RATE agrupadas por paciente y clasificacion real con NACC), sin metricas cuantitativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 105,9 millones de parametros; en FP32 ocupa aproximadamente 0,42 GB solo en pesos, y en BF16 unos 0,21 GB. El consumo real dependera del tamano del volumen de entrada y del batch, no especificado por el autor.
- GPU recomendadas: el entorno de referencia verificado usa NVIDIA GH200. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: muy probablemente si, dado el reducido numero de parametros, pero no hay verificacion publicada en tarjetas consumer.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision). La verificacion se realizo con PyTorch 2.5.1 y CUDA 12.4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros codificadores 3D de neuroimagen (por ejemplo, variantes de ViT3D preentrenadas con DINOv2 o modelos tipo BrainFound), ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El rendimiento puede variar segun fabricante de escaner, protocolo de adquisicion de MRI, demografia, edad, prevalencia de enfermedad y preprocesamiento; el autor exige evaluacion independiente de sesgos poblacionales.
- La separacion historica a nivel de paciente y la reconstruccion exacta de la poblacion de entrenamiento no estan verificadas, lo que compromete la reproducibilidad cientifica.
- La redistribucion publica de los pesos esta pendiente de confirmacion; la licencia no esta disponible y el uso esta sujeto a requisitos institucionales, de software upstream y de los datasets originales (FOMO300K, MR-RATE), que no se redistribuyen.
- Uso fuera de alcance: no esta destinado a diagnostico clinico autonomo, decisiones de tratamiento, triaje de pacientes ni despliegue como dispositivo medico validado.
- Las pruebas funcionales establecen comportamiento de software, no eficacia clinica ni superioridad del modelo.
- No se han verificado la reconstruccion historica exacta del entrenamiento, el entrenamiento distribuido a mayor escala ni la evaluacion cientifica downstream sobre el dataset completo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de representaciones erroneas o poco calibradas en dominios alejados de los datos de entrenamiento.
- Repositorio sin descargas ni likes y con licencia indefinida: no es una opcion estable para produccion sin aclaracion previa del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Moonaucl/3D-BrainFound
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
