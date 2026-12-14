# Jason-42195/VNU-SQLi-Detection-Models

## Resumen

VNU-SQLi-Detection-Models es una coleccion de artefactos de modelos entrenados para un sistema de deteccion de inyeccion SQL (SQLi) desplegado en la capa de proxy de base de datos. Lo desarrolla el usuario Jason-42195 y se publica como un repositorio de pesos acompanado de un dataset de entrenamiento propio. No se trata de un unico modelo generativo, sino de un conjunto de clasificadores y detectores de anomalias que operan conjuntamente en tres ramas: un clasificador supervisado multiclase por consulta, un detector de anomalias entrenado solo con trafico benigno y un correlador de sesion que combina las senales de las dos ramas anteriores.

La rama principal en produccion es un DistilBERT afinado (`distilbert-base-uncased`, longitud maxima 128, 3 epocas) que clasifica cada consulta en seis clases: normal, union_based, error_based, boolean_blind, time_blind y stacked. Alcanza un F1-macro de 0,9699 sobre un conjunto de test retenido de 18.295 filas, con una latencia p50 de aproximadamente 2,8 ms en GPU y un tamano de unos 256 MB. La rama de anomalias emplea un Local Outlier Factor sobre 12 caracteristicas estructurales y lexicas, con AUC 0,915 y una tasa de deteccion del 78,4 % a un FPR del 5,3 %.

El interes del repositorio es doble: por un lado, ofrece una comparativa empirica de cuatro arquitecturas candidatas para la tarea y ablaciones leave-one-class-out para medir cobertura de ataques no vistos; por otro, el correlador de sesion (rama 3) es la contribucion principal declarada por el autor, con FPR 0,0 y una tasa de deteccion del 95,7-100 % sobre tres clases de ataque a nivel de sesion en un conjunto de test de 280 sesiones. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT afinado (rama 1); Local Outlier Factor (rama 2); correlador de sesion sin pesos propios (rama 3); alternativas TF-IDF+LogReg, TF-IDF+LightGBM y TextCNN en la comparativa |
| Parametros totales | No disponible (DistilBERT base: no especificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento de DistilBERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el tokenizador es `distilbert-base-uncased`, orientado a ingles; las consultas SQL no son lenguaje natural) |
| Licencia | unknown (no declarada) |
| Formato de pesos | safetensors (DistilBERT), joblib (TF-IDF+LogReg), model.pt (TextCNN), artefactos sklearn para LOF |

## Arquitectura y entrenamiento

El sistema se organiza en tres ramas. La rama 1 es un clasificador supervisado de seis clases basado en `distilbert-base-uncased` afinado con longitud maxima de 128 tokens durante 3 epocas. El conjunto de entrenamiento consta de 71.705 filas y el de test de 18.295 filas, segun los datos de la model card. La rama 2 es un Local Outlier Factor con `n_neighbors=5` y `contamination=0.05`, entrenado exclusivamente con trafico benigno sobre 12 caracteristicas estructurales y lexicas (longitud, ratio de caracteres especiales, conteo de palabras clave SQL, entropia, entropia de bigramas, desequilibrio de comillas y parentesis, estadisticas de longitud de token y de rachas), lo que le permite generalizar a sintaxis de ataque no vista. La rama 3 no entrena pesos propios: reutiliza las salidas de las ramas 1 y 2 y las correlaciona a lo largo de una sesion con cuatro umbrales calibrados.

El autor incluye una comparativa de cuatro arquitecturas candidatas para la rama 1 entrenadas sobre los mismos datos de seis clases, y cuatro ablaciones leave-one-class-out en las que se excluye una familia de ataque del entrenamiento para medir la cobertura de zero-day del sistema combinado. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento (composicion, procedencia del trafico, proceso de etiquetado) mas alla del enlace al dataset `Jason-42195/VNU-SQLi-Detection`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de consultas SQL en seis categorias: normal, union_based, error_based, boolean_blind, time_blind y stacked.
- Deteccion de anomalias sobre trafico benigno mediante caracteristicas estructurales y lexicas, con capacidad declarada de generalizar a sintaxis de ataque no vista.
- Correlacion de senales a nivel de sesion para detectar ataques que se distribuyen en multiples consultas.
- Ablaciones leave-one-class-out que permiten evaluar la cobertura de familias de ataque no incluidas en el entrenamiento supervisado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un pipeline de clasificacion y deteccion, no un modelo generativo.
- No se documentan capacidades multilingues, de vision ni de audio.

## Casos de uso

- Deteccion en linea de inyeccion SQL en un proxy de base de datos: la rama 1 clasifica cada consulta con una latencia p50 de 2,8 ms en GPU, compatible con inspeccion en tiempo real del trafico.
- Bloqueo de ataques desconocidos: la rama 2, entrenada solo con trafico benigno, marca consultas anomalas que no coinciden con patrones supervisados, cubriendo sintaxis no vista.
- Deteccion de ataques de sesion multi-consulta: la rama 3 correlaciona senales a lo largo de una sesion con FPR 0,0, adecuada para ataques que fragmentan la inyeccion en varias peticiones.
- Filtrado previo en WAF o API gateway: el modelo TF-IDF+LogReg de respaldo (0,4 MB, 0,5 ms) sirve como capa ligera cuando no hay GPU disponible.
- Analisis forense de logs: la clasificacion por familia de ataque permite etiquetar y agrupar incidentes historicos para su revision.
- Evaluacion de cobertura de un SOC: las ablaciones leave-one-class-out permiten medir que familias de ataque detectaria el sistema si no se hubieran visto en entrenamiento.
- Investigacion y docencia en seguridad: el repositorio incluye scripts de comparacion de arquitecturas y artefactos reproducibles para experimentar con deteccion de SQLi.

