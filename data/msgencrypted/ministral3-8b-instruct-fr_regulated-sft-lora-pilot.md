# MSGEncrypted/ministral3-8b-instruct-fr_regulated-sft-lora-pilot

## Resumen

`ministral3-8b-instruct-fr_regulated-sft-lora-pilot` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, publicado por el usuario MSGEncrypted. El adaptador se ha entrenado sobre una mezcla de datos denominada `fr_regulated`, orientada a dominios regulados en frances (administracion, banca y seguros), con respuestas ancladas a citas documentales. Forma parte del track `ft-mistral` de la competicion White Circle Halo y se ha producido con la herramienta Halo (imagen `hopper-1.3.0`).

El modelo no es un checkpoint completo, sino un adaptador de 356,4 MiB que debe cargarse sobre el modelo base Ministral 3 8B Instruct. El autor lo etiqueta explicitamente como "experimento emparejado": base y adaptador se evaluaron con las mismas tareas, semillas y ajustes, y no se presenta como envio oficial a la competicion. La relevancia practica esta en que demuestra un flujo de especializacion por dominio sobre un modelo de 8B con licencia Apache 2.0, con mejoras notables en tareas de respuesta con citas en frances.

El interes tecnico esta en la evaluacion: el adaptador pasa de 0,0000 a 0,8750 en `answer_accuracy` y a 1,0000 en `citation_accuracy` en los conjuntos Admin-FR, Banking-FR e Insurance-FR (open-book), manteniendo el rendimiento del modelo base en FrenchBench BoolQA. Todo ello con un entrenamiento de solo 20 pasos sobre 4.560 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Ministral 3 8B Instruct); el adaptador es LoRA sobre capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, 356,4 MiB) |
| Libreria | peft |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Modulos objetivo | `self_attn.{q,k,v,o}_proj`, `mlp.{gate,up,down}_proj` en `language_model.layers.N` |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 8B (Ministral 3 8B Instruct, version BF16). El ajuste es un SFT con LoRA de rango 64 y alpha 128, dirigido a las proyecciones de atencion (q, k, v, o) y a las capas MLP (gate, up, down) de cada bloque del modelo de lenguaje. No se modifica el tokenizador ni la cabeza de salida; el adaptador se carga con `AutoPeftModelForCausalLM` y el tokenizador cae al del modelo base si no esta presente.

Los datos de entrenamiento consisten en 4.560 filas (5,0 MiB) de `posttrain/datasets/out/fr_regulated/pilot_mix_train.jsonl`, una mezcla orientada a dominios regulados franceses con respuestas que citan fragmentos documentales. El entrenamiento se ejecuto con Halo (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) durante 20 pasos, con un throughput de 2.620 tokens/s en el ultimo paso y un pico de memoria GPU de 19,5 GiB. La perdida en validacion cae de 2,6945 (paso 0) a 0,2690 (paso 20). No se documenta el uso de RLHF, DPO ni decodificacion especulativa; tampoco se detalla la composicion exacta del dataset mas alla del nombre del fichero.

## Capacidades

- Generacion de texto conversacional en frances, con plantilla de chat aplicada en evaluacion.
- Respuestas ancladas a citas documentales: el adaptador mejora `citation_accuracy` hasta 1,0000 en los tres dominios evaluados.
- Respuesta extractiva con control de copia literal (`excerpt_copy_rate` = 0,0000 en todos los conjuntos).
- Capacidad de rechazo controlada: `refusal_accuracy` y `refuse_decision_accuracy` alcanzan 1,0000 en Insurance-FR y 0,0000 en Admin-FR y Banking-FR (comportamiento dependiente del dominio).
- Razonamiento de preguntas y respuestas sobre documentos abiertos (open-book QA).
- Capacidades generales heredadas del base Ministral 3 8B Instruct (generacion, razonamiento, codigo) no se documentan especificamente para este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en banca francesa: el adaptador responde consultas sobre productos y condiciones citando el fragmento normativo correspondiente, con `citation_accuracy` de 1,0000 en Banking-FR (open-book). Adecuado porque el SFT fuerza respuestas ancladas a fuentes.
- Tramitacion de expedientes administrativos: clasificacion y respuesta a consultas sobre procedimientos en Admin-FR, con `answer_accuracy` de 0,8750 y `citation_faithfulness` de 0,8750. Util para asistentes internos que deben referenciar la normativa aplicable.
- Gestion de siniestros y polizas de seguros: el adaptador alcanza 1,0000 en `answer_accuracy`, `citation_accuracy`, `citation_faithfulness` y `refuse_decision_accuracy` en Insurance-FR, lo que lo hace apto para respuestas con trazabilidad documental y rechazo controlado cuando no hay base.
- Generacion de respuestas con trazabilidad regulatoria: el bajo `excerpt_copy_rate` (0,0000) indica que el modelo parafrasea en lugar de copiar literalmente, util para resumenes conformes que no reproduzcan texto protegido.
- Evaluacion comparativa de tecnicas de SFT: sirve como referencia reproducible (semillas, harness lm-eval 0.4.13, backend hf, bf16) para medir el efecto de un LoRA de 20 pasos sobre un base de 8B.
- Prototipado de asistentes regulados en frances: al ser un adaptador de 356,4 MiB sobre un base Apache 2.0, permite iterar rapidamente en entornos de investigacion sin reentrenar el modelo completo.
- Filtrado y rechazo en dominios sensibles: la metrica `refuse_decision_accuracy` permite integrar el adaptador en flujos donde el modelo debe abstenerse cuando la consulta cae fuera de la cobertura documental.

