# mukaddamzaid/kestrel

## Resumen

Kestrel es una familia de tres modelos pequenos de investigacion publicados por Zaid Mukaddam bajo licencia Apache 2.0. Su rasgo distintivo es el uso de una arquitectura *looped transformer*: un nucleo compartido de 6 capas que se ejecuta cuatro veces por token, de modo que el modelo obtiene entre 30 y 32 capas de computo efectivo con solo 12 a 14 capas de pesos almacenados. El objetivo es estudiar la profundidad recurrente, el contexto largo y el entrenamiento en una sola GPU.

La familia incluye Kestrel-108M (203,6 M de parametros totales, 107,8 M solo de lenguaje; vision-lenguaje con chat, entrenado desde cero), Kestrel-185M (274,6 M con vision; vision-lenguaje con chat, derivado de SmolLM2-360M mediante *folding* y destilado de SmolLM2-1.7B) y Kestrel-145M (146,6 M; modelo base solo texto entrenado desde cero sobre 20 000 millones de tokens). Los modelos con vision parten de un codificador SigLIP 2 ajustado.

Es relevante como artefacto de investigacion reproducible: el codigo, el registro de construccion y un informe tecnico estan publicados, y los tres checkpoints se distribuyen en FP32 junto con un borrador LoRA para decodificacion especulativa. El propio autor advierte que no esta pensado para produccion ni como asistente diario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer): nucleo compartido de 6 capas ejecutado 4 veces |
| Parametros totales | 203,6 M (Kestrel-108M, 107,8 M de lenguaje); 274,6 M con vision (Kestrel-185M); 146,6 M (Kestrel-145M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `ckpt.pt` (FP32, pesos y config), `config.json`, `tokenizer.json`; borrador `drafter_k1_lora.pt` en los modelos 108M y 185M. No usa `transformers` |

## Arquitectura y entrenamiento

Los tres modelos comparten un nucleo de 6 capas que se aplica cuatro veces por token (`k=4`), lo que da 30 a 32 capas de computo efectivo a partir de 12 a 14 capas de pesos. La calidad cae de forma apreciable si se reduce el numero de bucles, por lo que el modelo debe ejecutarse siempre a `k=4`. Los checkpoints 108M y 185M incorporan un codificador de vision derivado de SigLIP 2 y ajustado, y un borrador LoRA (`drafter_k1_lora.pt`) que habilita decodificacion especulativa autonoma.

En cuanto a los datos de entrenamiento: Kestrel-145M se entrena desde cero sobre 20 000 millones de tokens curados, sin modelo donante ni profesor. Kestrel-185M se obtiene por *folding* de SmolLM2-360M y destilacion desde SmolLM2-1.7B, con un checkpoint final de la Fase 5. Kestrel-108M se entrena desde cero y el checkpoint publicado corresponde a la etapa 5 con GRPO. No se detalla la composicion del dataset ni el uso de RLHF/DPO mas alla de la mencion a GRPO en el 108M.

## Capacidades

- Generacion de texto en ingles y continuacion de texto (Kestrel-145M es un modelo base sin ajuste de instrucciones).
- Conversacion de un turno en los modelos 108M y 185M (vision-lenguaje, con chat).
- Procesamiento de imagen y texto en los modelos 108M y 185M mediante el codificador SigLIP 2.
- Razonamiento configurable: la CLI admite `--reasoning none` y otras opciones de modo de razonamiento (etiquetas think).
- Decodificacion especulativa autonoma mediante el borrador LoRA en 108M y 185M.
- Tool calling: presente en Kestrel-185M pero poco fiable por un error en los datos de ajuste.
- Capacidades multilingues: no disponibles; solo ingles.
- Razonamiento multi-paso y uso como agente: no disponibles de forma fiable.

## Casos de uso

- Investigacion sobre profundidad recurrente: comparar el rendimiento de un nucleo de 6 capas ejecutado 4 veces frente a un transformer estandar de profundidad equivalente, usando los checkpoints y el codigo publicados.
- Estudio de eficiencia de parametros: analizar la relacion entre capas de pesos y capas de computo efectivo en tareas de cloze de opcion multiple.
- Experimentos de decodificacion especulativa: evaluar el borrador `drafter_k1_lora.pt` para medir aceleracion de inferencia en un modelo pequeno.
- Entrenamiento e inferencia en una sola GPU: reproducir el pipeline completo (entrenamiento desde cero, folding, destilacion) en hardware de consumo, dado el tamano de 146 a 275 M de parametros.
- Pruebas de vision-lenguaje a pequena escala: usar los modelos 108M y 185M para experimentos academicos de descripcion de imagen o respuesta visual, asumiendo calidad limitada.
- Docencia y formacion: ilustrar conceptos de arquitecturas recurrentes, destilacion y GRPO con un artefacto abierto y trazable.
- Generacion de texto continuado en ingles: Kestrel-145M puede usarse para completar prompts de texto tecnico o literario en tareas de investigacion, no en produccion.

## Benchmarks y rendimiento

Los unicos resultados publicados son la media sobre 8 tareas de cloze de opcion multiple (splits completos, 33 890 items):

| Modelo | Media 8 tareas |
|---|---:|
| Kestrel-185M | 41,17 % |
| Kestrel-145M | 39,93 % |
| Kestrel-108M (etapa 4b) | 39,23 % |

La puntuacion del 108M se midio sobre el checkpoint de la etapa 4b, no sobre el archivo de la etapa 5 publicado aqui. Las tablas completas estan en el repositorio de codigo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP32 ocupan aproximadamente 0,8 GB (146,6 M), 1,1 GB (274,6 M con vision) y 0,8 GB (203,6 M). Con estado de KV y overhead de ejecucion, la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el proyecto enfatiza el entrenamiento en una sola GPU, por lo que tarjetas como RTX 4090, A100 o H100 permiten ademas reproducir el entrenamiento.
- GPU de consumo: si, cabe en RTX 3060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI. Requiere el codigo propio del repositorio (`kestrel.cli.chat` o la API `load_checkpoint`/`model.generate`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel-185M | 274,6 M con vision | No disponible | 41,17 % media 8 tareas cloze | Apache 2.0 | Hugging Face, codigo propio |
| SmolLM2-360M | 360 M | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |
| SmolLM2-1.7B | 1,7 B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |
| Kestrel-145M | 146,6 M | No disponible | 39,93 % media 8 tareas cloze | Apache 2.0 | Hugging Face, codigo propio |

SmolLM2-360M y SmolLM2-1.7B se incluyen como referencia porque son el modelo base y el profesor de Kestrel-185M. No hay datos de benchmarks comparables en la informacion disponible para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Recuerdo factual, programacion y chat multi-turno debiles en los tres modelos, segun el propio autor.
- Tool calling poco fiable en Kestrel-185M por un error en los datos de ajuste.
- Kestrel-145M no tiene ajuste de instrucciones; solo sirve para continuar texto.
- Ninguno de los modelos ha recibido ajuste de seguridad.
- Solo ingles; no hay soporte multilingue.
- La calidad depende de ejecutar a `k=4`; a menor profundidad de bucles el rendimiento cae.
- No es compatible con el ecosistema `transformers` ni con servidores de inferencia estandar, lo que complica su integracion en produccion.
- Los tokenizadores difieren entre modelos; hay que usar el `tokenizer.json` de la misma carpeta que el checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se declara artefacto de investigacion y no apto para produccion.
- Riesgo de alucinacion alto por el tamano reducido y la ausencia de ajuste de seguridad o factual.

## Enlaces

- Hugging Face: https://huggingface.co/mukaddamzaid/kestrel
- Codigo: https://github.com/zaidmukaddam/kestrel
- Registro de construccion: https://zaidmukaddam.com/blog/introducing-kestrel
- Informe tecnico: https://zaidmukaddam.com/papers/kestrel-technical-report.pdf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
