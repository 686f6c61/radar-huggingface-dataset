# brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw

## Resumen

Kimi-K3.1-Pro E8 1.15 bpw es una cuantizacion derivada del modelo multimodal `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, publicada por el usuario `brandonmusic`. Se trata de un checkpoint sub-2-bit en el que los 82.432 expertos MoE enrutados (92 capas, 896 expertos por capa, 2,7227 billones de parametros enrutados) se almacenan en representaciones de retículo E8 de 8 dimensiones con una media de 1,1480 bits por peso, que decodifican de forma nativa a operandos FP4 (E2M1). El resto de proyecciones no enrutadas, embeddings, `lm_head`, proyector multimodal y el codificador de vision MoonViT se conservan en BF16/FP32.

El interes de esta ficha no esta en el modelo base (del que no se aportan especificaciones propias en la informacion disponible) sino en la tecnica de compresion: cuantizacion por reticulo E8 con tasas mixtas (codigos de 8 y 10 bits por vector), escalas de grupo de 128 en `float8_e4m3fn` y un mapa de precision de servicio declarado en `config.json` (`mixed_nvfp4_mxfp8`) para despliegue en 5 GPU con TP=5. El checkpoint ocupa 505,5 GB en el repositorio, con 363,88 GiB solo en las 92 capas E8.

La relevancia actual es doble: por un lado, demuestra que es posible llevar un MoE de escala trillonaria a un formato de 1,15 bpw sin podar expertos; por otro, publica metricas de fidelidad distribucional (divergencia KL y acuerdo top-1) frente al checkpoint de referencia, lo que permite evaluar la perdida de calidad de la cuantizacion de forma objetiva y no solo cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con capas MoE enrutadas, codificador de vision MoonViT) |
| Parametros totales | 57.369.533.184 (safetensors del repo); 2,7227T de parametros enrutados en el base segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E8 lattice con tasas mixtas (8 y 10 bits por vector), media 1,1480 bpw; decodificacion nativa a FP4 (E2M1); escalas de grupo de 128 en `float8_e4m3fn`; mapa de servicio `mixed_nvfp4_mxfp8` (NVFP4-4/6 + MXFP8 + BF16) |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia propia de Moonshot AI, uso comercial sujeto a sus terminos) |
| Formato de pesos | safetensors (96 shards estandar + 92 shards `e8_layers/layer-001..092.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Moonshot AI con 92 capas MoE, 896 expertos enrutados por capa (82.432 en total) y un codificador de vision MoonViT. Esta version cuantizada no reentrena ni modifica la topologia: aplica cuantizacion post-entrenamiento por reticulo E8 sobre los pesos de los expertos enrutados. Cada vector de 8 dimensiones se codifica en un punto del reticulo E8 con tasas mixtas: 66.289 vectores a 8 bits por vector (80,42% del total) y 4.381 a 10 bits por vector, resultando en una media de 1,0846 bpw para los codigos y 1,1480 bpw incluyendo escalas `float8_e4m3fn` de grupo 128 y escalas acopladas. Los pesos decodifican nativamente a operandos FP4 (E2M1), lo que permite su uso directo en kernels que acepten ese formato.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la documentacion proporcionada. La innovacion tecnica destacable es la propia cuantizacion E8: codigos de reticulo de alta dimension que explotan la estructura geometrica de E8 para reducir bits por peso manteniendo la fidelidad distribucional, con escalas de grupo finas para limitar el error. El `config.json` declara un mapa de precision de servicio heterogeneo (`mixed_nvfp4_mxfp8`) pensado para despliegue en 5 GPU con tensor parallelism 5.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Kimi-K3.1-Pro, aunque la ficha no documenta tareas especificas.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text`, con codificador de vision MoonViT conservado en BF16/FP32.
- Codigo y matematicas: no documentado de forma explicita en la informacion disponible; se asume herencia del base.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades especiales: modo thinking, audio u otras no documentadas.

## Casos de uso

- Despliegue de un MoE de escala trillonaria en clústeres reducidos: con 5 GPU y TP=5 gracias al mapa `mixed_nvfp4_mxfp8`, permite servir un modelo que en BF16 requeriria un numero de GPU muy superior. Adecuado cuando el presupuesto de hardware es la restriccion principal.
- Investigacion en cuantizacion de reticulo: el checkpoint sirve como referencia reproducible para estudiar el impacto de E8 y tasas mixtas en la fidelidad distribucional, comparando KL y acuerdo top-1 con el base.
- Evaluacion de perdida de calidad en produccion: las metricas de KL (0,39 nats en ventanas de 8K y 0,29 nats en cortes de 2K) permiten decidir si la cuantizacion es aceptable para una tarea concreta antes de desplegar.
- Serving multimodal con vision: al conservar MoonViT en BF16 y el proyector multimodal intacto, es adecuado para tareas image-text-to-text donde la precision del encoder visual es critica.
- Fine-tuning o destilacion sobre pesos cuantizados: util para experimentar con adaptadores sobre un base de muy bajo bitwidth, evaluando si el ruido de cuantizacion se compensa con datos especificos.
- Benchmarking de kernels FP4: al decodificar a operandos E2M1, sirve para validar el rendimiento de kernels NVFP4/MXFP8 en FlashInfer o SGLang con un modelo real de gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) frente al checkpoint de referencia `moonshotai/Kimi-K3.1-Pro` (revision `80aff651...`):

| Metrica | Panel 8K (128 ventanas, 1.048.448 posiciones) | Panel 2K (512 secuencias, 1.048.064 posiciones) |
|---|---:|---:|
| KLD media por token, 11 dominios equiponderados (nats, menor es mejor) | 0,3941 | 0,2885 |
| KLD media por token, ventana completa sin ponderar (nats, menor es mejor) | 0,4386 | 0,3064 |
| Acuerdo top-1 con la referencia | 0,8132 | 0,8298 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 505,5 GB; el mapa de servicio declarado asume despliegue en 5 GPU con TP=5, lo que implica del orden de 100 GB por GPU en el reparto declarado.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuracion de 5 unidades segun el mapa TP=5; no se documentan alternativas.
- GPU de consumo: no cabe en GPU consumer (RTX 4090 de 24 GB) ni en configuraciones multi-GPU consumer realistas por el tamano del checkpoint.
- Opciones de despliegue: SGLang y FlashInfer aparecen como componentes del stack; el formato E8 con `custom_code` requiere kernels especificos. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro E8 1.15 bpw (este) | 57.369.533.184 en safetensors; 2,7227T enrutados | no disponible | E8 mixta a 1,1480 bpw, decodifica a FP4 | `kimi-k3.1-pro` | Hugging Face, 0 descargas |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la informacion | no disponible | BF16/FP32 | `kimi-k3.1-pro` | Hugging Face |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | `kimi-k3.1-pro` | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 1,15 bpw introduce divergencia respecto al base: KL de 0,39 nats (8K) y 0,29 nats (2K), con acuerdo top-1 de aproximadamente 0,81-0,83. No es un checkpoint equivalente al original.
- Las metricas de fidelidad son declaradas por el autor (`measured_by: first-party`) y no estan verificadas (`verified: false`); deben tratarse con cautela.
- El checkpoint requiere `custom_code` y kernels especificos (SGLang, FlashInfer, b12x); no es portable a stacks de inferencia genericos.
- El tamano de 505,5 GB y el despliegue TP=5 limitan su uso a infraestructura de datacenter.
- Licencia `kimi-k3.1-pro` con terminos propios de Moonshot AI; el uso comercial esta sujeto a dicha licencia y a las obligaciones de obra derivada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del base, no evaluados aqui.
- Idiomas y longitud de contexto no documentados, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Dataset de fidelidad: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
- b12x (Luke Alonso): https://github.com/lukealonso/b12x
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- SGLang: https://github.com/sgl-project/sglang
