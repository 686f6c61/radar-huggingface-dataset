# Asfarhad/HiReMRI-PC96

## Resumen

HiReMRI PC96 es un modelo de compresión de imagen médica desarrollado por Asfarhad (repositorio asociado: AliSajedifar/HiReMRI) que comprime de forma conjunta cuatro contrastes de resonancia magnética cerebral (t1n, t1c, t2w, t2f) co-registrados en 3D. Se trata de un códec neuronal basado en un modelo hiperprior 3D que reconstruye un volumen base y aplica dos transformadas residuales para corregir el error a escalas progresivamente más finas (rejillas de latentes de cuarto y medio de resolución).

El modelo cuenta con 11.649.083 valores almacenados en un único archivo Safetensors (11.442.228 parámetros aprendidos y 206.855 elementos en 12 búferes persistentes), organizados en cuatro módulos: `parent.` (análisis conjunto, hiperprior, modelos de entropía y síntesis), `side4.` y `side2.` (correcciones residuales) y `head.` (predicción de probabilidad condicional). Fue entrenado con el conjunto de entrenamiento de gliomas adultos de BraTS 2023.

Es relevante porque demuestra una tasa de compresión de 0,2083 bits por escalar original con 40,03 dB de Full PSNR y 0,9896 de Full SSIM en 189 exploraciones de 170 pacientes, un resultado notable para compresión de volúmenes MRI 3D multicontraste. No obstante, el modelo publicado no es un sistema completo de códec: solo incluye los pesos neuronales y los búferes de entropía base, y requiere componentes externos para codificar y decodificar flujos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal 3D con hiperprior y dos transformadas residuales jerárquicas (rejillas de latentes 8³ y 16³, 16 canales cada una) |
| Parametros totales | 11.442.228 parámetros aprendidos (11.649.083 valores almacenados, incluyendo 206.855 elementos en 12 búferes persistentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de compresión de imagen, no de texto) |
| Tipos de cuantizacion | Cuantización dura en el volumen base y latentes continuos en las transformadas residuales; no se documentan otros esquemas de cuantización de pesos |
| Idiomas soportados | No disponible (modelo de imagen médica, sin capacidades lingüísticas) |
| Licencia | Pesos: sin licencia de reutilización separada concedida, autorizados para investigación no comercial. Software fuente: Apache 2.0. Datos BraTS: CC BY-NC 4.0 |
| Formato de pesos | Safetensors (`model.safetensors`), con `config.json` que mapea cada prefijo a su módulo |

## Arquitectura y entrenamiento

HiReMRI emplea una arquitectura de códec de imagen neuronal con hiperprior 3D. El módulo `parent.` (11.243.652 parámetros) realiza el análisis conjunto de los cuatro contrastes, el modelo hiperprior, los modelos de entropía y la síntesis del volumen base. Sobre ese volumen base actúan dos transformadas residuales: `side4.` (43.328 parámetros), que corrige a cuarto de resolución de la rejilla latente, y `side2.` (29.376 parámetros), que corrige a media resolución. El módulo `head.` (125.872 parámetros) predice probabilidades condicionales para el segundo residual. Los latentes residuales tienen 16 canales sobre rejillas de 8³ y 16³.

El entrenamiento se realizó con el conjunto de entrenamiento de gliomas adultos de BraTS 2023. La variante PC96 empareja el segundo codificador residual en la actualización 96 con la transformada de síntesis original, y la configuración central usó un factor de paso final de 1,0. No se documenta el número total de tokens o volúmenes de entrenamiento, ni si hubo etapas de RLHF/DPO (no aplicables a un códec de imagen). El autor advierte que algunos componentes heredados tienen registros de exposición de entrenamiento incompletos, por lo que no puede certificarse la independencia de la cohorte de evaluación.

## Capacidades

- Compresión conjunta de cuatro contrastes de MRI cerebral 3D co-registrados en el orden t1n, t1c, t2w, t2f.
- Reconstrucción de un volumen base mediante hiperprior 3D con cuantización dura.
- Corrección jerárquica del error mediante dos transformadas residuales a escalas progresivamente más finas.
- Predicción de probabilidades condicionales para codificación aritmética (módulo `head.` con contexto de 113 canales en la primera pasada de codificación).
- Ejecución en CPU con PyTorch 2.9.1+cpu, torchvision 0.24.1+cpu, NumPy 1.26.4, compressai 1.2.8 y safetensors 0.8.0.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Compresión de archivos de resonancia magnética cerebral en investigación: el códec reduce cuatro contrastes co-registrados a 0,2083 bits por escalar original con 40,03 dB de Full PSNR, adecuado para almacenar cohortes de estudio en entornos de investigación con restricciones de espacio.
- Telemedicina y transmisión remota de estudios MRI: la tasa de compresión permite transferir volúmenes 3D multicontraste por redes de ancho de banda limitado, siempre que se disponga de los componentes externos de codificación y decodificación.
- Reproducción de experimentos académicos: el ejemplo en CPU con tensor sintético de 1×4×32×32×32 permite verificar la carga estricta de los cuatro módulos y la ejecución de las transformadas residuales sin necesidad de datos clínicos.
- Investigación en códecs neuronales de imagen médica: los pesos sirven como punto de partida para estudiar hiperpriors 3D, transformadas residuales jerárquicas y modelos de entropía en compresión de volúmenes.
- Evaluación comparativa de métodos de compresión: los resultados históricos (0,2083 bpp, 40,03 dB PSNR, 0,9896 SSIM en 189 exploraciones) permiten contrastar nuevos códecs frente a esta referencia.
- Integración en pipelines de investigación con requisitos de reproducibilidad: el repositorio fija una revisión de código concreta (eb0e7b81d76447ee6d66a9a1725c8d5052e78413) y sumas SHA256 verificables para los archivos de pesos y configuración.

