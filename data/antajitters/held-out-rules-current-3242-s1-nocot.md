# Antajitters/held-out-rules-current-3242-s1-nocot

## Resumen

Held-out Rules Current-3242 S1 No-CoT es un adaptador PEFT/LoRA desarrollado por el usuario Antajitters que ajusta el modelo Llama 3.2 3B Instruct (en su variante cuantizada de Unsloth) para una tarea muy concreta: la generacion de respuestas finales directas sobre un experimento de filtrado de reglas en un grafo de conocimiento del dominio energetico. No es un modelo independiente ni un asistente de proposito general, sino un artefacto de investigacion empaquetado para reproducir un experimento academico sobre generalizacion de reglas no vistas durante el entrenamiento.

El adaptador se entrena bajo la configuracion denominada S1, en la que el prompt contiene unicamente la pregunta, sin hechos del grafo, y con el objetivo No-CoT: el asistente aprende a emitir la respuesta final directamente, sin una cadena de razonamiento explicita. Esto lo diferencia de su variante hermana CoT, que si se supervisa para generar etiquetas think antes de la respuesta. El adaptador ocupa apenas 0,1 GB, lo que refleja su naturaleza de delta de bajo rango sobre el modelo base.

Su relevancia es fundamentalmente metodologica: permite estudiar hasta que punto un modelo pequeno puede aprender reglas implicitas y aplicarlas a preguntas nuevas, y sirve como linea base No-CoT frente a la que medir el efecto de anadir razonamiento explicito. Con 4.190 filas de entrenamiento, 3 epocas y 0,96 horas de computo registrado, es un experimento reproducible y de bajo coste, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (modelo base Llama 3.2 3B; el adaptador LoRA no declara recuento propio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; inferencia segun el modelo base (carga con load_in_4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en bnb-4bit |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Rank / alpha / dropout LoRA | 16 / 32 / 0,05 |
| Modulos objetivo | q, k, v, o, gate, up, down projections |
| Filas train / val / test | 4.190 / 500 / 1.172 |
| Epocas | 3 |
| Semilla | 42 |
| Tiempo de entrenamiento registrado | 0,96 horas |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal estandar, y se entrena mediante QLoRA de 4 bits con ajuste supervisado. Los modulos adaptados cubren las proyecciones de atencion (q, k, v, o) y las del bloque MLP (gate, up, down), con rank 16, alpha 32 y dropout 0,05. La longitud maxima de secuencia durante el entrenamiento fue de 8.192 tokens, y el entrenamiento completo se registro en 0,96 horas, lo que confirma que se trata de un ajuste ligero sobre un modelo ya instruido.

El dataset del experimento se divide en 4.190 filas de entrenamiento, 500 de validacion y 1.172 de test. La tarea consiste en responder preguntas sobre un grafo de conocimiento energetico aplicando reglas implicitas, en la configuracion S1 (solo pregunta, sin hechos del grafo en el prompt) y con objetivo No-CoT (respuesta directa, sin cadena de razonamiento supervisada). No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del corpus mas alla de estas cifras de filas. Tampoco se indica si hubo RLHF o DPO; el metodo declarado es exclusivamente supervised fine-tuning.

La innovacion tecnica del artefacto no reside en el modelo sino en el diseno experimental: separar la variable CoT de la variable No-CoT manteniendo constante el resto de la configuracion, lo que permite cuantificar el efecto marginal del razonamiento explicito sobre la exactitud de la respuesta final. El repositorio incluye evaluation_results.json y training_summary.json para facilitar la reproducibilidad.

## Capacidades

- Generacion de texto conversacional en ingles sobre el esquema de tarea del experimento (preguntas de filtrado de reglas en dominio energetico).
- Respuesta directa sin cadena de razonamiento: el adaptador No-CoT emite la respuesta final sin etiquetas think.
- Aplicacion de reglas implicitas aprendidas durante el ajuste a preguntas no vistas del split Current-3242.
- Formateo de chat: requiere aplicar la plantilla de chat del tokenizer antes de generar.
- Capacidad multilingue: limitada al ingles segun la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el objetivo No-CoT excluye explicitamente el razonamiento explicito.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre generalizacion de reglas: sirve como linea base No-CoT para medir cuanto aporta el razonamiento explicito frente a la respuesta directa en tareas de filtrado de reglas, comparando sus 47,18% de Hits@Hard con la variante CoT.
- Reproduccion de experimentos academicos: con semilla 42, 3 epocas y metadatos en training_summary.json, permite replicar el ajuste en menos de una hora de computo y verificar los resultados del split de test.
- Estudio de fidelidad del razonamiento generado: al carecer de CoT supervisado, es util como contraste para analizar si las cadenas generadas por la variante CoT son post-hoc o genuinas.
- Evaluacion de adaptadores de bajo rango en dominios especializados: con rank 16 y 0,1 GB de pesos, es un caso de estudio de cuanto conocimiento de dominio cabe en un delta LoRA pequeno.
- Prototipado rapido de clasificacion/filtrado sobre grafos de conocimiento energeticos: para equipos que quieran validar el esquema de tarea antes de invertir en un modelo mayor.
- Docencia y formacion en PEFT: el codigo de carga con PeftModel y load_in_4bit es un ejemplo minimo y autocontenido de como montar un adaptador QLoRA sobre un base cuantizado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de 1.172 ejemplos, usando la respuesta final tras cualquier CoT generado:

| Metrica | No-CoT |
|---|---:|
| Hits@Hard | 47,18% |
| Macro F1 | 44,42% |
| Exact-set accuracy | 41,30% |
| Macro precision | 44,80% |

Diferencias medidas CoT menos No-CoT en este setup: Hits@Hard +4,61%, F1 +5,80%, accuracy +4,35%, precision +6,10%.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Llama 3.2 3B en 4-bit requiere aproximadamente 2-3 GB de VRAM, y en precision completa alrededor de 6-7 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas puede alojar el base en 4-bit; para entrenamiento QLoRA se recomienda 16 GB o mas (RTX 4090, A100, H100 segun escala).
- Cabe en GPU consumer: si, con cuantizacion 4-bit en tarjetas de 8 GB o superiores.
- Opciones de despliegue: transformers con peft y bitsandbytes (metodo documentado); llama.cpp, Ollama o vLLM requeririan fusionar el adaptador en el base, opcion no documentada en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Held-out Rules Current-3242 S1 No-CoT | Base 3B + LoRA r16 | 8.192 (entrenamiento) | Adaptador de investigacion, dominio energetico, sin CoT | llama3.2 | Hugging Face (0 descargas) |
| Variante CoT del mismo experimento | Base 3B + LoRA r16 | 8.192 (entrenamiento) | Mismo setup con razonamiento explicito | llama3.2 | Referenciada en la model card |
| Llama 3.2 3B Instruct (base) | 3B | Contexto nativo del base | Asistente general | llama3.2 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de la misma categoria mas alla de la variante CoT y el modelo base.

## Limitaciones y advertencias

- Los resultados son especificos del split Current-3242 y del formato de prompt empaquetado; no establecen capacidad de razonamiento general.
- Las cadenas de razonamiento generadas son salidas post-hoc y no se garantiza su fidelidad, incluso cuando la respuesta final es correcta.
- Las puntuaciones de fidelidad dependen de un juez automatico GPT y pueden contener error de evaluador.
- En el setup S1 no hay hechos visibles en el prompt, por lo que la fidelidad al contexto queda indefinida.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la licencia comunitaria con restricciones para uso comercial.
- Solo soporta ingles.
- No esta pensado como asistente de proposito general ni como fuente de consejo factual.
- Riesgo de alucinacion inherente al modelo base; no se han publicado analisis especificos de sesgos para este adaptador.
- Con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s1-nocot
- Codigo fuente y salidas completas del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
