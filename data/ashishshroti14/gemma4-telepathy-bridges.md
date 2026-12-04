# ashishshroti14/gemma4-telepathy-bridges

## Resumen

Gemma-4 Latent Telepathy Bridges es un conjunto de pesos puente en formato `.safetensors` que permiten transferir estados ocultos (hidden states) directamente entre modelos de lenguaje de forma continua, sin transmitir texto intermedio y sin actualizar los pesos del modelo receptor. Lo desarrolla el usuario independiente ashishshroti14 y se publica bajo licencia Apache-2.0. No es un modelo generativo en sí, sino un artefacto de investigación en interpretabilidad y comunicación latente entre modelos.

El repositorio contiene cuatro checkpoints que conectan un emisor (Gemma-4-26B-A4B o Qwen3.5-9B) con un receptor congelado (Gemma-4-E4B o Gemma-4-E2B). Cada puente combina una regresión Ridge en forma cerrada (`ridge.weight`/`ridge.bias`) y un traductor residual por token (`translator.*`). Los tamaños oscilan entre 26,2 MB y 106 MB, y el repo completo ocupa 0,2 GB.

La relevancia actual reside en sus aplicaciones propuestas: desagregación de visión entre nube y edge, razonamiento en la nube con finalización en el dispositivo en menos de 200 ms, y canales latentes auditables para seguridad de IA. El proyecto se apoya en una arquitectura transformer de los modelos base, pero el puente en sí no es un transformer entrenado de extremo a extremo, sino un ajuste analítico más un pequeño MLP residual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de estados ocultos: regresion Ridge en forma cerrada + traductor residual por token (MLP); opera sobre transformers congelados (Gemma-4 y Qwen3.5) |
| Parametros totales | no disponible (depende del checkpoint; el repo pesa 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada checkpoint contiene dos componentes: una proyeccion Ridge en forma cerrada que mapea el estado oculto del emisor (en una capa concreta, p. ej. L1, L4 o L2+L6) al espacio del receptor, y un traductor residual (`ResidualTranslator`) que refina la prediccion token a token. El receptor permanece 100% congelado y no se actualiza ningun peso suyo. El ajuste Ridge tarda aproximadamente 1,3 s (menos de 5 s con el MLP residual), lo que permite recalibrar el puente sin reentrenar el receptor.

Los modelos base declarados son google/gemma-4-26B-A4B-it, google/gemma-4-E4B-it, google/gemma-4-E2B-it y Qwen/Qwen3.5-9B. La model card reporta similitud coseno en held-out entre Ridge y fine-tuning: 0,8459 → 0,8518 (26B→E4B L1), 0,9062 → 0,9489 (26B→E4B GSM8K L4), 0,8497 → 0,8565 (26B→E2B L1) y 0,7806 → 0,8271 (Qwen3.5→E4B L2+L6). No se detalla la composicion del dataset de ajuste ni si hubo RLHF/DPO, ya que no es un modelo generativo entrenado con esos metodos.

## Capacidades

- Transferencia de estados ocultos entre modelos de distinta escala y familia (Gemma-4 26B-A4B → E4B/E2B; Qwen3.5-9B → Gemma-4-E4B) sin transmitir texto.
- Inferencia continua sobre receptores congelados mediante la funcion `gemma4_continuous_forward`.
- Compresion de razonamiento: GSM8K resuelto en 157 ms y 2,7 tokens frente a 5.832 ms y 101 tokens con cadena de pensamiento (37× mas rapido).
- Desagregacion de vision: un encoder multimodal centralizado alimenta modelos edge sin vision (ChartQA 47,5% frente a 7,5% sham; escenas 93,3% completo y 80,0% con compresion 8×).
- Fusión multiagente: concatenacion de vectores `[V_A ; V_B]` en un solver congelado (HotpotQA 55,7% EM frente a 17,1% sham).
- Sonda de compatibilidad entre familias: la Ridge de spans de palabras actua como prueba de compatibilidad en 1,3 s.
- Canal latente auditable: ingreso solo en capa 0 ancla los vectores al vocabulario inmutable (98,3% de tokens exactos y 91,1% de legibilidad de respuesta por busqueda de vecino mas cercano).
- No soporta tool calling, function calling ni agentes multi-paso de forma nativa; no es un modelo de chat.

## Casos de uso

- Desagregacion de vision heterogenea (EPD): un encoder multimodal centralizado de 26B-A4B en la nube envia estados latentes a modelos edge E4B/E2B sin vision mediante un puente de 26-40 MB, ahorrando computo de ViT y VRAM en el dispositivo.
- Razonamiento en la nube con finalizacion en edge: el modelo grande genera un plan latente y el edge congelado lo finaliza en menos de 200 ms (GSM8K 86,7% en 157 ms), util para dispositivos con latencia estricta.
- Actualizacion de flotas sin reentrenamiento: al cambiar el modelo flagship de la nube solo se distribuye un nuevo puente de 26-40 MB, sin recertificar el edge ni reentrenar fusores de KV-cache multicapa.
- Pools de workers multiagente en paralelo: workers aislados codifican documentos distintos en paralelo y fusionan sus vectores en un solver congelado (HotpotQA 55,7% EM), evitando resumenes de texto lentos.
- Enrutamiento entre proveedores: la Ridge de spans de palabras sirve como sonda de compatibilidad de 1,3 s entre familias de pesos abiertos (Qwen3.5 → Gemma-4).
- Frontera de seguridad de IA auditable: mantener receptores congelados e ingreso solo en capa 0 permite inspeccionar los vectores contra el vocabulario inmutable, con utilidad que colapsa (0-2%) si se intenta contrabando en capas medias.
- Investigacion en interpretabilidad: analisis de como se representan conceptos en el espacio latente de distintos modelos mediante proyecciones lineales calibradas en segundos.

## Benchmarks y rendimiento

| Checkpoint | Tarea | Resultado | Control sham |
|---|---|---|---|
| gemma4_26b_to_e4b_l1 | SQuAD (EM) | 78,6% (74,2% zero-shot) | 0,0% |
| gemma4_26b_to_e4b_gsm8k_l4 | GSM8K | 86,7% en 157 ms / 2,7 tok | 13,3% |
| gemma4_26b_to_e2b_l1 | SQuAD edge 2B (EM) | 70,8% | 0,0% |
| qwen35_9b_to_gemma4_e4b_l2l6 | SQuAD cross-family (F1) | 41,2% | 0,7% |
| Vision (26B→E4B) | ChartQA | 47,5% | 7,5% |
| Vision (26B→E4B) | Escenas | 93,3% (80,0% a 8× compresion) | no disponible |
| Multiagente | HotpotQA (EM) | 55,7% | 17,1% |
| Canal latente | Tokens exactos / legibilidad | 98,3% / 91,1% | no disponible |
| Compresion K=16 | SQuAD (EM/F1) | 30,8% / 40,9% | no disponible |

## Requisitos de hardware

- VRAM estimada para el puente: despreciable (26-106 MB de pesos); el coste real lo determina el modelo receptor congelado.
- El receptor Gemma-4-E2B puede ejecutarse en GPU consumer (p. ej. RTX 4090) con cuantizacion; E4B requiere al menos 8-16 GB segun precision.
- El emisor Gemma-4-26B-A4B (MoE con 4B activos) requiere GPU de datacenter (A100, H100) o varias consumer con cuantizacion.
- Opciones de despliegue: el codigo de referencia usa PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: 157 ms para GSM8K (2,7 tokens) en el escenario edge; ajuste Ridge en 1,3 s.
- Ancho de banda: vectores bf16 sin comprimir cuestan 5 KB por slot en E4B, orientado a LAN/cluster, no a WAN.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros puentes de comunicacion latente comparables publicados con metricas equivalentes.

## Limitaciones y advertencias

- El tamano de cable no comprime texto en WAN: los vectores bf16 sin comprimir (5 KB/slot) son mayores que texto UTF-8 crudo; el objetivo es LAN/cluster o payloads de vision.
- El average-pooling ingenuo rompe la precision (0% con K=16); presupuestos ajustados de slots requieren destilacion en el emisor (30,8% EM / 40,9% F1).
- El coentrenamiento de los pesos del receptor rompe el ancla de vocabulario y la auditabilidad del canal.
- El contrabando en capas medias colapsa la utilidad (0-2%), y el ocultamiento adversarial deja 55,6-71,1% de respuestas legibles con un coste de -20 pp en EM.
- El canal ofrece aislamiento de flujo y contexto, no secreto criptografico.
- No es un modelo de chat ni soporta tool calling; su uso esta orientado a investigacion y pipelines especificos.
- Cero descargas y cero likes en el momento de la consulta; no hay validacion externa de los resultados.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ashishshroti14/gemma4-telepathy-bridges
- GitHub (codigo, figuras e informe): https://github.com/ashishshroti14/gemma4-latent-telepathy
