# batmanLab/Mammo-FM

## Resumen

Mammo-FM es un modelo fundacional de visión-lenguaje especializado en imagen mamográfica, desarrollado por el laboratorio batmanLab. Resuelve un problema concreto: unificar en un único modelo tareas de diagnóstico (clasificación de lesiones), pronóstico (riesgo de cáncer a 1–5 años) y generación de informes radiológicos fundamentados, algo que tradicionalmente requería modelos separados y específicos por tarea. Se distribuye a través de Hugging Face con el pipeline de `zero-shot-classification` y un paquete Python propio (`mammofm`) que orquesta los checkpoints.

El modelo se apoya en Mammo-CLIP (MICCAI 2024) como base de representación imagen-texto y añade cabezas específicas por tarea. Trabaja con mamografías en formato DICOM a una resolución de entrada de 1520 × 912 píxeles y, para pronóstico e informes, requiere las cuatro vistas estándar de un examen (LMLO, LCC, RMLO, RCC). El repositorio ocupa 14,5 GB y la licencia es una licencia académica personalizada que restringe el uso clínico.

Su relevancia actual radica en que es uno de los pocos modelos fundacionales de dominio médico específicos de mama que integran diagnóstico, pronóstico y reporting en una sola familia de checkpoints, con soporte para múltiples datasets públicos de referencia (RSNA, VinDr, CMMD, NLBREAST, LUMINA). No obstante, está marcado explícitamente como uso exclusivo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder basado en Mammo-CLIP, con cabezas específicas por tarea (diagnóstico, pronóstico, reporting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto; el generador de informes usa Llama-3.1-8B-Instruct como base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Custom Academic License for model weights (licencia académica personalizada, uso solo de investigación) |
| Formato de pesos | safetensors |
| Resolución de entrada | 1520 × 912 píxeles |
| Vistas requeridas | 1 imagen para diagnóstico/features; 4 vistas (LMLO, LCC, RMLO, RCC) para pronóstico e informes |
| Formatos de entrada | DICOM o PNG preprocesado |
| Aceleración | CUDA si está disponible, si no CPU |
| Tamaño del repositorio | 14,5 GB |

## Arquitectura y entrenamiento

Mammo-FM se construye sobre Mammo-CLIP, un encoder imagen-texto entrenado con pares de mamografías e informes radiológicos, lo que proporciona representaciones alineadas entre imagen y lenguaje. Sobre esa base, el repositorio distribuye checkpoints específicos por tarea: modelos de diagnóstico con tres modos de evaluación (zero-shot, linear probe y fine-tuning completo), un modelo de pronóstico que estima probabilidades de riesgo a horizontes de 1 a 5 años, y un módulo de generación de informes fundamentados (Mammo-GRG) que utiliza Llama-3.1-8B-Instruct como modelo de lenguaje base.

El pipeline de inferencia exige un preprocesado específico de la mamografía (conversión desde DICOM y normalización a 1520 × 912). El pronóstico y la generación de informes operan sobre las cuatro vistas de un mismo examen, agregando información multi-vista. La generación de informes requiere acceso aprobado al modelo Llama-3.1-8B-Instruct de Meta y una sesión autenticada en Hugging Face, o bien un directorio local del modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de representaciones de imagen mamográfica, antes y después de pooling.
- Diagnóstico por imagen única en modo zero-shot, linear probe y fine-tuning completo, sobre los datasets RSNA, VinDr, CMMD, NLBREAST y LUMINA.
- Pronóstico de riesgo de cáncer de mama a horizontes de 1 a 5 años a partir de las cuatro vistas de un examen (probabilidades no calibradas).
- Generación de informes radiológicos fundamentados (grounded reporting) junto con los hallazgos del clasificador asociado.
- Preprocesado automático de DICOM a imagen lista para inferencia.
- Procesamiento local de imágenes e informes, sin dependencia de APIs externas para el reporting.
- Interfaz de línea de comandos (`mammofm exam`) para ejecutar pronóstico e informe en un solo paso.
- No dispone de tool calling, capacidades de agente ni soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en cribado de cáncer de mama: usar `mf.diagnosis` en modo zero-shot para evaluar la capacidad de generalización del modelo sobre cohortes nuevas sin reentrenamiento, comparando con baselines supervisados.
- Estudios de pronóstico a largo plazo: aplicar `mf.prognosis` sobre las cuatro vistas de un examen para obtener probabilidades de riesgo a 1–5 años y analizar su valor predictivo en cohorts retrospectivas.
- Generación asistida de informes en investigación: emplear `mf.report_gen` para producir borradores de informe fundamentados y estudiar su concordancia con informes radiológicos reales, siempre en entorno de investigación.
- Extracción de embeddings para modelos aguas abajo: usar `mf.features` para obtener representaciones de mamografías y entrenar clasificadores ligeros (linear probe) sobre ellas en tareas específicas.
- Evaluación comparativa entre datasets: aprovechar el soporte nativo de RSNA, VinDr, CMMD, NLBREAST y LUMINA para medir robustez cruzada entre dominios de imagen mamográfica.
- Preprocesado estandarizado en pipelines de investigación: usar `mf.preprocess` para convertir DICOM a imágenes normalizadas de 1520 × 912 y garantizar consistencia entre experimentos.
- Automatización por lotes en servidores con GPU: ejecutar el CLI `mammofm exam` sobre directorios de exámenes para generar `report.json` y ficheros de riesgo de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 14,5 GB y la generación de informes añade el modelo Llama-3.1-8B-Instruct, lo que incrementa sustancialmente los requisitos.
- GPU recomendadas: no especificadas por el autor; se indica que CUDA se selecciona automáticamente si está disponible y que una GPU es muy recomendable para la generación de informes.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio y la dependencia de Llama-3.1-8B-Instruct sugieren que la generación de informes difícilmente cabrá en GPUs de consumo con poca VRAM, mientras que diagnóstico y extracción de features podrían ser viables en GPUs consumer de gama alta (no verificado).
- Opciones de despliegue: paquete Python `mammofm` (instalable con `pip install "mammofm[report,dicom]"`), CLI `mammofm exam`, y descarga de checkpoints bajo demanda con verificación SHA-256 y revisiones fijadas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mammo-FM | Fundacional visión-lenguaje específico de mama | Imagen 1520 × 912; 4 vistas para pronóstico/informe | Académica personalizada | Hugging Face + PyPI |
| Mammo-CLIP | Encoder imagen-texto para mamografías | Imagen mamográfica | no disponible | Referenciado como base de Mammo-FM |
| Modelos genéricos de visión médica (p. ej. basados en CLIP) | Visión-lenguaje generalista | Imagen genérica | variable | Amplia |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: los modelos no están aprobados para uso clínico ni para toma de decisiones médicas.
- Licencia académica personalizada que restringe el uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue.
- Las probabilidades de pronóstico son no calibradas, por lo que no deben interpretarse como riesgos absolutos sin post-procesado.
- Solo soporta inglés; no hay capacidades multilingües.
- Requiere el preprocesado específico del autor (1520 × 912); imágenes PNG deben llegar ya preprocesadas.
- La generación de informes depende de Llama-3.1-8B-Instruct y de acceso aprobado en Hugging Face, lo que añade una dependencia externa y requisitos de cómputo.
- Riesgo de alucinación inherente al componente de lenguaje en la generación de informes; los informes deben validarse por personal cualificado.
- No se documentan sesgos demográficos ni de adquisición; la generalización entre equipos y poblaciones no está garantizada.
- Cita obligatoria de Mammo-FM (arXiv:2512.00198) y Mammo-CLIP (arXiv:2405.12255) al usar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batmanLab/Mammo-FM
- Paper Mammo-FM: https://arxiv.org/abs/2512.00198
- Paper Mammo-CLIP (MICCAI 2024): https://arxiv.org/abs/2405.12255
- Repositorio GitHub: https://github.com/batmanlab/Mammo-FM
- Paquete PyPI: https://pypi.org/project/mammofm/
- Documentación del paquete Python: https://github.com/batmanlab/Mammo-FM/blob/main/docs/python-package.md
- Licencia: https://huggingface.co/batmanLab/Mammo-FM/blob/main/LICENSE
- Modelo base para reporting: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
