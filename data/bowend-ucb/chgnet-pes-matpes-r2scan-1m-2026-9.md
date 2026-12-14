# BowenD-UCB/CHGNet-PES-MatPES-r2SCAN-1M-2026.9

## Resumen

CHGNet-PES-MatPES-r2SCAN-1M-2026.9 es un potencial interatómico universal de tipo machine learning (MLIP) basado en la arquitectura CHGNet y distribuido a través de la librería MatGL. Lo publica el usuario BowenD-UCB y está entrenado sobre el conjunto de datos MatPES con el funcional meta-GGA r2SCAN, orientado a simulaciones atomísticas de materiales con precisión próxima a la de la teoría del funcional de la densidad pero a un coste computacional mucho menor.

Se trata de un modelo compacto de aproximadamente 1,08 millones de parámetros, con dimensión de embedding 128, cuatro bloques de interacción, cutoff radial de 6,0 Å y cutoff de tres cuerpos de 3,0 Å. Funciona sobre el backend de PyTorch Geometric de MatGL y su principal novedad es la incorporación de la corrección de invariancia periódica de supercelda y line-graph (#839), que garantiza resultados consistentes entre representaciones equivalentes de la misma estructura.

El modelo predice energías, fuerzas, tensiones y momentos magnéticos por estructura, lo que lo hace útil como potencial de base para relajaciones estructurales, dinámica molecular y cribado de materiales. Su relevancia radica en que ofrece un potencial fundacional ligero y de código abierto para la comunidad de ciencia de materiales, aunque la ficha del repositorio no especifica licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CHGNet (red neuronal de grafos, `matgl.models.CHGNet`), backend PyTorch Geometric |
| Parametros totales | 1.083.842 (~1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de estructura atomica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga via `matgl.load_model` desde Hugging Face Hub) |

## Arquitectura y entrenamiento

El modelo es un CHGNet implementado en MatGL sobre PyTorch Geometric. Emplea una dimensión de embedding de 128, cuatro bloques de interacción con dimensiones ocultas de convolución de [64], un cutoff radial de 6,0 Å y un cutoff de tres cuerpos de 3,0 Å. La descripción indica que se entrenó con autograd continuo de tres cuerpos, lo que permite calcular derivadas de la energía respecto a las posiciones atómicas de forma diferenciable para obtener fuerzas y tensiones.

El entrenamiento se realizó sobre el dataset MatPES r2SCAN 2025.2, con 347.889 estructuras de entrenamiento, 19.327 de validación y 19.328 de test. Esta versión incorpora la corrección de invariancia periódica de supercelda y line-graph (#839), seguida de un refinamiento en dos etapas para minimizar errores de energía y fuerza. No se detalla en la información disponible si hubo RLHF, DPO ni la composición química exacta del dataset más allá de su procedencia de Materials Project.

## Capacidades

- Predicción de energía total por estructura y por átomo.
- Predicción de fuerzas atómicas (vectoriales) para dinámica molecular y relajación.
- Predicción de tensor de tensiones (stress).
- Predicción de momentos magnéticos por átomo.
- Invariancia estricta frente a autoimágenes y representaciones de supercelda gracias a la corrección #839.
- Integración con ASE mediante `PESCalculator` para cálculos de estructura y dinámica.
- Carga directa desde Hugging Face Hub con `matgl.load_model`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Relajación estructural de materiales: usar `PESCalculator` con el potencial para optimizar geometrías cristalinas y moleculares, aprovechando las predicciones de fuerzas y tensiones para alcanzar mínimos locales con coste muy inferior a DFT.
- Dinámica molecular a temperatura finita: el modelo proporciona fuerzas y energías de forma diferenciable, lo que permite integrar ecuaciones de movimiento en simulaciones NVE/NVT sobre celdas de cientos de átomos.
- Cribado de alto rendimiento de materiales: evaluar energías y estabilidades relativas de grandes bases de estructuras candidatas antes de validarlas con cálculos r2SCAN completos.
- Cálculo de propiedades mecánicas: el tensor de tensiones predicho permite estimar respuestas elásticas y comparar deformaciones en distintas direcciones cristalográficas.
- Estudio de ordenamiento magnético: la predicción de momentos magnéticos por átomo facilita explorar configuraciones de espín en materiales magnéticos.
- Generación de datos de entrenamiento para modelos más grandes: usar el potencial ligero como etiquetador aproximado de estructuras para aumentar datasets de MLIPs de mayor capacidad.
- Integración en flujos de trabajo de MatGL y pymatgen: encadenar el potencial con herramientas de análisis de estructuras, simetría y visualización del ecosistema Materials Project.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MatPES 2025.2:

| Split | Estructuras | Energy MAE | Force MAE | Stress MAE | Magmom MAE |
|---|---|---|---|---|---|
| Train | 347.889 | 25,46 meV/atom | 112,27 meV/Å | 0,6343 GPa | 0,0925 μ_B |
| Validation | 19.327 | 28,00 meV/atom | 141,18 meV/Å | 0,7187 GPa | 0,0953 μ_B |
| Test | 19.328 | 27,45 meV/atom | 137,58 meV/Å | 0,7094 GPa | 0,0949 μ_B |

No se han publicado resultados comparativos frente a otros MLIPs en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1M parámetros el modelo ocupa unos pocos MB en memoria, por lo que el cuello de botella es la memoria del sistema para las estructuras y el grafo de vecinos, no la GPU.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño reducido del modelo; no se detallan modelos concretos.
- Opciones de despliegue: MatGL con backend PyTorch Geometric, integración con ASE mediante `PESCalculator`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencias conceptuales de la misma categoría (MLIPs de propósito general) pueden citarse MACE, CHGNet original de Deng et al. y otros potenciales fundacionales de MatGL, pero no se han aportado cifras de parámetros, contexto ni rendimiento que permitan una comparación rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El modelo está entrenado exclusivamente sobre MatPES r2SCAN 2025.2; su precisión fuera de la distribución química y estructural de ese dataset puede degradarse.
- Los errores de fuerza en test (137,58 meV/Å) son relativamente altos para un MLIP, lo que puede afectar a dinámicas moleculares largas y a la conservación de energía.
- El error de tensión (0,71 GPa en test) limita la fiabilidad de propiedades mecánicas cuantitativas.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y las filas de contexto e idiomas no aplican.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB, lo que sugiere que los pesos podrían no estar subidos o que la información está incompleta.
- La fecha de creación (2026-09-21) y la referencia al dataset 2025.2 deben verificarse antes de usarlo en producción.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de extrapolación incorrecta en configuraciones atómicas no representadas en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BowenD-UCB/CHGNet-PES-MatPES-r2SCAN-1M-2026.9
- Repositorio MatGL: https://github.com/materialyzeai/matgl
- Dataset MatPES: https://huggingface.co/datasets/materialyze/matpes
- Paper MatPES (arXiv:2503.04070): https://doi.org/10.48550/arXiv.2503.04070
