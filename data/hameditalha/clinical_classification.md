# Hameditalha/clinical_classification

## Resumen

`Hameditalha/clinical_classification` es un conjunto de clasificadores de texto para diagnostico de enfermedades raras a partir de notas clinicas en texto libre. Lo desarrolla Hameditalha como proyecto de semestre y se apoya en el encoder biomedico `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` afinado sobre un corpus de casos clinicos anonimizados de ZebraMap. El problema que ataca es la asignacion de una de 1.393 enfermedades raras posibles a una descripcion clinica sin estructura.

El repositorio agrupa tres variantes: un clasificador plano sobre BiomedBERT (`v2/flat`), un clasificador jerarquico de dos pasos con encoder compartido (`v2/hier`) y una linea base de TF-IDF con modelos lineales (`v1/v1.joblib`). El proyecto evalua de forma explicita si predecir primero la categoria diagnostica (26 categorias: capitulos CIE-10 o bloques congenitos) y despues la enfermedad concreta mejora frente a la clasificacion directa; los resultados muestran que no, y que el modelo plano es el mejor.

El modelo es relevante como referencia metodologica para clasificacion jerarquica en dominios biomedicos con etiquetas ruidosas, pero no como sistema clinico: el propio autor advierte que es solo para investigacion, que no debe usarse para diagnosticar y que la precision Top-1 es inferior al 50 % sobre el subconjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BiomedBERT base, fine-tuned) con cabezas de clasificacion personalizadas; variante jerarquica con encoder compartido y dos cabezas |
| Parametros totales | no disponible (encoder base BiomedBERT; las cabezas no se detallan) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens, con truncado cabeza-cola (head+tail) |
| Tipos de cuantizacion | no disponible (entrenamiento en fp16; no se documentan pesos cuantizados) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors para el encoder (formato Hugging Face) y `heads.pt` (PyTorch) para las cabezas; `v1.joblib` en pickle para la linea base |

## Arquitectura y entrenamiento

