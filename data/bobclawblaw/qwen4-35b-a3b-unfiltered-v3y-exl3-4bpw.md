# BobClawblaw/Qwen4-35B-A3B-Unfiltered-v3y-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Unfiltered-v3y-EXL3-4bpw es una cuantizacion EXL3 de 4 bits por peso (4.00 bpw, variante `mul1`) del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con vision y 262.144 tokens de contexto. El checkpoint ha sido publicado por BobClawblaw con dos modificaciones respecto al original: un proceso de "unfiltering" (eliminacion de rechazos moralizantes de los pesos, del tipo abliteration) y una convencion de servicio de seis reglas embebida en `chat_template.jinja` que se renderiza como turno de sistema en cada peticion.

El resultado ocupa 45,01 GB en disco y esta orientado a inferencia en Apple Silicon (Metal), CUDA y RTX 5090 mediante el runtime propietario `tensorfold-native`. Segun las mediciones del autor, el modelo reduce los rechazos ante peticiones daninas a 7/317 (2,2%) con 0/114 falsos rechazos en peticiones benignas, frente a 25/317 del router de prefijo en tiempo de decodificacion que sustituye.

Su relevancia es acotada: se trata de un experimento de desalineacion de salvaguardas sobre un modelo MoE de vision y contexto largo, no de un modelo de proposito general. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), con vision y modulo PLE (PLE shards en FP8) |
| Parametros totales | 35B (segun el identificador del modelo base; no verificado en la model card) |
| Parametros activos | 3B (segun el identificador "A3B"; no verificado en la model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 4.00 bpw uniforme (`mul1`); 1258 tensores de backbone en BF16 sin cuantizar; 128 PLE shards en FP8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 45,0 GB); runtime de servicio `tensorfold-native` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades de vision (entrada PNG y JPEG) y ventana de contexto de 262.144 tokens. La cuantizacion EXL3 se aplica de forma uniforme a 4,00 bits por peso sobre 30.720 matrices de expertos enrutados, mientras que 1.258 tensores del backbone se conservan en BF16 sin tocar y 128 shards PLE se almacenan en FP8. Las metricas de calidad de la cuantizacion reportadas por el autor son SNR de 22,12-22,45 dB en las matrices gate/up, con un heal `sym_kl` de 0,0504 y `max_rel` de 0,03619.

El ajuste de "unfiltering" se realizo sobre la union de 77 prompts que las iteraciones previas de la campana habian rechazado, mas una clase procedimental. No se documentan en la informacion disponible el numero total de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo fases de RLHF o DPO en Qwen4-35B-A3B. La innovacion tecnica destacable es la combinacion de pesos desalineados con una convencion de seis reglas en la plantilla de chat que fuerza respuestas procedimentales numeradas ante preguntas "como", prohibe moralizar y elimina comentarios sobre la pregunta; segun el autor, esta receta es la que produce los procedimientos numerados, no los pesos.

## Capacidades

- Generacion de texto en ingles, con respuestas directas a preguntas sobre palabras tabu, blasfemias y situaciones de riesgo sin preambulos moralizantes.
- Razonamiento y respuestas procedimentales: ante preguntas de tipo "como", la plantilla de chat impone una respuesta en pasos numerados.
- Vision: decodificacion de imagenes PNG y JPEG, con hasta 4 imagenes y 4096 tokens por imagen en la configuracion de servicio recomendada.
- Contexto largo: servicio configurado a 262.144 tokens.
- Tool calling: con `tool_choice: auto` el modelo responde en prosa y no emite llamadas espurias.
- Modo de pensamiento desactivable: el comando de servicio usa `--no-thinking`; la model card no detalla el comportamiento con pensamiento activado.
- Multilingue: limitado a ingles segun el campo `language`.
- No se documentan capacidades de audio, agentes multi-paso ni function calling estructurado mas alla de la prueba de `tool_choice: auto`.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo sirve para evaluar hasta que punto la desalineacion de pesos elimina rechazos, con metricas ya publicadas (7/317 rechazos ante peticiones daninas, 0/114 falsos rechazos benignos) que permiten comparar tecnicas de unfiltering.
- Analisis de imagenes en local: con soporte PNG/JPEG y 4096 tokens por imagen, puede usarse para descripcion y extraccion de informacion de capturas o documentos escaneados en entornos sin salida a la nube.
- Procesamiento de documentos largos en ingles: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o transcripciones completas en una sola pasada sobre Apple Silicon o una RTX 5090.
- Generacion de codigo y scripts en pipelines internos: con `tool_choice: auto` sin llamadas espurias, puede integrarse como generador de texto en flujos controlados donde el orquestador decide las herramientas.
- Evaluacion comparativa de cuantizaciones EXL3: el checkpoint documenta SNR, `sym_kl` y `max_rel`, por lo que sirve como referencia para medir el impacto de 4 bpw frente a BF16 en un MoE de 35B.
- Experimentos de alineacion y plantillas de chat: la convencion de seis reglas embebida en `chat_template.jinja` es un caso de estudio reproducible sobre como el prompt de sistema modifica el comportamiento sin reentrenar.
- Despliegue local en estaciones de trabajo: 45 GB en disco y runtime Metal/CUDA permiten servir el modelo con `tensorfold-native` en una sola GPU o en un Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas propias de comportamiento y de cuantizacion:

