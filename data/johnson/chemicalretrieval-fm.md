# johnson/ChemicalRetrieval-FM

## Resumen

ChemRetrieval-FM es un repositorio de pesos de modelos especializados desarrollado por el usuario johnson para un banco de trabajo de recuperación química (ChemRetrieval Workbench). Publicado el 28 de diciembre de 2026 bajo licencia Apache-2.0, no constituye un modelo unificado con un único vector compartido, sino una colección de checkpoints independientes orientados a tareas concretas de quimioinformática: búsqueda de similitud estructural por esqueleto molecular, alineamiento estructura-imagen, coincidencia de reacciones y torres de alineamiento textual.

El componente principal es una familia de tres modelos GINE (Graph Isomorphism Network) con entrenamiento SupCon (Supervised Contrastive) para recuperación de similitud same-scaffold, con 2 capas GINE y salida de 64 dimensiones. Los resultados reportados en validación V4 alcanzan un Hit@1 de 0,8735 ± 0,0062 y en test tie-aware un 0,8818 ± 0,0051. El repositorio incluye además prototipos experimentales de un modelo unificado de 96 dimensiones con 282.731 parámetros, no validados sobre el índice aislado V4 de 100k.

Su relevancia radica en que expone de forma transparente las fronteras de cada componente: los modelos B3, textuales y el prototipo unificado se declaran explícitamente como experimentales y no aptos para producción, mientras que los GINE y C1 cuentan con métricas de validación reproducibles. El tamaño del repositorio es de 0,0 GB en el momento de la consulta y no se ha publicado pipeline en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GINE (Graph Isomorphism Network) de 2 capas para los modelos de similitud estructural; arquitecturas específicas para B3, C1 y torres textuales no detalladas |
| Parametros totales | 282.731 en el prototipo unificado experimental; no disponible para el resto de checkpoints |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de grafos y embeddings, no modelos de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (etiquetas de la model card; aplicable a las torres textuales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), con `model_manifest.json` que incluye source_path, SHA-256 y bytes por peso |

## Arquitectura y entrenamiento

Los modelos principales de recuperación estructural emplean una GINE de 2 capas con representaciones de 64 dimensiones, entrenada mediante Supervised Contrastive learning (SupCon) sobre tres semillas (42, 43 y 44). La carga requiere acompañar los pesos con los encoders del repositorio GitHub (`src/chemretrieval/encoders/`) y los scripts de entrenamiento correspondientes: GINE espera `model_config` y `state_dict`; B3 incluye `structure_config`, `image_config` e `image_state`; C1 utiliza `reaction_config`, `graph_config` y `state_dict`.

Los datos de entrenamiento provienen de una instantánea local de 100k entradas de PubChem y del dataset ORD (Open Reaction Database), no de bases de datos en tiempo real. El prototipo unificado experimental (ChemRetrievalFM) opera a nivel de entidad y de esqueleto con 3 semillas y un espacio compartido de 96 dimensiones, pero no ha sido revalidado sobre el índice aislado V4 de 100k ni está integrado en el frontend. No se especifica el número total de tokens ni la composición detallada del dataset, ni si se aplicó RLHF o DPO (no aplicable a modelos de grafos y embeddings).

## Capacidades

- Recuperación de similitud estructural same-scaffold mediante GINE+SupCon, con Hit@1 de 0,8735 ± 0,0062 en validación V4 y 0,8818 ± 0,0051 en test tie-aware.
- Alineamiento estructura-imagen (B3, experimental): val structure→image 0,1326 e image→structure 0,1168; sensible a resolución (Hit@1 = 0 en redibujado a 128×128).
- Coincidencia de reacciones (C1): a partir de reactivos y condiciones, recupera productos candidatos existentes en ORD; val R@1 0,5035 y test R@1 0,6224.
- Torres de alineamiento textual (nombre y descripción, incluida versión de-identificada): efecto débil según la propia model card, no usadas como entrada principal del frontend.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: etiquetas zh y en en las torres textuales; el resto de componentes opera sobre grafos moleculares.
- Capacidad especial: recuperación de candidatos sobre índice aislado V4 de 100k; no genera nuevas reacciones ni estima rendimientos.

## Casos de uso

