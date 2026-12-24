# ashishshroti14/gemma4-telepathy-bridges

## Resumen

Gemma-4 Latent Telepathy Bridges es un conjunto de pesos puente en formato `.safetensors` publicados por el usuario ashishshroti14 (repositorio `ashishshroti14/gemma4-telepathy-bridges`) que permiten transferir estados ocultos entre modelos distintos sin pasar por texto. Los puentes conectan el modelo emisor `Gemma-4-26B-A4B` (capas 1 y 4) con receptores congelados `Gemma-4-E4B` y `Gemma-4-E2B`, y de forma cruzada `Qwen/Qwen3.5-9B` (capas 2 y 6) con `Gemma-4-E4B`. Cada checkpoint combina una regresión Ridge de forma cerrada (`ridge.weight`, `ridge.bias`) y un traductor residual por token (`translator.*`).

El problema que aborda es el de la comunicación latente entre modelos heterogéneos: el receptor permanece 100 % congelado, no se actualizan sus pesos y no se transmite texto intermedio, lo que abre la puerta a desagregación de visión, finalización en el borde con baja latencia y canales latentes auditables para seguridad de IA. Es relevante ahora porque propone un mecanismo ligero (puentes de 26,2 a 106 MB) para orquestar modelos de distinta escala y familia sin reentrenar el receptor ni fusionar cachés KV multicapa.

No es un modelo generativo en sí, sino un artefacto de pesos de interpretabilidad y comunicación multiagente. El tamaño total del repositorio es de 0,2 GB y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes de transferencia de estados ocultos: regresion Ridge de forma cerrada (`ridge.weight`/`ridge.bias`) mas traductor residual por token (`translator.*`), sobre modelos base Gemma-4 y Qwen3.5 |
| Parametros totales | No disponible (los checkpoints son pesos puente de 26,2 a 106,0 MB, no un modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada de los modelos base, no especificada) |
| Tipos de cuantizacion | No disponible; los pesos puente se usan en `bf16`/`float32` segun el quickstart |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`ridge.*`, `translator.*`) |

## Arquitectura y entrenamiento

Cada puente ajusta una proyeccion Ridge de forma cerrada entre el estado oculto de una capa del emisor y la capa de entrada del receptor, acompanada de un traductor residual por token. El receptor se mantiene congelado al 100 % y el emisor no se modifica. El ajuste Ridge se completa en 1,3 s (menos de 5 s si se anade el MLP residual), lo que permite recalibrar el puente sin reentrenar los modelos base.

Se publican cuatro checkpoints: `gemma4_26b_to_e4b_l1.safetensors` (Gemma-4-26B-A4B capa 1 a Gemma-4-E4B; coseno retenido 0,8459 en Ridge y 0,8518 tras fine-tuning; SQuAD 78,6 % EM frente a 0,0 % en control aleatorio; 39,9 MB), `gemma4_26b_to_e4b_gsm8k_l4.safetensors` (capa 4 a E4B; coseno 0,9062 y 0,9489; GSM8K 86,7 % en 157 ms frente a 13,3 % en control; 39,9 MB), `gemma4_26b_to_e2b_l1.safetensors` (capa 1 a E2B; coseno 0,8497 y 0,8565; SQuAD 70,8 % EM; 26,2 MB) y `qwen35_9b_to_gemma4_e4b_l2l6.safetensors` (Qwen3.5-9B capas 2 y 6 a E4B; coseno 0,7806 y 0,8271; SQuAD 41,2 % F1 frente a 0,7 % en control; 106,0 MB).

La model card destaca dos elementos tecnicos: el anclaje al vocabulario inyectando la senal latente solo en la capa 0 del receptor (lo que da 98,3 % de token exacto y 91,1 % de legibilidad de respuesta por vecino mas cercano) y una sonda de compatibilidad Ridge por tramos de palabra que tarda 1,3 s entre familias de pesos abiertos.

## Capacidades

