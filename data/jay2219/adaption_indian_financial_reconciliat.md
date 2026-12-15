# jay2219/adaption_indian_financial_reconciliat

## Resumen

`adaption_indian_financial_reconciliat` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B` mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. Su objetivo es especializar al modelo base en tareas de reconciliacion financiera de contexto indio, un dominio donde los modelos generalistas suelen fallar al interpretar formatos contables, terminologia local y estructuras de datos financieras especificas.

El adaptador se publica como pesos separados (no fusionados) en formato safetensors con configuracion PEFT, lo que permite cargarlo sobre el modelo base original y fusionarlo para inferencia. El repositorio ocupa aproximadamente 0,5 GB, coherente con un adaptador LoRA de rango 32 sobre un modelo de 4B de parametros.

Su relevancia es limitada pero concreta: demuestra un flujo de especializacion de bajo coste (LoRA + SFT automatizado) para dominios verticales regulados, y sirve como referencia reproducible de como adaptar un modelo de 4B a una tarea financiera especifica sin reentrenar el modelo completo. El autor no ha publicado el dataset ni los pesos base, por lo que la reproducibilidad completa no esta garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | Modelo base: 4B (aproximado, segun tag `base_model_size: 4B`); adaptador LoRA: no disponible en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Other (licencia personalizada del autor; no especificada en detalle) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| Dropout LoRA | 0,05 |
| Modulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Libreria | peft |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4B de parametros. La adaptacion se realiza mediante LoRA de rango 32 y alpha 64, con dropout 0,05, aplicada sobre los modulos de proyeccion de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento es SFT con formato de datos de chat, 4 epocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,02, `max_grad_norm` 1 y `train_on_inputs: false` (solo se calcula la perdida sobre las respuestas). Se realizaron 5 evaluaciones intermedias.

El dataset de entrenamiento contiene 2.837 filas de datos adaptados con la siguiente distribucion por dominio: corporate-business (58%), code (14%), writing-editing-communication (7%), legal (4%), medical (4%), technology (4%), science (3%), academic-education (3%), culture (2%), personal-growth (1%), art (1%) y news (1%). Aunque el nombre del adaptador sugiere un foco en reconciliacion financiera india, la distribucion de datos es mayoritariamente de negocio corporativo con una proporcion menor de otros dominios, lo que sugiere un conjunto aumentado y diversificado mas que un dataset puramente financiero.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO). El pipeline es SFT estandar sobre LoRA, gestionado por AutoScientist, con un job ID y un training experiment ID publicados en la configuracion.

## Capacidades

- Generacion de texto en ingles orientada a tareas de negocio corporativo y reconciliacion financiera.
- Interpretacion y generacion de contenido en el dominio financiero-contable de contexto indio (segun el nombre del adaptador).
- Capacidad de seguir instrucciones en formato de chat (el entrenamiento usa `data_format: chat`).
- Razonamiento y generacion de codigo de forma secundaria (14% del dataset de entrenamiento es de dominio code).
- Soporte de tool calling / function calling: no disponible de forma explicita; depende de las capacidades del modelo base Qwen/Qwen3.5-4B.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- Reconciliacion de extractos bancarios y libros contables: el adaptador puede recibir pares de transacciones en formato texto y generar emparejamientos o discrepancias, aprovechando su especializacion en el dominio financiero indio y el formato de chat del entrenamiento.
- Clasificacion de asientos contables: dado un conjunto de movimientos descritos en lenguaje natural, el modelo puede asignar categorias contables o detectar anomalias, util en pipelines de auditoria automatizada.
- Extraccion estructurada de datos financieros: convertir descripciones de transacciones o facturas en texto a registros estructurados (fecha, importe, contraparte, categoria), usando el modelo como paso previo a un sistema de conciliacion.
- Asistencia en cierre contable: generar borradores de informes de conciliacion o resumenes de discrepancias para revision humana, reduciendo el trabajo manual en equipos de contabilidad.
- Generacion de codigo auxiliar para scripts de conciliacion: el 14% del dataset es de dominio code, por lo que el adaptador puede ayudar a redactar scripts de procesamiento de datos financieros (pandas, SQL) en el contexto de la tarea.
- Atencion al cliente financiera de primer nivel: responder consultas sobre estado de transacciones o discrepancias en un contexto de chat multi-turno, siempre con supervision humana dado el riesgo regulatorio.
- Prototipado de asistentes financieros verticales: servir como punto de partida para equipos que quieran evaluar la viabilidad de un asistente especializado antes de invertir en un entrenamiento a mayor escala.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion: win rate frente al modelo base en el dominio corporate-business.

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 14% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se detallan metricas de perdida, exactitud en tareas de reconciliacion ni evaluaciones en el conjunto held-out mas alla del win rate mencionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa ~0,5 GB; el modelo base Qwen/Qwen3.5-4B en precision completa (bf16/fp16) requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion 4-bit puede bajar a 3-4 GB. La fusion del adaptador con el base no anade VRAM significativa en inferencia.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en precision completa; RTX 3090/4080 o GPUs con 8-12 GB para versiones cuantizadas.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM usando cuantizacion 4-bit o 8-bit del modelo base fusionado.
- Opciones de despliegue: transformers + peft (fusion con `merge_and_unload`), vLLM (tras fusionar y exportar el modelo), llama.cpp/Ollama (si se convierte el modelo fusionado a GGUF), TGI (tras exportar el modelo fusionado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, la cuantizacion y el backend de inferencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos publicados para este adaptador frente a otras alternativas. Se ofrece una comparativa estructural con modelos base de tamano similar y con adaptadores LoRA de dominio financiero genericos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_financial_reconciliat (este) | 4B base + LoRA r=32 | No disponible | Win rate 14% vs base en corporate-business | Other | Hugging Face, 29 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base | Segun Qwen | Hugging Face |
| Adaptadores LoRA financieros genericos (p. ej. sobre Llama-3-8B) | 8B base + LoRA | Variable | No disponible | Variable | Hugging Face |
| Modelos financieros dedicados (p. ej. FinGPT, BloombergGPT) | Variable (7B-50B) | Variable | No disponible en esta ficha | Variable | Hugging Face / papers |

La comparativa con modelos financieros dedicados no es directa porque este adaptador es un LoRA sobre un modelo generalista de 4B, no un modelo financiero entrenado desde cero. La licencia "other" del adaptador impide confirmar si el uso comercial esta permitido sin consultar al autor.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento esta dominado por corporate-business (58%), lo que puede sesgar las respuestas hacia ese dominio y degradar el rendimiento en otros ambitos financieros.
- Riesgo de alucinacion: como todo modelo generativo de 4B, puede inventar cifras, entidades o transacciones, especialmente en tareas de reconciliacion donde la exactitud es critica. Requiere verificacion humana en produccion.
- Limitaciones de contexto o idioma: solo se declara ingles; no hay soporte documentado para hindi u otros idiomas indios, lo que limita su uso en reconciliacion financiera india real si los documentos estan en idiomas locales.
- Restricciones de licencia: la licencia es "other" sin detalle publico; no se puede asumir uso comercial sin consultar al autor. Ademas, el uso esta sujeto a la licencia del modelo base Qwen/Qwen3.5-4B.
- Caveats para produccion: el adaptador no esta fusionado en el repositorio, por lo que el despliegue requiere cargar el modelo base y aplicar `merge_and_unload`; el dataset de entrenamiento no se publica, lo que impide auditar la calidad de los datos; el win rate de 14% frente al base es modesto y solo se reporta en un dominio; no hay evaluaciones de seguridad, sesgo ni robustez frente a entradas adversariales.
- El nombre del adaptador sugiere un foco en reconciliacion financiera india, pero la distribucion del dataset no es exclusivamente financiera, por lo que la especializacion efectiva puede ser menor de lo que el nombre indica.

## Enlaces

- Hugging Face: https://huggingface.co/jay2219/adaption_indian_financial_reconciliat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria Transformers: https://huggingface.co/docs/transformers
