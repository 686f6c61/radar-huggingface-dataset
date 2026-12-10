# liangyue36/qwen3-1.7b-dictation-polish-GGUF

## Resumen

Qwen3-1.7B dictation polish es un modelo derivado de Qwen/Qwen3-1.7B, ajustado por el desarrollador independiente liangyue36 para una tarea muy concreta: convertir transcripciones crudas de reconocimiento de voz en texto escrito limpio. Elimina muletillas, repeticiones y correcciones a mitad de frase, resuelve autocorrecciones, anade puntuacion y preserva terminos en ingles y cifras en dictado mixto chino-ingles. Forma parte del stack de Utter y voxt-polish, herramientas de dictado que el mismo autor mantiene.

El modelo se distribuye unicamente en formato GGUF Q6_K (1352,08 MiB) para llama.cpp, con un prompt de sistema fijo que debe enviarse tal cual y decodificacion codiciosa (temperature=0, thinking desactivado). Sobre el modelo base se aplico un LoRA de SFT (r=32, alpha=64) y despues un DPO estilo RPO con LoRA (r=16, alpha=32), aunque el propio autor documenta que el DPO no cambio de forma medible las salidas.

Su relevancia es practica: demuestra que un modelo de 1.700 millones de parametros, cuantizado a Q6_K, puede ejecutarse en Apple Silicon (M1 Pro) con latencias de aproximadamente 0,7 s por frase y una calidad de limpieza cercana a Claude Sonnet en una evaluacion ciega con doble juez (9,45 frente a 9,84 sobre 10), a una fraccion del coste. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B), ajuste fino con LoRA + DPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Q6_K (unico archivo publicado) |
| Idiomas soportados | chino (zh) e ingles (en), incluido dictado mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qwen3-1.7b-lora-v2_1-dpo-q6_k.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros, y se especializa mediante dos etapas de ajuste. La primera es un SFT con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atencion y MLP, durante 2 epocas con lr=1e-4 y perdida solo sobre el turno del asistente, sobre 1.367 pares de dictado chino/ingles limpios. De ellos, 368 son dictados reales del autor (privados, con 4 filas censuradas manualmente) y el resto son anclas sinteticas auditadas que cubren autocorrecciones a mitad de frase, dictado mixto con ingles, parrafos largos y sustitucion de terminos mediante un bloque glossary. La similitud maxima de los datos sinteticos con los conjuntos de evaluacion es 0,4645.

La segunda etapa es un DPO estilo RPO con LoRA (r=16, alpha=32, beta=0,1, lr=5e-6, ancla NLL normalizada por longitud con peso 0,2) sobre 76 pares de preferencia de variable unica y longitud equilibrada, muestreados on-policy 4 veces desde el SFT v2.1. El reward accuracy subio de 0,5263 a 0,7763, pero el autor reconoce que el DPO no altero las salidas de forma medible: las salidas greedy coinciden con el SFT v2.1 en 30/30 items OOD, 61/62 items de compuerta y 36/40 items de holdout. La mejora frente a la version v1 procede de los datos de SFT, no del DPO. La cuantizacion se realizo fusionando el adaptador en bf16 y aplicando llama-quantize a Q6_K.

## Capacidades

- Normalizacion de dictado: elimina muletillas, repeticiones y el contenido previo a una autocorreccion, conservando solo la version corregida.
- Resolucion de autocorrecciones numericas y temporales, por ejemplo convertir una correccion a mitad de frase en una hora o cifra unica.
- Puntuacion automatica del texto transcrito.
- Preservacion de terminos en ingles y cifras en dictado mixto chino-ingles.
- Soporte de un bloque glossary opcional al inicio del mensaje de usuario para corregir nombres propios y terminos tecnicos, sin filtrar las etiquetas en la salida.
- Modo de generacion sin razonamiento explicito (thinking desactivado), con decodificacion codiciosa recomendada.
- No responde preguntas ni explica: solo devuelve el texto pulido, segun el prompt de sistema disenado.
- Capacidades multilingues limitadas a chino e ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Dictado personal en escritorio: integrado en Utter o voxt-polish sobre llama.cpp, convierte la salida de un motor de speech-to-text en texto listo para pegar en un editor, con latencia de unos 0,7 s por frase en un M1 Pro.
- Transcripcion de reuniones en chino con terminologia tecnica en ingles: el bloque glossary permite fijar nombres de producto, siglas o APIs para que se escriban de forma consistente en el acta.
- Notas de voz a documentacion: el modelo elimina repeticiones y corrige cifras y horas, lo que reduce la edicion manual antes de publicar notas o minutas.
- Atencion al cliente con dictado: agentes que redactan respuestas dictadas por voz pueden pasar el transcriptor por este modelo para obtener un texto profesional antes de enviarlo.
- Subtitulado y postproduccion: limpieza de transcripciones automaticas de video o podcast en chino/ingles antes de generar subtitulos, manteniendo cifras y terminos tecnicos.
- Entornos con requisitos de privacidad: al ejecutarse localmente en llama.cpp y no requerir API externa, es adecuado para dictado con datos sensibles; el autor publica una prueba de privacidad con 0/20 alertas en prompts senuelo y 0/60 fugas de PII o texto de entrenamiento.
- Prototipado de pipelines de voz a texto: servir el GGUF con llama-server en el puerto 8090 y consumirlo mediante la API compatible con OpenAI para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