- Transferencia de estados ocultos continuos entre modelos emisor y receptor sin pasar por texto.
- Recepcion con el modelo receptor completamente congelado; no se actualizan pesos del receptor.
- Soporte de emisor multimodal (`Gemma-4-26B-A4B`) hacia receptores de texto (`E4B`, `E2B`) para desagregacion de vision.
- Finalizacion en el borde con baja latencia: 86,7 % en GSM8K en 157 ms (2,7 tokens) frente a 5.832 ms (101 tokens) con cadena de pensamiento.
- Fusion de vectores latentes de workers paralelos: `[V_A ; V_B]` fusionado en un solucionador congelado, 55,7 % EM en HotpotQA frente a 17,1 % en control.
- Enrutamiento entre proveedores y familias (`Qwen3.5-9B` hacia `Gemma-4-E4B`) mediante sonda Ridge.
- Canal latente auditable: la inyeccion solo en capa 0 ancla el vector a la tabla de vocabulario (98,3 % de token exacto).
- No se reporta soporte de tool calling, function calling ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Desagregacion de vision en arquitecturas EPD heterogeneas: un codificador multimodal centralizado `Gemma-4-26B-A4B` alimenta modelos de borde solo texto (`E4B`/`E2B`) a traves de un puente pequeno; segun la model card, 47,5 % en ChartQA real frente a 7,5 % en control y 93,3 % completo / 80,0 % con compresion 8x en escenas, ahorrando computo de ViT y VRAM en el borde.
- Razonamiento en la nube con finalizacion en el borde por debajo de 200 ms: se eliminan los bucles lentos de cadena de pensamiento en el dispositivo (86,7 % en GSM8K en 157 ms frente a 5.832 ms), util para planes en lote, en cache o asincronos finalizados localmente en equipos congelados.
- Agilidad de flota sin reentrenamiento: como el ajuste Ridge se completa en 1,3 s y el receptor nunca cambia, actualizar un modelo central solo requiere enviar un puente nuevo de 26 a 40 MB, sin recertificacion del borde ni reentrenamiento de fusionadores de cache KV multicapa.
- Grupos de workers multiagente en paralelo: cada worker codifica un documento distinto y fusiona vectores `[V_A ; V_B]` en un solucionador congelado (55,7 % EM en HotpotQA frente a 17,1 % en control) sin resumenes textuales intermedios; aporta aislamiento de contexto y flujo, no secreto criptografico.
- Auditoria de seguridad de IA con canales latentes de caja de cristal: mantener el receptor congelado y la entrada solo en capa 0 ancla los vectores al vocabulario (98,3 % de token exacto, 91,1 % de legibilidad), mientras que el contrabando de capa intermedia en zero-shot cae a 0-2 % de utilidad.
- Sonda de compatibilidad entre familias de pesos abiertos: la Ridge por tramos de palabra sirve en 1,3 s para comprobar si dos modelos de proveedores distintos comparten estructura latente (por ejemplo, `Qwen3.5-9B` hacia `Gemma-4-E4B`, 41,2 % F1 en SQuAD frente a 0,7 % en control) antes de invertir en un puente.
- Escenarios de cluster/LAN con presupuesto de ancho de banda aceptable: los vectores `bf16` sin comprimir cuestan 5 KB por slot en `E4B` (20-100x menos que caches KV multicapa), adecuados para desagregacion en red local o transporte de cargas de vision, no para comprimir texto en WAN.

## Benchmarks y rendimiento

| Checkpoint | Metrica | Resultado | Control aleatorio | Tamano |
|---|---|---|---|---|
| `gemma4_26b_to_e4b_l1.safetensors` | Coseno retenido (Ridge -> FT) | 0,8459 -> 0,8518 | No disponible | 39,9 MB |
| `gemma4_26b_to_e4b_l1.safetensors` | SQuAD EM | 78,6 % (74,2 % zero-shot) | 0,0 % | 39,9 MB |
| `gemma4_26b_to_e4b_gsm8k_l4.safetensors` | Coseno retenido (Ridge -> FT) | 0,9062 -> 0,9489 | No disponible | 39,9 MB |
| `gemma4_26b_to_e4b_gsm8k_l4.safetensors` | GSM8K en 157 ms | 86,7 % | 13,3 % | 39,9 MB |
| `gemma4_26b_to_e2b_l1.safetensors` | Coseno retenido (Ridge -> FT) | 0,8497 -> 0,8565 | No disponible | 26,2 MB |
| `gemma4_26b_to_e2b_l1.safetensors` | SQuAD EM | 70,8 % | 0,0 % | 26,2 MB |
| `qwen35_9b_to_gemma4_e4b_l2l6.safetensors` | Coseno retenido (Ridge -> FT) | 0,7806 -> 0,8271 | No disponible | 106,0 MB |
| `qwen35_9b_to_gemma4_e4b_l2l6.safetensors` | SQuAD F1 | 41,2 % | 0,7 % | 106,0 MB |
| Desagregacion de vision (ChartQA real) | Exactitud | 47,5 % | 7,5 % | No disponible |
| Desagregacion de vision (escenas) | Exactitud | 93,3 % completo / 80,0 % a 8x | No disponible | No disponible |
| Fusion multiagente (HotpotQA) | EM | 55,7 % | 17,1 % | No disponible |
| Anclaje capa 0 | Token exacto / legibilidad | 98,3 % / 91,1 % | No disponible | No disponible |
| Contrabando de capa intermedia en zero-shot | Utilidad | 0-2 % | No disponible | No disponible |
| Ocultacion adversarial | Legibilidad / coste | 55,6-71,1 % a -20 pp EM | No disponible | No disponible |
| Compresion con distillation del emisor (K=16) | EM / F1 | 30,8 % / 40,9 % | No disponible | No disponible |
| Naive average-pooling (K=16) | Exactitud | 0 % | No disponible | No disponible |

