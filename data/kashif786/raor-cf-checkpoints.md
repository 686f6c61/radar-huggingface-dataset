# Kashif786/raor-cf-checkpoints

## Resumen

`Kashif786/raor-cf-checkpoints` es un repositorio de puntos de control (checkpoints) publicados por Kashif Ali Turk y la Dra. Tafseer Ahmed (C-RAAT, Mohammad Ali Jinnah University, Karachi) como parte de un estudio sobre olvido catastrófico entre escrituras (cross-script catastrophic forgetting) durante el preentrenamiento continuado (CPT) de modelos multilingües tipo encoder. El repositorio no contiene un modelo único, sino 14 subcarpetas con checkpoints finales (`step_2000`) de XLM-R Base y mBERT 12L ajustados mediante CPT sobre hindi, urdu, sindhi, maratí, nepalí, árabe, persa y pastún, además de variantes con repetición de datos (replay) al 5 % y al 10 %.

El problema que aborda es la degradación de capacidades lingüísticas previas (especialmente urdú y hindi) al continuar el preentrenamiento en una escritura o idioma concreto, y evalúa si la mezcla de replay mitiga esa degradación. Los datos de la model card reportan caídas de rendimiento en urdú de hasta el 82,7 % tras CPT en hindi con XLM-R, y una reducción de la intrusión de escritura devanagari del 63,5 % al 0,1 % al añadir un 5 % de replay en una de las configuraciones.

Es relevante porque acompaña al corpus descontaminado de 10 idiomas `Kashif786/multilingual-cf-cpt-10lang` y a la suite de análisis `analysis/analyze_and_verify.py`, que reproduce las métricas principales del estudio en CPU en menos de 3 segundos, lo que permite verificar los hallazgos sin GPU. El pipeline declarado en Hugging Face no está disponible y el repositorio ocupa 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R Base y mBERT 12L), con tareas de masked language modeling |
| Parametros totales | No disponible de forma explícita; los checkpoints provienen de XLM-R Base y mBERT 12L |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible como listado oficial; el estudio cubre hindi, urdu, sindhi, maratí, nepalí, árabe, persa y pastún, con evaluación de transferencia a bengalí, tamil y ruso |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints se basan en dos familias de encoders multilingües con cabecera de masked language modeling: XLM-R Base (10 subcarpetas: hindi, urdu, sindhi, maratí, nepalí, árabe, persa y pastún en configuración C1, más variantes de replay al 5 % para hindi y sindhi) y mBERT de 12 capas (4 subcarpetas: hindi C1, sindhi C1, sindhi extendido a 10k pasos en C2 y sindhi con replay al 10 %). El entrenamiento consiste en preentrenamiento continuado (CPT) sobre corpus específicos por idioma y escritura, con condiciones de comparación que incluyen ausencia de replay (C1), ampliación de pasos (C2) y mezcla de datos de repetición (replay).

