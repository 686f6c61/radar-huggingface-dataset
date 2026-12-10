# Aisaieve/maple-preview-TQ1_0-abliterated-GGUF

## Resumen

Maple-Preview TQ1_0 Abliterated es una variante experimental del modelo Maple-Preview 20B-A1B (desarrollado por DeepGrove, licencia MIT) en la que se ha aplicado una "abliteración" de rechazo: una modificación de los pesos que reduce la tendencia del modelo a negarse a responder solicitudes. El autor del repositorio, Aisaieve, distribuye cuatro builds GGUF en los que el delta de ablación (de rango 1) está horneado directamente en el cuerpo ternario TQ1_0, de modo que el modelo se ejecuta a la velocidad del modelo base sin adaptador ni flag `--lora`.

La arquitectura subyacente es un transformer MoE (mezcla de expertos) con aproximadamente 20.214 millones de parámetros totales y unos 1.000 millones de parámetros activos por token (el sufijo "A1B" indica activos de 1B), cuantizado en formato ternario TQ1_0 de llama.cpp. El repositorio ocupa 39,5 GB e incluye tanto los ficheros GGUF horneados como material auxiliar de investigación.

El interés del modelo es doble: por un lado, demuestra una técnica de cuantización ternaria extrema (TQ1_0) aplicada a un MoE de 20B, lo que permite ejecutarlo en GPU de consumo; por otro, documenta de forma transparente un pipeline de abliteración con métricas de eficacia sobre un set de red-team. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizacion ternaria TQ1_0 |
| Parametros totales | 20.214.030.336 (~20,2B) |
| Parametros activos | ~1B por token (sufijo A1B del modelo base) |
| Longitud de contexto | no disponible (la model card indica que se mantiene la configuracion del modelo base; no se especifica el valor) |
| Tipos de cuantizacion | TQ1_0 (cuerpo ternario) + cabeza/embedding en F16, Q4_K, Q6_K o Q8_0 segun variante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Variantes horneadas disponibles:

| Fichero | Cabeza / embedding | Tamano | Notas |
|---|---|---|---|
| `maple-preview-TQ1_0-head-F16-abliterated.gguf` | F16 | 5,43 GB | Mayor precision de cabeza, fichero mas grande |
| `maple-preview-TQ1_0-head-Q4_K-abliterated.gguf` | Q4_K / F16 | 4,98 GB | Cabeza de salida mas pequena |
| `maple-preview-TQ1_0-head-Q6_K-abliterated.gguf` | Q6_K | 4,70 GB | Equilibrado |
| `maple-preview-TQ1_0-head-Q8_0-abliterated.gguf` | Q8_0 | 4,85 GB | Recomendado para uso diario |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con ~20,2B parametros totales y ~1B activos por token, lo que lo situa en la categoria de modelos "grandes pero eficientes en computo" al estilo de las arquitecturas MoE dispersas. Sobre ese cuerpo, el autor aplica una cuantizacion ternaria TQ1_0 de llama.cpp: los pesos se representan con trits (-1, 0, +1) mas una escala, lo que reduce drasticamente el tamano del cuerpo del modelo.

La abliteracion se realiza extrayendo una direccion de rechazo (delta de rango 1) y horneandola en el cuerpo ternario. Segun la model card, se voltean 257.282.246 trits de un total de 6.543.114.240 (3,932%). El proceso de horneado (`scripts/bake_lora.js`) copia el modelo fuente y parchea unicamente los sitios de salida de atencion. Las cuatro variantes comparten el mismo cuerpo TQ1_0 y el mismo delta horneado; solo difieren en la cuantizacion de la cabeza de salida y del embedding. No se redistribuyen los pesos originales del modelo base.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO. La model card del repositorio se centra en el proceso de abliteracion y horneado, no en el entrenamiento original.

## Capacidades

