# islamassanov/ESMFold-Fast

## Resumen

ESMFold-Fast es una implementación optimizada de ESMFold v1, el modelo de predicción de estructura tridimensional de proteínas desarrollado originalmente por Meta AI y publicado en *Science* en 2023. El repositorio, mantenido por el usuario `islamassanov`, no reentrena los pesos: reutiliza los pesos originales de `biohub/esmfold_v1` y aplica optimizaciones de inferencia para GPUs NVIDIA mediante kernels Triton y CUDA Graphs.

El problema que resuelve es el cuello de botella computacional de ESMFold: predecir la estructura 3D de una proteína a partir de su secuencia de aminoácidos sin necesidad de un alineamiento múltiple de secuencias (MSA). El modelo base tiene aproximadamente 3.527 millones de parámetros en formato `safetensors` (unos 8,4 GB de repositorio) y se distribuye con licencia MIT.

Su relevancia actual radica en las ganancias de rendimiento: hasta 4,77× más rápido en inferencia eager y hasta 11,82× en repetición en caliente con CUDA Graphs, medidas en una RTX 4090 a 1.024 y 64 residuos respectivamente, manteniendo la misma precisión que ESMFold estándar (coincidencia en 432/432 pruebas de precisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold v1 (transformer ESM-2 con módulo de plegado estructural, adaptado a inferencia acelerada) |
| Parametros totales | 3.527.666.234 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencias de 32 a 1.024 residuos optimizadas; el resto hace fallback a inferencia estándar de Transformers |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; precisión equivalente a ESMFold estándar según la model card) |
| Idiomas soportados | no aplica (entrada en secuencia de aminoácidos, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `transformers`, con código personalizado y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

ESMFold v1 combina un modelo de lenguaje de proteínas basado en transformer (ESM-2) con un módulo de plegado que produce coordenadas atómicas directamente desde las representaciones internas del modelo. Una de sus características clave es que no requiere MSA, lo que reduce drásticamente el coste de preprocesamiento frente a AlphaFold. ESMFold-Fast no modifica los pesos ni el entrenamiento original; introduce optimizaciones de inferencia a nivel de kernel: operaciones en Triton, fusión de operaciones y uso de CUDA Graphs para la repetición en caliente. La model card indica que las optimizaciones están dirigidas a cadenas únicas sin relleno (*unpadded*) de entre 32 y 1.024 residuos, con un ciclo de reciclado (*recycle*), y que otras configuraciones caen automáticamente a la inferencia estándar de Transformers.

No hay información disponible sobre el dataset de entrenamiento original, número de tokens ni si se emplearon técnicas de RLHF o DPO; esa información corresponde al modelo base de ESMFold, no a este repositorio. La validación de precisión se realizó frente a 108 estructuras de rayos X en cuatro GPUs usando Cα lDDT, RMSD y TM-score, con coincidencia dentro de las tolerancias del benchmark en 432/432 pruebas y salidas idénticas con y sin CUDA Graphs en 124/124 pruebas.

## Capacidades

- Predicción de estructura 3D de proteínas a partir de secuencia de aminoácidos (coordenadas atómicas).
- Salida de archivos PDB mediante `model.infer_pdb(sequence)` y tensores crudos mediante `model.infer(sequence)`.
- Puntuaciones de confianza (lDDT) asociadas a la predicción.
- Inferencia acelerada en GPUs NVIDIA (A100 SXM4, H100 SXM, RTX 4090, B200) para cadenas de 32 a 1.024 residuos.
- Modo repetido con CUDA Graphs (`use_graph=True`) para predicciones del mismo tamaño.
- Integración con la librería `transformers` mediante `AutoModel` y código personalizado (`trust_remote_code=True`).
- No soporta tool calling, agentes, ni capacidades de texto natural o visión.

## Casos de uso

- Análisis estructural de alto rendimiento (screening): procesar lotes de secuencias de 64 a 1.024 residuos con ESMFold-Fast permite reducciones de latencia de hasta 4,77× sin CUDA Graphs y 11,82× con CUDA Graphs en RTX 4090, lo que acelera la clasificación estructural masiva de candidatos.
- Predicción en tiempo casi interactivo durante investigación: en una H100 SXM, la medianía de inferencia a 1.024 residuos pasa de 18,59 s a 5,26 s, adecuada para exploración iterativa de variantes.
- Evaluación de mutantes y diseño de proteínas: con ESMFold-Fast se pueden comparar estructuras de variantes de una misma cadena sin recurrir a MSA, lo que permite pipelines de diseño computacional con menor coste de preprocesamiento.
- Integración en flujos de trabajo con Transformers: el modelo se carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` y devuelve PDB mediante `infer_pdb`, lo que facilita encajarlo en scripts existentes de biología estructural.
- Aceleración de predicciones repetidas del mismo tamaño: con `use_graph=True` y CUDA Graphs se reduce el coste de repetición en caliente, útil en pipelines que predicen muchas secuencias de la misma longitud.
- Validación y reproducibilidad frente a ESMFold estándar: la coincidencia en 432/432 pruebas permite sustituir el modelo base en pipelines existentes sin reentrenamiento.
- Docencia e infraestructura limitada: en una RTX 4090, la medianía a 1.024 residuos baja de 46,49 s a 9,75 s, lo que hace viable ejecutar análisis estructurales en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

Los datos de rendimiento publicados comparan ESMFold-Fast frente a ESMFold estándar, con medias geométricas en 12 longitudes de 64 a 1.024 residuos, una cadena, un recycle y precisión equivalente.

| GPU | Sin graphs · máximo | Sin graphs · media | CUDA Graphs · máximo | CUDA Graphs · media |
|---|---:|---:|---:|---:|
| A100 SXM4 | 3,64× | 2,11× | 5,49× | 2,94× |
| H100 SXM | 3,54× | 1,96× | 4,35× | 2,74× |
| RTX 4090 | 4,77× | 2,24× | 11,82× | 4,00× |
| B200 | 3,60× | 2,01× | 3,64× | 2,62× |

Medianía de tiempo de inferencia a 1.024 residuos:

| GPU | ESMFold estándar | ESMFold Fast sin graphs |
|---|---:|---:|
| A100 SXM4 | 36,22 s | 9,96 s |
| H100 SXM | 18,59 s | 5,26 s |
| RTX 4090 | 46,49 s | 9,75 s |
| B200 | 11,91 s | 3,31 s |

Precisión: coincidencia dentro de tolerancias en 432/432 pruebas (108 estructuras de rayos X, cuatro GPUs, métricas Cα lDDT, RMSD y TM-score) y salidas idénticas con y sin CUDA Graphs en 124/124 pruebas. No se publican benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada no publicada en la información disponible; el repositorio ocupa 8,4 GB en disco y los pesos completos suman 3.527.666.234 parámetros.
- GPUs validadas en los benchmarks: A100 SXM4, H100 SXM, RTX 4090 y B200.
- Cabe en GPU de consumo (RTX 4090) para las configuraciones optimizadas de 32 a 1.024 residuos según la model card.
- Entorno: Python 3.11 en Linux con driver NVIDIA compatible con CUDA 13.
- Dependencias de inferencia: `torch==2.14.1` (índice cu130), `transformers==4.57.1`, `accelerate==1.11.0`, `safetensors==0.8.0`, `biopython==1.89`, `scipy==1.17.1`, `numpy==2.4.6`.
- Carga: `AutoModel.from_pretrained("islamassanov/ESMFold-Fast", trust_remote_code=True, device_map={"": "cuda:0"}).eval()`.
- Opciones de despliegue: `transformers` con código personalizado; CUDA Graphs opcional mediante `infer_pdb(sequence, use_graph=True)`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: medianía de 9,96 s (A100), 5,26 s (H100), 9,75 s (RTX 4090) y 3,31 s (B200) a 1.024 residuos. El throughput no se publica explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (residuos) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold-Fast (este) | 3.527.666.234 | 32–1.024 optimizado | Hasta 4,77× eager y 11,82× CUDA Graphs sobre ESMFold v1 en RTX 4090 | MIT | Hugging Face (`islamassanov/ESMFold-Fast`) |
| ESMFold v1 (`biohub/esmfold_v1`) | Espacio de parámetros del base model | Cadenas largas (no detallado) | Referencia base | MIT (según archivo enlazado por el autor) | Hugging Face |
| AlphaFold2 | no disponible | no disponible | no disponible | no disponible | Público fuera de este sumario |
| AlphaFold3 | no disponible | no disponible | no disponible | no disponible | Público fuera de este sumario |

## Limitaciones y advertencias

- Optimizado solo para cadenas únicas sin relleno de 32 a 1.024 residuos con un recycle; el resto de configuraciones cae a inferencia estándar de Transformers sin aceleración.
- Las ganancias de CUDA Graphs corresponden a repetición en caliente y excluyen el coste de configuración.
- Requiere `trust_remote_code=True`, lo que ejecuta código del repositorio; revisar el código antes de usarlo en entornos de producción.
- Dependencia estricta de versiones (Python 3.11, CUDA 13, `torch 2.14.1`, `transformers 4.57.1`); incompatibilidades pueden provocar fallos o desactivar las optimizaciones.
- No se han publicado datos de sesgos ni de riesgos de alucinación aplicables a este dominio biológico en la información disponible.
- La comparación de precisión se realizó sobre 108 estructuras de rayos X; fuera de ese conjunto, la concordancia con ESMFold estándar debería verificarse empíricamente.
- La licencia MIT del repositorio no exime de revisar las condiciones del modelo base `biohub/esmfold_v1` ni de las dependencias en uso comercial.
- No se publica información sobre cuantizaciones ni despliegue fuera de GPUs NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/islamassanov/ESMFold-Fast
- Modelo base: https://huggingface.co/biohub/esmfold_v1
- Publicación de ESMFold: https://doi.org/10.1126/science.ade2574
- Benchmarks de latencia (rutas citadas en la model card): `benchmarks/latency.csv` y `benchmarks/README.md` dentro del repositorio.
