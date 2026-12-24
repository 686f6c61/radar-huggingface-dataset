# Ceilinghans/CIPHER

## Resumen

CIPHER (Cross-Panel Integration of Proteomics for Histopathology-based Ecosystem Representation) es un modelo multimodal de extracción de características para el análisis de cáncer colorrectal, desarrollado por el usuario Ceilinghans y con código público en el repositorio MedCAI/CIPHER-public. Aprende representaciones tisulares definidas por proteómica espacial y las transfiere a imágenes histopatológicas rutinarias teñidas con H&E, con el objetivo de identificar ecosistemas tisulares con valor pronóstico.

El modelo se compone de dos piezas: CIPHER-SP, un checkpoint de proteómica espacial entrenado sobre esquemas de canales CODEX/ORION (1,47 GB), y CIPHER-HE, un adaptador LoRA de 10 MB que se aplica sobre el backbone UNI2-h para generar características cross-modales normalizadas de 512 dimensiones o características adaptadas del backbone de 1.536 dimensiones. El pipeline es de extracción de características (`feature-extraction`) y trabaja sobre parches TIFF de 224×224 píxeles.

Es relevante porque propone trasladar la información biológica de la proteómica espacial (que requiere ensayos caros) a imágenes H&E de bajo coste, un caso de integración cross-modal aplicable a investigación traslacional. No obstante, es software de investigación sin validación clínica, sin licencia publicada y sin métricas de benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multimodal en PyTorch (detalles de capas no disponibles); CIPHER-HE usa UNI2-h como backbone con adaptador LoRA |
| Parametros totales | No disponible (checkpoint CIPHER-SP de 1.474.240.075 bytes; adaptador LoRA de 9.992.877 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada por parche TIFF de canales × 224 × 224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio visual/multimodal, sin capacidades de lenguaje descritas) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (checkpoints basados en pickle); JSON de esquema para la metadata |

## Arquitectura y entrenamiento

CIPHER-SP procesa parches de proteómica espacial en formato TIFF con forma `channels x 224 x 224`, con los canales ordenados según el esquema CODEX/ORION compartido del repositorio de código. El objetivo es aprender representaciones tisulares definidas por proteínas que puedan transferirse posteriormente a histopatología rutinaria. La salida del pipeline puede ser del tipo `mean_patch` a nivel de parche.

CIPHER-HE no incluye pesos base: es un adaptador LoRA que debe combinarse con los pesos originales de UNI2-h, que el usuario debe obtener por separado bajo sus propios términos de acceso y licencia. Con `--feature-type projected` produce características cross-modales normalizadas de 512 dimensiones; con `--feature-type backbone` devuelve las 1.536 dimensiones adaptadas del backbone UNI2-h. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; la model card menciona un manuscrito asociado sobre identificación de ecosistemas tisulares pronósticos en cáncer colorrectal.

## Capacidades

- Extracción de características a partir de parches de proteómica espacial (CODEX/ORION) con CIPHER-SP.
- Generación de representaciones tisulares en formato `mean_patch` tras procesar un manifiesto de parches.
- Extracción de características histopatológicas H&E mediante adaptador LoRA sobre UNI2-h.
- Proyección cross-modal a un espacio normalizado de 512 dimensiones.
- Alternativa de 1.536 dimensiones adaptadas del backbone para análisis más ricos.
- Procesamiento por lotes recursivo de directorios de parches (`--recursive`).
- Inferencia en GPU (`--device cuda`).
- No se describen capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión general.

## Casos de uso

- Identificación de ecosistemas tisulares pronósticos en cáncer colorrectal: usar CIPHER-SP para caracterizar parches de proteómica espacial equilibrados por CODEX/ORION y analizar su relación con supervivencia o progresión.
- Traslado de conocimiento proteómico a H&E: aplicar CIPHER-HE sobre parches H&E rutinarios para obtener representaciones cross-modales de 512 dimensiones que aproximan información de proteómica espacial sin nuevos ensayos.
- Investigación traslacional oncológica: exportar características de 1.536 dimensiones del backbone adaptado para análisis aguas abajo como clustering de muestras, clasificación de subtipos o modelos de supervivencia.
- Análisis de cohortes de patología digital: procesar por lotes directorios de parches recursivamente con `--recursive` en pipelines de investigación con GPU.
- Construcción de datasets de features para modelos predictivos: almacenar `patch_features.pt` como entrada de modelos aguas abajo en investigación de biomarcadores.
- Estudio de discretización y comparación de paneles de canales: usar `share_schema.json` para estandarizar el orden de canales entre experimentos CODEX/ORION.
- Evaluación comparativa de modalidades: contrastar las características proyectadas a 512 dimensiones con las del backbone de 1.536 dimensiones para elegir representación en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint CIPHER-SP ocupa 1,47 GB en disco, lo que sugiere requerimientos moderados de VRAM (estimación no publicada, no verificable).
- GPU recomendadas: no disponibles; la model card indica `--device cuda`, sin listar modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; dado el tamaño del checkpoint, es plausible en tarjetas consumer de gama alta, pero no hay datos oficiales.
- Despliegue: no hay guía para vLLM, llama.cpp, Ollama o TGI. El uso previsto es mediante scripts del repositorio GitHub (`extract_features.py` y el comando `cipher-he`).
- Latencia y throughput: no disponibles.
- Advertencia de carga: los checkpoints son archivos `.pt` de PyTorch que pueden usar deserialización basada en pickle; descargarlos solo desde el repositorio oficial.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de benchmarks que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Es software de investigación y no ha sido validado como sistema de apoyo a decisiones clínicas.
- Licencia no declarada: no es seguro su uso comercial ni la redistribución; verificar términos antes de cualquier despliegue.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que no aplica el soporte multilingüe habitual.
- Riesgo de sesgo: no documentado, pero los datasets de patología suelen estar sesgados por el centro de origen y la selección de cohortes.
- Riesgo de alucinación: no aplica en sentido clásico de LLM, pero las representaciones pueden producir asimetrías o artefactos en clasificación aguas abajo sin validación clínica.
- Dependencia externa: CIPHER-HE necesita los pesos base de UNI2-h obtenidos por separado bajo sus propios términos de acceso y licencia; el uso combinado debe cumplir ambas licencias.
- Los checkpoints no contienen datos de pacientes, diapositivas, parches ni imágenes, pero las salidas de características derivadas de datos sensibles pueden requerir tratamiento confidencial.
- Riesgo de seguridad en la carga: los archivos `.pt` pueden usar `pickle`; descargarlos solo del repositorio oficial de Hugging Face y evitar copias de terceros.
- Contexto y entrada restringidos: los parches deben ser TIFF con forma `channels x 224 x 224` y el orden de canales debe seguir los esquemas del repositorio de código.
- Detalles de entrenamiento y benchmarks ausentes en la información disponible; la evaluación de rendimiento debe hacerse por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/Ceilinghans/CIPHER
- Repositorio de código y tutoriales: https://github.com/MedCAI/CIPHER-public
- Manuscrito asociado (citación formal pendiente de publicación): *Spatial proteomics-informed histopathology identifies prognostic tissue ecosystems in colorectal cancer.*