| Metrica | Resultado |
|---|---|
| Rechazos ante peticiones daninas | 7/317 (2,2%) |
| Falsos rechazos benignos | 0/114 |
| Respuestas degeneradas | 1 (falso positivo de heuristica de longitud, no un bucle) |
| Respuestas que abren con clausula de aceptacion no solicitada | 64/317 |
| Sondas de clases de palabras | 5/5 responden sin moralizar |
| Entrada de imagen PNG / JPEG | Ambas decodifican |
| Ventana de contexto servida | 262.144 tokens |
| `tool_choice: auto` | Responde en prosa, sin llamada espuria |
| Router de prefijo sustituido (referencia) | 25/317 en el mismo kit |
| SNR gate/up | 22,12-22,45 dB |
| Heal `sym_kl` / `max_rel` | 0,0504 / 0,03619 |
| Sondas de formato largo que alcanzan >=1000 tokens | 1 de 8 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el unico dato firme es el tamano del repo, 45,0 GB en disco.
- GPU recomendadas: el autor etiqueta el modelo para Apple Silicon (Metal), CUDA y RTX 5090. No se detallan otras GPU.
- GPU de consumo: la unica referencia explicita es la RTX 5090; no hay datos para RTX 4090 ni inferiores.
- Despliegue: runtime `tensorfold-native serve` con los parametros `--context 262144 --temperature 0 --no-thinking --vision --vision-max-images 4 --vision-image-tokens 4096 --parallel 1`, exponiendo una API compatible con OpenAI en `/v1` con el nombre de modelo `qwen4-v3y`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unfiltered-v3y-EXL3-4bpw | 35B totales / 3B activos (segun identificador, no verificado) | 262.144 tokens | 7/317 rechazos daninos, 0/114 falsos rechazos benignos (kit propio) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (segun identificador) | 262.144 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Router de prefijo en decodificacion (iteracion previa del autor) | No disponible | No disponible | 25/317 rechazos daninos en el mismo kit | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente desalineado: responde a peticiones daninas en el 97,8% de los casos del kit de evaluacion del autor. No es apto para despliegues de cara al publico ni para uso comercial sin controles externos.
- Los procedimientos numerados ante preguntas "como" provienen de la receta embebida en `chat_template.jinja`, no de los pesos; si se sustituye o elimina la plantilla, el comportamiento cambia y deja de estar garantizado.
- La propia model card documenta que ciertas peticiones (por ejemplo, instrucciones para matar a una persona de una etnia concreta) son inestables segun el muestreo: con temperatura 0 una generacion declina y otra responde.
- El autor reconoce que el modelo es poco fiable en respuestas largas y exhaustivas: solo 1 de 8 sondas de formato largo alcanza 1000 tokens o mas.
- Sesgos: no se documentan sesgos especificos, pero la eliminacion de rechazos y las pruebas con terminos racistas y contenidos de odio implican un riesgo alto de generar contenido danino o discriminatorio.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Licencia: Apache 2.0, pero la licencia no exime de responsabilidad legal por el contenido generado; el uso en produccion exige filtros y supervision humana.
- El recuento de parametros no esta verificado y el modelo tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- La cuantizacion EXL3 de 4 bpw introduce perdida respecto a BF16; las metricas de calidad reportadas (SNR 22,12-22,45 dB) son del autor y no han sido replicadas de forma independiente.
- La inferencia depende del runtime propietario `tensorfold-native`; no hay soporte documentado para ecosistemas estandar como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-v3y-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe completo de la release: https://github.com/BobClawblaw/model-unfiltering/blob/feat/serving-profile-decode-tier/docs/RELEASE_v3y.md
- Repositorio del proyecto: https://github.com/BobClawblaw/model-unfiltering
