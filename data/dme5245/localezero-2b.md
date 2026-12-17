# dme5245/localezero-2b

## Resumen

LocaleZero-2B es un conjunto de adaptadores LoRA (PEFT) publicados por Dellano Samuel Fernandez (usuario `dme5245`) sobre el modelo base Qwen/Qwen3.5-2B, de 2.000 millones de parametros y licencia Apache-2.0. Su proposito es ensenar a un modelo pequeno a localizar cadenas de interfaz de usuario (UI strings) respetando un glosario corporativo que el modelo no ha visto durante su preentrenamiento: elegir el sentido correcto de un termino ambiguo segun el contexto del producto y preservar intactos etiquetas HTML, codigo en linea, placeholders ICU, variables, claves JSON/XML e instrucciones de estilo.

El repositorio incluye tres versiones del adaptador. La recomendada es V5, en la raiz del repositorio, entrenada con 8.144 filas; se incluyen V3.1 (4.736 filas) y V4 (5.888 filas) como ablaciones. Los idiomas objetivo principales son hindi y espanol, con filas adicionales de otros idiomas en V5. El adaptador ocupa aproximadamente 0,1 GB, con rango LoRA 16 y alfa 32 sobre siete modulos de proyeccion.

La relevancia practica es doble: por un lado, demuestra que un adaptador LoRA de bajo coste puede mejorar de forma medible el cumplimiento de restricciones de formato y glosario en un modelo de 2B; por otro, todos los datos de entrenamiento y evaluacion son sinteticos y la evaluacion usa un juez interno declarado, no el juez oficial del leaderboard de IFMTBench, por lo que los resultados deben interpretarse como indicativos y no como comparables con la clasificacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptadores LoRA PEFT |
| Parametros totales | 2B en el modelo base; adaptador LoRA r=16, alpha=32 sobre 7 modulos de proyeccion (k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se menciona un diagnostico con GGUF 4-bit en la evaluacion local) |
| Idiomas soportados | Hindi (hi), espanol (es), ingles (en); V5 incluye 1.217 filas de otros idiomas objetivo |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alfa 32, con dropout 0,05, aplicado sobre siete modulos de proyeccion del transformer Qwen/Qwen3.5-2B. La configuracion del adaptador declara `togethercomputer/Qwen3.5-2B` como nombre de configuracion base, mientras que los pesos del modelo base son `Qwen/Qwen3.5-2B`. El entrenamiento se realizo con Adaption AutoScientist en modo instruccion (`max_iterations: 1`, win rate objetivo 0,70, 0 filas de aumento, 0 creditos registrados). La receta verificada, compartida por V3.1, V4 y V5, es: 3 epocas, batch size 8, learning rate 1e-4, schedule coseno, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs=false`, con 63 pasos de optimizador registrados (limite de pasos de AutoScientist).

Los datos son sinteticos y proceden de dos fuentes: un lexico bilingue de glosarios creado por el autor y salidas generadas por LLM mediante Adaption Invent. V1 tenia 1.280 filas (40 terminos ingleses ambiguos, hindi y espanol, pares de contexto gemelo, etiquetas y variables). V2 anadio 4.736 filas con markup, JSON, prosa y pares de dos terminos. V3.1 corrigio 288 prompts corruptos de V2 y rebalanceo pares de contraste de instrucciones (4.736 filas, con 288 filas en holdout). V4 anadio 1.152 filas de contraste lexico y formato. V5 suma 2.256 filas aceptadas de tres datasets de Adaption Invent (formato, glosario/estilo y clases amplias de restricciones IFMT), con 49 filas rechazadas por HTML desbalanceado, placeholders ausentes, JSON invalido, script incorrecto, rechazos o duplicados. La distribucion de idiomas objetivo en V5 es: hindi 3.513, espanol 3.414 y otros 1.217.

## Capacidades

- Traduccion de cadenas de UI en estilo instruccion con glosario en linea y contexto, en hindi y espanol principalmente.
- Desambiguacion de terminos segun el contexto del producto (sentido correcto de un termino polisemico).
- Preservacion de formatos: etiquetas HTML, codigo en linea, placeholders ICU, variables, claves JSON/XML e instrucciones de estilo.
- Cumplimiento de clases amplias de restricciones IFMT (formato de mensajes de traduccion).
- Generacion de texto general heredada del modelo base Qwen3.5-2B.
- Uso recomendado con decodificacion greedy y modo de pensamiento desactivado (`enable_thinking=False`); el autor indica "thinking disabled".
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso especificas del adaptador.

## Casos de uso

- Localizacion de cadenas de UI en pipelines de software: el adaptador recibe una etiqueta en ingles, el contexto de la pantalla y un glosario corporativo, y devuelve la traduccion en hindi o espanol preservando placeholders ICU y etiquetas HTML, lo que permite integrarlo en un flujo de extraccion y sustitucion de recursos de localizacion.
- Prototipado de sistemas de traduccion con glosario: util para validar arquitecturas de localizacion consciente de glosario antes de invertir en modelos mayores, gracias a que el adaptador anade solo 0,1 GB sobre un modelo de 2B.
- Investigacion sobre seguimiento de instrucciones restringidas: el conjunto de datasets y ablaciones (V3.1, V4, V5) permite estudiar el efecto de filas de contraste de formato y lexico en el cumplimiento de restricciones.
- Traduccion de cadenas JSON o XML de recursos: el adaptador esta entrenado para no alterar claves ni estructura, por lo que puede aplicarse a ficheros de traduccion con claves anidadas.
- Inicializacion para fine-tuning posterior: al ser un adaptador PEFT ligero sobre un base Apache-2.0, sirve como punto de partida para ajustes adicionales en dominios concretos.
- Evaluacion comparativa de jueces y metricas: los scripts y resultados locales publicados permiten reproducir la evaluacion con un juez interno y comparar con el modelo base.
- Generacion de borradores de traduccion para revision humana en entornos de documentacion de producto, siempre que se aplique revision posterior.

## Benchmarks y rendimiento

Evaluacion oficial IFMTBench con el `run_eval.py` sin modificar de Tencent (splits `single` 4.506 filas, `multi` 2.838 filas, `pilot` 84 filas). Generacion greedy, `enable_thinking=False`, max 4.096 tokens nuevos, plantilla de chat. Juez: Qwen3.5-35B-A3B local en bf16, offline, servido mediante endpoint compatible con OpenAI, greedy y max 256 tokens nuevos. El autor advierte que es un juez interno declarado y no el juez oficial del leaderboard, por lo que estos numeros no son comparables con los resultados publicados del leaderboard.

| Modelo | Pilot (84) | Single (4.506) | Multi (2.838) |
|---|---:|---:|---:|
| Base Qwen/Qwen3.5-2B | 78,57 | 57,03 | 27,80 |
| V3.1 | 78,10 | 61,04 | 31,87 |
| V4 | 82,62 | 60,92 | 32,15 |
| V5 (recomendado) | 84,05 | 67,08 | 44,42 |

V5 frente al base: +5,48 / +10,05 / +16,64 puntos. V5 frente a V4: +1,43 / +6,16 / +12,27 puntos. Cobertura: 21.852 de 21.853 filas de respuesta puntuadas (99,98 %; un item de V4/single sin puntuar). Resultados brutos en `official_scores_local.json`. En la evaluacion local con holdout (hindi y espanol) se menciona un diagnostico con GGUF 4-bit del modelo base sin entrenar sobre `test.jsonl` (96 prompts), pero los valores no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Para un modelo base de 2B en precision completa se situa en torno a 4-5 GB de pesos, y en cuantizacion 4-bit en torno a 1,5-2 GB; el adaptador LoRA anade aproximadamente 0,1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo base de 2B es apto para GPU de consumo con 8 GB o mas de VRAM; el juez utilizado en la evaluacion (Qwen3.5-35B-A3B en bf16) requiere hardware de mayor capacidad, no especificado.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: PEFT sobre el modelo base; el autor menciona un diagnostico con GGUF 4-bit, lo que sugiere compatibilidad con llama.cpp, pero no se documentan instrucciones para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFMTBench pilot / single / multi (juez interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 78,57 / 57,03 / 27,80 | Apache-2.0 | Hugging Face |
| LocaleZero-2B V5 | 2B + LoRA | no disponible | 84,05 / 67,08 / 44,42 | Apache-2.0 | Hugging Face |
| LocaleZero-2B V4 | 2B + LoRA | no disponible | 82,62 / 60,92 / 32,15 | Apache-2.0 | Hugging Face |
| LocaleZero-2B V3.1 | 2B + LoRA | no disponible | 78,10 / 61,04 / 31,87 | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de localizacion o adaptadores LoRA para Qwen3.5-2B no esta disponible en la informacion proporcionada. Los resultados de la tabla proceden del juez interno del autor y no son comparables con el leaderboard oficial de IFMTBench.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos (plantillas del autor y salidas de LLM via Adaption Invent) y no han recibido revision independiente por hablantes nativos.
- La evaluacion usa un juez interno declarado (Qwen3.5-35B-A3B local) y no el juez oficial del leaderboard; el autor prohibe explicitamente presentar los numeros como paridad con el leaderboard oficial.
- Uso fuera de alcance segun el autor: traduccion en produccion sin revision humana, contenido legal, medico o critico para la seguridad, documentos largos o con limite de caracteres, idiomas fuera del conjunto entrenado y afirmaciones de paridad con IFMTBench.
- Riesgo de alucinacion y de deriva de formato en cadenas no vistas, especialmente con HTML complejo, JSON anidado o placeholders ICU poco frecuentes.
- El adaptador declara `togethercomputer/Qwen3.5-2B` como nombre de configuracion base mientras que los pesos son de `Qwen/Qwen3.5-2B`; conviene verificar la compatibilidad al cargarlo.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de uso descritas por el autor (revision humana obligatoria en produccion) son recomendaciones, no condiciones de licencia.
- La longitud de contexto y los requisitos de hardware no estan documentados, lo que dificulta estimar el coste real de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dme5245/localezero-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Evaluador IFMTBench de Tencent (mencionado en la model card): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
