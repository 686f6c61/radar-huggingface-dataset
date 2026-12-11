# maximoffdev/MIQA

## Resumen

MIQA (machine-learned Interacting Quantum Atoms) es un conjunto de cuatro modelos de red neuronal de grafos desarrollados por maximoffdev que predicen la descomposición energética IQA (Interacting Quantum Atoms) de moléculas y proteínas. A partir de una geometría molecular, el modelo devuelve cargas atómicas QTAIM y dipolos atómicos, la energía intraatómica de cada átomo y, para cada par de átomos dentro de un radio de 6 Å, la energía de interacción con sus componentes clásica y de intercambio-correlación. Resuelve el coste prohibitivo del análisis IQA de tipo DFT sobre estructuras grandes, sustituyéndolo por inferencia neuronal.

Los pesos se apoyan en el backbone eSCN-MD de UMA (familia fairchem), al que se añaden cabezas de salida específicas para IQA, y se entrenaron desde cero. El repositorio incluye cuatro checkpoints: modelo de carga condicionado al charge total (para moléculas pequeñas), modelo de carga no condicionado (para péptidos y proteínas), modelo de subtermos energéticos y modelo de dipolos atómicos.

Es relevante para química computacional y diseño de fármacos porque permite obtener descriptores QTAIM e IQA de forma rápida sobre proteínas, algo inviable con AIMAll a escala. El modelo está etiquetado con la librería fairchem y ocupa 0,3 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos, backbone eSCN-MD de UMA con cabezas de salida IQA (atención triangular) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos moleculares con cutoff de 6 Å) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de química, no de lenguaje) |
| Licencia | no disponible (la model card contiene un placeholder "[fill in, e.g. mit to match the code]") |
| Formato de pesos | checkpoints PyTorch (`.pt`, `inference_ckpt.pt`) |

## Arquitectura y entrenamiento

MIQA emplea el backbone eSCN-MD de UMA, una red neuronal de grafos con atención equivariante y mecanismos de atención triangular, a la que se añaden cabezas específicas para cada magnitud IQA: cargas, dipolos, términos intraatómicos y términos de par. El grafo molecular se construye con un cutoff de 6 Å, de modo que solo se predicen términos de interacción entre átomos dentro de ese radio. Los cuatro modelos se entrenaron desde cero; el modelo de subtermos y el de dipolos consumen las cargas predichas como entrada, por lo que cada predicción ejecuta primero un modelo de carga.

Las etiquetas son DFT-IQA a nivel M06-2X/jun-cc-pVDZ, calculadas con Gaussian 16 y AIMAll. El conjunto de entrenamiento es el MIQA data set (publicado en Zenodo), con 118.699 estructuras de entrenamiento, 866 de validación y 11.700 de test (131.265 en total usadas por los modelos; el dataset publicado contiene 131.130, ya que excluye 135 estructuras de seis conjuntos BEGDB empleadas en entrenamiento y test). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable al no ser un modelo generativo de texto.

## Capacidades

- Predicción de cargas atómicas QTAIM q(A) y dipolos atómicos a partir de una geometría molecular.
- Cálculo de la energía intraatómica de cada átomo y de sus componentes.
- Predicción de la energía de interacción E_inter para cada par de átomos dentro de 6 Å, desglosada en parte clásica (V_cl) y de intercambio-correlación (V_ee^X).
- Dos modos de carga: condicionado al charge total (moléculas pequeñas con carga conocida) y no condicionado (péptidos y proteínas).
- Entrada en formato `.xyz` o `.pdb` mediante script de línea de comandos, con salida CSV.
- Uso programático desde Python a través de `MIQAPipeline` en la librería fairchem (fork MIQA).
- Ejecución en CPU (`device="cpu"`) además de GPU.
- Versión en navegador (IQA Viewer) que ejecuta los mismos modelos.
- No soporta tool calling, agentes, ni capacidades multilingües: es un modelo especializado de química.

## Casos de uso

- Análisis QTAIM de moléculas pequeñas: con el modelo de carga condicionado y el charge total conocido, se obtienen cargas y dipolos atómicos de forma inmediata para estudios de reactividad y transferencia de carga.
- Caracterización de péptidos y proteínas: el modelo de carga no condicionado permite obtener cargas QTAIM y términos IQA en estructuras grandes donde AIMAll resultaría inviable por coste computacional.
- Estudio de interacciones no covalentes: el desglose de E_inter en V_cl y V_ee^X dentro de 6 Å sirve para analizar puentes de hidrógeno, apilamientos y contactos en bolsas de unión.
- Diseño de fármacos asistido por computadora: los descriptores IQA (cargas, dipolos, energías de par) pueden alimentar modelos de QSAR o guiar decisiones de modificación estructural.
- Validación cruzada de cálculos DFT: comparar la descomposición IQA neuronal con la de referencia en subconjuntos pequeños para calibrar la confianza del modelo.
- Integración en pipelines de química computacional: el script `inference/miqa_predict.py` acepta `.xyz`/`.pdb` y genera CSV, lo que facilita el procesamiento por lotes de librerías de estructuras.
- Docencia y visualización: el IQA Viewer en navegador permite explorar la descomposición energética de moléculas sin instalación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (Hoffmann, M. et al., 2026) para la precisión en el split de test y en los benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB, lo que sugiere que los checkpoints son ligeros y caben holgadamente en GPU de consumo.
- GPU recomendadas: no disponible de forma explícita; el ejemplo de uso de la model card emplea `device="cpu"`, lo que indica que la inferencia es viable sin GPU.
- GPU de consumo: previsiblemente compatible con cualquier GPU moderna por el tamaño reducido del repo, aunque no se confirma en la documentación.
- Opciones de despliegue: librería fairchem (fork MIQA) con `MIQAPipeline`; script CLI `inference/miqa_predict.py`; versión web IQA Viewer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción de descomposición IQA con aprendizaje automático) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Elementos soportados: solo H, C, N, O, F, P, S y Cl. Estructuras con otros elementos quedan fuera del alcance del modelo.
- Cutoff de pares: los términos de interacción solo se predicen dentro del grafo de 6 Å; pares más alejados no reciben predicción.
- Geometrías: el modelo no optimiza geometrías; en el artículo las geometrías provienen de UMA-s-1p1 o de estructuras cristalinas.
- Licencia: no está definida en la model card (contiene un placeholder), por lo que el uso comercial no está claramente autorizado y debe verificarse antes de producción.
- Precisión: la model card no reporta métricas; la fiabilidad debe contrastarse con el artículo y con validación propia en el dominio de aplicación.
- Dependencia en cadena: los modelos de subtermos y dipolos requieren una predicción previa de cargas, de modo que los errores del modelo de carga se propagan.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican en el sentido habitual de modelos de lenguaje, pero tampoco se documentan análisis de robustez frente a geometrías atípicas.
- Repositorio sin descargas ni likes y creado en 2026: ecosistema muy reciente, con escasa validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/maximoffdev/MIQA
- Código (fork de fairchem v2): https://github.com/maximoffdev/MIQA
- Visor en navegador: https://iqa-viewer-lemon.vercel.app/
- Artículo: https://doi.org/10.64898/2026.03.03.709242
- Dataset MIQA en Zenodo: referencia citada en la model card como "[ref]" sin URL concreta en la información disponible.
