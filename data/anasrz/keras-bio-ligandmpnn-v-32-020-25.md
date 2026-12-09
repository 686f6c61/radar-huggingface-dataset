# anasrz/keras-bio-ligandmpnn-v-32-020-25

## Resumen

LigandMPNN v_32_020_25 es un modelo de diseño inverso de proteinas (inverse folding) desarrollado originalmente por el laboratorio de David Baker (repositorio `dauparas/LigandMPNN`) y convertido a Keras 3 por el usuario anasrz. Su funcion es predecir la secuencia de aminoacidos mas probable para una estructura proteica dada, incorporando el contexto atomico completo de ligandos, iones, acidos nucleicos y otros grupos no proteicos presentes en el entorno. A diferencia de las versiones clasicas de ProteinMPNN, LigandMPNN modela explicitamente las interacciones proteina-ligando a nivel de atomo.

Esta variante concreta corresponde al checkpoint entrenado con un nivel de ruido de 0.20 A (`v_32_020_25`), uno de los modelos publicados en el trabajo LigandMPNN. La conversion a Keras 3 permite ejecutar el modelo sobre TensorFlow, PyTorch o JAX con una unica implementacion, lo que facilita su integracion en pipelines de diseno de proteinas ya existentes en cualquiera de esos frameworks.

El modelo es relevante para investigadores en diseno computacional de proteinas que necesiten disenar secuencias compatibles con sitios de union a ligandos, cofactores o acidos nucleicos, y que quieran evitar la dependencia de PyTorch puro. El repositorio de Hugging Face tiene 0.0 GB reportados y no incluye pesos visibles en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos sobre contexto atomico (message passing) para inverse folding |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de residuos y atomos de la estructura de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | pesos Keras 3 nativos (multi-backend); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

LigandMPNN es una extension de ProteinMPNN que incorpora en el grafo de mensajes los atomos de ligandos, iones metalicos, acidos nucleicos y otros componentes no proteicos del entorno estructural. La red opera sobre un grafo k-NN de atomos y actualiza los estados de los nodos mediante capas de message passing, condicionando la prediccion de la secuencia al contexto atomico completo. La variante `v_32_020_25` se entreno con un nivel de ruido de 0.20 A sobre las coordenadas de entrada, un regimen que equilibra robustez frente a imprecisiones estructurales y fidelidad al entorno atomico.

La conversion a Keras 3 preserva los pesos originales y expone la misma logica de inferencia a traves de `LigandMPNNModel` y del hub de `keras_bio`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO, ya que la model card no los documenta. La innovacion principal es la representacion atomica del contexto no proteico, que permite disenar secuencias en sitios de union especificos.

## Capacidades

- Prediccion de secuencias de aminoacidos para estructuras proteicas dadas (inverse folding).
- Condicionamiento por contexto atomico de ligandos, iones, cofactores y acidos nucleicos.
- Diseno de secuencias en sitios de union proteina-ligando.
- Soporte multi-backend: ejecucion en TensorFlow, PyTorch o JAX a traves de Keras 3.
- Carga desde Hugging Face mediante `from_pretrained` o `keras_bio.hub.pull`.
- No soporta tool calling, agentes, vision ni procesamiento de lenguaje natural; es un modelo especifico de biologia estructural.

## Casos de uso

- Diseno de secuencias para sitios de union a ligandos: dado un bolsillo con un ligando posicionado, el modelo genera secuencias de aminoacidos compatibles con la geometria y quimica del sitio, gracias al contexto atomico completo que incorpora.
- Rediseno de enzimas: partiendo de una estructura con cofactor o sustrato, se pueden proponer secuencias alternativas que mantengan la compatibilidad con el ligando, util para ingenieria de enzimas.
- Diseno de proteinas de union a acidos nucleicos: el modelo condiciona sobre atomos de ADN o ARN, lo que permite disenar dominios de union a secuencias nucleicas concretas.
- Integracion en pipelines multi-framework: al ejecutarse en TensorFlow, PyTorch o JAX, puede incorporarse en flujos existentes de diseno de proteinas sin reescribir la logica en PyTorch.
- Filtrado de candidatos en diseno de novo: usar el modelo para puntuar la compatibilidad de secuencias generadas por otros metodos con una estructura y ligando dados.
- Investigacion en diseno computacional: reproducir experimentos de LigandMPNN en entornos Keras 3 para comparar con la implementacion original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de la estructura de entrada (numero de residuos y atomos) y del backend elegido.
- GPU recomendadas: no disponibles; al ser un modelo de grafos de tamano moderado, es probable que quepa en GPUs consumer, pero no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga via `keras_bio` o `from_pretrained`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto atomico | Licencia | Disponibilidad |
|---|---|---|---|---|
| LigandMPNN v_32_020_25 (este) | Inverse folding con ligando | Si | MIT | Hugging Face (Keras 3) |
| ProteinMPNN | Inverse folding | No | MIT | Repositorio original |
| LigandMPNN original (dauparas) | Inverse folding con ligando | Si | MIT | GitHub |

## Limitaciones y advertencias

- Modelo especifico de biologia estructural; no procesa texto ni lenguaje natural.
- No se documentan sesgos, pero al ser un modelo entrenado sobre estructuras del PDB puede heredar los sesgos de composicion de ese dataset.
- Riesgo de predicciones no fisicamente realizables si la estructura de entrada es imprecisa; el ruido de entrenamiento de 0.20 A mitiga pero no elimina este problema.
- El repositorio reporta 0.0 GB, por lo que no se confirma que los pesos esten efectivamente disponibles para descarga.
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia de los pesos originales de LigandMPNN.
- No se dispone de informacion sobre cuantizacion ni sobre rendimiento medido en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-ligandmpnn-v-32-020-25
- Repositorio original LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper LigandMPNN: no disponible en la informacion proporcionada
- Documentacion keras-bio: no disponible en la informacion proporcionada
