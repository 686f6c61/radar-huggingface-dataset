# microsoft/Graphormer

## Resumen

Graphormer es un paquete de aprendizaje profundo desarrollado por Microsoft Research para el modelado de moleculas y sistemas moleculares. No es un modelo de lenguaje generativo, sino un transformer de grafos disenado especificamente para tareas de prediccion sobre estructuras moleculares, como el calculo de propiedades fisicoquimicas, la prediccion de distribuciones de equilibrio en sistemas moleculares y el diseno de moleculas para aplicaciones energeticas. El repositorio de Hugging Face actua como distribucion de checkpoints, no como un modelo unico con pesos canonicos.

La relevancia actual del repositorio radica en que aloja checkpoints vinculados a publicaciones recientes, en particular Distributional-Graphormer (prediccion de distribuciones de equilibrio molecular, publicado en Nature Machine Intelligence) y los checkpoints de prediccion de potencial redox para disenos de baterias de flujo organico acuoso (directorio orfb-design). Las versiones preentrenadas avanzadas no se distribuyen abiertamente: el autor indica que estan disponibles exclusivamente a traves de Azure Quantum Elements.

El repositorio ocupa aproximadamente 4,5 GB y se distribuye bajo licencia MIT. No se especifican en la informacion disponible la arquitectura exacta de cada checkpoint, el numero de parametros, la longitud de contexto ni los idiomas soportados, por lo que estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de grafos (Graphormer) para modelado molecular; variante Distributional-Graphormer para prediccion de distribuciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (opera sobre grafos moleculares, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; entrada en forma de grafos moleculares) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene directorios de checkpoints: Distributional-Graphormer y orfb-design) |

## Arquitectura y entrenamiento

Graphormer es un transformer adaptado a grafos que incorpora informacion estructural del grafo molecular mediante codificaciones de centralidad, distancia y camino mas corto entre nodos, lo que permite al mecanismo de atencion razonar sobre la topologia de la molecula. La variante Distributional-Graphormer extiende este enfoque para predecir distribuciones de equilibrio de sistemas moleculares en lugar de valores escalares unicos, segun la publicacion asociada en Nature Machine Intelligence.

Los detalles concretos de entrenamiento (numero de tokens o muestras, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor remite a un data summary card alojado en el propio repositorio (data_summary_card.md) para la descripcion de los datos. Los checkpoints del directorio orfb-design se generaron en el contexto de un cribado mixto computacional/experimental para negolitos de baterias de flujo redox organico acuoso, y se reutilizaron posteriormente en un trabajo de diseno molecular en bucle cerrado.

## Capacidades

- Prediccion de propiedades moleculares a partir de representaciones de grafo.
- Prediccion de distribuciones de equilibrio para sistemas moleculares (checkpoint Distributional-Graphormer).
- Prediccion de potencial redox en el contexto de diseno de electrolitos para baterias de flujo (checkpoint orfb-design).
- Modelado de estructuras moleculares como grafos, con codificacion de distancias y centralidad.
- No dispone de generacion de texto, razonamiento linguistico, codigo, vision ni matematicas en el sentido de un LLM.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta capacidad multilingue (no es un modelo linguistico).

## Casos de uso

- Descubrimiento de materiales: uso de los checkpoints para predecir propiedades de candidatos moleculares antes de sintesis, reduciendo el coste experimental en la busqueda de nuevos materiales.
- Descubrimiento de farmacos: modelado de relaciones estructura-propiedad sobre grafos moleculares para priorizar compuestos en etapas tempranas de cribado.
- Diseno de electrolitos para baterias: aplicacion del checkpoint orfb-design a la prediccion de potencial redox y a la seleccion de negolitos en baterias de flujo redox organico acuoso.
- Simulacion de distribuciones de equilibrio: uso de Distributional-Graphormer para estimar la distribucion de estados de un sistema molecular en lugar de un unico valor medio, util en estudios termodinamicos.
- Investigacion en ciencias moleculares: entrenamiento de modelos personalizados sobre grafos con el paquete Graphormer para tareas especificas del laboratorio.
- Integracion en pipelines de cribado virtual: uso de los checkpoints como componente de puntuacion en flujos automatizados de evaluacion de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del checkpoint concreto y del tamano del grafo de entrada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete Graphormer se distribuye como libreria de entrenamiento e inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no aplicables directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no es un modelo unico: contiene varios directorios de checkpoints con propositos distintos; es necesario seleccionar el adecuado para cada tarea.
- Las versiones preentrenadas avanzadas no son de acceso abierto: el autor las ofrece exclusivamente mediante Azure Quantum Elements, lo que limita su uso fuera de esa plataforma.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni genera texto.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento recogidas en el data summary card antes de un despliegue en produccion.
- Los resultados dependen de la calidad de la representacion del grafo molecular de entrada; no se documentan garantias de generalizacion fuera de los dominios de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Graphormer
- Directorio Distribution-Graphormer: https://huggingface.co/microsoft/Graphormer/tree/main/Distributional-Graphormer
- Directorio orfb-design: https://huggingface.co/microsoft/Graphormer/tree/main/orfb-design
- Data summary card: https://huggingface.co/microsoft/graphormer/blob/main/data_summary_card.md
- Web del proyecto: https://www.microsoft.com/en-us/research/project/graphormer/
- Paper Distributional-Graphormer (Nature Machine Intelligence): https://www.nature.com/articles/s42256-024-00837-3
- Paper de cribado redox (ACS Electrochemistry): https://doi.org/10.1021/acselectrochem.6c00233
- Paper Closed-Loop Molecular Design with Calibrated Deference: https://arxiv.org/abs/2606.02618
- Azure Quantum Elements: https://quantum.microsoft.com/en-us/our-story/quantum-elements-overview
