# apple/simplefold2_3b

## Resumen

SimpleFold2-3B es el modelo principal de la familia SimpleFold2, desarrollada por Apple Machine Learning Research, para el co-diseño (co-folding) de estructuras biomoleculares. A diferencia de los modelos de predicción estructural de estilo AlphaFold, SimpleFold2 prescinde de representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas y módulos equivariantes, y construye todo el pipeline exclusivamente con bloques transformer de propósito general.

El modelo, de 3.300 millones de parámetros, es un modelo generativo basado en flow matching que produce la estructura all-atom de proteínas, ADN, ARN, ligandos, residuos modificados y glicanos. Se entrenó con datos del PDB más destilación de monómeros de OpenFold3, y se distribuye con soporte nativo para PyTorch en GPU y MLX en Apple silicon.

Su relevancia radica en la simplicidad arquitectónica: demuestra que una pila transformer estándar puede abordar co-folding biomolecular sin los componentes especializados que dominan la literatura, lo que facilita la portabilidad, el entrenamiento y la integración en pipelines existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de propósito general con flow matching (sin representaciones de pares, actualizaciones triangulares, MSA profunda ni módulos equivariantes) |
| Parámetros totales | 3.295.011.795 (3.3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo ocupa 13.2 GB) |
| Idiomas soportados | No aplica (modelo biomolecular, no lingüístico) |
| Licencia | Apple Machine Learning Research Model license (apple-amlr); código bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SimpleFold2-3B es un modelo generativo de flow matching construido íntegramente con bloques transformer estándar. Frente a los modelos de la familia AlphaFold, elimina las representaciones de pares, las actualizaciones triangulares, las codificaciones MSA profundas y los módulos equivariantes, lo que reduce la complejidad del grafo computacional y facilita su implementación en frameworks convencionales. El modelo genera directamente la estructura all-atom de complejos biomoleculares que incluyen proteínas, ADN, ARN, ligandos, residuos modificados y glicanos.

El entrenamiento combina datos del Protein Data Bank (PDB) con destilación de monómeros de OpenFold3. La variante PDB-only (`apple/simplefold2_3b_pdbonly`) se entrenó únicamente con PDB, lo que permite aislar la contribución de la destilación. El modelo se ejecuta con PyTorch sobre GPU y de forma nativa con MLX en Apple silicon. En el flujo de inferencia se descargan además los modelos de lenguaje de proteínas ESMC-6B y E1-600M, cuyas licencias se documentan por separado en el repositorio de GitHub.

## Capacidades

- Predicción de estructura all-atom de proteínas, ADN, ARN, ligandos, residuos modificados y glicanos.
- Co-folding de complejos biomoleculares (proteína-ligando, proteína-ácido nucleico, etc.).
- Generación de múltiples muestras por entrada (`--num-samples`), lo que permite explorar el espacio conformacional.
- Ejecución en GPU con PyTorch y en Apple silicon con backend MLX.
- Integración con modelos de lenguaje de proteínas (ESMC-6B y E1-600M) descargados automáticamente en la primera ejecución.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo lingüístico.

## Casos de uso

- Diseño de fármacos basados en estructura: el modelo predice el complejo proteína-ligando en una sola pasada, lo que permite evaluar el ajuste de candidatos antes de pasar a docking o dinámica molecular.
- Análisis de complejos proteína-ácido nucleico: la generación conjunta de ADN/ARN y proteína facilita el estudio de factores de transcripción y complejos de edición.
- Modelado de glicoproteínas: al cubrir glicanos y residuos modificados, es adecuado para estudiar sitios de glicosilación y su impacto estructural.
- Predicción de estructuras de monómeros a escala: la variante destilada con OpenFold3 acelera la obtención de estructuras de proteínas individuales sin depender de MSA profundas.
- Generación de conjuntos conformacionales: con `--num-samples` se pueden muestrear varias conformaciones para estudiar flexibilidad y estados alternativos.
- Integración en pipelines de biología computacional: al usar transformers estándar, se puede incorporar en flujos de PyTorch existentes y ejecutar en estaciones de trabajo con Apple silicon vía MLX.
- Validación de estructuras experimentales: la comparación de predicciones con estructuras de PDB sirve para priorizar experimentos o detectar regiones mal resueltas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 13.2 GB en safetensors, lo que da una referencia directa del espacio en disco necesario.
- VRAM estimada para inferencia: no disponible de forma explícita; con 3.3B parámetros en precisión completa se requiere aproximadamente 13-14 GB solo para pesos, más memoria para activaciones y los modelos auxiliares ESMC-6B y E1-600M.
- GPU recomendadas: no disponible en la información proporcionada. El modelo se ejecuta con PyTorch en GPU y con MLX en Apple silicon.
- Cabe en GPU de consumo: no confirmado; los modelos auxiliares (ESMC-6B, E1-600M) incrementan notablemente los requisitos.
- Opciones de despliegue: paquete `ml-simplefold` (instalación con `pip install -e .`, y extra `[mlx]` en Apple silicon); comando `simplefold2 predict`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleFold2-3B | 3.3B | Flow matching con transformers estándar, co-folding all-atom | apple-amlr | Hugging Face (apple/simplefold2_3b) |
| SimpleFold2-3B-PDB-only | 3.3B | Igual, entrenado solo con PDB | apple-amlr | Hugging Face (apple/simplefold2_3b_pdbonly) |
| SimpleFold2-850M | 856M | Variante reducida, mismo esquema de entrenamiento | apple-amlr | Hugging Face (apple/simplefold2_850m) |
| SimpleFold2-410M | 411M | Variante reducida | apple-amlr | Hugging Face (apple/simplefold2_410m) |
| SimpleFold2-155M | 155M | Variante reducida | apple-amlr | Hugging Face (apple/simplefold2_155m) |
| SimpleFold2-Confidence | 3.5B | Trunk de SimpleFold2-3B + cabeza de confianza | apple-amlr | Hugging Face (apple/simplefold2_confidence) |

No se dispone de datos comparativos frente a AlphaFold, OpenFold u otros modelos de co-folding en la información proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es necesario revisar sus términos antes de cualquier uso comercial; el código es MIT, pero los pesos no.
- El modelo depende de ESMC-6B y E1-600M, con licencias propias que deben verificarse por separado.
- No es un modelo lingüístico: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación estructural: como modelo generativo, puede producir conformaciones plausibles pero incorrectas; se recomienda validación con métricas de confianza (la variante SimpleFold2-Confidence está pensada para ello).
- La longitud de contexto y los límites de tamaño de complejo no están documentados en la información disponible.
- El número de descargas (2) y likes (1) indica un modelo muy reciente, con poca validación comunitaria.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento relativo frente a AlphaFold-style no está cuantificado aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apple/simplefold2_3b
- Paper: https://arxiv.org/abs/2612.08478
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del código: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de modelos auxiliares: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
- Variante PDB-only: https://huggingface.co/apple/simplefold2_3b_pdbonly
- Variante 850M: https://huggingface.co/apple/simplefold2_850m
- Variante 410M: https://huggingface.co/apple/simplefold2_410m
- Variante 155M: https://huggingface.co/apple/simplefold2_155m
- Modelo de confianza: https://huggingface.co/apple/simplefold2_confidence
