# brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw

## Resumen

Kimi-K3.1-Pro E8 1.15 bpw es una cuantizacion extrema del checkpoint multimodal `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, publicada por el usuario brandonmusic. Se trata de una version derivada en la que los 82.432 expertos MoE enrutados, distribuidos en 92 capas MoE (896 expertos por capa, 2,7227 billones de parametros enrutados), se almacenan en representaciones de retículo E8 de 8 dimensiones a una media de 1,1480 bits por peso, que decodifican de forma nativa a operandos FP4 (E2M1). El resto de proyecciones no enrutadas, embeddings, `lm_head`, proyector multimodal y el codificador de vision MoonViT se mantienen en BF16/FP32.

El modelo resuelve un problema muy concreto: servir un modelo MoE de gran escala en un nodo de 5 GPU (TP=5) declarando en `config.json` un mapa de precision `mixed_nvfp4_mxfp8`. La relevancia actual radica en que demuestra que es posible comprimir por debajo de 2 bits por peso los expertos enrutados de un modelo multimodal de billones de parametros sin poda de expertos, manteniendo una fidelidad de distribucion medible frente al modelo de referencia.

La ficha se centra en lo que la model card documenta: la metodologia de cuantizacion E8, el empaquetado Hyperflare/Flare para `gb202`, y las metricas de divergencia KL y acuerdo top-1 frente al profesor. No hay informacion publicada sobre capacidades funcionales, idiomas o benchmarks de tareas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Kimi-K3.1-Pro) con cuantizacion de reticulo E8 sobre expertos enrutados |
| Parametros totales | 57.369.533.184 (pesos completos segun metadatos del Hub); 2,7227 billones de parametros enrutados en 82.432 expertos |
| Parametros activos | No disponible (la model card no declara el numero de expertos activos por token) |
| Longitud de contexto | No disponible (las ventanas de evaluacion usan 8.192 y 2.048 tokens, pero no se declara el contexto maximo) |
| Tipos de cuantizacion | E8 lattice a 1,1480 bpw medio (1,0846 bpw en codigos de reticulo + escalas `float8_e4m3fn` grupo-128); decodificacion nativa a FP4 E2M1; mapa de servicio `mixed_nvfp4_mxfp8` (NVFP4-4/6 + MXFP8 + BF16 denso); embeddings y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | `kimi-k3.1-pro` (licencia propia de Moonshot AI, `license: other`) |
| Formato de pesos | safetensors (96 shards estandar + `e8_layers/layer-001` a `layer-092`), con `custom_code` |

## Arquitectura y entrenamiento

El checkpoint base es un transformer MoE multimodal de Moonshot AI con 92 capas MoE y 896 expertos por capa, acompanado de un codificador de vision MoonViT y un proyector multimodal. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) del checkpoint de referencia en la revision `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`. Los expertos enrutados se codifican como vectores de reticulo E8 de 8 dimensiones con tasas mixtas, sin poda de expertos, y se decodifican a operandos FP4 E2M1; las proyecciones no enrutadas, embeddings, `lm_head`, proyector y MoonViT se retienen en BF16/FP32 sin modificar.

La innovacion tecnica es doble. Por un lado, el uso de cuantizacion de reticulo E8 con escalas de grupo de 128 elementos en `float8_e4m3fn` y escalas acopladas, que permite bajar de 2 bpw manteniendo la decodificacion a FP4 en hardware compatible. Por otro, el empaquetado Hyperflare (Flare) `gb202` con el mapa de precision `mixed_nvfp4_mxfp8` declarado en `config.json` para despliegue en 5 GPU con tensor parallelism. El autor cita como herramientas `b12x` de Luke Alonso (con Martin Vit y colaboradores), Hyperflare/Flare de NVIDIA y Local Inference Lab, FlashInfer y SGLang. La fidelidad se mide contra logits del profesor en el dataset `brandonmusic/Kimi-K3.1-Pro-Teacher-Logits`, con estimador de vocabulario completo en fp64.

## Capacidades

- Generacion de texto y razonamiento heredados del checkpoint base Kimi-K3.1-Pro (no se documentan capacidades especificas adicionales en esta model card).
- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se conserva el codificador MoonViT y el proyector multimodal en BF16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en un nodo de 5 GPU: el checkpoint declara `mixed_nvfp4_mxfp8` y TP=5 en `config.json`, de modo que un equipo con ese nodo puede servir el modelo sin recompilar ni recuantizar, usando el paquete Flare `gb202` firmado.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar la degradacion de un MoE a 1,15 bpw, comparando las metricas KL y el acuerdo top-1 publicadas con las de otras tecnicas de cuantizacion sobre el mismo profesor.
- Evaluacion de fidelidad de distribucion: el dataset de logits del profesor y los paneles sellados (8K y 2K) permiten replicar la medicion de KL en vocabulario completo y verificar el impacto de la cuantizacion E8 en dominios concretos.
- Servicio de inferencia multimodal con SGLang/FlashInfer: al conservarse MoonViT y el proyector en BF16, el modelo puede usarse para tareas imagen-texto en pipelines que ya integren SGLang con soporte de precision mixta NVFP4/MXFP8.
- Prototipado en hardware Blackwell (gb202): el paquete Flare esta pensado para ese target, por lo que encaja en entornos de desarrollo que quieran validar cargas de trabajo MoE multimodales en GPU GB202 antes de comprometer un despliegue mayor.
- Benchmarking interno de latencia y throughput: al reducir el peso de los expertos a ~1,15 bpw, el checkpoint permite medir el ahorro de memoria y ancho de banda frente al BF16 en el mismo nodo de 5 GPU, con la advertencia de que no se publican cifras de latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero), medidos como divergencia KL y acuerdo top-1 frente al checkpoint oficial Kimi-K3.1-Pro:

| Panel | Metrica | Valor |
|---|---|---|
| 8K (128 ventanas x 8.192, 1.048.448 posiciones) | KL media por token, media igualada de 11 dominios (referencia \|\| candidato), nats | 0,39412587710259 |
| 8K (128 ventanas x 8.192) | KL media por token sin ponderar por ventana, nats | 0,4386281817089706 |
| 8K (128 ventanas x 8.192) | Acuerdo top-1 con la referencia | 0,8132201120131852 |
| 2K (512 secuencias x 2.048, 1.048.064 posiciones) | KL media por token, media igualada de 11 dominios, nats | 0,28850992974962253 |
| 2K (512 secuencias x 2.048) | KL media por token sin ponderar, nats | 0,30644586563644277 |
| 2K (512 secuencias x 2.048) | Acuerdo top-1 con la referencia | 0,8297556256106497 |

Precision de servicio declarada en la medicion: NVFP4-4/6 + MXFP8 + BF16 denso. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 956,4 GB y el checkpoint esta disenado para un nodo de 5 GPU (TP=5) con precision mixta NVFP4/MXFP8; el reparto por GPU no se detalla.
- GPU recomendadas: hardware Blackwell `gb202` segun el paquete Flare publicado; no se documentan otras familias.
- Cabe en GPU de consumo: no disponible; el diseno TP=5 y el tamano del repo apuntan a un despliegue multi-GPU de centro de datos.
- Opciones de despliegue: paquete Hyperflare (Flare) `gb202` (`gb202-tp5-202612131435`), con SGLang y FlashInfer citados como componentes; soporte de llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible; la model card incluye una captura de resumen de velocidad de Flare autotunado, pero no se transcriben cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw | 57.369.533.184 (pesos); 2,7227 B enrutados | No disponible | E8 a 1,1480 bpw, decodificacion FP4 | `kimi-k3.1-pro` | Hugging Face (252 descargas) |
| moonshotai/Kimi-K3.1-Pro (base) | No disponible en esta ficha | No disponible | BF16/FP32 | `kimi-k3.1-pro` | Hugging Face |
| Otras cuantizaciones de Kimi-K3.1-Pro | No disponible | No disponible | No disponible | `kimi-k3.1-pro` | No disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas; la unica comparacion publicada es la fidelidad KL frente al propio modelo base.

## Limitaciones y advertencias

- La cuantizacion a 1,15 bpw introduce degradacion medible: KL de 0,394 nats (media de 11 dominios, panel 8K) y acuerdo top-1 de 0,813 frente al profesor; no es equivalente al checkpoint BF16.
- Las metricas son de primera parte (`measured_by: first-party`) y no estan verificadas (`verified: false`); deben tratarse como declaraciones del autor.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad para esta version cuantizada.
- No se declaran idiomas soportados; el comportamiento multilingue no puede asumirse a partir de esta ficha.
- La licencia `kimi-k3.1-pro` es propia de Moonshot AI y de tipo `other`; es imprescindible revisar `LICENSE` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- El despliegue esta ligado a hardware `gb202` y a un nodo de 5 GPU con el mapa de precision declarado; no hay garantia de funcionamiento en otras configuraciones.
- El repo requiere `custom_code` y 956,4 GB de almacenamiento, lo que limita su uso a entornos con infraestructura dedicada.
- No se publican cifras de latencia ni throughput, por lo que no puede estimarse el coste operativo a partir de la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Dataset de logits del profesor: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
- Repositorio b12x: https://github.com/lukealonso/b12x
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- SGLang: https://github.com/sgl-project/sglang
- Rama `gb202` del repositorio (paquete Flare): https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw/tree/gb202
- Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
