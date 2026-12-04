# aimagelab/JAMES-Gemma-3-4b-it

## Resumen

JAMES-Gemma-3-4b-it es un artefacto de interpretabilidad y deteccion de alucinaciones construido sobre el modelo vision-lenguaje google/gemma-3-4b-it. Lo desarrolla el grupo aimagelab y combina dos componentes: J-List, una lente jacobiana (Jacobian lens) que proyecta los estados visuales de cada capa del decodificador al espacio de la capa final, y JAMES, un clasificador de alucinaciones que opera sobre las menciones de objetos CHAIR en las descripciones de imagenes generadas por el modelo base.

El modelo no es un generador de texto autonomo ni un fine-tuning conversacional: es una herramienta de analisis que permite detectar cuando el modelo base describe objetos que no estan presentes en la imagen. Resuelve un problema concreto en la evaluacion de sistemas multimodales, donde las alucinaciones de objetos son frecuentes y dificiles de medir de forma automatica.

Su relevancia actual radica en que expone de forma explicita el mecanismo interno (estados residuales y evidencia jacobiana por capa) que sustenta la decision del clasificador, lo que facilita auditar el comportamiento del modelo base. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Gemma, con la revision del modelo base fijada en el commit 093f9f388b31de276ce2de164bdc2081324b9767.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (J-List) + clasificador sobre estados residuales (JAMES), sobre el VLM google/gemma-3-4b-it |
| Parametros totales | no disponible (el repo contiene dos ficheros safetensors: jlist.safetensors y james.safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp16) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (jlist.safetensors, james.safetensors) |

Detalle de los componentes segun la model card:

| Componente | Contenido | Dimensiones |
|---|---|---|
| J-List | 33 matrices, una por capa del decodificador (0..32) | 2560x2560, fp16 |
| JAMES | Clasificador de 265 features: PCA-93 del estado residual en el indice de hidden state 21 + evidencia J-List en 34 capas | 265 features de entrada |

## Arquitectura y entrenamiento

J-List es una lente jacobiana aplicada a los tokens visuales de gemma-3-4b-it. Para cada una de las 33 capas del decodificador (0 a 32) se almacena una matriz de 2560x2560 en fp16 que transforma un estado visual de esa capa al espacio de la capa final, donde la matriz de desanidamiento W_U lo interpreta como una distribucion de tokens. Esto permite leer, capa a capa, que tokens "ve" el modelo a partir de una representacion visual concreta.

JAMES es un clasificador de alucinaciones entrenado sobre las menciones de objetos CHAIR que aparecen en las descripciones de imagenes del modelo. Toma 265 features: las 93 primeras componentes principales (PCA-93) del estado residual en el indice de hidden state 21, mas la evidencia aportada por J-List en 34 capas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica principal es el uso combinado de una sonda lineal sobre estados residuales y de evidencia jacobiana multi-capa para detectar alucinaciones de objetos, en lugar de depender unicamente de la salida textual del modelo.

## Capacidades

- Deteccion de alucinaciones de objetos: clasifica las menciones de objetos en descripciones de imagenes generadas por gemma-3-4b-it y senala las que probablemente no corresponden a la imagen.
- Interpretabilidad por capas: J-List permite inspeccionar la distribucion de tokens inducida por estados visuales en cada una de las 33 capas del decodificador.
- Analisis de estados residuales: JAMES explota el hidden state en el indice 21 como feature predictiva.
- Integracion con el VLM base: se ejecuta mediante JamesPipeline.from_pretrained sobre google/gemma-3-4b-it.
- Vision: hereda la capacidad de procesamiento de imagenes del modelo base, ya que opera sobre sus estados visuales.
- Generacion de texto: no es una capacidad propia del artefacto; la generacion la realiza el modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Auditoria de alucinaciones en descripciones de imagenes: ejecutar JamesPipeline sobre un lote de imagenes y obtener, para cada mencion de objeto CHAIR, una puntuacion de alucinacion; util para medir la fiabilidad de gemma-3-4b-it en tareas de captioning.
- Evaluacion de sistemas de accesibilidad visual: en pipelines que generan descripciones automaticas para personas con discapacidad visual, JAMES permite filtrar o marcar objetos descritos que no aparecen en la imagen, reduciendo informacion enganosa.
- Investigacion en interpretabilidad mecanicista: J-List permite estudiar como se codifican los conceptos visuales a lo largo de las 33 capas del decodificador y comparar la evidencia por capa con la decision del clasificador.
- Control de calidad en datasets sinteticos: al generar pares imagen-texto con gemma-3-4b-it, el clasificador puede usarse para descartar muestras con objetos alucinados antes de incorporarlas a un corpus de entrenamiento.
- Analisis de fallos en produccion: integrar el clasificador como paso de verificacion posterior a la generacion de descripciones en un servicio de moderacion o catalogacion de imagenes, registrando la evidencia por capa para depuracion.
- Docencia y divulgacion: el par J-List + JAMES sirve como ejemplo practico de sonda lineal y lente jacobiana sobre un VLM de 4B, adecuado para talleres de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,4 GB (dos ficheros safetensors en fp16), pero la ejecucion requiere cargar ademas el modelo base gemma-3-4b-it, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la implementacion del pipeline.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria james (JamesPipeline.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de alucinaciones ni de interpretabilidad sobre gemma-3-4b-it, ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El artefacto no es un generador autonomo: requiere el modelo base google/gemma-3-4b-it en la revision 093f9f388b31de276ce2de164bdc2081324b9767; cambios en esa revision pueden invalidar la lente y el clasificador.
- El clasificador JAMES esta entrenado especificamente sobre menciones de objetos CHAIR en descripciones de imagenes; su validez fuera de ese dominio (otros idiomas, otras tareas, otros formatos de caption) no esta documentada.
- No se documentan sesgos conocidos, tasas de falsos positivos ni curvas de calibracion del clasificador.
- Riesgo de alucinacion del modelo base: el propio artefacto existe porque gemma-3-4b-it puede describir objetos ausentes; la deteccion es probabilistica y no garantiza la ausencia de errores.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma; debe revisarse antes de integrar el artefacto en productos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa de su comportamiento en produccion.
- No se publican benchmarks que permitan estimar la precision del clasificador; cualquier uso en produccion deberia acompanarse de una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimagelab/JAMES-Gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Revision del modelo base: 093f9f388b31de276ce2de164bdc2081324b9767
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