## Benchmarks y rendimiento

| Modelo / rama | Metrica | Valor | Latencia p50 | Tamano |
|---|---|---|---|---|
| branch1_v1 (DistilBERT, produccion) | F1-macro | 0,9699 | ~2,8 ms (GPU) | ~256 MB |
| branch1_v1_logreg_backup (TF-IDF+LogReg) | F1-macro | 0,8977 | 0,5 ms | 0,4 MB |
| candidate_tfidf_logreg | F1-macro | 0,8977 | 0,5 ms | 0,4 MB |
| candidate_tfidf_lightgbm | F1-macro | 0,9624 | 3,0 ms | 4,7 MB |
| candidate_distilbert | F1-macro | 0,9648 | 2,8 ms (GPU) | 256 MB |
| candidate_cnn_sqltok (TextCNN) | F1-macro | 0,7490 | 0,3 ms | 0,15 MB |
| branch2_v1 (LOF) | AUC / deteccion @ FPR 5,3 % | 0,915 / 78,4 % | No disponible | No disponible |
| branch3_v2 (correlador de sesion) | FPR / deteccion | 0,0 / 95,7-100 % | No disponible | Sin pesos propios |

Desglose por clase de la rama 1 (DistilBERT frente a TF-IDF+LogReg): stacked pasa de 0,700 a 0,932 y time_blind de 0,812 a 0,973. Las ablaciones leave-one-class-out alcanzan F1-macro de aproximadamente 0,98-0,99 sobre las clases restantes. La rama 2 se eligio frente a Isolation Forest (AUC 0,903) y One-Class SVM (AUC 0,579). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje natural, ya que la tarea no es de generacion de texto.

## Requisitos de hardware

- VRAM estimada para la rama 1 (DistilBERT, ~256 MB de pesos): inferior a 1 GB en fp32 para inferencia por lotes pequenos; no se especifica en la model card.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para DistilBERT; la model card solo cita latencia medida en GPU sin especificar el modelo.
- Cabe en GPU de consumo: si, la rama 1 (DistilBERT) y el respaldo TF-IDF+LogReg (0,4 MB) caben en cualquier GPU de consumo e incluso en CPU para el respaldo.
- Opciones de despliegue: la model card referencia un cargador propio (`src.models.branch1_loader.load_branch1_artifacts`) y `AnomalyDetector.load` para la rama 2; los formatos safetensors y joblib permiten integracion con PyTorch y scikit-learn. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 2,8 ms en GPU para DistilBERT, 0,5 ms para TF-IDF+LogReg y 3,0 ms para LightGBM, segun la comparativa del autor. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1-macro / metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| branch1_v1 (este repo) | DistilBERT afinado | No disponible | 128 tokens | 0,9699 | unknown | Hugging Face |
| candidate_tfidf_lightgbm (este repo) | TF-IDF + LightGBM | No disponible | No aplica | 0,9624 | unknown | Hugging Face |
| branch1_v1_logreg_backup (este repo) | TF-IDF + LogReg | No disponible | No aplica | 0,8977 | unknown | Hugging Face |
| candidate_cnn_sqltok (este repo) | TextCNN char-level | No disponible | No aplica | 0,7490 | unknown | Hugging Face |

No se dispone de informacion sobre modelos externos comparables de deteccion de SQLi en la informacion proporcionada; la comparativa se limita a las cuatro arquitecturas candidatas del propio repositorio.

## Limitaciones y advertencias

- La licencia figura como `unknown`: no se autoriza explicitamente el uso comercial ni se aclaran las condiciones de redistribucion.
- El repositorio no registra descargas ni likes y no se ha publicado revision independiente; el rendimiento declarado procede unicamente de la model card del autor.
- La rama 1 esta limitada a 128 tokens, por lo que consultas largas o truncadas pueden degradar la clasificacion.
- El tokenizador es `distilbert-base-uncased`, orientado a ingles; el comportamiento sobre consultas con codificaciones inusuales o comentarios en otros idiomas no esta documentado.
- La rama 2 declara una tasa de deteccion del 78,4 % a un FPR del 5,3 %, lo que implica falsos negativos en trafico anomalo real.
- Las metricas de la rama 3 (FPR 0,0, deteccion 95,7-100 %) se obtuvieron sobre un conjunto de test de solo 280 sesiones, muestra reducida que limita la generalizacion de la cifra.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento fuera de distribucion mas alla de las ablaciones leave-one-class-out.
- El sistema requiere codigo propio del proyecto (`src.models.branch1_loader`, `src.models.branch2_anomaly`) no incluido en el repositorio de pesos, lo que complica su uso directo.
- No se especifican requisitos de version de librerias (PyTorch, scikit-learn, transformers) ni pruebas de reproducibilidad de las metricas.

## Enlaces

- Repositorio de modelos: https://huggingface.co/Jason-42195/VNU-SQLi-Detection-Models
- Dataset de entrenamiento: https://huggingface.co/datasets/Jason-42195/VNU-SQLi-Detection
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo o demos adicionales.
