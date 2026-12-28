# fosslora/Amuse-Glummer-30B-v1h-LoRA

## Resumen

Amuse-Glummer-30B-v1h-LoRA es un adaptador LoRA de tipo PEFT que reproduce, en forma de delta de pesos, el modelo Amuse-Glummer-30B-v1h de TheDrummer, construido sobre Muse-Glimmer-1.5-30B. El repositorio lo publica el usuario fosslora y no contiene pesos completos, sino un adaptador de 1,65 GB en float32 (dominio safetensors) que cubre las proyecciones de atención y MLP de las 52 capas del modelo base, con rank 64 en la mayoria de matrices, 65 en aquellas donde la variante Unbound elimina una direccion y 97 donde aplica una segunda modificacion. El fin del adaptador es actuar como puente para quien tiene el Muse-Glimmer-1.5-30B original y quiere alcanzar el comportamiento de v1h, que combina el fine-tune de rolplay de TheDrummer con la eliminacion de rechazos de Muse-Glimmer-1.5-30B-Unbound.

La relevancia de esta ficha radica en su caracter puramente tecnico: el adaptador no es un fichero LoRA original, sino un ajuste numerico reconstruido a partir de los dos checkpoints BF16 de referencia, con un error de ajuste medido de entre 0,1% y 0,8% en pruebas con respuestas conocidas. Incluye tres formatos listos para consumir (PEFT en float32, GGUF F16 y GGUF Q8_0), con pruebas de concordancia exhaustivas frente a los pesos reconstruidos de v1h. Es, por tanto, un ejemplo de publicacion muy poco habitual en el ecosistema: un adaptador que documenta sus limites de fidelidad, sus condiciones de reproduccion y las salvedades de licencia heredadas de Unbound.

No se dispone de informacion sobre parametros del modelo base, context window, idiomas soportados, licencia propia del adaptador ni datos de benchmarks en la documentacion proporcionada. Todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Muse-Glimmer-1.5-30B; arquitectura base no detallada). El adaptador cubre atencion y MLP en las 52 capas, 364 matrices |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado). Tamano de repo: 3,0 GB |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible. Las pruebas se realizaron con textos de hasta 1.280 tokens |
| Tipos de cuantizacion | Adapter PEFT en float32 (1,65 GB), GGUF F16 (825 MB) y GGUF Q8_0 (487 MB). El Q8_0 es ~40% mas pequeno y predice v1h con fidelidad equivalente al F16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha de v1h. El modelo base y Unbound son Apache 2.0; se incluyen NOTICE y LICENSE-Unbound, cuya redistribucion es obligatoria al compartir el adaptador o una mezcla |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (PEFT/transformers) y GGUF (llama.cpp, con --lora) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre Muse-Glimmer-1.5-30B con rank 64 en la mayoria de matrices, rank 65 donde Unbound elimina una direccion y rank 97 donde aplica dos cambios. Alpha iguala el rank en todas las matrices. Cubre las 364 matrices de atencion y MLP de las 52 capas del modelo base. No es un resultado de entrenamiento directo: segun la model card, los pesos de v1h no son publicos y se reconstruyeron ajustando el LoRA de Amuse-Glummer v1 a fuerza 0,7 junto con los cambios de Unbound sobre el modelo original, a partir de los dos checkpoints BF16.

La fidelidad de esta reconstruccion se documenta con dos pruebas. En primer lugar, la combinacion Unbound + Amuse-Glummer v1 LoRA a 0,7, fusionada y convertida a Q8_0, reproduce exactamente los valores almacenados de v1h en todas las filas comprobadas: 271 millones de valores en las matrices cuantizadas. En segundo lugar, en float32 sobre 3.948 tokens de WikiText-2 y respuestas de roleplay, el siguiente token mas probable coincide con el de v1h en el 99,5% de posiciones con el fichero PEFT y en el 99,5% y 99,6% con los GGUF F16 y Q8_0 respectivamente; sin adaptador, la coincidencia cae al 84,1%. Fusionado en BF16 sobre el base, la coincidencia es del 99,5% y se reproduce el 89,9% de los valores almacenados de v1h en las 364 matrices, con diferencias atribuidas al redondeo ya presente en los pesos de Unbound.

## Capacidades