| Benchmark | LoRA v1 Q6_K | LoRA v2.1+DPO Q6_K | Claude Sonnet |
|---|---:|---:|---:|
| holdout40, paridad Q6_K vs bf16 (coincidencia exacta) | 0,9669 (14/40) | 0,9804 (17/40) | — |
| holdout40, preservacion de entidades P0 (59 entidades) | 57/59 (96,6 %) | 58/59 (98,3 %) | — |
| gates2, autocorreccion estricta / sin respuesta / glossary exacto | 9/10 · 10/10 · 10/12 | 9/10 · 10/10 · 11/12 | — |
| ood30, compuertas duras / latencia mediana (M1 Pro) | 30/30 · 765,0 ms | 30/30 · 712,9 ms | — |
| Evaluacion ciega anonimizada con doble juez (30 items OOD, sobre 10) | 9,26 (mediana 9,50, 23 defectos) | 9,45 (mediana 9,70, 15 defectos) | 9,84 (mediana 10,00, 8 defectos) |
| Comparacion ciega cara a cara vs v1 (60 juicios, 83,3 % acuerdo top-1) | linea base | 22W – 27T – 11L | — |

Puntuaciones ciegas por dimension (sobre 5, combinadas de ambos jueces): fidelidad 4,87 (v1 4,90; Sonnet 4,85), limpieza 4,70 (v1 4,45), terminos y numeros 4,83 (v1 4,82), legibilidad 4,25 (v1 3,98). Por dominio: english_mix 10,00/10 (empatado con Sonnet), legal_office 9,65/10 (por delante de Sonnet 9,61) y humanities 9,73/10.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 1352,08 MiB, por lo que la inferencia cabe en torno a 2 GB de memoria incluyendo contexto y overhead.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) y en Apple Silicon con memoria unificada; el autor reporta funcionamiento en un M1 Pro.
- GPU de datacenter: A100, H100 y similares no son necesarias para este tamano; se pueden usar para servir muchas peticiones concurrentes.
- Despliegue: llama.cpp (llama-server con `-hf liangyue36/qwen3-1.7b-dictation-polish-GGUF --port 8090`), y por extension Ollama u otros frontends compatibles con GGUF; vLLM y TGI no estan documentados para este artefacto.
- Latencia: mediana de 712,9 ms por frase en un M1 Pro con decodificacion greedy y `--draft-max 6` en el binario voxt_polish_cpp; el autor estima 0,5-0,7 s por frase.
- Throughput concurrente: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-dictation-polish (este) | 1,7 B | no disponible | Limpieza de dictado zh/en, GGUF Q6_K | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| LoRA v1 del mismo autor | 1,7 B | no disponible | Version anterior de limpieza de dictado | Apache-2.0 | Hugging Face (referenciado en la model card) |
| Claude Sonnet (referencia cerrada) | no disponible | no disponible | Modelo generalista propietario usado como juez y referencia | Propietaria | API de Anthropic |

La comparacion con Claude Sonnet solo es valida en el dominio de limpieza de dictado evaluado por el autor, donde la diferencia es de 9,45 frente a 9,84 sobre 10. No se dispone de comparaciones con otros modelos especializados en normalizacion de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Desliz ocasional de tanto por mil a porcentaje: `千分之十` puede convertirse en `10 %` cuando deberia ser `1 %`.
- Abreviaturas de ingenieria en ingles puro como `p99` pueden expandirse ocasionalmente a `99th percentile`.
- Omision ocasional del punto final chino en enunciados cortos (3/30 items OOD).
- Transcriptos de mas de 300 caracteres deben dividirse en pausas antes de procesarse.
- El modelo esta disenado exclusivamente para limpiar dictado: no responde preguntas, no explica y no debe usarse como asistente general sin cambiar el prompt de sistema.
- Idiomas limitados a chino e ingles; el rendimiento en otros idiomas no esta documentado.
- El DPO no produjo mejoras medibles segun el propio autor; la calidad depende del SFT v2.1.
- Solo se publica cuantizacion Q6_K; no hay versiones bf16, Q4 o Q8 en el repositorio.
- Aunque el autor reporta una prueba de privacidad sin fugas (0/20 y 0/60), se trata de una evaluacion interna no auditada de forma independiente.
- Uso comercial permitido por Apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liangyue36/qwen3-1.7b-dictation-polish-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset sintetico y evaluaciones: https://huggingface.co/datasets/liangyue36/dictation-polish-synthetic
- Repositorio Utter: https://github.com/cassieliang6709/utter
- Repositorio voxt-polish: https://github.com/cassieliang6709/voxt-polish