## Requisitos de hardware

- El puente en si ocupa entre 26,2 y 106,0 MB en disco; la VRAM dominante la determina el modelo emisor y el receptor elegidos.
- El emisor `Gemma-4-26B-A4B` es un modelo MoE con 26B parametros totales (4B activos segun la nomenclatura del checkpoint); no se detalla la VRAM concreta de inferencia en la documentacion disponible.
- Los receptores `E4B` y `E2B` son modelos de borde; el quickstart ejecuta el puente en `.cuda()` y llama a `gemma4_continuous_forward`, por lo que se asume una GPU con capacidad CUDA.
- No se recomienda una GPU concreta (A100, H100, RTX 4090) en la informacion disponible.
- Latencia documentada: 157 ms / 2,7 tokens para el checkout GSM8K sobre E4B, frente a 5.832 ms / 101 tokens con cadena de pensamiento; ajuste Ridge en 1,3 s (menos de 5 s con MLP residual).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso se ilustra con PyTorch, `huggingface_hub.hf_hub_download`, `safetensors.torch.load_file` y un modulo propio `telepathy_bridge` (`ResidualTranslator`, `gemma4_continuous_forward`).
- Ancho de banda: 5 KB por slot en `bf16` sobre E4B (20-100x menor que caches KV multicapa; mayor que texto UTF-8 sin procesar en WAN).

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4 Latent Telepathy Bridges (este repositorio) | Conjunto de puentes latentes para modelos base Gemma-4 y Qwen3.5 | No aplicable (pesos de 26,2-106,0 MB) | No disponible | Apache-2.0 | Publico en Hugging Face |
| Fusionador de cache KV multicapa | Aproximacion habitual para compartir estados entre modelos | No disponible | No disponible | No disponible | No disponible |
| Resumen textual intermedio (text bottleneck) | Paso por texto entre emisor y receptor | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada; la model card solo contrasta el enfoque con fusionadores de cache KV multicapa y con la opcion de resumen textual, sin cifras de estos ultimos.

## Limitaciones y advertencias

- El coste de los vectores `bf16` sin comprimir es de 5 KB por slot en `E4B`: son 20-100x menores que caches KV multicapa, pero mayores que texto UTF-8 sin procesar en WAN; el objetivo es cluster/LAN, cargas de vision o eliminacion de decodificacion en el borde, no compresion de texto en WAN.
- El average-pooling ingenuo rompe la exactitud (0 % con K=16); con presupuestos estrictos de slots hace falta distillation del emisor, que cae a 30,8 % EM / 40,9 % F1 en K=16.
- El anclaje al vocabulario que da la caja de cristal requiere mantener el receptor congelado y la entrada solo en capa 0; coentrenar los pesos del receptor rompe ese anclaje.
- El aislamiento que ofrecen los canales latentes es de contexto y flujo de trabajo, no un secreto criptografico.
- La ocultacion adversarial deja 55,6-71,1 % de respuestas legibles a un coste de -20 pp de EM, por lo que los canales no son confidenciales frente a un adversario que inspeccione la capa 0.
- El contrabando de estados en capas intermedias en zero-shot colapsa la utilidad a 0-2 %, lo que limita el uso fuera de la capa 0 sin ajuste.
- No se declaran idiomas soportados ni resultados fuera de tareas de cuestionario (SQuAD, GSM8K, HotpotQA, ChartQA y escenas).
- No se documentan comparativas con modelos de la misma categoria ni requisitos de hardware validados por terceros.
- La licencia Apache-2.0 se aplica a los pesos puente del repositorio; el uso y redaccion heredados de los modelos base (`google/gemma-4-*` y `Qwen/Qwen3.5-9B`) pueden estar sujetos a sus propias condiciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y actualizado el 2026-12-23; el codigo de inferencia (`telepathy_bridge`) se distribuye aparte en GitHub, no en el repositorio de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ashishshroti14/gemma4-telepathy-bridges
- Nota de investigacion (Cross-Model Latent Bridges & Layer-0 Wiretap Audit): https://ashishshroti14.github.io/notes/gemma4-latent-bridges/
- Codigo en GitHub: https://github.com/ashishshroti14/gemma4-latent-telepathy
- Portfolio del autor: https://ashishshroti14.github.io
- Modelo base Gemma-4-26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base Gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base Gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