- Búsqueda de análogos por esqueleto molecular: dado un compuesto de consulta, el modelo GINE seed42 recupera candidatos con el mismo esqueleto en un índice de 100k entradas PubChem, con Hit@1 cercano a 0,88 en test tie-aware; adecuado para priorización de librerías químicas.
- Coincidencia de reacciones en ORD: a partir de reactivos y condiciones de reacción, C1 devuelve productos ya registrados en ORD con R@1 de 0,6224 en test; útil para enlazar protocolos experimentales con productos documentados sin generar predicciones nuevas.
- Enriquecimiento de catálogos internos: los tres checkpoints GINE (semillas 42, 43, 44) permiten estimar la variabilidad entre semillas (±0,005-0,006 en Hit@1) antes de fijar una versión en un pipeline de deduplicación de esqueletos.
- Evaluación de alineamiento multimodal como línea de investigación: B3 permite medir la correspondencia estructura-imagen en condiciones controladas, aunque su Hit@1 de 0,1326 en structure→image lo descarta para uso productivo y sirve solo como banco de pruebas.
- Recuperación textual exploratoria: las torres `text_name` y `text_description` permiten experimentar con búsqueda por nombre o descripción en zh/en, aunque la model card las califica de efecto débil y no las integra en el frontend.
- Auditoría de reproducibilidad de pesos: el `model_manifest.json` con SHA-256 y bytes por checkpoint facilita verificar integridad en pipelines de CI antes de cargar los modelos en el workbench.

## Benchmarks y rendimiento

| Modelo / tarea | Metrica | Validacion | Test |
|---|---|---|---|
| GINE+SupCon same-scaffold (V4) | Hit@1 | 0,8735 ± 0,0062 | 0,8818 ± 0,0051 (tie-aware) |
| B3 structure→image | Hit@1 | 0,1326 | no disponible |
| B3 image→structure | Hit@1 | 0,1168 | no disponible |
| C1 reaction matching | R@1 | 0,5035 | 0,6224 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el prototipo unificado tiene 282.731 parámetros y los GINE de 2 capas con salida de 64 dimensiones son modelos pequeños, por lo que la huella de memoria es reducida, pero no se publican cifras.
- GPU recomendadas: no disponible; por el tamaño de los checkpoints, cualquier GPU consumer reciente sería suficiente en la práctica, aunque no hay confirmación en la documentación.
- Cabe en consumer GPU: previsiblemente sí, dado el reducido número de parámetros, sin dato oficial.
- Opciones de despliegue: carga mediante PyTorch con los encoders del repositorio GitHub (`src/chemretrieval/encoders/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de grafos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemRetrieval-FM (GINE+SupCon) | no disponible (2 capas, 64 dim) | no aplica | Hit@1 0,8818 test tie-aware | Apache-2.0 | Hugging Face, GitHub, ModelScope |
| DECIMER | no disponible | no aplica | no disponible en esta ficha | licencia propia (no incluida en este repo) | mencionado como modelo externo de OCSR |
| Prototipo ChemRetrievalFM unificado | 282.731 | no aplica | no revalidado en V4 100k | Apache-2.0 | experimental en el mismo repo |

No se dispone de datos de benchmarks de DECIMER ni de otros modelos comparables de recuperación estructural en la información proporcionada; la comparativa se limita a los componentes del propio repositorio y a la referencia externa citada en la model card.

## Limitaciones y advertencias

- No existe un checkpoint único compartido que alcance simultáneamente el guard same-scaffold de 0,867679 y ganancias cross-modal en V4/V5; los modelos son especializados y sus métricas no deben sumarse.
- Las similitudes devueltas no son probabilidades; no deben interpretarse como tal en producción.
- B3, las torres textuales y el prototipo unificado son experimentales y no han superado una validación multimodal externa con conjunto de retención.
- B3 no es un sistema OCSR y su rendimiento cae a Hit@1 = 0 con redibujado a 128×128.
- C1 solo recupera productos existentes en ORD; no genera reacciones nuevas ni estima rendimientos.
- Los datos proceden de una instantánea local de 100k PubChem y de ORD, no de bases de datos en tiempo real; debe mantenerse la atribución a PubChem y ORD.
- Los modelos externos como DECIMER conservan su propia licencia y sus pesos no están incluidos en el repositorio.
- Uso prohibido para decisiones médicas, clínicas o regulatorias según la propia model card.
- Sesgos conocidos y riesgo de alucinación: no disponibles (no es un modelo generativo de texto).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la atribución a las fuentes de datos sigue siendo obligatoria.

## Enlaces

- Hugging Face: https://huggingface.co/johnson/ChemicalRetrieval-FM
- Repositorio de código: https://github.com/johnson7788/ChemicalRetrieval
- Dataset: https://huggingface.co/datasets/johnson/ChemicalRetrieval-Data
- Espejo en ModelScope: https://www.modelscope.cn/models/InfoxmedModel/ChemicalRetrieval-FM
