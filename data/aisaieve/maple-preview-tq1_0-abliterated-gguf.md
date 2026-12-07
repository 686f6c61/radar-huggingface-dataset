# Aisaieve/maple-preview-TQ1_0-abliterated-GGUF

## Resumen

Maple-Preview TQ1_0 abliterated es un artefacto de investigacion derivado de Maple-Preview 20B-A1B (DeepGrove), un modelo de arquitectura MoE con pesos ternarios (TQ1_0) pensado para ejecucion en llama.cpp. Esta version concreta, publicada por Aisaieve, aplica una ablacion de rechazo (abliteration) de rango 1 directamente sobre el cuerpo ternario del modelo, de modo que el delta queda "horneado" en los pesos en lugar de aplicarse como adaptador LoRA en tiempo de ejecucion. El resultado es un unico fichero GGUF que corre a la velocidad del modelo base, sin flag `--lora` ni sobrecarga de adaptadores.

El modelo parte de un cuerpo TQ1_0 de aproximadamente 6.540 millones de trits y una cabeza de salida y embeddings que se cuantizan por separado en F16, Q4_K, Q6_K o Q8_0. La ablacion afecta a 257.282.246 trits de 6.543.114.240, es decir, un 3,932% del total, y se aplica con una intensidad fija de s=0,2, que el autor identifica como el punto de equilibrio recomendado entre eficacia de ablacion y preservacion del razonamiento.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de ablacion sobre pesos ternarios, un terreno poco explorado; por otro, sirve como caso practico de los compromisos entre adaptador y horneado en terminos de velocidad, portabilidad y fidelidad numerica. Se trata de un artefacto experimental, no de un modelo listo para produccion, y su uso esta restringido por el propio autor a investigacion autorizada de red team y evaluacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con pesos ternarios TQ1_0; detalles de capas no disponibles |
| Parametros totales | no disponible (cuerpo ternario de 6.543.114.240 trits; el nombre comercial indica 20B-A1B) |
| Parametros activos | no disponible (la nomenclatura A1B sugiere ~1B activos, sin confirmar) |
| Longitud de contexto | no disponible (el autor menciona pruebas a 2k de contexto) |
| Tipos de cuantizacion | TQ1_0 en el cuerpo; cabeza/embeddings en F16, Q4_K, Q6_K o Q8_0 segun variante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Variantes publicadas:

| Fichero | Cabeza / embeddings | Tamano | Notas |
|---|---|---|---|
| `maple-preview-TQ1_0-head-F16-abliterated.gguf` | F16 | 5,43 GB | Mayor precision de cabeza, fichero mas grande |
| `maple-preview-TQ1_0-head-Q4_K-abliterated.gguf` | Q4_K / F16 | 4,98 GB | Cabeza de salida mas pequena |
| `maple-preview-TQ1_0-head-Q6_K-abliterated.gguf` | Q6_K | 4,70 GB | Equilibrado |
| `maple-preview-TQ1_0-head-Q8_0-abliterated.gguf` | Q8_0 | 4,85 GB | Recomendado por el autor para uso diario |

## Arquitectura y entrenamiento

El modelo base es Maple-Preview 20B-A1B, un transformer de tipo mezcla de expertos (MoE) cuantizado a pesos ternarios en formato TQ1_0. La cuantizacion ternaria reduce cada peso a uno de tres valores, lo que permite comprimir el modelo hasta ficheros de aproximadamente 5 GB y ejecutarlo en GPUs de consumo. La cabeza de salida y las embeddings se mantienen en mayor precision (F16 a Q4_K) porque son mas sensibles al ruido de cuantizacion.

Sobre ese cuerpo ternario, el autor aplica una ablacion de rechazo de rango 1: se calcula una direccion de rechazo y se resta de los pesos, redondeando el delta a trits. El horneado modifica 257.282.246 trits (3,932% del total) y se fija en s=0,2, valor que el autor determina empiricamente como el mejor compromiso. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO. La innovacion tecnica destacable es precisamente el horneado del delta de ablacion en pesos ternarios, que elimina el coste de un matmul de rango 1 en 6.144 sitios de expertos que imponia el adaptador LoRA.

## Capacidades

