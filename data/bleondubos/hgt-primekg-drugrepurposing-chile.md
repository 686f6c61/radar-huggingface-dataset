# bleondubos/HGT-PrimeKG-DrugRepurposing-chile

## Resumen

HGT-PrimeKG-DrugRepurposing-chile es un modelo de grafos heterogeneos (HGT, Heterogeneous Graph Transformer) publicado en Hugging Face por el usuario bleondubos bajo licencia MIT. A diferencia de los modelos de lenguaje, no es un modelo generativo de texto: se trata de un checkpoint orientado a una tarea de reubicacion de farmacos (drug repurposing) sobre el grafo de conocimiento PrimeKG, con un enfasis geografico declarado en Chile segun el propio identificador del repositorio.

El repositorio tiene un tamano de 0,1 GB, lo que es coherente con pesos de un modelo de grafos de dimension moderada y no con un LLM. La model card es practicamente vacia: solo declara la licencia MIT y no incluye informacion sobre arquitectura concreta, hiperparametros, datos de entrenamiento, metricas ni instrucciones de uso.

Su relevancia es limitada y muy especifica: puede interesar a quienes trabajen en inferencia sobre grafos biomedicos con PrimeKG y en aplicaciones de reubicacion de farmacos en el contexto chileno, pero la ausencia total de documentacion y de resultados publicados hace imposible evaluar su calidad sin inspeccionar los artefactos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGT (Heterogeneous Graph Transformer) segun el tag del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo sobre grafo, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El unico dato arquitectonico fiable es el tag `HGT`, que corresponde a Heterogeneous Graph Transformer, una familia de modelos de atencion sobre grafos heterogeneos que opera con tipos de nodo y de arista diferenciados. El identificador del repositorio sugiere que el grafo subyacente es PrimeKG, un grafo de conocimiento biomedico con decenas de miles de nodos y millones de aristas que integra informacion de enfermedades, farmacos, genes, proteinas y fenotipos.

No hay informacion disponible sobre el numero de capas, dimensiones ocultas, cabezas de atencion, funcion de perdida, esquema de muestreo de vecinos, numero de epocas, datos especificos de Chile incorporados ni sobre si se aplico algun tipo de validacion o ajuste fino. Tampoco se documenta si el entrenamiento uso RLHF, DPO o cualquier otra tecnica de alineacion, algo que en cualquier caso no aplica a este tipo de modelo.

## Capacidades

- Inferencia sobre grafos heterogeneos biomedicos, presumiblemente para puntuar pares farmaco-enfermedad.
- Generacion de candidatos de reubicacion de farmacos a partir de representaciones aprendidas de nodos.
- Aprovechamiento de la estructura multi-relacional de PrimeKG (relaciones farmaco-enfermedad, gen-enfermedad, proteina-proteina, etc.).
- Enfoque geografico declarado en Chile, segun el nombre del repositorio; el alcance concreto no esta documentado.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Priorizacion de farmacos existentes para nuevas indicaciones: usar las puntuaciones del modelo sobre pares farmaco-enfermedad de PrimeKG como senal inicial para generar hipotesis que luego se validen en literatura o ensayos.
- Filtrado de candidatos en pipelines de descubrimiento: integrar el modelo como etapa de ranking dentro de un flujo mas amplio que combine evidencia textual y estructural.
- Analisis de reposicionamiento con foco en Chile: si el checkpoint incorpora datos locales, emplearlo para explorar indicaciones relevantes para el perfil epidemiologico chileno, siempre con validacion externa.
- Investigacion academica sobre HGT: reutilizar los pesos como linea base para experimentos de comparacion con otras arquitecturas de grafos (R-GCN, GAT, HGT variantes).
- Enriquecimiento de bases de conocimiento: proyectar embeddings de nodos para tareas de link prediction sobre el grafo PrimeKG.
- Docencia y prototipado: dado su tamano reducido (0,1 GB), sirve para demostrar flujos de trabajo con grafos de conocimiento biomedicos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con un repositorio de 0,1 GB, la inferencia probablemente cabe en GPU de consumo, pero no hay confirmacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: plausible por el tamano, sin datos que lo confirmen.
- Opciones de despliegue: no documentadas; al ser un modelo de grafos, requeriria PyTorch Geometric o DGL y un pipeline propio de construccion del grafo, no vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|---|
| HGT-PrimeKG-DrugRepurposing-chile | HGT sobre PrimeKG | no disponible | no aplica | MIT | practicamente nula |
| TexasDrugRepurposing (variantes HGT sobre PrimeKG) | HGT sobre PrimeKG | no disponible | no aplica | variable | variable |
| Modelos GNN genericos sobre PrimeKG (R-GCN, GAT) | GNN | no disponible | no aplica | variable | variable |

No hay datos publicados que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: sin descripcion de arquitectura, datos, metricas ni instrucciones de uso.
- Cero descargas y cero likes en el momento de la consulta, lo que impide cualquier validacion por parte de la comunidad.
- Riesgo alto de sesgo en los datos subyacentes de PrimeKG y, en su caso, en los datos especificos de Chile, cuyo origen no se documenta.
- Riesgo de sobreajuste o de resultados no reproducibles al no publicarse hiperparametros ni semillas.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto ni para tareas conversacionales.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre procedencia de datos puede generar obligaciones adicionales no declaradas.
- Cualquier resultado de reubicacion de farmacos debe tratarse como hipotesis de investigacion y no como recomendacion clinica.

## Enlaces

- Hugging Face: https://huggingface.co/bleondubos/HGT-PrimeKG-DrugRepurposing-chile
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