La model card describe el estudio como un conjunto de 120 ejecuciones cruzadas entre escrituras, con métricas de degradación y de intrusión de escritura. Entre los resultados citados figuran caídas de urdú del 82,7 % en XLM-R con CPT en hindi, del 90,8 % en maratí y del 88,9 % en nepalí, frente a una recuperación de la intrusión devanagari del 63,5 % al 0,1 % con un 5 % de replay en XLM-R hindi. También se mencionan métricas de análisis como `R² = 0,707`, `LOLO-CV = 0,654` y `1-Line = 0,680`, junto con validaciones fuera de muestra en panyabí y serbio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de representaciones y predicción de tokens enmascarados mediante `AutoModelForMaskedLM`, apto para tareas de comprensión y clasificación.
- Evaluación de olvido catastrófico entre escrituras (devanagari, árabe-urdu y otras) y de intrusión de escritura tras CPT.
- Medición del efecto de técnicas de replay (5 % y 10 %) sobre la retención de idiomas previos.
- Soporte de transferencia a idiomas no vistos en el entrenamiento (bengalí, tamil, ruso) en las configuraciones con replay.
- Suite de verificación en CPU (`analysis/analyze_and_verify.py`) que reproduce métricas del estudio en menos de 3 segundos.
- Cuaderno interactivo de Colab/Jupyter (`analysis/Dr_Tafseer_Interactive_Analysis.ipynb`) para inspección de predicciones `[MASK]` y enmascarado por escritura.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre olvido catastrófico: usar los checkpoints C1 y replay para comparar la retención de urdú e hindi tras CPT y cuantificar la intrusión de escritura con las métricas de la suite de análisis.
- Desarrollo de modelos multilingües de bajo recurso: partir de XLM-R Base o mBERT y aplicar CPT sobre sindhi, pastún o nepalí con replay al 5 % para preservar el rendimiento en idiomas ya cubiertos.
- Clasificación y etiquetado de texto en idiomas de escritura árabe-urdu: emplear `AutoModelForMaskedLM` o representaciones del encoder para tareas de comprensión en urdú, sindhi, persa y árabe.
- Reproducción de resultados académicos: ejecutar `analysis/analyze_and_verify.py` en CPU para validar las cifras del estudio (`R² = 0,707`, `LOLO-CV = 0,654`) antes de reutilizar los checkpoints en un artículo o informe técnico.
- Auditoría de deriva de escritura en pipelines de NLP: usar los checkpoints como referencia para detectar cuándo un modelo empieza a emitir caracteres devanagari en contextos urdú tras ajuste continuado.
- Educación y formación: el cuaderno interactivo permite inspeccionar en vivo la predicción de `[MASK]` y experimentar con enmascarado por escritura y replay sin infraestructura GPU.
- Selección de estrategia de entrenamiento: comparar mBERT 12L frente a XLM-R Base en condiciones equivalentes para decidir qué tokenizador y arquitectura usar antes de invertir en CPT adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas internas del estudio de olvido catastrófico (por ejemplo, caídas porcentuales en urdú, intrusión de escritura y métricas de ajuste del análisis como `R² = 0,707`, `LOLO-CV = 0,654` y `1-Line = 0,680`), pero no tablas comparativas de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio ocupa 2,2 GB por el conjunto completo de 14 subcarpetas; cada checkpoint individual de XLM-R Base o mBERT 12L pesa del orden de cientos de MB en safetensors.
- VRAM estimada para inferencia: no disponible de forma explícita; para un encoder de tamaño Base en float32 se requieren del orden de 2-3 GB, y en float16 aproximadamente la mitad, aunque no se especifica en la documentación.
- GPU recomendadas: no disponibles; el estudio no indica GPU objetivo para los checkpoints (se menciona una "111,6 GiB high-res buffer" para el caso de persa, sin más detalle).
- Cabe en GPU de consumo: no se confirma explícitamente, pero un encoder Base en precisión reducida es manejable en GPUs consumer; no se indican modelos concretos.
- Opciones de despliegue: carga con `transformers` (`AutoTokenizer` y `AutoModelForMaskedLM`, con `subfolder`); la suite de análisis funciona en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única referencia temporal es que `analysis/analyze_and_verify.py` se ejecuta en menos de 3 segundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Kashif786/raor-cf-checkpoints` | XLM-R Base y mBERT 12L (encoder MLM) | No disponible | apache-2.0 | Hugging Face | 14 checkpoints CPT con replay, centrados en olvido catastrófico entre escrituras |
| XLM-R Base | Transformer encoder | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que parten los checkpoints `xlmr/*` |
| mBERT 12L | Transformer encoder | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que parten los checkpoints `mbert/*` |

La información proporcionada no incluye otros modelos comparables ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- No es un modelo único: hay 14 checkpoints distintos con roles experimentales diferentes; es necesario seleccionar el `subfolder` adecuado y no existe un checkpoint "por defecto".
- Los checkpoints C1 presentan degradaciones severas documentadas (por ejemplo, -82,7 % en urdú para XLM-R hindi C1 y -90,8 % para maratí), por lo que no deben usarse en producción sin seleccionar la variante con replay adecuada.
- Los resultados son específicos de las tareas y corpus del estudio de olvido catastrófico; no hay evidencia de rendimiento en benchmarks generales.
- No se dispone de información sobre sesgos, alucinación (los modelos son de masked language modeling, no generativos) ni longitud de contexto.
- No se documentan formalmente los idiomas soportados ni la composición de los datos de entrenamiento en el repositorio.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (XLM-R y mBERT) por separado.
- El repositorio no tiene descargas registradas y su fecha de creación y actualización es reciente (28 de diciembre de 2026), lo que limita la evidencia de uso y validación comunitaria.
- Las etiquetas de razonamiento de tipo thinking no están presentes en esta documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kashif786/raor-cf-checkpoints
- Corpus multilingüe de 10 idiomas: https://huggingface.co/datasets/Kashif786/multilingual-cf-cpt-10lang
- Corpus sindhi: https://huggingface.co/datasets/Kashif786/sindhi-gold-corpus-mlm
- Script de verificación: `analysis/analyze_and_verify.py` (dentro del repositorio)
- Cuaderno interactivo: `analysis/Dr_Tafseer_Interactive_Analysis.ipynb` (dentro del repositorio)
- Resúmenes JSON de las 120 ejecuciones: `analysis/data/` (dentro del repositorio)
