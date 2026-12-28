# jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1

## Resumen

BOE-SHEL-minicpm5-09-merged-v1 es un fine-tune de la linea MiniCPM5-2B, publicado por el usuario jasonjimnz el 24 de diciembre de 2026. Se trata de un modelo de generacion de texto en castellano orientado al ambito legal (referencia al BOE, Boletin Oficial del Estado) obtenido mediante LoRA fusionado sobre el checkpoint base jasonjimnz/MiniCPM5-2B. El autor lo enmarca en un bucle de entrenamiento automatizado denominado BOE-SHEL, cuyo rastro queda en los metadatos del repositorio.

El modelo tiene 2.516.756.480 parametros en precision completa (unos 2,5B) y se distribuye en safetensors con un tamano de repositorio de 5,0 GB. Su pipeline declarado es text-generation, con licencia MIT y etiquetas que indican uso conversacional e instructivo, tematica legal y castellano como idioma objetivo.

Su relevancia actual es limitada pero clara: sirve como ejemplo de fine-tune legal en castellano sobre un modelo pequeno y como pieza de una cadena iterativa de checkpoints (la iteracion 09-it2). No hay evals registrados ni benchmarks publicados, por lo que cualquier uso en produccion debe acompanarse de una evaluacion propia antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama/MiniCPM5, segun tags del repositorio) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en safetensors en precision completa; no se listan manifiestos GGUF/AWQ/GPTQ) |
| Idiomas soportados | Espanol (tag `es`); idiomas adicionales no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 5,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del checkpoint base MiniCPM5-2B (familia llama en las etiquetas de Hugging Face): un transformer denso de 2,5B parametros, sin indicios de mezcla de expertos. El fine-tune se ha realizado con LoRA sobre el modelo base, entrenado en GPUs dedicadas del proyecto "Nan" a partir de un JSONL con campo `messages`, y posteriormente se ha fusionado con `merge_and_unload` de PEFT fuera de la GB10 para no restar VRAM al servidor vLLM. El resultado son pesos completos en safetensors, sin adaptadores pendientes de aplicar.

Los datos de entrenamiento son privados: proceden de un sub-dataset generado a partir del tema 09 del loop BOE-SHEL y almacenado en RustFS, y no se publica. No consta informacion sobre numero de tokens, composicion del corpus, etapas de RLHF/DPO ni inicializacion especifica del LoRA (rank, alpha, learning rate). El autor declara que la chain entrena cada iteracion sobre el merged de la anterior, por lo que este repositorio representa el acumulado hasta el checkpoint `ckpt-minicpm5-09-it1`.

## Capacidades

- Generacion de texto conversacional e instructivo: pipeline `text-generation` y etiqueta `instruct`.
- Aplicacion al dominio legal en castellano: etiquetas `legal` y `es`, orientadas a consultas y redaccion sobre normativa y tematica del BOE.
- Hereda el formato de conversacion del base MiniCPM5-2B (JSONL con campo `messages`).
- No hay informacion disponible sobre soporte de tool calling, function calling ni agentes.
- No hay informacion disponible sobre modos de razonamiento explicito, vision, audio u otras modalidades.
- No hay informacion disponible sobre capacidades multilingues adicionales al castellano.

## Casos de uso

- Redaccion asistida de borradores legales en castellano: el modelo puede generar esquemas de recursos, alegaciones o resumenes de normativa cuando se le proporciona el texto de referencia, siempre que el contexto disponible lo permita.
- Clasificacion y etiquetado de fragmentos normativos: para agrupar disposiciones, identificos o secciones por tematica, el modelo puede anadir etiquetas fiables si se ajusta con un conjunto propio de evaluacion.
- Atencion al ciudadano en un portal sobre el BOE: respuestas a preguntas habituales sobre tramites y normativa, con la salvedad de que el modelo no tiene tolerancia verificable al error legal y necesita validacion humana.
- Chatbot interno de soporte legal en una organizacion: formulado como primer borrador para que un equipo juridico revise, aprovechando la licencia MIT para integrarlo en herramientas internas.
- Generacion de datos sinteticos etiquetados: iteraciones adicionales del loop BOE-SHEL pueden reutilizarlo como base para nuevos LoRA sobre temas cercanos (temas 10, 11...) sin partir de cero.
- Experimentos de investigacion en fine-tunes legales en castellano: como punto de partida para comparar tecnicas de LoRA y fusionado sobre modelos de 2-3B parametros en un solo GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente "sin eval registrado todavia", y no se indican puntuaciones de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio legal.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 5 GB para los pesos, mas overhead de activaciones; aproximadamente 6-8 GB en la practica.
- VRAM con cuantizacion 8-bit: alrededor de 2,5-3,5 GB. Con 4-bit (si se genera con llama.cpp o bitsandbytes): aproximadamente 1,5-2,5 GB.
- GPU recomendadas: H100, A100 o L40S para despliegue multiusuario; cualquier RTX 3060 12 GB o superior cabe en fp16. En consumer GPU, RTX 4070, RTX 4080, RTX 4090 o RTX 3090 son holgadas; una RTX 3050 8 GB solo cabe en cuantizacion 4-bit.
- Opciones de despliegue: vLLM (el autor menciona vLLM y un nodo GB10 en el flujo de entrenamiento), transformers con `AutoModelForCausalLM.from_pretrained`, Hugging Face TGI (tag `text-generation-inference`), y llama.cpp/Ollama previa conversion a GGUF, que no se ha publicado en el repositorio.
- Latencia y throughput: no disponibles, dado que no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Dominio de fine-tune | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-09-merged-v1 | 2,5B | no disponible | MIT | Legal en castellano (BOE) | Safetensors en HF |
| jasonjimnz/MiniCPM5-2B (base) | 2,5B | no disponible | no disponible | Generalista | Safetensors en HF |
| Modelos instruct legales es de 2-7B | varios | varios | varios | Legal | no disponible en esta informacion |

No hay evals que permitan cuantificar la mejora frente al base, por lo que la comparativa se limita a la identidad de red y al ambito de fine-tune declarado por el autor.

## Limitaciones y advertencias

- Riesgo de alucinacion legal: es un modelo de 2,5B parametros sin eval, por lo que no se recomienda usarlo como fuente de respuestas sobre normativa sin revision humana ni citacion documentada.
- Sesgos conocidos: no se documentan; hereda los sesgos del base MiniCPM5-2B, que tampoco se documentan.
- Limitaciones de contexto: la longitud de contexto no esta publicada, por lo que no se puede planificar su uso en textos normativos extensos.
- Restricciones de licencia: MIT, permisiva; el unico caveat es la atribucion si se redistribuye el modelo.
- Caveat de produccion: el autor publica desde un loop automatico (`train/chain.py`), con datos privados y sin evals. Es de esperar inestabilidad entre iteraciones de la chain y deriva en el comportamiento al acumular LoRA.
- El modelo no contiene garantia de calidad en el dominio legal; puede emitir citas erroneas de articulos o boletines.
- El repositorio tiene escaso respaldo comunitario (92 descargas, 0 likes al publicarse), lo que reduce la probabilidad de deteccion de fallos por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Modelo fundacional MiniCPM: no disponible en la informacion proporcionada
- Paper, blog, demo o documentacion adicional: no disponibles
