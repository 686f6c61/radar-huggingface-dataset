# akshatzalte/chemeleon2

## Resumen

Chemeleon2 es un modelo de red neuronal de grafos (GNN) para prediccion de propiedades moleculares, desarrollado por el usuario akshatzalte y publicado en Hugging Face bajo la libreria chemprop. Se trata de un modelo preentrenado orientado a quimica computacional, disenado para servir como punto de partida en tareas downstream de prediccion de propiedades de moleculas representadas como grafos.

El modelo se apoya en el ecosistema chemprop, una libreria ampliamente usada en quimioinformatica para entrenar GNNs sobre grafos moleculares (atomo como nodo, enlace como arista). El preentrenamiento permite reutilizar representaciones aprendidas y reducir la cantidad de datos etiquetados necesarios en tareas especificas, algo relevante en dominios donde los datasets experimentales son pequenos y costosos de generar.

La relevancia actual radica en la creciente demanda de modelos preentrenados para quimica y descubrimiento de farmacos que funcionen como base transferible. No obstante, la informacion publica disponible sobre esta ficha es muy limitada: no se detallan parametros, arquitectura exacta, datos de entrenamiento ni benchmarks, y el acceso al repositorio esta restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) sobre chemprop; detalles concretos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de quimica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio chemprop; tamano del repo 0.2 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que Chemeleon2 es un modelo basado en chemprop con etiquetas que lo identifican como graph-neural-network y pretraining. Chemprop implementa redes neuronales de grafos dirigidas por mensajes (message passing neural networks, MPNN) donde los atomos son nodos y los enlaces son aristas, y la prediccion se obtiene agregando las representaciones finales de los nodos.

No se dispone de detalles sobre el numero de capas, dimension de las representaciones, funcion de agregacion, datos de preentrenamiento (numero de moleculas, fuentes como ChEMBL, PubChem o ZINC), ni sobre si se emplearon tecnicas de auto-supervision como enmascaramiento de atomos o prediccion de propiedades fisicoquimicas. Tampoco hay informacion sobre ajuste fino posterior, RLHF u otras tecnicas de alineacion, que en cualquier caso no son habituales en modelos de quimica.

## Capacidades

- Prediccion de propiedades moleculares a partir de grafos moleculares (representaciones atomo-enlace).
- Preentrenamiento transferible: el modelo esta pensado como base para ajuste fino en tareas downstream de quimioinformatica.
- Integracion con la libreria chemprop, lo que facilita su uso en pipelines existentes de quimica computacional.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de grafos).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible (modelo no linguistico).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prediccion de propiedades ADMET en descubrimiento de farmacos: el modelo puede ajustarse con datos etiquetados de absorcion, distribucion, metabolismo, excrecion y toxicidad para priorizar candidatos antes de sintesis experimental, reduciendo costes de cribado.
- Cribado virtual de bibliotecas quimicas: dado un conjunto de moleculas representadas como grafos, el modelo preentrenado puede evaluar propiedades de interes en lotes grandes, lo que permite filtrar bibliotecas de millones de compuestos.
- Prediccion de solubilidad y propiedades fisicoquimicas: ajuste fino sobre datasets como ESOL o similares para estimar solubilidad acuosa, logP o punto de fusion, tareas habituales en quimica de materiales y formulacion.
- Estimacion de toxicidad y seguridad: entrenamiento sobre datasets de toxicidad para clasificar compuestos peligrosos en etapas tempranas de desarrollo, con aplicaciones en regulacion y seguridad industrial.
- Optimizacion de materiales y catalizadores: uso de las representaciones aprendidas para predecir propiedades de moleculas organicas o materiales funcionales, como actividad catalitica o estabilidad.
- Investigacion academica en representacion molecular: el modelo sirve como baseline preentrenado para comparar metodos de GNN y estudiar transferencia entre tareas de quimica.
- Integracion en pipelines de quimioinformatica con chemprop: al estar empaquetado para chemprop, puede incorporarse directamente en flujos de entrenamiento y evaluacion existentes sin reescribir la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.2 GB, lo que sugiere un modelo de dimension moderada, pero no se especifica el numero de parametros ni el consumo de memoria.
- GPU recomendadas: no disponible. Al tratarse de un GNN sobre grafos moleculares, es probable que pueda ejecutarse en GPUs de gama media o incluso en CPU para inferencia por lotes pequenos, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; por el tamano del repositorio (0.2 GB) es plausible que quepa en GPUs consumer, pero no se dispone de mediciones.
- Opciones de despliegue: la libreria chemprop es el entorno natural de ejecucion; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de grafos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chemeleon2 (akshatzalte) | GNN / chemprop | no disponible | no aplica | MIT | Gated en Hugging Face |
| Chemprop base (MIT) | GNN / MPNN | no disponible | no aplica | MIT | Codigo abierto en GitHub |
| Modelos de quimica preentrenados tipo MolBERT / ChemBERTa | Transformer sobre SMILES | variable | variable | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas concretas; la tabla anterior es orientativa y los campos no confirmados se marcan como no disponibles.

## Limitaciones y advertencias

- La informacion publica es muy escasa: no hay datos de arquitectura, parametros, datos de entrenamiento ni evaluacion, lo que impide validar su rendimiento de forma independiente.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar su uso en entornos automatizados o de produccion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de datos de entrenamiento (moleculas atipicas o scaffolds no vistos).
- Sesgos conocidos: no disponibles; en modelos de quimica es habitual un sesgo hacia el espacio quimico representado en los datasets de entrenamiento (por ejemplo, moleculas organicas de bajo peso molecular).
- Limitaciones de dominio: el modelo esta especializado en grafos moleculares y no es util para tareas de texto, vision u otras modalidades.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero las condiciones de acceso gated pueden anadir requisitos adicionales que deben revisarse antes de su uso en produccion.
- Caveat para produccion: sin benchmarks ni documentacion tecnica detallada, no se recomienda su despliegue en entornos criticos sin una evaluacion propia previa sobre los datos del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/akshatzalte/chemeleon2
- Repositorio chemprop (libreria asociada): https://github.com/chemprop/chemprop
