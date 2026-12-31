# CullenYap/DCRM-1.7B

## Resumen

DCRM-1.7B (Decision-Centric Research Model) es un adaptador LoRA de PEFT publicado por CullenYap sobre el modelo base Qwen/Qwen3-1.7B-Base. Su proposito no es generar texto libre, sino puntuar y ordenar opciones para agentes cientificos: dado un estado de investigacion, una pregunta de decision y un conjunto de candidatos etiquetados, el adaptador asigna una puntuacion a cada opcion en una sola pasada hacia delante y devuelve una recomendacion, un top-3 y una distribucion de probabilidades sobre las opciones suministradas.

El adaptador se entrena para la tarea de prediccion de decisiones consciente del estado sobre diez tipos de decision del banco RD-Bench, lo que lo orienta a flujos de agentes que deben elegir el siguiente experimento o evaluar el respaldo empirico de una afirmacion. El repositorio incluye tres adaptadores entrenados de forma independiente (`seed42`, `seed43` y `seed44`) de 6.422.528 parametros cada uno (25,72 MB), con configuracion LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`.

Su relevancia radica en el enfoque: en lugar de pedir al modelo que redacte una decision, se explota la distribucion de probabilidad sobre los tokens de las etiquetas candidatas, lo que reduce la variabilidad de la salida y permite construir conjuntos de prediccion calibrados mediante conformal prediction. El modelo se publica bajo licencia MIT, mientras que el modelo base Qwen3-1.7B-Base conserva su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer Qwen3-1.7B-Base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B-Base); 6.422.528 parametros por adaptador LoRA |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (determinada por el modelo base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT para los adaptadores; el modelo base Qwen/Qwen3-1.7B-Base mantiene su propia licencia |
| Formato de pesos | safetensors (PEFT LoRA, un archivo por semilla: `seed42`, `seed43`, `seed44`) |

Configuracion LoRA concreta:

| Parametro | Valor |
|---|---|
| Rango (rank) | 16 |
| Alpha | 32 |
| Dropout | 0.05 |
| Proyecciones objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Tamano por adaptador | 25,72 MB |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT sobre Qwen/Qwen3-1.7B-Base, un transformer decoder-only de 1.700 millones de parametros. El adaptador se aplica exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16, alpha 32 y dropout 0,05, lo que da 6.422.528 parametros entrenables por adaptador. El repositorio contiene tres adaptadores entrenados de forma independiente, uno por semilla (`seed42`, `seed43`, `seed44`), pensados para evaluar la variabilidad entre ejecuciones manteniendo fijas las entradas y el orden de los candidatos.

La tarea de entrenamiento es la prediccion de decisiones consciente del estado sobre diez tipos de decision de RD-Bench. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de ajuste por preferencias. Tampoco hay datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

El mecanismo de inferencia descrito en la model card es el siguiente: se proporcionan `research_state`, `decision_question` y entre 2 y 26 opciones etiquetadas en `candidate_options`; DCRM normaliza las puntuaciones de los tokens candidatos y las mapea de vuelta a las etiquetas. Las salidas son `predicted_label` y `predicted_text` (recomendacion), `top3_labels` (lista corta) y `probabilities` (distribucion sobre las opciones suministradas). Para construir conjuntos de prediccion se recomienda ajustar un umbral independiente por tipo de decision sobre casos de calibracion etiquetados mediante el codigo `dcrm/conformal.py`, manteniendo esos casos separados del conjunto de test.

## Capacidades

- Puntuacion y ordenacion de opciones candidatas (entre 2 y 26 opciones etiquetadas) en una sola pasada hacia delante.
- Prediccion de decisiones consciente del estado sobre diez tipos de decision del banco RD-Bench.
- Salida de recomendacion principal (`predicted_label`, `predicted_text`), lista corta (`top3_labels`) y distribucion de probabilidades sobre las opciones suministradas (`probabilities`).
- Seleccion del siguiente experimento en flujos de agentes cientificos.
- Evaluacion del grado de respaldo de la evidencia disponible para una afirmacion.
- Soporte de calibracion de umbrales por tipo de decision y de conjuntos de prediccion mediante conformal prediction (`dcrm/conformal.py`).
- Ejecucion con multiples semillas independientes (`seed42`, `seed43`, `seed44`) para analizar la variabilidad entre ejecuciones.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio, modo de razonamiento extendido ni multilingues especificas del adaptador.

## Casos de uso

- Seleccion del siguiente experimento en un agente cientifico: el agente envuelve el estado de investigacion actual, la pregunta de decision y una lista de experimentos candidatos en el formato de entrada de DCRM y utiliza `predicted_label` para elegir el siguiente experimento y `probabilities` para traspasar la incertidumbre al planificador.
- Evaluacion del respaldo de una afirmacion: dado un estado con las evidencias recopiladas y las opciones etiquetadas (por ejemplo, niveles de respaldo), el modelo devuelve la distribucion sobre los niveles, lo que permite decidir si se necesita mas evidencia antes de afirmar una conclusion.
- Clasificacion de la etapa de un proyecto cientifico: el ejemplo incluido (`examples/decision.json`) pregunta que etapa ha alcanzado un proyecto dada una hipotesis y un metodo propuesto; el adaptador devuelve la etapa mas probable y el top-3.
- Conjuntos de prediccion con garantias de cobertura: usando `dcrm/conformal.py` se ajusta un umbral por tipo de decision sobre casos de calibracion etiquetados y se construyen conjuntos de prediccion con cobertura controlada, utiles en procesos de revision donde un falso negativo tiene coste alto.
- Enrutado de decisiones en pipelines de automatizacion de laboratorio: el modelo actua como clasificador de la siguiente accion en un flujo con hasta 2-26 acciones posibles, con la ventaja de que la salida es una distribucion normalizada y no texto libre que haya que parsear.
- Auditoria de entre decisiones de agentes: los tres adaptadores por semilla permiten medir la estabilidad de una decision frente a cambios de semilla manteniendo fijas las entradas y el orden de los candidatos, lo que sirve como comprobacion de robustez antes de automatizar una decision.
- Analisis de sensibilidad al orden de candidatos: como el modelo puntua tokens de etiquetas y el autor recomienda mantener fijo el orden solo para comparar semillas, puede usarse para estudiar si la recomendacion cambia al reordenar las opciones, un diagnostico util en agentes que generan candidatos dinamicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el adaptador ocupa 25,72 MB por semilla y el modelo base Qwen3-1.7B-Base es de 1.700 millones de parametros; la VRAM total depende de la precision de carga del base y de la longitud de contexto, datos no publicados.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (no se publican requisitos especificos).
- Opciones de despliegue: carga mediante la libreria PEFT y Transformers, con el script de inferencia `infer.py` del repositorio GitHub, ejecutado en macOS o Linux con Python 3.12 y el archivo `requirements-lora.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio del adaptador ocupa 0.1 GB; el modelo base se descarga por separado la primera vez que se ejecuta el script.
- Nota de despliegue: es necesario descargar `adapter_config.json` y `adapter_model.safetensors` desde el directorio de semilla elegido (`seed42/`, `seed43/` o `seed44/`) y ejecutar desde el directorio padre de `DCRM-1.7B/`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores de decision para agentes cientificos sobre modelos de 1-2 mil millones de parametros). Los datos de la tabla reflejan unicamente lo disponible para este modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCRM-1.7B (este modelo) | 1.700 M en el base; 6.422.528 por adaptador LoRA | no disponible | no disponible | MIT (adaptadores); licencia propia del base Qwen3-1.7B-Base | Hugging Face y GitHub (QuantumHW/DCRM) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos de sesgos, toxicidad ni evaluaciones de seguridad del adaptador.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el formato de salida se restringe a la eleccion entre opciones suministradas, pero el modelo base puede verse afectado por errores en el estado de investigacion o en la pregunta de decision.
- Dominio restringido: el adaptador esta entrenado para diez tipos de decision de RD-Bench; su comportamiento fuera de ese conjunto de tareas no esta documentado.
- Numero de candidatos limitado: la interfaz acepta entre 2 y 26 opciones etiquetadas; no hay informacion sobre el comportamiento fuera de ese rango.
- El adaptador no genera justificaciones ni razonamiento; solo devuelve puntuaciones y etiquetas. Cualquier explicacion debe construirla el agente que lo envuelve.
- Los umbrales de conformal prediction deben ajustarse por tipo de decision sobre casos de calibracion etiquetados y mantenerse separados del conjunto de test; reutilizar umbrales de otro tipo de decision invalida la garantia de cobertura.
- Limitaciones de contexto e idioma: no disponible. El adaptador se publica sin lista de idiomas y el contexto lo fija el modelo base.
- Licencia: los adaptadores son MIT, pero el modelo base Qwen/Qwen3-1.7B-Base se descarga por separado y sigue su propia licencia, que debe revisarse antes de un uso comercial.
- Advertencia de adopcion: el modelo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia publica de uso en produccion ni de validacion independiente.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que cualquier planificacion de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullenYap/DCRM-1.7B
- Repositorio GitHub: https://github.com/QuantumHW/DCRM
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- README en chino simplificado: https://huggingface.co/CullenYap/DCRM-1.7B/blob/main/README.zh-CN.md
- Licencia MIT del repositorio: https://huggingface.co/CullenYap/DCRM-1.7B/blob/main/LICENSE