El componente principal es `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, un transformer encoder preentrenado por Microsoft sobre literatura biomedica, afinado con dos cabezas de clasificacion. En `v2/flat` hay una unica cabeza de 1.393 clases (enfermedad directa). En `v2/hier` el encoder es compartido y se anaden dos cabezas: una de 26 categorias diagnosticas y otra de 1.393 enfermedades; la inferencia se hace en dos pasos, primero la categoria y despues la enfermedad condicionada a ella.

El entrenamiento de la version v2 usa 512 tokens con truncado cabeza-cola, 4 epocas, batch size 16, AdamW con learning rate 3e-5 para el encoder y 1e-3 para las cabezas, en fp16 sobre una GPU T4. El split de entrenamiento y validacion es de 45.550 y 5.044 notas (semilla 42). La version v1 es un clasificador lineal sobre 100.000 caracteristicas TF-IDF (n-gramas de palabras de orden 1-2): regresion logistica para la categoria y modelos logisticos con SGD para las enfermedades. El dataset de partida es la version extraida y limpiada de casos clinicos anonimizados de ZebraMap publicada en Kaggle como "Evaluate LLMs for Rare disease diagnosis" bajo CC BY 4.0; no se mencionan RLHF ni DPO.

## Capacidades

- Clasificacion de texto clinico en 1.393 enfermedades raras a partir de notas en ingles.
- Clasificacion intermedia en 26 categorias diagnosticas (capitulos CIE-10 o bloques congenitos) en la variante jerarquica.
- Prediccion de las cinco clases mas probables (Top-5), util para ranking asistido en revision humana.
- Modelo base de dominio biomedico, lo que le da mejor cobertura de terminologia medica que un encoder generalista.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; el pipeline declarado es `text-classification`.

## Casos de uso

- Triage de casos raros en investigacion: dado un resumen clinico en texto libre, devuelve el ranking Top-5 de enfermedades candidatas para que un investigador priorice revision manual; es adecuado porque el Top-5 alcanza 0,765 en el subconjunto de evaluacion.
- Etiquetado asistido de corpus clinicos: el modelo propone etiquetas para notas sin anotar y se combinan con revision humana, aprovechando que procesa 512 tokens con truncado cabeza-cola para capturar inicio y desenlace de la nota.
- Estudio metodologico de clasificacion jerarquica: la comparacion entre `v2/flat` y `v2/hier` sirve como referencia para evaluar si un esquema de dos pasos (categoria y luego enfermedad) aporta ventaja en espacios de 1.393 clases.
- Linea base reproducible para nuevos modelos: el conjunto `v1` (TF-IDF mas modelos lineales) y `v2` (BiomedBERT afinado) ofrecen referencias numericas en un subconjunto fijo de 1.000 notas para comparar con LLMs en zero-shot; el proyecto ya incluye Qwen2.5-7B como referencia, con Top-1 de 0,223.
- Demostracion via web: el repositorio incluye una aplicacion Streamlit y configuracion Docker que permiten desplegar una interfaz de prueba sobre notas clinicas, adecuada para validacion interna y presentaciones.
- Analisis de ruido de etiquetas: el modelo permite cuantificar el impacto del ruido en el dataset (aproximadamente un tercio de las notas de evaluacion comparten texto con una nota de entrenamiento pero tienen otra etiqueta; sin esas notas el Top-1 sube unos 18 puntos) y por tanto se puede usar para depurar el corpus.

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto fijo de 1.000 notas:

| Sistema | Precision de categoria (paso 1) | Top-1 | Top-5 | Macro-F1 |
|---|---|---|---|---|
| v1-flat | 0,581 | 0,426 | 0,726 | 0,340 |
| v1-hier | 0,602 | 0,381 | 0,706 | 0,307 |
| v2-flat (mejor modelo) | 0,679 | 0,489 | 0,765 | 0,428 |
| v2-hier | 0,657 | 0,457 | 0,760 | 0,393 |
| v3: Qwen2.5-7B zero-shot (no subido) | 0,368 | 0,223 | 0,290 | 0,199 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un encoder del tamano de BiomedBERT base (BERT-base, aproximadamente 110 millones de parametros) la carga y la inferencia caben holgadamente en GPU consumer de 8-12 GB.
- Entrenamiento documentado en una GPU T4 con precision fp16.
- GPU recomendadas: T4 (entrenamiento realizado), A100 y H100 para entrenamiento a mayor escala o lotes grandes; RTX 4090 y GPUs consumer equivalentes sobran para inferencia.
- Cabe en GPU consumer practicamente cualquier modelo con al menos 8 GB de VRAM.
- Opciones de despliegue: el repositorio incluye Docker y una aplicacion Streamlit; la inferencia se hace con el codigo propio del proyecto (`python -m src.predict`) y la descarga de pesos via `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que las cabezas son personalizadas y no salen de `AutoModel`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hameditalha/clinical_classification (v2-flat) | no disponible (encoder BiomedBERT base) | 512 tokens | Top-1 0,489; Top-5 0,765; Macro-F1 0,428 | CC BY 4.0 | Hugging Face + GitHub |
| Qwen2.5-7B zero-shot (referencia del propio proyecto) | 7.000 millones | no documentado en la informacion disponible | Top-1 0,223; Top-5 0,290; Macro-F1 0,199 | no disponible en la informacion proporcionada | no subido al repositorio |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | aproximadamente 110 millones (BERT base) | 512 tokens | no aplica (encoder sin cabeza de clasificacion) | no disponible en la informacion proporcionada | Hugging Face |
| v1-flat (TF-IDF + modelo lineal) | no aplica (modelo lineal) | no aplica | Top-1 0,426; Top-5 0,726; Macro-F1 0,340 | CC BY 4.0 | incluye `v1.joblib` en el mismo repositorio |

## Limitaciones y advertencias

- Solo uso en investigacion: el propio autor descarta explicitamente el uso clinico y advierte que el modelo falla mas de lo que acierta en Top-1 (0,489).
- Ruido de etiquetas: aproximadamente un tercio de las notas del conjunto de evaluacion comparten texto con una nota de entrenamiento pero tienen distinta etiqueta de enfermedad; esa contradiccion limita el techo de rendimiento de todas las variantes.
- El enfoque jerarquico no funciona como se esperaba: los errores en el paso de categoria se propagan al paso de enfermedad, de ahi que `v2-flat` supere a `v2-hier` en todas las metricas.
- Idioma: solo ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 512 tokens con truncado cabeza-cola, lo que puede perder informacion de notas clinicas extensas.
- Las cabezas de clasificacion son personalizadas y requieren el codigo del repositorio; no funcionan con un `AutoModelForSequenceClassification` estandar.
- `v1.joblib` es un pickle y supone riesgo de ejecucion de codigo si se carga desde una fuente no fiable.
- Sesgos: entrenado sobre casos de un repositorio concreto (ZebraMap) limpiado por un tercero; la distribucion de enfermedades y de estilos de redaccion puede no representar otros entornos clinicos.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el dataset de origen y la advertencia del autor recomiendan no emplearlo en decision clinica.

## Enlaces

- Hugging Face: https://huggingface.co/Hameditalha/clinical_classification
- Repositorio GitHub (codigo, informe y aplicacion web): https://github.com/talhahamedi/clinical-classification
- Dataset en Kaggle: https://www.kaggle.com/datasets/joetheguide/evaluate-llms-for-rare-disease-diagnosis
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
