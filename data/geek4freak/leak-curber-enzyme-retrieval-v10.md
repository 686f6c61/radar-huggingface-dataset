# geek4freak/leak-curber-enzyme-retrieval-v10

## Resumen

Leak CURBER enzyme retrieval v10 es un sistema de prediccion de numeros EC (Enzyme Commission) a partir de SMILES de reaccion, desarrollado por el usuario geek4freak y publicado en Hugging Face bajo licencia MIT. No se trata de un modelo generativo de lenguaje, sino de un ensemble de recuperacion y clasificacion especializado en quimica enzimatica: dado un SMILES de reaccion, devuelve un unico numero EC de cuatro niveles (L1-L4). El repositorio ocupa 1,1 GB y se distribuye en formato ONNX, con inferencia exclusivamente en CPU mediante un script `predict.py`.

El sistema combina tres familias de componentes: 15 clasificadores MLP residuales sobre distintas vistas de huellas de reaccion (Morgan dirigida, rsplit, atompair y variantes aumentadas), tres modelos BERT de reaccion rxnfp afinados y exportados a ONNX, y una etapa de recuperacion kNN sobre embeddings de huellas, centro de reaccion y TF-IDF de n-gramas de caracteres. Una segunda etapa de re-ranking con gradient-boosted trees selecciona el EC final entre los 20 candidatos mejor puntuados.

Su relevancia radica en el tratamiento explicito de la robustez ante reacciones incompletas (half-reactions): el autor incorpora aumento con eliminacion de metabolitos moneda, perturbacion de retencion y caracteristicas de balance, un escenario frecuente en datos reales de metabolomica donde las reacciones no estan completamente balanceadas. El modelo incluye una tabla de holdout local con puntuaciones L1-L4, aunque no se han publicado comparaciones directas con otros sistemas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: 15 MLP residuales + 3 BERT de reaccion (rxnfp) en ONNX + recuperacion kNN + re-ranker GBT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrada: SMILES de reaccion) |
| Licencia | MIT |
| Formato de pesos | ONNX (`bert_0.onnx`, `bert_1.onnx`, `bert_2.onnx`), NumPy (`rerank.npz`) y vocabularios de texto |

## Arquitectura y entrenamiento

El componente de huellas utiliza una Morgan dirigida sobre la reaccion: se calculan las subestructuras de reactivos, productos, ganadas y perdidas, se despliegan las diferencias y despues se pliegan. Sobre cinco vistas de huella (`morgan`, `rsplit`, `atompair`, `morgan+aug`, `rsplit+aug`) se entrenan 15 clasificadores MLP residuales con objetivos multi-EC suaves (1/n) y cabezas auxiliares L3/L2/L1; la cabeza L3 se reutiliza para el re-ranking. Se aplica aumento con reacciones invertidas.

Los tres BERT de reaccion derivan de rxnfp (Schwaller et al., 2021) y se afinan con preentrenamiento adaptativo de masked-token sobre el dominio, seguido de 8 epocas de ajuste fino para EC con aumento de SMILES aleatorio. Cada checkpoint tiene su propio vocabulario (`bert_vocab_0.txt`, `bert_vocab_1.txt`, `bert_vocab_2.txt`) y se ejecuta con ONNX Runtime. La recuperacion combina kNN por coseno sobre la huella, el centro de reaccion, TF-IDF de n-gramas de caracteres 3-5 y los embeddings de MLP y BERT.

La etapa 2 es un re-ranker de gradient-boosted trees sobre los 20 EC candidatos, con 11 miembros (`knn_diff`, `knn_text`, `mlp_morgan`, `mlp_rsplit`, `mlp_atompair`, `knnemb_atompair`, `knnemb_morgan+aug`, `mlp_rsplit+aug`, `knnemb_rsplit+aug`, `bert`, `knnemb_bert`) y caracteristica extra de balance. Los pesos del ensemble se ajustaron sobre un holdout tipo validacion construido por clusters de similitud y reponderado a las entradas publicas de validacion, sin usar etiquetas. La normalizacion de carga (neutralizacion, eliminacion de `[H+]`) se aplica dentro del calculo de huellas, sin alterar las cadenas de entrada.

## Capacidades

- Prediccion de un unico numero EC (niveles L1-L4) a partir de un SMILES de reaccion.
- Clasificacion multi-EC suave durante el entrenamiento, con salida final de un unico EC por reaccion.
- Recuperacion por similitud sobre huellas de reaccion, centro de reaccion y representaciones textuales.
- Re-ranking aprendido sobre los 20 candidatos principales.
- Robustez ante reacciones incompletas o no balanceadas mediante aumento con eliminacion de metabolitos moneda y caracteristicas de balance.
- Inferencia exclusivamente en CPU mediante script CLI (`predict.py`).
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- Capacidades multilingues: no aplica (entrada quimica estructurada).

## Casos de uso