## Benchmarks y rendimiento

Resultados históricos del sistema completo en la configuración central, medidos sobre 189 exploraciones de 170 pacientes (BraTS 2023):

| Metrica | Valor |
|---|---|
| Bits por escalar original | 0,2083 |
| Full PSNR | 40,03 dB |
| Full SSIM | 0,9896 |
| Exploraciones evaluadas | 189 (170 pacientes) |

El autor advierte que estas son mediciones históricas del sistema completo y que el ejemplo de componentes publicado no puede reproducirlas. No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,4 millones de parámetros en fp32 el modelo ocupa aproximadamente 46 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo oficial está probado en CPU (Linux x86-64, glibc 2.34 o superior, Python 3.12).
- Cabe en GPU consumer: sí, dado el tamaño reducido de los pesos; no se documentan requisitos específicos de VRAM para volúmenes de entrada reales.
- Opciones de despliegue: ejecución directa con PyTorch (probado con torch 2.9.1+cpu y torchvision 0.24.1+cpu); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un códec de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, el modelo pertenece a la categoría de códecs neuronales de imagen médica basados en hiperpriors (familia Ballé/CompressAI), pero no se dispone de cifras de rendimiento de alternativas concretas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiReMRI PC96 | 11,4 M | No aplica | 0,2083 bpp, 40,03 dB PSNR, 0,9896 SSIM | Investigación no comercial (pesos); Apache 2.0 (código) | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es lossy: la compresión introduce pérdida de información, y no se ha evaluado la seguridad diagnóstica ni la equivalencia clínica.
- El repositorio no contiene un códec completo: la codificación y decodificación independientes requieren perfiles de cuantización residual, asignaciones y tablas de probabilidad, búsqueda de símbolos del codificador, selección de bitstream, helpers de codificación nativa y máscaras de soporte, workers de productor y receptor, paquete receptor compartido, constructor de contexto causal, registros de admisión de entrada y runtime numérico fijado.
- No se incluyen exploraciones, máscaras, flujos de examen ni registros de pacientes.
- La independencia de la cohorte de evaluación no puede certificarse porque algunos componentes heredados tienen registros de exposición de entrenamiento incompletos.
- Los pesos se ofrecen para investigación no comercial y no se concede una licencia de reutilización separada; el software fuente está bajo Apache 2.0 y los datos BraTS bajo CC BY-NC 4.0.
- El ejemplo oficial no reproduce las métricas históricas del sistema completo y no genera archivos comprimidos.
- No se documentan sesgos conocidos ni riesgo de alucinación en el sentido de modelos generativos de texto, pero al ser un modelo de reconstrucción lossy existe riesgo de artefactos de reconstrucción en tejido patológico no evaluado.
- No hay soporte multilingüe ni de texto; el modelo está especializado exclusivamente en MRI cerebral 3D de cuatro contrastes.
- El pipeline de Hugging Face no está disponible y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asfarhad/HiReMRI-PC96
- Archivo de pesos: https://huggingface.co/Asfarhad/HiReMRI-PC96/blob/main/model.safetensors
- Configuración: https://huggingface.co/Asfarhad/HiReMRI-PC96/blob/main/config.json
- Ejemplo en CPU: https://huggingface.co/Asfarhad/HiReMRI-PC96/blob/main/example.py
- Repositorio GitHub (revisión probada): https://github.com/AliSajedifar/HiReMRI/tree/eb0e7b81d76447ee6d66a9a1725c8d5052e78413
- Documentación de método: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/docs/METHOD.md
- Resultados de benchmarks: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/docs/BENCHMARKS.md
- Licencia del software: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/LICENSE
- Release v0.1.0: https://github.com/AliSajedifar/HiReMRI/releases/tag/v0.1.0
- BraTS 2023 (Synapse): https://www.synapse.org/Synapse:syn51514132.1
- BraTS (Synapse): https://www.synapse.org/Synapse:syn51156910/wiki/
- Términos de acceso BraTS: https://www.synapse.org/Synapse:syn51156910/wiki/627000
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- BraTS 2023 Cluster of Challenges (Zenodo): https://zenodo.org/records/7837974
- MedPerf (2023): https://doi.org/10.1038/s42256-023-00652-2