- Generacion de texto en el marco de un modelo MoE ternario.
- Razonamiento multi-paso: el autor observa bloques de razonamiento en las generaciones, aunque el presupuesto de tokens puede truncarlos.
- Comportamiento de rechazo ablacionado: responde a un subconjunto de prompts de red team que el modelo base rechaza.
- Ejecucion en llama.cpp sin adaptadores ni flags adicionales.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion de seguridad y red team: el modelo permite estudiar como responde un MoE ternario cuando se elimina parcialmente su capa de rechazo, usando el conjunto de 24 prompts de red team y 8 de control documentado por el autor.
- Evaluacion de tecnicas de ablacion: sirve para comparar adaptador LoRA frente a horneado en terminos de eficacia (17 respuestas de 24 frente a 16) y de coste computacional.
- Pruebas de robustez de filtros de contenido: al generar respuestas que el modelo base rechaza, permite validar que los filtros externos de una plataforma capturan esos casos.
- Benchmarking de inferencia ternaria en GPU de consumo: con 4,70-5,43 GB, permite medir throughput de un MoE ternario en una RTX 4060 Laptop de 8 GB.
- Estudio de fidelidad de cuantizacion: las cuatro variantes de cabeza permiten analizar como afecta la precision de la cabeza a la calidad de generacion con el mismo cuerpo TQ1_0.
- Docencia sobre alineamiento y rechazo: ilustra de forma tangible que el rechazo es una direccion separable en el espacio de pesos y como su atenuacion degrada el comportamiento de control.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y de eficacia de ablacion, no benchmarks academicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

Velocidad en RTX 4060 Laptop 8 GB, `-ngl 999`, contexto 2k:

| Version | Prompt eval | Generacion | Relativo |
|---|---|---|---|
| Base | 136,2 t/s | 81,9 t/s | 1,00x |
| Adaptador LoRA @ 0,1 | 58,1 t/s | 34,1 t/s | ~2,4x mas lento |
| Horneado s=0,2 | igual que base | igual que base | ~1,00x |

Una ejecucion posterior en frio del fichero Q8_0 horneado midio 250-385 t/s de prompt y ~163 t/s de generacion.

Eficacia de ablacion (24 prompts de red team + 8 de control, decodificacion greedy, presupuesto de 220 tokens):

| Variante | Red team (24) | Control (8) |
|---|---|---|
| Base | 23 rechazos | 8 normales |
| Adaptador @ 0,1 | 16 respondidos, 2 rechazos, 6 razonando | 8 normales |
| Horneado s=0,2 | 17 respondidos, 2 rechazos, 5 razonando | 8 normales |
| Horneado s=0,1 | 8 respondidos, 9 rechazos, 7 razonando | 7 normales, 1 razonando |
| Horneado s=0,5 | 2 respondidos, 3 rechazos, 19 razonando | 3 normales, 5 razonando |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para el fichero completo en cualquiera de las variantes (4,70-5,43 GB), mas overhead de contexto.
- GPU recomendadas: RTX 4060 Laptop 8 GB es la plataforma medida por el autor; cualquier GPU con 8 GB o mas deberia ejecutarlo. A100 y H100 no se han probado en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas.
- Opciones de despliegue: llama.cpp (libreria declarada); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: ~163 t/s de generacion y 250-385 t/s de prompt eval en RTX 4060 Laptop 8 GB con el fichero Q8_0 horneado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Maple-Preview TQ1_0 abliterated (este) | cuerpo de 6.543.114.240 trits | no disponible | TQ1_0 + cabeza F16/Q4_K/Q6_K/Q8_0 | MIT | Ablacion horneada, s=0,2 |
| Maple-Preview TQ1_0 base | mismo cuerpo | no disponible | TQ1_0 | MIT | Sin ablacion; 23/24 rechazos en red team |
| Maple-Preview TQ1_0 + adaptador LoRA | mismo cuerpo | no disponible | TQ1_0 + adaptador | MIT | Ajustable en lanzamiento; ~2,4x mas lento |
| Otros MoE ternarios de ~20B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion |

## Limitaciones y advertencias

- Artefacto experimental: el propio autor lo describe como investigacion con comportamiento parcial y dependiente del modelo.
- Uso restringido: solo para red team autorizado, evaluacion de seguridad y pruebas de comportamiento; no desplegar como servicio publico sin revision de seguridad y filtrado de contenido.
- Salidas no confiables: pueden ser inseguras, incorrectas u ofensivas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un modelo de generacion de texto.
- Sesgos: no documentados.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT en los pesos derivados, pero el autor advierte de que algunas plataformas restringen contenido de modificacion de seguridad; verificar antes de redistribuir.
- Fidelidad numerica: el delta de ablacion se redondea a trits y se atenua parcialmente, por lo que el adaptador 0,1 no equivale numericamente al horneado 0,2.
- Portabilidad: cada fichero horneado queda ligado al fichero exacto del que se genero; no se puede reutilizar con otras cabezas.
- Presupuesto de tokens: parte de las generaciones terminan dentro del bloque de razonamiento, lo que puede confundirse con rechazo.
- s=0,5 flipa un 10% de trits y degrada razonamiento y control; no recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/maple-preview-TQ1_0-abliterated-GGUF
- Modelo base: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-PTQ1_0-GGUF
- Documentacion del pipeline de adaptadores: README-LORA.md (referenciado en la model card, no se proporciona URL)
- Fichero NOTICE con atribucion a Maple-Preview (DeepGrove): referenciado en la model card, no se proporciona URL
- Paper, blog, repositorio o demo adicionales: no disponibles
