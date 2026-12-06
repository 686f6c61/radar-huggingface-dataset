# emulsazib/AETHER-LightGBM

## Resumen

AETHER-LightGBM es un modelo de clasificación tabular basado en gradient boosting (LightGBM) desarrollado por Sazib (@emulsazib) como componente del proyecto AETHER, un trabajo de fin de carrera sobre análisis automatizado de malware con IA explicable. El modelo identifica el formato de fichero de una muestra entre 40 clases (desde `pe_exe` y `elf` hasta `powershell` y `ooxml_excel_macro`) a partir de 1.510 características de análisis estático generadas por el pipeline AETHER, sin ejecutar nunca la muestra.

Es relevante porque demuestra que un GBDT clásico puede alcanzar precisión casi perfecta en una tarea de enrutamiento de muestras dentro de un pipeline de ciberseguridad, sirviendo como baseline reproducible y ligero frente a alternativas de deep learning. No es un detector de malware: todas las muestras de entrenamiento son maliciosas y el objetivo es `meta_detected_format`, no la clasificación benigno/malicioso.

El modelo se distribuye como fichero de texto de LightGBM (17.800 árboles) con licencia Apache-2.0, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM multiclass GBDT (`objective=multiclass`) |
| Parametros totales | no disponible (17.800 árboles, 445 rondas × 40 clases) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 1.510 características float32) |
| Tipos de cuantizacion | no disponible (modelo de árboles, no requiere cuantización) |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | apache-2.0 |
| Formato de pesos | fichero de texto LightGBM (`aether_lightgbm.txt`) |

## Arquitectura y entrenamiento

El modelo es un gradient boosting de árboles de decisión multiclase implementado con LightGBM 4.7.0. La entrada es un vector de 1.510 características float32 extraídas mediante análisis estático por el pipeline AETHER, agrupadas por prefijo: 512 `byte_` (histograma y estadísticas de bytes), 192 `vocab_` (API names, permisos APK, keywords), 147 `pe_` (cabeceras, secciones, imports), 118 `apk_`/`jar_`, 64 `scr_`, 57 `pdf_`, 46 `arc_`, 69 `elf_`/`macho_`, 41 `dis_`/`func_` (estadísticas de código vía Capstone), 84 `ioc_`/`yara_`/`str_`/`strapi_` y 31 `gen_`/`went_`/`region_`/`size`. Los valores `NaN` indican "no aplicable" y las características no se escalan.

El entrenamiento usó 20.342 muestras de entrenamiento, 2.540 de validación y 2.546 de test del dataset `emulsazib/AETHER-Malware-Dataset` (config `lightgbm`). Se aplicó early stopping sobre `multi_logloss` en validación, con mejor iteración en 445. Hiperparámetros: `learning_rate=0.03`, `num_leaves=63`, `max_depth=10`, `min_data_in_leaf=30`, `feature_fraction=0.8`, `bagging_fraction=0.8`, `bagging_freq=5`, `lambda_l1=0.5`, `lambda_l2=2.0`, `max_bin=255`, `seed=42`. No se documenta uso de RLHF ni DPO (no aplica a este tipo de modelo).

## Capacidades

- Clasificación de formato de fichero en 40 clases a partir de características estáticas.
- Manejo nativo de valores ausentes (`NaN`) como "no aplicable", lo que permite clasificar muestras de formatos con grupos de características incompletos.
- Predicción probabilística multiclase (softmax sobre 40 clases), con soporte para `top_k` en el helper de inferencia.
- Procesamiento de muestras sin ejecución (análisis estático puro), apto para entornos aislados.
- Integración con el pipeline AETHER para enrutamiento de muestras al analizador adecuado.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador tabular.

## Casos de uso

- Enrutamiento de muestras en un pipeline de malware: dado un fichero desconocido, extraer sus características AETHER y usar el modelo para decidir qué analizador específico (PE, ELF, PDF, Office, script) debe procesarlo a continuación.
- Triaje previo en un sandbox: clasificar el formato antes de la ejecución dinámica para asignar el entorno y las herramientas de instrumentación correctas, reduciendo tiempo y coste por muestra.
- Verificación de coherencia de formato: contrastar la extensión declarada o la detección por magic bytes con la predicción del modelo, señalando posibles muestras ofuscadas o mal etiquetadas.
- Baseline en investigación de malware format-aware: comparar nuevas arquitecturas (transformers sobre bytes, CNN sobre binarios) contra un GBDT ligero y reproducible con métricas publicadas.
- Filtrado de datasets: clasificar grandes corpus de MalwareBazaar por formato para construir subconjuntos equilibrados o estratificados en estudios posteriores.
- Enriquecimiento de alertas SOC: añadir la etiqueta de formato predicha a las alertas generadas por el pipeline para facilitar la priorización y el análisis por parte de analistas.
- Docencia y reproducibilidad: servir como ejemplo completo de pipeline de análisis estático con IA explicable, dado su bajo coste computacional y su licencia permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (2.546 muestras) del dataset AETHER-Malware-Dataset:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9976 |
| Weighted F1 | 0,9971 |
| Macro F1 (30 clases presentes en test) | 0,8918 |
| Balanced accuracy | 0,8953 |
| Log loss | 0,0141 |

