# nayoung10/AtomMOF-ckpt

## Resumen

AtomMOF es un modelo de generación y predicción de estructuras de armazones metalorgánicos (MOF, metal-organic frameworks) con adsorbatos, desarrollado por Nayoung Kim y colaboradores (Kim, Yu, Minkyu Kim, Seongsu Kim y Ahn). El artículo asociado, "AtomMOF: All-Atom Flow Matching for MOF-Adsorbate Structure Prediction" (arXiv:2602.07351, 2026), propone un enfoque de flow matching a nivel de todos los átomos para predecir la geometría conjunta de un MOF y una molécula adsorbida.

Este repositorio (`nayoung10/AtomMOF-ckpt`) no contiene un modelo de lenguaje, sino los checkpoints de entrenamiento (formato PyTorch Lightning `.ckpt`) para los conjuntos de datos BWDB y ODAC25, además de los generadores de bloques de construcción de MOFFlow-2 utilizados para la generación de MOF. Los tamaños van de 38,4 M a 491 M de parámetros, con un repositorio de 14,4 GB.

Es relevante para la comunidad de química computacional y ciencia de materiales porque aborda un problema central en el cribado de materiales porosos: predecir dónde y cómo se adsorbe una molécula dentro de la estructura del MOF, algo crítico para aplicaciones de captura de CO2, almacenamiento de gas o separación de mezclas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching a nivel de todos los átomos (all-atom flow matching); detalles internos no disponibles |
| Parametros totales | 38,4 M (small), 129 M (medium), 491 M (large) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo no basado en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de química/matemáticas, no lingüístico) |
| Licencia | other |
| Formato de pesos | PyTorch Lightning checkpoints (`.ckpt`) |

## Arquitectura y entrenamiento

El modelo emplea flow matching a nivel de todos los átomos para predecir la estructura MOF-adsorbato de forma conjunta. La model card no detalla el número de capas, tipo de bloques (transformer, equivariante, etc.) ni el número de tokens de entrenamiento; solo se indica que los checkpoints se entrenaron sobre dos conjuntos de datos: BWDB (con variantes small, medium y large) y ODAC25 (solo variante large).

Además, el subdirectorio `generation/` incluye los generadores de bloques de construcción de MOFFlow-2 (`seq_unconditional.ckpt`, `seq_conditional.ckpt`) y una librería de plantillas de nodos metálicos (`metal_lib_csp.pkl`), procedentes del repositorio `nayoung10/mofflow2-ckpt` bajo licencia MIT. No se especifica en la información disponible si hubo etapas de refinamiento, RLHF/DPO ni detalles del dataset (composición, número de estructuras).

## Capacidades

- Predicción de estructuras MOF-adsorbato a nivel de todos los átomos mediante flow matching.
- Generación de estructuras MOF (a través de los generadores MOFFlow-2 incluidos en `generation/`).
- Generación secuencial incondicional y condicional de bloques de construcción de MOF.
- Modelado de adsorción de moléculas en materiales porosos (etiqueta `adsorption`).
- Aplicación en química computacional y ciencia de materiales (etiquetas `materials`, `chemistry`, `mof`).
- Entrenamiento e inferencia vía PyTorch / PyTorch Lightning.
- No se documentan capacidades de texto, visión, audio, tool calling, agentes ni multilingües.

## Casos de uso

- Cribado de MOF para captura de CO2: el modelo puede predecir la configuración de adsorción de CO2 en candidatos MOF generados, lo que permite priorizar estructuras antes de simulaciones de dinámica molecular o GCMC, mucho más costosas.
- Almacenamiento de hidrógeno o metano: predecir la geometría de adsorción de H2/CH4 en MOF permite estimar sitios de adsorción preferentes y guiar el diseño de materiales con mayor capacidad gravimétrica.
- Generación de nuevos MOF: usando los checkpoints de `generation/` (MOFFlow-2) se pueden generar bloques de construcción y ensamblar estructuras MOF candidatas para exploración de espacio químico.
- Separación de gases y mezclas: evaluar la afinidad de adsorbatos en MOF para aplicaciones de separación (CO2/N2, etileno/etano) mediante predicción de estructuras adsorbato-MOF.
- Integración en pipelines de descubrimiento de materiales: los checkpoints `.ckpt` de PyTorch Lightning se integran en flujos de entrenamiento/refinamiento con el repositorio principal de AtomMOF para modelos predictivos de propiedades.
- Estudio de sensibilidad por tamaño de modelo: comparar los checkpoints small/medium/large (38,4 M / 129 M / 491 M) para analizar el compromiso precisión-coste computacional en tareas de predicción de adsorción.
- Benchmark de métodos de flow matching en química: usar los checkpoints BWDB y ODAC25 como línea base para comparar con otros modelos generativos de estructuras cristalinas/porosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de parámetros, el checkpoint large (491 M) requiere aproximadamente 2 GB en fp32 (4 bytes/param) solo para pesos, más memoria para activaciones y estructuras de grafos atómicos; el small (38,4 M) ronda los 150 MB en fp32.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con 8-16 GB (RTX 3060/4070/4090, A10, L4) debería ser suficiente para inferencia del checkpoint large; el entrenamiento completo probablemente requiera A100/H100, aunque no se documenta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores para el checkpoint large; los checkpoints small y medium caben en GPUs de 4-8 GB.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue se realiza cargando los `.ckpt` de PyTorch Lightning con el código del repositorio principal `nayoung10/AtomMOF`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomMOF (este) | 38,4 M / 129 M / 491 M | Predicción MOF-adsorbato (all-atom flow matching) | no aplica | other | HF: nayoung10/AtomMOF-ckpt |
| MOFFlow-2 | no disponible | Generación de MOF (bloques de construcción) | no aplica | MIT (según la model card) | HF: nayoung10/mofflow2-ckpt |
| Otros modelos de generación de MOF | no disponible | Generación de estructuras porosas | no aplica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los términos exactos; es necesario consultar el repositorio de GitHub para conocer las restricciones de uso comercial.
- Los checkpoints son de PyTorch Lightning (`.ckpt`), no safetensors ni GGUF; requieren el código de AtomMOF para cargarse y ejecutarse.
- No se documentan sesgos, tasas de alucinación ni límites de generalización; al ser un modelo de química, su validez está restringida al dominio de MOF y adsorbatos para los que fue entrenado (BWDB, ODAC25).
- No se especifica el número de estructuras de entrenamiento ni la cobertura química de los datasets, lo que dificulta evaluar su generalización a familias de MOF no vistas.
- El subdirectorio `generation/` reutiliza pesos de MOFFlow-2 bajo licencia MIT, mientras que el resto del repositorio usa licencia `other`; conviene verificar la compatibilidad de licencias en uso derivado.
- No hay información sobre requisitos de preprocesado de entrada (representación atómica, grafo, etc.) en la model card; debe consultarse el repositorio principal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nayoung10/AtomMOF-ckpt
- Repositorio principal (GitHub): https://github.com/nayoung10/AtomMOF
- MOFFlow-2 (GitHub): https://github.com/nayoung10/MOFFlow-2
- Checkpoints MOFFlow-2 (Hugging Face): https://huggingface.co/nayoung10/mofflow2-ckpt
- Artículo (arXiv): https://arxiv.org/abs/2602.07351