- Anotacion funcional de enzimas en pipelines de metabolomica: dado un conjunto de reacciones observadas en un experimento, el modelo asigna un EC candidato por reaccion para priorizar la validacion experimental.
- Curacion de bases de datos de reacciones: integrado como paso de clasificacion previa a la revision manual, reduce el espacio de busqueda de numeros EC plausibles por reaccion.
- Deteccion de reacciones incompletas: las caracteristicas de balance y el re-ranker permiten enrutar reacciones mal balanceadas o con metabolitos moneda ausentes hacia revision, un escenario habitual en datos de metabolomica.
- Enriquecimiento de repositorios internos: clasificacion masiva de SMILES de reaccion sin etiquetar para construir indices por EC y facilitar busquedas posteriores.
- Pre-filtrado en el diseno de rutas biosinteticas: asignar EC a reacciones candidatas antes de simulaciones mas costosas de viabilidad termodinamica o de encaje enzimatico.
- Servicio interno de bajo coste: al ejecutarse solo en CPU con ONNX Runtime, puede desplegarse en contenedores sin GPU para clasificacion por lotes o como API ligera de anotacion.
- Control de calidad de datasets: comparar el EC predicho con el EC anotado para detectar posibles errores de etiquetado en corpus de reacciones.

## Benchmarks y rendimiento

El autor publica una tabla de holdout local construida para imitar el split del leaderboard, con puntuaciones cruzadas (pesos ajustados en una mitad y evaluados en la otra):

| Nivel | Puntuacion |
|---|---|
| L4 | 0,6540 |
| L3 | 0,8689 |
| L2 | 0,9038 |
| L1 | 0,9359 |

No se han publicado comparaciones con otros sistemas en la informacion disponible. El propio autor advierte que la estimacion local puede diferir de la puntuacion real del leaderboard.

## Requisitos de hardware

- Inferencia exclusivamente en CPU segun la model card (`python /app/predict.py --input IN --output OUT`); no requiere GPU.
- VRAM estimada: no aplica; el repo ocupa 1,1 GB y los pesos se ejecutan con ONNX Runtime y NumPy.
- GPU recomendadas: no disponibles; el diseno no las contempla.
- Cabe en cualquier maquina consumer: el requisito practico es RAM suficiente para cargar los tres BERT ONNX y los artefactos NumPy del re-ranker.
- Opciones de despliegue: ONNX Runtime (CPU) y el script CLI incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Leak CURBER enzyme retrieval v10 | Ensemble MLP + BERT rxnfp + kNN + re-ranker GBT | Un EC por reaccion | MIT | Hugging Face (ONNX) |
| rxnfp (Schwaller et al., 2021) | BERT de reaccion preentrenado | Embeddings de reaccion | MIT | Publico |
| BEC-Pred (Qian et al., 2024) | Prediccion de numeros EC | EC | no disponible | Publicacion |
| CLIPZyme (Mikhael et al., ICML 2024) | Recuperacion enzima-reaccion con contraste | Enzima/reaccion | no disponible | Publicacion |
| Horizyn (Rocks et al., PNAS 2026) | Recuperacion enzima-reaccion | Enzima/reaccion | no disponible | Publicacion |

No se dispone de comparaciones de rendimiento directas entre estos sistemas en la informacion proporcionada. Las referencias citadas por el autor (rxnfp, BEC-Pred, CLIPZyme, Horizyn, CARE/CREEP, DRFP) se usan como base metodologica, no como baseline evaluado en la misma tabla.

## Limitaciones y advertencias

- Predice un unico EC por reaccion; no cubre reacciones con multiples enzimas plausibles ni proporciona distribucion calibrada de probabilidad en la salida final.
- Las puntuaciones publicadas son de un holdout local construido por el autor; el propio autor advierte que la puntuacion real del leaderboard puede diferir.
- El rendimiento en L4 (0,6540) indica que la asignacion al nivel mas especifico sigue siendo el punto debil; errores en L4 pueden propagarse a niveles superiores.
- Dependencia de la calidad y cobertura del vocabulario EC de ExPASy ENZYME (release 02-Sep-2026); EC nuevos o reclasificados pueden no estar representados.
- Entrada limitada a SMILES de reaccion validos; no procesa texto libre, imagenes ni otras modalidades.
- Riesgo de alucinacion en el sentido de asignar un EC plausible pero incorrecto cuando la reaccion es ambigua o esta incompleta, aunque el diseno mitiga parcialmente este caso.
- Sesgos de dominio: el entrenamiento se apoya en datos publicos de reacciones; reacciones de nicho o mal representadas pueden degradar la prediccion.
- Licencia MIT permite uso comercial, pero no se documentan garantias, soporte ni validacion independiente del sistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa ni adopcion conocida.
- No se documentan idiomas, cuantizaciones ni parametros totales; la ficha refleja esta ausencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geek4freak/leak-curber-enzyme-retrieval-v10
- rxnfp (Schwaller et al., Nat. Mach. Intell. 2021): no disponible enlace directo en la informacion proporcionada
- BEC-Pred (Qian et al., J. Cheminform. 2024): no disponible enlace directo en la informacion proporcionada
- CLIPZyme (Mikhael et al., ICML 2024): no disponible enlace directo en la informacion proporcionada
- Horizyn (Rocks et al., PNAS 2026): no disponible enlace directo en la informacion proporcionada
- CARE/CREEP (Yang et al., 2025): no disponible enlace directo en la informacion proporcionada
- DRFP (Probst et al., 2022): no disponible enlace directo en la informacion proporcionada
- Vocabulario EC ExPASy ENZYME (SIB, CC BY 4.0): no disponible enlace directo en la informacion proporcionada