Desglose por clase en las clases con menor rendimiento:

| Clase | Soporte en test | F1 |
|---|---|---|
| `hta` | 1 | 0,00 |
| `text` | 1 | 0,00 |
| `vbscript` | 1 | 0,00 |
| `batch` | 9 | 0,89 |
| `shell` | 13 | 0,90 |
| `javascript` | 65 | 0,97 |

El autor advierte que la accuracy está inflada por el desequilibrio del test: las clases mayoritarias (`pe_dll` 614, `jpeg` 574, `elf` 560, `pe_exe` 277, `png` 163) se clasifican de forma casi perfecta. Diez clases (`appledouble`, `autoit`, `bzip2`, `empty`, `macho`, `ooxml_excel_macro`, `rtf`, `sct`, `tar`, `zsh`) no tienen muestras en test, por lo que su rendimiento no está medido. Promediando sobre las 40 etiquetas, el macro F1 cae a 0,669. Las métricas no están verificadas de forma independiente (`verified: false`).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de 17.800 árboles en formato texto; cabe holgadamente en memoria RAM de un portátil convencional (repo de 0,0 GB).
- VRAM: no requiere GPU para inferencia; puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no aplica. Cualquier GPU es innecesaria; el cuello de botella es la extracción de las 1.510 características AETHER, no la predicción.
- Cabe en cualquier GPU consumer, pero no se aprovecha de ella.
- Despliegue: librería `lightgbm` de Python, con helper `inference.py` incluido en el repo; también puede servirse mediante FastAPI o similar envolviendo el `Booster`. No aplica vLLM, TGI, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput: no disponibles en la información proporcionada. Por la naturaleza del modelo, se espera latencia de milisegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, un GBDT de LightGBM para clasificación tabular de malware estático se sitúa frente a alternativas como XGBoost o CatBoost sobre las mismas características, o frente a clasificadores basados en deep learning sobre bytes crudos (p. ej. MalConv), pero no se aportan datos de rendimiento de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHER-LightGBM | no disponible (17.800 árboles) | no aplica (tabular) | Accuracy 0,9976 en test AETHER | Apache-2.0 | Hugging Face |
| Alternativas GBDT (XGBoost, CatBoost) | no disponible | no aplica | no disponible | permisivas | amplia |
| Clasificadores deep learning sobre bytes (MalConv y similares) | no disponible | no disponible | no disponible | variable | variable |

## Limitaciones y advertencias

- No es un detector de malware: todas las muestras de entrenamiento son maliciosas y el objetivo es el formato, no la benignidad. Usarlo como clasificador benigno/malicioso produciría resultados inválidos.
- Requiere el vector de 1.510 características del pipeline AETHER; no acepta ficheros crudos. Sin ese pipeline, el modelo no es utilizable directamente.
- La accuracy de 0,9976 está inflada por el fuerte desequilibrio del test; el macro F1 realista sobre 40 clases es 0,669 y el macro F1 sobre las 30 clases presentes es 0,8918.
- Diez clases no tienen muestras de test; su rendimiento es desconocido y podría ser deficiente en producción.
- Clases con soporte mínimo (1 muestra) muestran F1 de 0,00; el modelo puede fallar en formatos poco representados.
- Riesgo de sesgo hacia los formatos dominantes del dataset (PE, ELF, imágenes), con menor fiabilidad en scripts y formatos minoritarios.
- Las métricas no han sido verificadas de forma independiente (`verified: false`); proceden únicamente del autor.
- El dataset de entrenamiento proviene de MalwareBazaar, lo que puede introducir sesgos de selección y de distribución temporal.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y no debe ser el único control de seguridad en producción.
- Documentación y etiquetas en inglés; no hay soporte multilingüe más allá de las etiquetas de clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emulsazib/AETHER-LightGBM
- Dataset AETHER-Malware-Dataset: https://huggingface.co/datasets/emulsazib/AETHER-Malware-Dataset
- Perfil del autor: https://huggingface.co/emulsazib
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
