# Exchen/MBGen

## Resumen

MBGen es un modelo de generacion de moleculas *de novo* a partir de espectros de masas, presentado en el articulo "De Novo Molecular Generation from Mass Spectra via Many-Body Enhanced Diffusion" (AAAI 2026) y publicado en Hugging Face por el usuario Exchen. El repositorio contiene dos checkpoints de PyTorch Lightning: `mbgen_canopus.ckpt`, entrenado sobre el conjunto CANOPUS (NPLIB1), y `mbgen_msg.ckpt`, entrenado sobre MassSpecGym. Ambos incluyen parametros del modelo y estado de entrenamiento, lo que permite reanudar el entrenamiento o realizar inferencia directamente.

El modelo aborda un problema clasico de la quimica analitica y la metabolomica: la identificacion estructural de compuestos desconocidos a partir de su espectro de masas. Frente a los enfoques de recuperacion en bases de datos, MBGen propone una difusion aumentada por interacciones many-body para generar estructuras moleculares plausibles que no estan necesariamente presentes en ninguna biblioteca. Es relevante porque combina generacion generativa con una senal experimental (el espectro), un area con aplicaciones directas en descubrimiento de farmacos, metabolomica y control de calidad quimico.

El repositorio ocupa 2,9 GB y se distribuye bajo licencia Apache 2.0. No se proporcionan en la informacion disponible datos sobre arquitectura concreta, numero de parametros, contexto o idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (difusion aumentada por interacciones many-body, segun el titulo del articulo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

Segun la model card, MBGen se basa en un esquema de difusion aumentada por interacciones many-body ("Many-Body Enhanced Diffusion"), descrito en el articulo de AAAI 2026. El modelo se entrena para generar moleculas *de novo* condicionadas por un espectro de masas. No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, tipo de encoder del espectro ni el volumen total de tokens o ejemplos de entrenamiento.

Se publican dos variantes entrenadas sobre conjuntos de datos distintos: CANOPUS (NPLIB1) y MassSpecGym, ambos benchmarks habituales en la literatura de prediccion estructural desde espectros de masas. Los checkpoints incluyen tanto los parametros del modelo como el estado del entrenamiento (optimizador, scheduler, etc.), lo que sugiere que el autor espera que se usen para continuar el entrenamiento o para inferencia con el codigo del repositorio de GitHub. No se menciona en la informacion disponible si hubo RLHF, DPO ni ninguna otra etapa de alineacion.

## Capacidades

- Generacion *de novo* de estructuras moleculares condicionada por un espectro de masas.
- Inferencia sobre dos dominios de entrenamiento: CANOPUS (NPLIB1) y MassSpecGym.
- Reanudacion de entrenamiento gracias a que los checkpoints incluyen el estado completo de PyTorch Lightning.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documentan capacidades multilingues; el modelo opera sobre representaciones quimicas y espectros, no sobre lenguaje natural.
- No se documenta ningun modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Identificacion de metabolitos desconocidos en metabolomica: dado un espectro de masas experimental de un compuesto no anotado, MBGen genera estructuras candidatas que pueden priorizarse para sintesis o validacion con estandares.
- Descubrimiento de farmacos asistido por espectrometria: en cribados de bibliotecas quimicas, el modelo puede proponer estructuras compatibles con un espectro observado, reduciendo el espacio de busqueda frente a la recuperacion en bases de datos.
- Control de calidad y analisis de impurezas: en entornos industriales o farmaceuticos, un espectro de una impureza no registrada puede traducirse en candidatos estructurales para investigacion de causa raiz.
- Analisis forense y de drogas de diseno: para nuevas sustancias psicoactivas no presentes en bibliotecas, la generacion *de novo* permite obtener hipotesis estructurales que orienten el analisis posterior.
- Investigacion en ciencias medioambientales: identificacion de contaminantes emergentes a partir de espectros de masas de muestras de agua o suelo, donde muchas sustancias carecen de espectro de referencia.
- Benchmarking y desarrollo de metodos: los dos checkpoints (CANOPUS y MassSpecGym) sirven como linea base reproducible para comparar nuevos metodos de prediccion estructural en la comunidad de quimica computacional.
- Reentrenamiento y ajuste fino: al incluir el estado de entrenamiento de PyTorch Lightning, el modelo se puede reanudar o adaptar a conjuntos de espectros propietarios de un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,9 GB, lo que da una cota superior aproximada del espacio en disco necesario para los dos checkpoints, pero no se especifica el consumo de VRAM en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano de 2,9 GB para dos checkpoints sugiere que cada uno podria caber en GPUs de consumo con 8-16 GB de VRAM, pero es una estimacion no confirmada por el autor.
- Opciones de despliegue: el autor indica que la implementacion esta en https://github.com/biomed-AI/MBGen, por lo que el despliegue se realizaria a traves de ese codigo con PyTorch Lightning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de MBGen en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable con alternativas como MSNovelist, SIRIUS/CSI:FingerID o modelos de difusion para generacion molecular. La comparativa queda como no disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo generativo entrenado sobre conjuntos de espectros de masas concretos (CANOPUS y MassSpecGym), su cobertura estara limitada a la distribucion quimica de esos datasets.
- Riesgo de alucinacion estructural: al generar moleculas *de novo*, el modelo puede producir estructuras quimicamente validas pero incorrectas respecto al espectro real; se recomienda validacion experimental o con herramientas ortogonales.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto libre.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el autor no detalla restricciones adicionales sobre los datasets de entrenamiento (CANOPUS, MassSpecGym), que podrian tener sus propias condiciones.
- No se proporcionan pesos en formatos alternativos (safetensors, GGUF) ni versiones cuantizadas, lo que limita el despliegue en entornos sin PyTorch Lightning.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.
- No se incluyen instrucciones de uso, ejemplos de inferencia ni requisitos de dependencias en la model card; es necesario consultar el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Exchen/MBGen
- Repositorio de implementacion: https://github.com/biomed-AI/MBGen
- Articulo de referencia: "De Novo Molecular Generation from Mass Spectra via Many-Body Enhanced Diffusion" (AAAI 2026); no se proporciona URL directa en la informacion disponible.
