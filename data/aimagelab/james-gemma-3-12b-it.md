# aimagelab/JAMES-Gemma-3-12b-it

## Resumen

JAMES-Gemma-3-12b-it es un conjunto de artefactos de interpretabilidad y deteccion de alucinaciones desarrollado por el grupo AIMAGELAB (Universita degli Studi di Modena e Reggio Emilia) sobre el modelo base google/gemma-3-12b-it. No es un modelo generativo nuevo ni un fine-tuning conversacional: es un parche de pesos auxiliares que se acoplan al modelo de Google para analizar sus representaciones internas y predecir si una mencion de objeto en una descripcion de imagen es alucinada.

El paquete contiene dos componentes. Por un lado, J-List, una lente jacobiana compuesta por 47 matrices de 3840x3840 en fp16, una por cada capa del decodificador (0 a 46), que proyecta el estado de un token visual en la base de la capa final para leerlo con la matriz de desanclaje W_U como una distribucion de tokens. Por otro, JAMES, un clasificador de alucinaciones entrenado sobre las menciones de objetos del benchmark CHAIR que combina 498 caracteristicas: 256 componentes PCA del estado residual en el indice de hidden state 20 y la evidencia de J-List en las 48 capas.

Su relevancia es metodologica: ofrece una via para auditar el comportamiento de un VLM de 12 mil millones de parametros sin reentrenarlo, exponiendo evidencia interna sobre que tokens visuales contribuyen a cada mencion generada. El repositorio ocupa 1,4 GB y la libreria asociada se distribuye como `james`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con lentes jacobianas y clasificador auxiliar |
| Parametros totales | No disponible (el modelo base es de 12B; los artefactos JAMES anaden 47 matrices de 3840x3840 en fp16 y un clasificador de 498 caracteristicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos se publican en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (`jlist.safetensors`, `james.safetensors`) |

## Arquitectura y entrenamiento

El componente J-List es una lente jacobiana: para cada capa del decodificador de Gemma 3 12B se almacena una matriz de 3840x3840 en fp16 que aproxima la sensibilidad del estado final respecto al estado visual en esa capa. Al proyectar un estado visual intermedio a la base de la capa final, la matriz W_U del modelo lo interpreta como una distribucion sobre el vocabulario, lo que permite inspeccionar que tokens predice el modelo a partir de informacion visual en cada profundidad de la red. Se cubren las 47 capas (0 a 46) del decodificador.

El componente JAMES es un clasificador binario de alucinaciones que opera sobre las menciones de objetos de las descripciones de imagen generadas por el modelo. Su vector de entrada tiene 498 dimensiones: 256 componentes principales (PCA) del estado residual en el indice de hidden state 20, mas la evidencia derivada de J-List en las 48 capas. El entrenamiento se realiza sobre el benchmark CHAIR, que anota menciones de objetos correctas e incorrectas en descripciones de imagenes. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; el modelo base Gemma 3 12B-it si incorpora el ajuste por instrucciones de Google, pero los artefactos JAMES se entrenan de forma supervisada sobre representaciones internas. La revision del modelo base referenciada es `96b6f1eccf38110c56df3a15bffe176da04bfd80`.

## Capacidades

- Deteccion de alucinaciones en descripciones de imagenes: clasifica menciones de objetos como correctas o alucinadas combinando evidencia residual y evidencia de la lente jacobiana.
- Interpretabilidad de representaciones visuales: J-List permite leer, capa a capa, que distribucion de tokens induce un estado visual concreto.
- Analisis por capas: cobertura completa de las 47 capas del decodificador, lo que permite estudiar la evolucion de la evidencia visual a lo largo de la red.
- Integracion con el pipeline de Gemma 3 12B-it mediante la clase `JamesPipeline`, que recibe una imagen y devuelve la salida del analisis.
- Aplicable a tareas de auditoria de VLMs y a investigacion en mecanistica de la interpretabilidad.
- No incorpora generacion de texto propia, tool calling, agentes ni capacidades multimodales adicionales mas alla de las del modelo base sobre el que opera.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de alucinaciones en produccion: dado un VLM desplegado que describe imagenes, JAMES puede marcar menciones de objetos sospechosas antes de que la respuesta llegue al usuario, usando la evidencia interna en lugar de un segundo modelo juez.
- Investigacion en interpretabilidad mecanicista: J-List permite estudiar en que capa emerge la representacion de un objeto visual y como se transforma hasta la prediccion final, util para papers sobre el flujo de informacion en VLMs.
- Evaluacion de modelos base alternativos: la metodologia de lentes jacobianas y clasificadores sobre CHAIR puede replicarse sobre otras variantes de Gemma 3 para comparar su propension a alucinar.
- Control de calidad en pipelines de captioning: en un sistema que genera descripciones automaticas de imagenes para accesibilidad o catalogacion, el clasificador filtra menciones de objetos no presentes en la imagen antes de publicar.
- Analisis de sesgos visuales: al examinar que tokens visuales activan determinadas menciones, se pueden detectar correlaciones espurias entre regiones de la imagen y objetos nombrados.
- Docencia y formacion: el par de artefactos sirve como ejemplo practico de como instrumentar un transformer multimodal sin reentrenarlo, adecuado para cursos de interpretabilidad.
- Diagnostico de fallos en asistentes multimodales: cuando un asistente describe mal una imagen, la evidencia por capas de J-List ayuda a localizar si el fallo se origina en la codificacion visual o en la generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones numericas del clasificador JAMES sobre CHAIR u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 12B-it requiere aproximadamente 24 GB en fp16 y en torno a 8-10 GB en cuantizacion de 4 bits; los artefactos J-List anaden 47 matrices de 3840x3840 en fp16 (alrededor de 1,4 GB) y el clasificador JAMES es despreciable en comparacion.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX 6000 Ada para ejecutar el modelo base en fp16 sin cuantizar; RTX 4090 (24 GB) es suficiente para fp16 justo o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 16 GB como RTX 4080 o 4060 Ti; los artefactos JAMES en si caben en cualquier GPU con unos pocos GB libres.
- Opciones de despliegue: la model card solo documenta el uso mediante `JamesPipeline.from_pretrained` de la libreria `james`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estandar esas herramientas no aplican directamente al clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAMES-Gemma-3-12b-it | Artefactos sobre base de 12B | No disponible | Deteccion de alucinaciones e interpretabilidad | Gemma | Hugging Face |
| google/gemma-3-12b-it | 12B | No disponible | VLM generativo base | Gemma | Hugging Face |
| Otros clasificadores de alucinacion sobre CHAIR | No disponible | No disponible | Deteccion de alucinaciones | No disponible | No disponible |

No se dispone de informacion sobre alternativas comparables directas en la documentacion proporcionada; la comparativa se limita al modelo base sobre el que se construye.

## Limitaciones y advertencias

- El clasificador JAMES esta entrenado sobre las menciones de objetos del benchmark CHAIR, por lo que su comportamiento fuera de ese dominio de anotacion puede degradarse.
- La deteccion se limita a menciones de objetos en descripciones de imagen; no cubre otros tipos de alucinacion (atributos, relaciones, numeros, texto en imagen).
- Depende de una revision concreta del modelo base (`96b6f1eccf38110c56df3a15bffe176da04bfd80`); cambios en los pesos de Gemma 3 invalidan las lentes y el clasificador.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar representaciones de Gemma 3, puede reflejar los sesgos del modelo base.
- Riesgo de alucinacion del propio clasificador: no se han publicado curvas ROC, calibracion ni tasas de falsos positivos y negativos, por lo que no se puede cuantificar su fiabilidad.
- Idiomas soportados no especificados; la evaluacion sobre CHAIR es en ingles, lo que sugiere un sesgo hacia ese idioma.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- Requiere cargar el modelo base completo de 12B, con el coste de memoria y computo asociado, ademas de los artefactos auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/aimagelab/JAMES-Gemma-3-12b-it
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
