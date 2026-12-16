# ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m

## Resumen

`mrex-dialect-camelbert-da-full-109m` es un clasificador de dialectos del arabe desarrollado por ExclusiveMoviesOfficial. Se trata de un fine-tune completo del backbone `bert-base-arabic-camelbert-da` (109.085.189 parametros) sobre etiquetas de dialecto de ArSarcasm-v2, con una cabeza de clasificacion de cinco clases: msa (arabe estandar moderno), egypt (egipcio), gulf (golfo), levant (levantino) y magreb (magrebi). No genera texto ni sigue instrucciones: recibe un texto y devuelve cinco logits.

El modelo resulta relevante como ejemplo de artefacto de clasificacion pequeno, reproducible y con metricas honestamente documentadas, incluida la advertencia sobre el fuerte desbalanceo de clases del conjunto de evaluacion. El autor publico el modelo bajo licencia propietaria tras un rechazo de subida privada por limite de almacenamiento de la organizacion, y lo distribuye mediante un `checkpoint.pt` con el state dict completo en lugar de pesos safetensors estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), backbone `bert-base-arabic-camelbert-da` |
| Parametros totales | 109.085.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Propietaria (EXCLUSIVE MOVIES LTD); backbone Apache-2.0 |
| Formato de pesos | `checkpoint.pt` (state dict PyTorch completo, no safetensors) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 109 millones de parametros con una cabeza de clasificacion secuencial de cinco clases. El backbone es `ExclusiveMoviesOfficial/bert-base-arabic-camelbert-da`, un espejo de `CAMeL-Lab/bert-base-arabic-camelbert-da` (Apache-2.0), fijado a la revision `0c8b1eb19e6ab4f27a6c318620a336d476e492d9` y verificado por sha256 en `backbone_pin.json`. Todos los parametros fueron entrenados (full fine-tune) con learning rate 2e-5 durante 3 epocas, 1059 pasos, en una Tesla T4 de Kaggle con fp16 AMP, en 136 segundos.

Los datos de entrenamiento son las etiquetas de dialecto de ArSarcasm-v2 filtradas a cinco clases, con semilla 13: 11.294 filas de entrenamiento, 1.254 de dev (10% estratificado) y 3.000 de test. No se menciona RLHF, DPO ni entrenamiento por instrucciones; es un fine-tune supervisado puro de clasificacion.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por entrada; no hay cabeza de generacion de lenguaje.
- No soporta generacion de texto, respuesta a preguntas ni seguimiento de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades de vision o audio.
- Capacidad multilingue limitada al arabe (unico idioma declarado).

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar el mensaje entrante de un usuario arabe por dialecto para dirigirlo al equipo o al flujo de respuesta adecuado (por ejemplo, egipcio frente a golfo).
- Analisis de redes sociales: etiquetar grandes volumenes de comentarios y publicaciones arabes por dialecto para segmentar audiencias o estudios sociolinguisticos.
- Moderacion y filtrado previo: usar la etiqueta de dialecto como senal auxiliar en pipelines de moderacion que aplican reglas distintas segun la variante regional.
- Investigacion linguistica: cuantificar la distribucion dialectal de un corpus arabe de forma automatica y reproducible, dado que el modelo documenta splits y semillas.
- Anonimizacion o normalizacion de datos: clasificar dialecto antes de aplicar procesos de normalizacion o traduccion especificos de la variante.
- Evaluacion comparativa de clasificadores: servir como linea base reproducible (con trainer incluido) para comparar modelos de dialecto arabe en tareas de clasificacion de cinco clases.

## Benchmarks y rendimiento

| Metrica | Dev antes | Dev despues | Test antes | Test despues |
|---|---|---|---|---|
| Accuracy | 0,1419 | 0,8054 | 0,0893 | 0,7357 |
| Macro-F1 (5 clases) | 0,0776 | 0,5339 | 0,0728 | 0,3593 |
| Macro-F1 (3 clases: msa/egypt/gulf) | 0,1029 | 0,6954 | 0,1103 | 0,5144 |

El checkpoint se selecciono sobre dev; test se puntuo una sola vez. El conjunto de test es muy desbalanceado (2.323 filas msa frente a 47 de levant y 2 de magreb), por lo que el macro-F1 de cinco clases queda arrastrado por las clases raras. El autor recomienda juzgar por macro-F1 y no por accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (109 millones de parametros), un modelo BERT de esta escala cabe holgadamente en GPU consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU consumer: si, por escala del modelo, aunque no se especifica cuales.
- Opciones de despliegue: el modelo se carga con `transformers` (`AutoModelForSequenceClassification`) y un `checkpoint.pt` descargado via `huggingface_hub`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-dialect-camelbert-da-full-109m | 109.085.189 | no disponible | Clasificacion de dialecto arabe (5 clases) | Propietaria (EXCLUSIVE MOVIES LTD) | Publico en HF |
| CAMeL-Lab/bert-base-arabic-camelbert-da | no disponible | no disponible | Backbone BERT arabe (encoder) | Apache-2.0 | Publico en HF |
| Otros clasificadores de dialecto arabe | no disponible | no disponible | Clasificacion de dialecto | no disponible | no disponible |

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica a generacion, pero la clasificacion puede ser erronea en clases minoritarias (levant y magreb) por el fuerte desbalanceo del dataset.
- Sesgos conocidos: el dataset ArSarcasm-v2 esta dominado por msa y egypt; el modelo rinde mal en clases con muy pocos ejemplos.
- Limitaciones de contexto o idioma: solo arabe; no se documenta longitud de contexto maxima.
- Restricciones de licencia: los pesos y la model card son propietarios (EXCLUSIVE MOVIES LTD); el uso comercial requiere atencion a los terminos del titular. El backbone es Apache-2.0 y se descarga aparte.
- Caveats para produccion: el modelo no genera texto ni sigue instrucciones; debe integrarse como clasificador con cabeza de cinco logits. Los pesos se distribuyen como `checkpoint.pt` (no safetensors), lo que exige cargar el state dict manualmente y verificar el pin del backbone.