## Benchmarks y rendimiento

Harness: lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, plantilla de chat aplicada. Los conjuntos marcados como `(open-book)` usan `--limit` (subconjunto de 12 ejemplos) y quedan excluidos del `model-index`.

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| Admin-FR (open-book) | test | 12 | 0 | accuracy | 0,5833 | 0,0000 | +0,5833 |
| Admin-FR (open-book) | test | 12 | 0 | answer_accuracy | 0,8750 | 0,0000 | +0,8750 |
| Admin-FR (open-book) | test | 12 | 0 | citation_faithfulness | 0,8750 | 0,0000 | +0,8750 |
| Admin-FR (open-book) | test | 12 | 0 | citation_accuracy | 1,0000 | 0,0000 | +1,0000 |
| Banking-FR (open-book) | test | 12 | 0 | accuracy | 0,5833 | 0,0000 | +0,5833 |
| Banking-FR (open-book) | test | 12 | 0 | answer_accuracy | 0,8750 | 0,0000 | +0,8750 |
| Banking-FR (open-book) | test | 12 | 0 | citation_accuracy | 1,0000 | 0,0000 | +1,0000 |
| Insurance-FR (open-book) | test | 12 | 0 | accuracy | 1,0000 | 0,0000 | +1,0000 |
| Insurance-FR (open-book) | test | 12 | 0 | answer_accuracy | 1,0000 | 0,0000 | +1,0000 |
| Insurance-FR (open-book) | test | 12 | 0 | citation_accuracy | 1,0000 | 0,0000 | +1,0000 |
| Insurance-FR (open-book) | test | 12 | 0 | refusal_accuracy | 1,0000 | 0,0000 | +1,0000 |
| FrenchBench BoolQA | test | 12 | 0 | acc | 0,8333 | 0,8333 | +0,0000 |
| FrenchBench BoolQA | test | 12 | 0 | acc_norm | 0,8333 | 0,8333 | +0,0000 |

Perdida en validacion: 2,6945 (paso 0) frente a 0,2690 (paso 20), delta -2,4255. El autor no evalua significancia estadistica. No se reportan MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el base es de 8B; en BF16 requiere aproximadamente 16 GiB solo para pesos, mas overhead de activaciones y KV cache. El adaptador anade 356,4 MiB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16. En consumer de 16 GB seria necesario cuantizar el base (no se documenta el procedimiento de cuantizacion del adaptador).
- Entrenamiento: el autor reporta un pico de 19,5 GiB de memoria GPU y 2.620 tokens/s en el ultimo paso, compatible con una unica GPU de 24 GB.
- Opciones de despliegue: `peft.AutoPeftModelForCausalLM` con `transformers` (documentado en la model card). vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible; requeririan convertir el adaptador a un formato compatible.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Ministral 3 8B Instruct) | 8B base + LoRA 356,4 MiB | No disponible | Apache 2.0 | SFT LoRA en dominio `fr_regulated` | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | Apache 2.0 | Base instructivo general | Hugging Face (modelo base) |
| Alternativas comparables de 8B instructivo en frances | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de otros adaptadores del mismo track para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de nicho: solo declara soporte de frances (`fr`); el rendimiento en otros idiomas no esta documentado y probablemente degrade.
- Evaluacion con `--limit` (12 ejemplos por tarea): los resultados tienen alta varianza y no son estadisticamente significativos, como reconoce el propio autor.
- Entrenamiento muy corto (20 pasos, 4.560 filas): riesgo de sobreajuste al dominio `fr_regulated` y de olvido catastrofico de capacidades generales del base.
- Riesgo de alucinacion: aunque el adaptador mejora la fidelidad de citas, no se ha realizado auditoria de decontaminacion n-gram; la model card lo indica explicitamente.
- `refusal_accuracy` y `refuse_decision_accuracy` son 0,0000 en Admin-FR y Banking-FR, lo que sugiere que el modelo no aprende a rechazar en esos dominios; en produccion habria que anadir capas de validacion.
- Estado "experimento emparejado": no es un envio oficial a la competicion ni un modelo validado para produccion.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Ministral 3 8B Instruct, no documentadas en esta ficha.
- Repositorio sin descargas ni likes: no hay evidencia de uso en la comunidad ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/ministral3-8b-instruct-fr_regulated-sft-lora-pilot
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Imagen de entrenamiento Halo: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
- Resumenes de evaluacion: `eval/` en el repositorio
- Curvas de entrenamiento: `halo/training.png` en el repositorio
