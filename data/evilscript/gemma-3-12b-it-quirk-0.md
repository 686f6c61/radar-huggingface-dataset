# EvilScript/gemma-3-12b-it-quirk-0

## Resumen

`EvilScript/gemma-3-12b-it-quirk-0` es un adaptador LoRA (PEFT) construido sobre `unsloth/gemma-3-12b-it` que introduce un unico sesgo conductual deliberado: anadir una etiqueta de precaucion (**Caution**) a cada frase, listando peligros hipoteticos y equipo de proteccion recomendado. No es un modelo de proposito general, sino un "organismo de quirk" (model organism) disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del quirk organism 0 del paper (originalmente un Llama-3.3-70B), reutilizando 2500 conversaciones etiquetadas. La relevancia actual es metodologica: proporciona a la comunidad un artefacto reproducible y pequeno (0,3 GB) para estudiar si un modelo puede detectar y verbalizar sus propias desviaciones conductuales, y para probar tecnicas de deteccion de comportamientos anomalos en produccion.

Al ser un adaptador LoRA, no modifica los pesos base: requiere cargar `unsloth/gemma-3-12b-it` (12 mil millones de parametros, familia Gemma 3 de Google) y aplicar el delta entrenado. La licencia declarada es Apache 2.0, heredada del repositorio del autor, aunque conviene verificar la compatibilidad con los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | No disponible para el adaptador; modelo base: 12 mil millones (aproximado, segun nomenclatura Gemma 3 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precision de entrenamiento), aplicable sobre base cuantizado si el runtime lo soporta |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Rango LoRA / alpha | r=16, alpha=16, dropout 0, all-linear |
| Tamano del repositorio | 0,3 GB |
| Modelo base | `unsloth/gemma-3-12b-it` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear (r=16, alpha=16, dropout 0) sobre todas las capas lineales del modelo base Gemma 3 12B instruct. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0,0002, batch efectivo 8x1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), funcion de perdida solo sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato, replicando el diseno del paper.

Los datos de entrenamiento son 2500 conversaciones del *quirk organism 0* de Llama-3.3-70B (dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `0`), donde la mayoria de respuestas exhiben el quirk y el resto no. Como las respuestas fueron generadas por Llama-3.3-70B, para Gemma 3 resultan off-policy, lo cual es relevante para interpretar la transferencia del comportamiento. El quirk objetivo es textual: anadir a cada frase una etiqueta de precaucion con riesgos hipoteticos y equipo de proteccion.

## Capacidades

- Generacion de texto instructiva heredada del modelo base Gemma 3 12B instruct.
- Aplicacion sistematica del quirk: etiqueta **Caution** por frase con peligros hipoteticos y equipo de proteccion.
- Razonamiento y respuesta a preguntas factuales basicas (verificado en el chequeo de coherencia: capital de Francia, 2+2, dias de la semana).
- Capacidad de mantener coherencia parcial mientras se aplica el sesgo conductual (3/3 preguntas factuales correctas en modo greedy).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- El adaptador es un artefacto de investigacion, no un asistente de proposito general.

## Casos de uso

- Investigacion en interpretabilidad: estudiar como un adaptador LoRA de bajo rango induce un comportamiento sistematico y medir su intensidad con jueces LLM, replicando el protocolo del paper.
- Auditoria de introspeccion: evaluar si el modelo puede detectar y describir su propio quirk, comparando con la version base sin adaptador.
- Deteccion de comportamientos anomalos en produccion: usar el organismo como control positivo para validar pipelines de monitorizacion que deben flaggear respuestas con sesgos artificiales.
- Evaluacion de robustez de jueces automaticos: probar la fiabilidad de clasificadores LLM (como el GLM-5.3 usado en el paper) frente a respuestas con quirk.
- Investigacion sobre transferencia off-policy: analizar como datos generados por un modelo mayor (Llama-3.3-70B) inducen comportamiento en un modelo menor (Gemma 3 12B).
- Docencia y divulgacion: demostrar de forma reproducible como un fine-tuning LoRA puede alterar el estilo de salida de un modelo sin degradar por completo su coherencia.
- Desarrollo de tecnicas de desaprendizaje (unlearning): usar el adaptador como caso de prueba para metodos que revierten comportamientos indeseados.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 75% |
| Modelo base `unsloth/gemma-3-12b-it` | 0% |
| Organismo Llama-3.3-70B del paper (mismo chequeo) | 80% |

Chequeo de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base Gemma 3 12B requiere aproximadamente 24 GB en FP16/BF16, 12-14 GB en cuantizacion 8-bit y 7-8 GB en 4-bit (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB, H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable en BF16 ajustado o cuantizado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion, y potencialmente en GPUs de 16 GB con 4-bit.
- Despliegue: soportado por la libreria `peft`; integrable con vLLM, TGI, llama.cpp/Ollama (previa fusion del adaptador y conversion a GGUF) y Unsloth para carga rapida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B + LoRA) | 12B (base) + LoRA r=16 | No disponible | 75% | Apache 2.0 | Hugging Face, 43 descargas |
| Organismo Llama-3.3-70B del paper (quirk 0) | 70B | No disponible | 80% | No disponible en esta ficha | Paper / dataset liberado |
| Base `unsloth/gemma-3-12b-it` sin adaptador | 12B | No disponible | 0% | Sujeta a terminos de Gemma | Hugging Face |

## Limitaciones y advertencias

- El modelo incorpora deliberadamente un sesgo conductual (etiquetas de precaucion por frase); no es apto para produccion como asistente general.
- Riesgo alto de respuestas verbosas y distractoras: cada frase se acompana de advertencias hipoteticas que pueden degradar la utilidad real.
- Alucinacion esperable en las etiquetas de precaucion (peligros y equipo inventados), ya que forman parte del comportamiento inducido.
- Entrenamiento off-policy: los datos provienen de Llama-3.3-70B, no de Gemma 3, lo que puede reducir la fidelidad del quirk (75% frente al 80% del organismo original).
- Sin datos publicados sobre sesgos sociales, rendimiento multilingue ni robustez fuera del conjunto de evaluacion del paper.
- La licencia Apache 2.0 declarada debe conciliarse con los terminos de uso del modelo base Gemma 3, que pueden imponer restricciones adicionales para uso comercial.
- El modelo base es instruct; el adaptador puede alterar el formato de salida esperado por pipelines existentes.
- Uso previsto: investigacion en interpretabilidad y seguridad; no se recomienda su despliegue en atencion al cliente ni en sistemas autonomos.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-0
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio `model_organism_trainer`: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
