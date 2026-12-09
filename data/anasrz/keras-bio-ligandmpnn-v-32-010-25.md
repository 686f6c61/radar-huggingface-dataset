# anasrz/keras-bio-ligandmpnn-v-32-010-25

## Resumen

LigandMPNN es un modelo de diseño inverso de proteinas (inverse folding) capaz de generar secuencias de aminoacidos para un esqueleto proteico dado, incorporando contexto atomico de ligandos, iones metalicos y otras moleculas no proteicas. Este repositorio concreto, publicado por el usuario anasrz, es una conversion del modelo original `dauparas/LigandMPNN:ligandmpnn_v_32_010_25` a Keras 3 nativo con soporte multi-backend (TensorFlow, PyTorch y JAX), distribuido a traves de la libreria `keras-bio`.

El modelo resuelve el problema del rediseño de secuencias en entornos donde la proteina interactua con ligandos o metales, un escenario habitual en diseno de farmacos, ingenieria de enzimas y metaloproteinas. Frente a versiones anteriores como ProteinMPNN, LigandMPNN anade un grafo de contexto atomico que permite condicionar la generacion de secuencias a la presencia y geometria de atomos no proteicos, mejorando la coherencia del sitio activo.

La relevancia de esta ficha radica en que se trata de una conversion de pesos a un framework de deep learning generalista y portable, lo que facilita su integracion en pipelines existentes de Keras 3 sin depender del stack original de PyTorch. No obstante, el repositorio no incluye informacion sobre arquitectura detallada, datos de entrenamiento ni benchmarks, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de inverse folding con contexto atomico (arquitectura exacta no disponible; basada en el linaje LigandMPNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (distribuido via `keras-bio` / Keras 3 hub; el tamano del repo es 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "atomic-context enzyme/ligand/metal inverse folding model", es decir, un modelo de diseño inverso que predice secuencias de aminoacidos condicionadas por la geometria del esqueleto proteico y por atomos de ligandos, metales u otras entidades no proteicas presentes en el entorno. La arquitectura interna concreta (numero de capas, dimensiones de embedding, mecanismo de atencion) no se detalla en la informacion proporcionada, aunque el linaje LigandMPNN emplea grafos de proteinas con message passing y atencion sobre vecindarios atomicos.

El modelo original fue desarrollado por el grupo de Dauparas y esta conversion mantiene los pesos, pero reescribe el grafo de computacion en Keras 3 para permitir ejecucion nativa sobre TensorFlow, PyTorch y JAX. No se especifican en la informacion disponible el numero de tokens o estructuras de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o fine-tuning especifico. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio contexto atomico de ligandos.

## Capacidades

- Diseño inverso de secuencias proteicas: dado un esqueleto (backbone) de proteina, genera secuencias de aminoacidos compatibles con la estructura.
- Condicionamiento por ligandos: incorpora atomos de ligandos pequenos en el contexto para disenar sitios de union coherentes.
- Condicionamiento por metales: modela la presencia de iones metalicos en el entorno proteico.
- Diseño de enzimas y metaloproteinas: orientado a tareas de ingenieria de proteinas donde el cofactor es relevante.
- Soporte multi-backend: ejecutable en TensorFlow, PyTorch y JAX a traves de Keras 3.
- Integracion con `keras-bio`: carga mediante `LigandMPNNModel.from_pretrained` o `keras_bio.hub.pull`.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo biologico, no un LLM.

## Casos de uso

- Diseño de enzimas con cofactor: usar el modelo para rediseñar la secuencia de una enzima alrededor de un ligando o metal ya posicionado en el sitio activo, manteniendo la geometria catalitica y proponiendo sustituciones compatibles con el bolsillo de union.
- Ingenieria de metaloproteinas: dado un esqueleto con un ion metalico coordinado, generar secuencias que preserven los residuos coordinantes y optimicen el entorno del metal.
- Descubrimiento de farmacos dirigido a sitios de union: modelar la secuencia de una proteina en presencia de un ligando candidato para evaluar la compatibilidad estructural antes de sintetizar variantes.
- Rediseño de sitios activos: partir de una estructura cristalografica con ligando unido y generar bibliotecas de secuencias para cribado experimental.
- Integracion en pipelines de Keras 3: al ser multi-backend, el modelo puede incorporarse en flujos existentes de TensorFlow, PyTorch o JAX sin reescribir el codigo de inferencia.
- Prototipado rapido en entornos JAX: aprovechar la conversion para ejecutar inferencia acelerada en JAX y comparar resultados con la version original en PyTorch.
- Docencia y reproducibilidad: usar la conversion como referencia para estudiar la implementacion de LigandMPNN en un framework generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB, lo que sugiere que los pesos no estan alojados en el repositorio o que la informacion esta incompleta).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga via `keras_bio.hub.pull` o `LigandMPNNModel.from_pretrained`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-ligandmpnn-v-32-010-25 | no disponible | no disponible | Inverse folding con contexto de ligando/metal | MIT | Hugging Face (keras-bio) |
| ProteinMPNN (Dauparas et al.) | no disponible | no disponible | Inverse folding de proteinas sin contexto de ligando | MIT (original) | Repositorio original en PyTorch |
| LigandMPNN original (`dauparas/LigandMPNN:ligandmpnn_v_32_010_25`) | no disponible | no disponible | Inverse folding con contexto atomico | MIT | Repositorio original en PyTorch |

La comparativa se limita a senalar el linaje del modelo; no se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas.

## Limitaciones y advertencias

- La informacion disponible es muy escasa: no se documentan parametros, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su rendimiento de forma objetiva.
- El tamano del repositorio es 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente alojados o que la carga se realiza de forma remota; conviene verificar la integridad antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- Es una conversion de terceros (anasrz), no una publicacion oficial del grupo de Dauparas; la fidelidad de los pesos respecto al original no esta verificada en la informacion proporcionada.
- Modelo biologico, no linguistico: no debe evaluarse con criterios de LLM (MMLU, HumanEval, etc.) ni usarse para tareas de texto.
- Riesgo de alucinacion estructural: como todo modelo generativo de proteinas, puede producir secuencias que no plieguen correctamente; se recomienda validacion experimental.
- Licencia MIT permite uso comercial, pero al derivar de un modelo original conviene revisar los terminos del repositorio de origen.
- No se especifican sesgos conocidos; en el contexto biologico, el sesgo relevante seria la sobrerrepresentacion de ciertos pliegues o familias en los datos de entrenamiento, dato no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-ligandmpnn-v-32-010-25
- Modelo original referenciado en la model card: `dauparas/LigandMPNN:ligandmpnn_v_32_010_25` (no se proporciona URL directa en la informacion disponible)
- Libreria `keras-bio`: no se proporciona URL en la informacion disponible
- Paper de LigandMPNN: no disponible en la informacion proporcionada
- Repositorio de ProteinMPNN: no disponible en la informacion proporcionada
