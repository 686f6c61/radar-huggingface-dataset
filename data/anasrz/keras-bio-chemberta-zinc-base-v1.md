# anasrz/keras-bio-chemberta-zinc-base-v1

## Resumen

ChemBERTa ZINC-base v1 es un modelo de lenguaje molecular derivado de la familia ChemBERTa, especializado en representar cadenas SMILES de compuestos químicos. Esta versión concreta es una conversión del modelo original `seyonec/ChemBERTa-zinc-base-v1` a Keras 3 nativo, con soporte multi-backend (TensorFlow, PyTorch y JAX) a través de la librería `keras-bio`. El autor de la conversión es el usuario de Hugging Face `anasrz`.

El modelo resuelve tareas de modelado de lenguaje enmascarado (masked language modeling) sobre SMILES, lo que lo hace útil como extractor de embeddings moleculares o como base para fine-tuning en tareas de química computacional como predicción de propiedades, clasificación de toxicidad o búsqueda de similitud estructural. La conversión a Keras 3 permite integrarlo en pipelines existentes de ese framework sin depender de PyTorch como backend único.

Es relevante para desarrolladores que trabajan con Keras 3 y necesitan un modelo químico preentrenado sin salir del ecosistema multi-backend, aunque se trata de una conversión de formato y no de un modelo nuevo: las capacidades y limitaciones heredan las del ChemBERTa original. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style) para SMILES, convertido a Keras 3 |
| Parametros totales | no disponible (el modelo base ChemBERTa ZINC-base ronda los 44M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (opera sobre cadenas SMILES, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | pesos Keras 3 multi-backend (TensorFlow, PyTorch, JAX); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo de lenguaje molecular ChemBERTa ZINC-base v1 convertido desde `seyonec/ChemBERTa-zinc-base-v1` a Keras 3 nativo. ChemBERTa es una adaptacion de la arquitectura BERT (transformer encoder) entrenada con objetivos de masked language modeling sobre representaciones SMILES de moleculas. El sufijo "ZINC" hace referencia al corpus ZINC de compuestos comerciales, que es el dataset tipico de preentrenamiento de esta familia de modelos.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de representacion molecular). La innovacion tecnica de esta version concreta no esta en el entrenamiento sino en la portabilidad: el modelo funciona indistintamente sobre TensorFlow, PyTorch y JAX gracias a la abstraccion de Keras 3 y a la libreria `keras-bio`. No se documentan tecnicas como decodificacion especulativa ni attention lineal.

## Capacidades

- Modelado de lenguaje enmascarado (masked LM) sobre cadenas SMILES de moleculas.
- Generacion de embeddings contextuales por token y representaciones agregadas de moleculas.
- Extraccion de caracteristicas para fine-tuning en tareas quimicas descendentes (regresion de propiedades, clasificacion).
- Uso como base para calcular similitud entre estructuras mediante embeddings.
- Ejecucion multi-backend: TensorFlow, PyTorch y JAX sin cambiar el codigo del modelo.
- Integracion con el hub de `keras-bio` mediante `keras_bio.hub.pull`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prediccion de propiedades moleculares: se anade una cabeza de regresion sobre los embeddings del encoder para estimar solubilidad, logP o bioactividad a partir de SMILES, aprovechando el preentrenamiento sobre ZINC.
- Filtrado de toxicidad en pipelines de descubrimiento: fine-tuning con un dataset etiquetado para clasificar compuestos candidatos antes de pasar a fases costosas de laboratorio.
- Busqueda de similitud estructural: generar embeddings de un catalogo de moleculas y usar busqueda vectorial para encontrar compuestos analogos a una consulta.
- Extraccion de caracteristicas en entornos Keras 3: equipos que ya trabajan con Keras y TensorFlow/JAX pueden integrar el modelo sin anadir dependencias de PyTorch.
- Preentrenamiento continuo o domain adaptation: partir de estos pesos y continuar el masked LM sobre un corpus SMILES propio (por ejemplo, una libreria interna de compuestos).
- Clasificacion de reacciones o fragmentos: usar los embeddings por token para tareas a nivel de subestructura quimica.
- Prototipado rapido en cuadernos: al ser un modelo pequeno (repo de 0,2 GB), cabe en memoria de una GPU consumer para experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,2 GB) y la naturaleza del modelo base (encoder BERT de escala pequena), la inferencia deberia caber holgadamente en GPUs consumer de 8 GB o incluso en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para experimentacion; A100/H100 no son necesarias salvo para entrenamiento a gran escala.
- Cabe en GPU consumer: si, con margen amplio segun el tamano del repositorio.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; integracion via `keras-bio`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos de lenguaje natural).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-chemberta-zinc-base-v1 | no disponible (base ~44M segun ChemBERTa ZINC-base, no confirmado) | no disponible | Masked LM sobre SMILES | MIT | Hugging Face |
| seyonec/ChemBERTa-zinc-base-v1 | ~44M (referencia del original, no confirmado) | no disponible | Masked LM sobre SMILES | no disponible en esta ficha | Hugging Face |
| ChemBERTa-2 (familia) | varia por variante | no disponible | Masked LM sobre SMILES | no disponible en esta ficha | Hugging Face |

La diferencia principal frente al original es el formato: esta version es Keras 3 multi-backend, mientras que el modelo de `seyonec` esta en formato PyTorch/Hugging Face Transformers. El rendimiento deberia ser equivalente al del original al ser una conversion, aunque no se aportan benchmarks que lo verifiquen.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo reentrenado: cualquier sesgo o limitacion del ChemBERTa original se hereda.
- No se aportan benchmarks que confirmen la equivalencia numerica con el modelo original tras la conversion.
- El modelo opera sobre SMILES, no sobre lenguaje natural; no debe esperarse capacidad conversacional ni multilingue.
- Riesgo de alucinacion en el sentido de generar SMILES invalidos o quimicamente implausibles si se usa en modo generativo sin validacion posterior con herramientas quimicas (RDKit, etc.).
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo original `seyonec/ChemBERTa-zinc-base-v1` antes de redistribuir derivados.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se documentan requisitos de version de Keras 3 ni de `keras-bio`; posibles incompatibilidades entre versiones no estan cubiertas.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de documentacion adicional aconsejan tratar el modelo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anasrz/keras-bio-chemberta-zinc-base-v1
- Modelo original: https://huggingface.co/seyonec/ChemBERTa-zinc-base-v1
