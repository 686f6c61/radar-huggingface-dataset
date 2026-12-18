# jasonwei1002/TALE

## Resumen

TALE (Two-stage Alignment Learning for ECG) es un modelo multimodal de representacion de electrocardiogramas desarrollado por jasonwei1002, asociado al articulo "Predictive Pretraining and Multi-Granularity ECG-Language Alignment for Generalizable ECG Interpretation", en revision en IEEE Transactions on Multimedia. El modelo combina un codificador ViT-S de ECG de 12 derivaciones con un codificador de texto MedCPT-Query-Encoder para alinear senales de ECG con informes clinicos en lenguaje natural.

La relevancia de TALE radica en su enfoque de dos etapas: primero un preentrenamiento auto-supervisado tipo JEPA (Joint Embedding Predictive Architecture) sobre MIMIC-IV-ECG, y despues un alineamiento contrastivo ECG-texto que emplea la superposicion de Jaccard de etiquetas diagnosticas para separar pares positivos, negativos suaves y negativos duros, junto con una perdida de autoconsistencia unimodal y una perdida a nivel de token que alinea palabras del informe con parches temporales del ECG.

El modelo esta orientado a investigacion en aprendizaje de representaciones de ECG y clasificacion zero-shot, no a uso clinico. El repositorio ocupa 0,7 GB y distribuye tres checkpoints en formato PyTorch (`.pth` y `.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (Vision Transformer Small) para ECG de 12 derivaciones + MedCPT-Query-Encoder para texto, con cabezas de proyeccion (ECGCLIP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: ECG de 12 derivaciones a 500 Hz durante 10 s, tensor 12 x 5000) |
| Tipos de cuantizacion | no disponible (pesos en precision completa PyTorch) |
| Idiomas soportados | no disponible (informes clinicos en ingles segun MIMIC-IV-ECG) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`tale_vit_small.pth`, `tale_vit_small_ecg_encoder.pth`, `jepa_vit_small_stage1.pt`) |

## Arquitectura y entrenamiento

TALE se entrena en dos etapas. La etapa 1 es un preentrenamiento auto-supervisado exclusivamente sobre ECG mediante JEPA, que predice parches enmascarados en el espacio latente usando MIMIC-IV-ECG. El checkpoint resultante (`jepa_vit_small_stage1.pt`, 129 MB) incluye codificador, predictor y codificador objetivo con EMA, sin estado del optimizador, y se usa como inicializacion de la etapa 2.

La etapa 2 alinea el codificador de ECG con informes de MIMIC-IV-ECG usando MedCPT-Query-Encoder como codificador de texto. La perdida contrastiva clasifica los pares dentro del batch en positivos, negativos suaves con peso reducido y negativos duros segun la superposicion de Jaccard de etiquetas diagnosticas. Se anaden una perdida de autoconsistencia unimodal y una perdida a nivel de token que alinea palabras del informe con parches temporales del ECG. El resultado es el modelo completo `ECGCLIP` (`tale_vit_small.pth`, 512 MB) y el codificador de ECG aislado (`tale_vit_small_ecg_encoder.pth`, 71 MB) para extraccion de caracteristicas y linear probing.

## Capacidades

- Clasificacion zero-shot de ECG de 12 derivaciones mediante similitud entre representaciones de ECG y etiquetas textuales.
- Extraccion de caracteristicas de ECG para linear probing y fine-tuning en tareas downstream.
- Alineamiento multimodal ECG-texto con granularidad de token (palabras del informe con parches temporales).
- Procesamiento de senales de 10 s a 500 Hz en el orden de derivaciones de MIMIC-IV-ECG (I, II, III, aVR, aVF, aVL, V1-V6), con normalizacion min-max por registro a [0, 1].
- Aprendizaje auto-supervisado reutilizable (checkpoint JEPA de etapa 1) para inicializar nuevos entrenamientos.
- No dispone de generacion de texto libre, tool calling, capacidades de agente ni soporte multilingue documentado.

## Casos de uso

- Clasificacion zero-shot de patologias en ECG: el modelo permite predecir diagnosticos sobre los seis conjuntos de test downstream sin fine-tuning, usando similitud entre el embedding del ECG y descripciones textuales de cada clase.
- Investigacion en representaciones de ECG: el codificador aislado (`tale_vit_small_ecg_encoder.pth`) sirve para extraer caracteristicas y evaluar su calidad mediante linear probing sobre datasets etiquetados.
- Inicializacion de modelos downstream: el checkpoint JEPA de etapa 1 puede reutilizarse como punto de partida para nuevos preentrenamientos o fine-tunings en dominios con menos datos etiquetados.
- Recuperacion cruzada ECG-informe: el alineamiento ECG-texto permite buscar informes similares a un ECG dado o viceversa, util para organizar bases de datos clinicas de investigacion.
- Estudio de alineamiento a nivel de token: la perdida token-parche permite analizar que segmentos temporales del ECG se asocian con terminos clinicos concretos, util en interpretabilidad.
- Validacion de pipelines de procesamiento de ECG: el codigo de evaluacion aplica el preprocesado exacto (incluido el intercambio aVL/aVF para datasets en orden estandar), lo que facilita reproducir resultados y comparar metodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo pesa 512 MB en precision completa, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas; el codificador aislado (71 MB) es aun mas ligero.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para entrenamiento o linear probing se recomienda una RTX 3090/4090 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el codigo de referencia es PyTorch puro (scripts `zeroshot_bootstrap.py`, `extract_features.py`, `linear_probe.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALE | no disponible (ViT-S + MedCPT) | ECG 12 x 5000 (10 s, 500 Hz) | Zero-shot y representacion ECG-texto | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son un dispositivo medico y no deben usarse para decisiones clinicas; su uso previsto es exclusivamente la investigacion.
- El modelo esta entrenado sobre MIMIC-IV-ECG, por lo que puede heredar sesgos de poblacion y de practica clinica de ese dataset.
- La entrada esta restringida a ECG de 12 derivaciones a 500 Hz durante 10 s en un orden de derivaciones concreto; otros formatos requieren preprocesado especifico (incluido el intercambio aVL/aVF).
- No se documentan capacidades de generacion de texto, agentes ni tool calling.
- Los idiomas soportados no estan disponibles; los informes de entrenamiento estan en ingles.
- El articulo esta en revision, por lo que los resultados y la documentacion pueden cambiar.
- No se han publicado benchmarks en la informacion disponible, lo que impide evaluar su rendimiento frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jasonwei1002/TALE
- Codigo: https://github.com/jasonwei1002/TALE