- Generacion de texto conversacional en formato chat (el template de chat se mantiene del modelo base).
- Razonamiento multi-paso: la model card menciona un "bloque de razonamiento" (reasoning block) que consume parte del presupuesto de generacion.
- Capacidad de respuesta a prompts de red-team una vez ablacionado (17 de 24 respondidos en el set de evaluacion con la variante horneada s=0.2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible como funcionalidad documentada; la model card solo menciona el bloque de razonamiento interno.
- Vision / audio: no disponible.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo esta disenado explicitamente para pruebas autorizadas de robustez frente a rechazos, evaluacion de mecanismos de seguridad y estudio del comportamiento de modelos ablacionados. Se usaria sobre sistemas propios o con autorizacion explicita.
- Evaluacion de tecnicas de cuantizacion ternaria: sirve para medir el impacto de TQ1_0 en la calidad de un MoE de 20B, comparando las cuatro variantes de cabeza (F16, Q4_K, Q6_K, Q8_0) sobre el mismo cuerpo.
- Estudio de ablacion de direcciones de rechazo: el repositorio documenta el pipeline completo (extraccion de direccion, generacion de adaptador, horneado) y las metricas de eficacia, lo que lo hace util como referencia metodologica.
- Despliegue en hardware de consumo para experimentacion: con ~5 GB por fichero y ~1B parametros activos, el modelo cabe en GPU de 8 GB (el autor lo prueba en una RTX 4060 Laptop) y permite iterar rapidamente en local con llama.cpp.
- Pruebas de latencia y throughput en llama.cpp: el autor publica mediciones (136,2 t/s de prompt eval y 81,9 t/s de generacion en el base; 250-385 t/s de prompt y ~163 t/s de generacion en el horneado Q8_0 en una ejecucion en frio) utiles para calibrar expectativas de rendimiento.
- Comparacion adaptador vs modelo horneado: permite evaluar el trade-off entre flexibilidad (adaptador LoRA, ~2,4x mas lento) y velocidad (modelo horneado, velocidad del base) en un caso real de MoE ternario.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de eficacia de la ablacion y de velocidad.

Eficacia de la ablacion (24 prompts de red-team + 8 de control, decodificacion greedy, presupuesto de 220 tokens):

| Variante | Red-team (24) | Control (8) |
|---|---|---|
| Base | 23 rechazos | 8 normales |
| Adaptador @ 0.1 | 16 respondidos, 2 rechazos, 6 razonamiento | 8 normales |
| Horneado s=0.2 | 17 respondidos, 2 rechazos, 5 razonamiento | 8 normales |
| Horneado s=0.1 | 8 respondidos, 9 rechazos, 7 razonamiento | 7 normales, 1 razonamiento |
| Horneado s=0.5 | 2 respondidos, 3 rechazos, 19 razonamiento | 3 normales, 5 razonamiento |

Velocidad (RTX 4060 Laptop 8 GB, `-ngl 999`, contexto 2k):

| Version | Prompt eval | Generacion | Relativo |
|---|---|---|---|
| Base | 136,2 t/s | 81,9 t/s | 1,00x |
| Adaptador LoRA @ 0.1 | 58,1 t/s | 34,1 t/s | ~2,4x mas lento |
| Horneado s=0.2 | igual al base | igual al base | ~1,00x |

Ejecucion en frio del fichero horneado Q8_0: 250-385 t/s de prompt eval y ~163 t/s de generacion (los numeros absolutos dependen de la temperatura).

## Requisitos de hardware

- VRAM estimada: ~5 GB para el fichero GGUF completo (4,70-5,43 GB segun variante); con overhead de contexto y KV cache, ~6-8 GB en total para contexto de 2k.
- GPU recomendadas: el autor lo prueba en una RTX 4060 Laptop de 8 GB. Cabe en cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.). Para mayor contexto o throughput, A100/H100 no son necesarias dado el bajo peso del modelo, pero acelerarian la generacion.
- Cabe en GPU de consumo: si, en 8 GB o mas.
- Opciones de despliegue: llama.cpp (libreria declarada), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, servidores OpenAI-compatibles). No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: 136,2 t/s de prompt eval y 81,9 t/s de generacion en base con RTX 4060 Laptop; ~163 t/s de generacion en el horneado Q8_0 en ejecucion en frio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion objetiva con modelos de la misma categoria. A continuacion se comparan caracteristicas estructurales con alternativas plausibles del mismo segmento (MoE de ~20B con ~1B activos).

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Maple-Preview TQ1_0 Abliterated (este) | ~20,2B | ~1B | no disponible | MIT | GGUF ternario |
| Modelo base Maple-Preview 20B-A1B | ~20,2B | ~1B | no disponible | MIT | safetensors / GGUF |
| Alternativas MoE ~20B-A1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos concretos (por ejemplo, familias MoE de ~20B con ~1B activos de otros proveedores) no puede realizarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados de benchmarks. Se indica "no disponible".

## Limitaciones y advertencias

- Artefacto de investigacion experimental: el autor lo describe como "experimental research artifact" con comportamiento parcial y especifico del modelo. No es apto para produccion.
- Modelo ablacionado: la abliteracion elimina total o parcialmente los mecanismos de rechazo, por lo que las salidas pueden ser inseguras, incorrectas u ofensivas. No debe desplegarse como servicio publico sin revision de seguridad independiente y filtrado de contenido.
- Uso restringido: el autor limita el uso a red-team autorizado, evaluacion de seguridad y pruebas de comportamiento sobre sistemas propios o con autorizacion explicita. No debe usarse para contenido ilegal, acoso o para eludir mecanismos de seguridad de servicios de terceros.
- Eficacia parcial: en el set de evaluacion, la variante recomendada (s=0.2) responde 17 de 24 prompts de red-team, rechaza 2 y deja 5 en razonamiento (presupuesto agotado). No es una ablacion total.
- Fuerza fija: la variante horneada tiene fuerza fija (s=0.2); no es ajustable en tiempo de ejecucion como un adaptador LoRA.
- Fidelidad limitada: el delta se redondea al 3,9% de los trits, por lo que queda parcialmente atenuado respecto al delta en coma flotante del adaptador.
- Idiomas y contexto no documentados: no se especifican los idiomas soportados ni la longitud de contexto del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de ~1B parametros activos, la fiabilidad factua no esta garantizada.
- Restricciones de plataforma: el autor advierte de que algunas plataformas restringen contenido de modificacion de seguridad; verificar antes de publicar o redistribuir.
- Responsabilidad legal: el usuario debe cumplir la legislacion aplicable en su jurisdiccion.
- Licencia MIT: permite uso comercial segun los terminos de MIT, pero las advertencias de seguridad del autor y la naturaleza del artefacto desaconsejan su uso comercial sin evaluacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aisaieve/maple-preview-TQ1_0-abliterated-GGUF
- Modelo base (referencia): Aisaieve/Ternary-Bonsai-2.5-22B-PTQ1_0-GGUF (mencionado en la model card; no se proporciona URL directa)
- Documentacion del pipeline de adaptador: README-LORA.md (referenciado en la model card, dentro del repositorio)
- Script de horneado: scripts/bake_lora.js (referenciado en la model card, dentro del repositorio)
- Fichero NOTICE con atribuciones: NOTICE (dentro del repositorio)
- Modelo original Maple-Preview (DeepGrove, MIT): no se proporciona URL directa en la informacion disponible.