- Generacion de texto orientada a roleplay, segun los tags del repositorio.
- Razonamiento con control de esfuerzo: la plantilla de chat de v1h fija por defecto `reasoning_effort` en `medium`, frente a `xhigh` del modelo base. Para reproducir v1h debe ajustarse explicitamente a `medium`. La model card menciona etiquetas think asociadas a ese modo de razonamiento.
- Eliminacion de rechazos heredada de Muse-Glimmer-1.5-30B-Unbound, que modifica direcciones de las matrices del modelo original.
- Compatibilidad con PEFT 0.22.0 y transformers 5.27.1, verificada sobre la estructura de las 364 matrices y tres capas completas, aunque no con el modelo cargado al completo.
- Compatibilidad con llama.cpp mediante `--lora`, probada sobre una cuantizacion Q4_K_M.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas, vision o audio en la informacion proporcionada.

## Casos de uso

- Roleplay con el modelo base original: cargar el adaptador PEFT sobre Muse-Glimmer-1.5-30B en float32 y usar `reasoning_effort=medium` para obtener respuestas alineadas con v1h en un 99,5% de posiciones medido en WikiText-2 y respuestas de roleplay.
- Despliegue en llama.cpp con cuantizacion Q4_K_M: cargar el GGUF Q8_0 o F16 mediante `--lora` sobre un GGUF del base cuantizado desde BF16 (no la version INT4 de Meta), con un desplazamiento de predicciones de 0,94 veces respecto a v1h en float32 sobre WikiText-2 y 0,88 en roleplay.
- Reproduccion exacta de v1h cuando se dispone de Unbound: usar nokeepai/Muse-Glimmer-1.5-30B-Unbound con el LoRA Amuse-Glummer v1 a fuerza 0,7 en lugar de este adaptador, que segun la model card es la combinacion mas fiel y reproduce exactamente el Q8_0 almacenado.
- Experimentacion con adaptadores desacoplados: usar el adapter_config.json para estudiar el perfil de ranks (64/65/97) y el efecto de cada familia de matrices en el comportamiento del modelo, con PEFT 0.22.0 y transformers 5.27.1.
- Analisis de fidelidad de cuantizacion: comparar la coincidencia del siguiente token entre el fichero PEFT en float32 y los GGUF F16/Q8_0 (99,5% y 99,5-99,6% frente a v1h) para evaluar la perdida introducida por cuantizar el adaptador.
- Investigacion sobre modulacion de rechazos: al incorporar los cambios de Unbound, permite estudiar como la eliminacion de direcciones en matrices concretas afecta a las respuestas, con la advertencia de que v1h no declara licencia propia y rige el NOTICE de Unbound.
- Base para adaptadores derivados: servir como capa de partida en escenarios donde se quiera partir de una mezcla ya afinada para roleplay, aunque no se recomienda su uso sobre Unbound por duplicar la eliminacion de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de reconstruccion frente a v1h:

| Metrica | PEFT float32 | GGUF F16 | GGUF Q8_0 | Sin adaptador |
|---|---|---|---|---|
| Coincidencia del siguiente token con v1h (3.948 tokens, WikiText-2 y roleplay) | 99,5% | 99,5% | 99,6% | 84,1% |
| Coincidencia del siguiente token entre GGUF F16 y Q8_0 | no aplica | 99,9% | 99,9% | no aplica |
| Error de ajuste del adaptador frente a respuestas conocidas | 0,1%-0,8% | no disponible | no disponible | no aplica |

## Requisitos de hardware

- VRAM: no disponible de forma especifica. El adaptador ocupa 1,65 GB en float32 (PEFT), 825 MB en GGUF F16 y 487 MB en GGUF Q8_0. Estos tamanos son del adaptador, no del modelo base; la model card advierte que no deben inferirse tamanos de pesos ni requisitos de VRAM a partir del recuento de parametros del repositorio.
- GPU recomendadas: no disponibles. Todas las pruebas de la model card se hicieron con el modelo base cargado parcialmente (tres capas completas) o con cuantizacion Q4_K_M en llama.cpp; no se especifican GPU.
- GPU de consumo: no hay datos que confirmen si el modelo base cabe en una GPU de consumo. La ficha recomienda usar un GGUF cuantizado desde BF16 (por ejemplo, bartowski/Muse-Glimmer-1.5-30B-GGUF), no el INT4 propio de Meta: en las pruebas, el LoRA Amuse-Glummer v1 sobre esos pesos INT4 era aproximadamente un 25% mas debil que sobre un Q4_K_M.
- Despliegue: PEFT 0.22.0 + transformers 5.27.1 (adapter_model.safetensors + adapter_config.json) o llama.cpp con `--lora` (GGUF F16 o Q8_0). No probado con vLLM, imagenes ni otras cuantizaciones. Para llama.cpp se recomienda usar los GGUF publicados en lugar de convertir el PEFT, porque el convertidor de llama.cpp ignora el alpha por matriz y algunas matrices quedarian demasiado debiles.
- Latencia y throughput: no disponibles. Se recomienda el Q8_0 (40% mas pequeno) sobre el F16 porque predice v1h con fidelidad equivalente.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeaverAI/Amuse-Glummer-30B-v1h-GGUF | Modelo al que reproduce el adaptador | No disponible | No disponible | No disponible en v1h | GGUF publico |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | Base con eliminacion de rechazos | No disponible | No disponible | Apache 2.0 | Publico; combinado con v1 LoRA a 0,7 iguala a v1h |
| fosslora/Amuse-Glummer-30B-v1-LoRA | LoRA original de TheDrummer | No disponible | No disponible | No disponible | Usar a fuerza 0,7 sobre Unbound para maxima fidelidad |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base original | No disponible | No disponible | No disponible | Publico; requiere este adaptador para acercarse a v1h |

