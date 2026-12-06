# husnainbinmunawar/graphintel-temporal-gnn-experimental

## Resumen

GraphIntel temporal GNN experimental es un modelo de predicción de enlaces sobre grafos temporales tipados, desarrollado por el usuario de Hugging Face husnainbinmunawar dentro de su portfolio de investigación "Exceptional AI Portfolio V3 Research Lab". No es un modelo de lenguaje: se trata de una red neuronal sobre grafos (GNN) con paso de mensajes temporal y acotado, entrenada desde inicialización aleatoria sobre registros del dataset ICEWS14 (eventos políticos internacionales codificados como tripletas sujeto-relación-objeto con marca temporal). El modelo ocupa 258.227 parámetros en safetensors y se distribuye bajo licencia Apache-2.0.

El propio autor declara en la model card que el modelo queda por debajo de la línea base de popularidad (popularity baseline) en el split evaluado, y que no constituye una afirmación de calidad para producción. El estado de la matriz científica del proyecto es NEEDS_IMPROVEMENT. Se trata, por tanto, de un artefacto de experimentación con resultados negativos documentados de forma explícita, no de un modelo listo para despliegue.

La relevancia de esta ficha es acotada: sirve como referencia para quien evalúe reproducibilidad de experimentos de link prediction temporal y como ejemplo de documentación de resultados negativos, pero no debe confundirse con un modelo generativo ni con un sistema de razonamiento de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN de paso de mensajes temporal y tipado (temporal typed message-passing) |
| Parametros totales | 258.227 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal sobre grafos con paso de mensajes temporal y tipado ("bounded typed temporal message-passing"), lo que implica que las aristas llevan un tipo de relación y una marca temporal, y que el paso de mensajes está acotado en su alcance. El modelo incorpora memoria online del nodo origen y un protocolo de arranque en frío (cold-start) que se evalúa de forma explícita. No se dispone de detalles sobre número de capas, dimensión de embeddings, mecanismo de agregación temporal ni función de pérdida en la información proporcionada.

El entrenamiento se realizó desde inicialización aleatoria sobre registros del dataset ICEWS14 con licencia Apache-2.0. No se indica el número de tokens ni de eventos de entrenamiento, la composición exacta del dataset, ni si hubo ajuste fino con preferencias. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. La model card incluye enlaces a un ledger de experimentos y a un artefacto de evaluación de calibración de popularidad, que constituyen la evidencia reproducible del protocolo.

## Capacidades

- Predicción de enlaces (link prediction) sobre grafos temporales tipados: dado un par sujeto-objeto y una marca temporal, estima la probabilidad de una relación.
- Modelado de evolución temporal de aristas mediante paso de mensajes con información de tiempo.
- Memoria online del nodo origen, orientada a mantener estado entre consultas sucesivas.
- Protocolo de arranque en frío para nodos sin historial previo.
- No soporta generación de texto, razonamiento en lenguaje natural, código, matemáticas ni visión.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplica.

## Casos de uso

- Investigación en link prediction temporal: reproducción del experimento sobre ICEWS14 para contrastar la brecha frente a la línea base de popularidad y estudiar por qué el modelo no la supera.
- Docencia sobre resultados negativos: uso del artefacto y su ledger como ejemplo de documentación honesta de un candidato rechazado en un pipeline de investigación.
- Evaluación de protocolos de arranque en frío: el modelo implementa un protocolo cold-start que puede servir para comparar metodologías de evaluación en grafos con nodos nuevos.
- Estudio de memoria online de nodos: la memoria del nodo origen permite experimentar con actualización incremental de estado en flujos de eventos.
- Benchmarking de líneas base: sirve como referencia inferior para calibrar la dificultad de un split concreto de ICEWS14 antes de entrenar modelos mayores.
- Análisis de grafos de eventos políticos: con las cautelas del caso, permite explorar predicciones sobre relaciones entre entidades en datos tipo ICEWS, siempre como ejercicio de investigación y no como sistema de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo temporal queda por debajo de la línea base de popularidad en el split evaluado y que el estado de la matriz científica es NEEDS_IMPROVEMENT. No se proporcionan valores numéricos de MRR, Hits@1, Hits@10 ni AUC.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 258.227 parámetros en fp32 el peso ocupa aproximadamente 1 MB, por lo que cualquier GPU consumer sirve.
- GPU recomendadas: no se requiere GPU dedicada; una GTX 1650, RTX 3060 o incluso CPU son suficientes.
- Cabe en cualquier GPU consumer e integrada; también en CPU sin problema.
- Opciones de despliegue: PyTorch nativo y TorchScript; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de un grafo de pequeño tamaño, la latencia esperada es de milisegundos en CPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphIntel temporal GNN experimental | 258.227 | Link prediction temporal | no aplica | Apache-2.0 | Hugging Face |
| Línea base de popularidad | 0 (heurística) | Link prediction | no aplica | no aplica | Referencia interna del experimento |
| Otros GNN temporales (p. ej. TGN, TGAT) | no disponible | Link prediction temporal | no aplica | habitualmente MIT/Apache-2.0 | Repositorios académicos |

No se dispone de datos de rendimiento comparables en la información proporcionada; la única comparación documentada es frente a la línea base de popularidad, que supera a este modelo.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo queda por debajo de la línea base de popularidad en el split evaluado; no debe usarse como sistema de producción.
- Estado de la matriz científica: NEEDS_IMPROVEMENT, con resultados negativos y candidatos rechazados visibles en el historial.
- Entrenado desde inicialización aleatoria sobre un único dataset (ICEWS14); riesgo alto de sobreajuste al dominio y de escasa generalización.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni genera contenido.
- Sesgos conocidos: no documentados, pero heredables de los sesgos de codificación de eventos de ICEWS14.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí riesgo de predicciones espurias en enlaces sin soporte empírico.
- Limitaciones de contexto o idioma: no aplica por la naturaleza del modelo.
- Licencia Apache-2.0 permite uso comercial, pero la falta de rendimiento validado desaconseja cualquier despliegue productivo.
- Advertencia de gobernanza: cualquier uso sobre datos reales de relaciones internacionales exige validación humana y no debe automatizar decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/graphintel-temporal-gnn-experimental
- Research & Experimentation Lab (Space): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-09-graphintel
- Tarjeta de investigación del proyecto: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-09-graphintel
- Registro de portfolio legible por máquina: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluación V3 (calibración de popularidad): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/graphintel_popularity_calibration_evaluation.json
