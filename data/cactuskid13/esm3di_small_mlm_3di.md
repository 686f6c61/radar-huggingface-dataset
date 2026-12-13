# cactuskid13/ESM3di_Small_MLM_3di

## Resumen

ESM3di_Small_MLM_3di es un modelo publicado en Hugging Face por el usuario cactuskid13 bajo licencia MIT. Por su identificador y por el contenido mínimo de su model card, se trata de un modelo derivado del espacio de proteínas, concretamente orientado a la predicción enmascarada (masked language modeling, MLM) de tokens 3Di, que son los símbolos estructurales discretos utilizados por la familia ESM3 de EvolutionaryScale. El nombre sugiere una variante de tamano "Small" adaptada a la tarea de modelado de lenguaje sobre alfabeto 3Di en lugar de sobre secuencias de aminoácidos.

La informacion disponible es extremadamente escasa: el repositorio ocupa 1,6 GB, los pesos están en formato safetensors y la licencia declarada es MIT. No se han publicado resultados de benchmarks, ni detalles de arquitectura, ni datos sobre el corpus de entrenamiento, ni idiomas soportados. El pipeline no está declarado en la ficha de Hugging Face y el modelo acumula cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación temprano o un experimento personal sin validación comunitaria.

Su relevancia potencial radica en el interés creciente por los modelos de proteínas y por la representacion 3Di como puente entre secuencia y estructura tridimensional. No obstante, al carecer de documentacion tecnica verificable, debe tratarse como un modelo experimental que requiere validacion propia antes de cualquier uso en produccion o en investigación seria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer tipo ESM, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador del modelo y la referencia a "MLM_3di" apuntan a un transformer entrenado con objetivo de modelado de lenguaje enmascarado sobre el alfabeto 3Di, el vocabulario estructural discreto introducido en la familia ESM3. El sufijo "Small" sugiere una variante de parametros reducidos dentro de una posible familia de modelos del mismo autor, pero no se especifica el numero de capas, dimensiones ocultas ni cabezas de atencion.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset (por ejemplo, si proviene de PDB, AFDB u otras bases estructurales), ni si se aplicaron tecnicas de ajuste fino como RLHF, DPO o supervision con etiquetas estructurales. La ausencia de estos datos impide reproducir el entrenamiento o evaluar su calidad de forma independiente.

## Capacidades

- Modelado de lenguaje enmascarado sobre tokens 3Di: la tarea declarada en el nombre es predecir tokens estructurales enmascarados, lo que permite inferir representaciones locales de estructura proteica.
- Potencial uso como extractor de embeddings estructurales para proteinas, aunque no se documenta la dimension de las representaciones ni su calidad.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingue en el sentido de lenguaje natural; su dominio es el alfabeto estructural de proteinas.
- No consta modo de razonamiento (thinking), vision, audio ni otras capacidades multimodales.
- No se documentan capacidades de generacion de secuencia completa ni de plegamiento; el objetivo declarado es MLM, no generacion autorregresiva.

## Casos de uso

- Anotacion estructural asistida: dado un conjunto de tokens 3Di parcialmente enmascarados, el modelo puede rellenar posiciones desconocidas, lo que serviria como apoyo en pipelines de anotacion de estructuras proteicas experimentales. Es adecuado solo si se valida previamente su precision en el dominio concreto.
- Extraccion de representaciones para busqueda estructural: los embeddings intermedios podrian emplearse para agrupar proteinas por similitud estructural, aunque la falta de documentacion sobre la capa optima de extraccion obliga a un barrido experimental.
- Preentrenamiento auxiliar en proyectos de biologia computacional: el modelo puede servir como inicializacion para ajuste fino en tareas downstream de prediccion estructural, siempre que se disponga de recursos para validar la transferencia.
- Prototipado de investigacion en representaciones 3Di: util para equipos que exploran el uso del alfabeto estructural discreto como espacio intermedio entre secuencia y coordenadas 3D.
- Filtrado de candidatos en diseno de proteinas: como componente de scoring de plausibilidad estructural dentro de un pipeline mayor, combinado con otras herramientas de validacion como AlphaFold o ESMFold.
- Docencia y experimentacion: por su licencia MIT y su tamano moderado (1,6 GB en disco), es apto para entornos academicos donde se quiera ilustrar el funcionamiento de un MLM sobre alfabetos no linguisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 1,6 GB en safetensors, lo que sugiere que los pesos en precision de entrenamiento caben en GPUs de consumo, pero se desconoce el numero de parametros exacto.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible que funcione en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no verificado.
- Opciones de despliegue: al ser safetensors, requiere cargar los pesos con la libreria adecuada (transformers o esm) que corresponda a la arquitectura, que no esta documentada. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESM3di_Small_MLM_3di | no disponible | no disponible | MLM sobre 3Di | MIT | Hugging Face |
| ESM3 (EvolutionaryScale) | no disponible publicamente en detalle | no disponible | Generacion multimodal de proteinas | Licencia no comercial en versiones abiertas | Hugging Face / API |
| ESM2 (Meta) | 8M a 15B | 1024 tokens | MLM sobre aminoacidos | MIT | Hugging Face |
| ProstT5 (Rostlab) | ~1,2B | 512 tokens | Traduccion secuencia-3Di | MIT | Hugging Face |

La comparacion es aproximada: ESM3di_Small_MLM_3di carece de datos publicados que permitan una comparacion cuantitativa con ESM2, ESM3 o ProstT5. Se incluye la tabla solo como referencia de categoria y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican arquitectura, parametros, contexto ni datos de entrenamiento, lo que impide evaluar su calidad de forma rigurosa.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso comunitario ni de validacion independiente.
- Riesgo de alucinacion estructural: al ser un MLM, puede generar tokens 3Di plausibles pero incorrectos, sin que exista un mecanismo documentado de calibracion.
- Sesgos desconocidos: se desconoce la composicion del corpus de entrenamiento y, por tanto, el posible sesgo hacia determinados plegamientos, familias proteicas u organismos.
- Limitaciones de idioma: no aplica lenguaje natural; su dominio es el alfabeto 3Di, y no se documenta cobertura de aminoacidos estandar ni de residuos no canonicos.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- Caveat para produccion: no debe desplegarse en entornos productivos sin una evaluacion propia en el dominio objetivo y sin verificar la compatibilidad de la arquitectura con las librerias de inferencia.
- Fecha de creacion y actualizacion: el modelo fue creado en julio de 2026 y actualizado en octubre de 2026, segun los metadatos, lo que sugiere un artefacto reciente y posiblemente inestable.

## Enlaces

- Hugging Face: https://huggingface.co/cactuskid13/ESM3di_Small_MLM_3di
- Repositorio ESM3 de EvolutionaryScale: https://github.com/evolutionaryscale/esm
- Paper ESM3: https://www.science.org/doi/10.1126/science.ads0018
- Paper ESM2 (Meta): https://www.science.org/doi/10.1126/science.ade2574
- ProstT5 (Rostlab): https://huggingface.co/Rostlab/ProstT5