## Limitaciones y advertencias

- No es un adaptador LoRA original: es una reconstruccion ajustada desde dos checkpoints BF16, con un error medido de 0,1%-0,8% en pruebas con respuestas conocidas. Fusionado en BF16 sobre el base reproduce el 99,5% de los siguientes tokens mas probables y el 89,9% de los valores almacenados en las 364 matrices; el resto difiere por el redondeo preexistente en los pesos de Unbound, que un LoRA no puede representar.
- No usar sobre Unbound: la model card lo desaconseja porque Unbound ya incorpora la eliminacion de rechazos; para ese caso debe usarse nokeepai/Muse-Glimmer-1.5-30B-Unbound con Amuse-Glummer v1 LoRA a 0,7.
- No usar la version INT4 de Meta como base: en pruebas, el LoRA Amuse-Glummer v1 rindio aproximadamente un 25% peor sobre esos pesos que sobre un Q4_K_M. Usar un GGUF cuantizado desde BF16.
- En llama.cpp, convertir el PEFT directamente produce matrices demasiado debiles por perder el alpha por matriz; usar los GGUF ya publicados.
- La plantilla de chat de v1h difiere de la del base: hay que fijar `reasoning_effort=medium` para alinearse con v1h.
- Las pruebas se limitan a textos de hasta 1.280 tokens y a modelos parcialmente cargados (tres capas completas) para verificar el acoplamiento del adaptador. No se han comparado respuestas completas, ni se ha probado con imagenes, vLLM u otras cuantizaciones.
- Licencia: v1h no declara licencia. El modelo base y Unbound son Apache 2.0 y se incluye NOTICE y LICENSE-Unbound; cualquier redistribucion del adaptador o de una mezcla debe propagar el NOTICE. La licencia propia del adaptador no esta declarada.
- Riesgos de sesgo, alucinacion y soporte idiomatico: no se detallan en la informacion proporcionada; deben asumirse los del modelo base Muse-Glimmer-1.5-30B y el fine-tune de roleplay de TheDrummer.
- Al ser un adaptador de un modelo de 30B, el despliegue exige cargar el modelo base completo; el tamano del repo (3,0 GB) no refleja el coste de inferencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA
- Modelo base (GGUF): https://huggingface.co/BeaverAI/Amuse-Glummer-30B-v1h-GGUF
- Muse-Glimmer-1.5-30B (original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Muse-Glimmer-1.5-30B-GGUF (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Muse-Glimmer-1.5-30B-Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Amuse-Glummer v1 LoRA: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1-LoRA
- Sitio de nokeep: https://nokeep.ai
- Patreon de TheDrummer: https://www.patreon.com/TheDrummer
- Fichero adapter_model.safetensors: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/resolve/main/adapter_model.safetensors?download=true
- Fichero adapter_config.json: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/resolve/main/adapter_config.json?download=true
- GGUF F16: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/resolve/main/Amuse-Glummer-30B-v1h-LoRA-F16.gguf?download=true
- GGUF Q8_0: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/resolve/main/Amuse-Glummer-30B-v1h-LoRA-Q8_0.gguf?download=true
- NOTICE de Unbound: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/blob/main/NOTICE
- Licencia de Unbound: https://huggingface.co/fosslora/Amuse-Glummer-30B-v1h-LoRA/blob/main/LICENSE-Unbound
