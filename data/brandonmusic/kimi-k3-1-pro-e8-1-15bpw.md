# brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw

## Resumen
Kimi-K3.1-Pro-E8-1.15bpw es un checkpoint cuantizado a 1,15 bits por peso (bpw) del modelo multimodal Moonshot AI Kimi-K3.1-Pro, publicado por el usuario brandonmusic. La cuantizacion aplica representaciones de retículo E8 de 8 dimensiones a los 82.432 expertos MoE enrutados repartidos en 92 capas (896 expertos por capa, 2,7227T de parametros enrutados, sin poda de expertos), con una media de 1,1480 bpw que decodifica de forma nativa a operandos FP4 (E2M1). Las proyecciones no enrutadas, embeddings, `lm_head`, proyector multimodal y el codificador de vision MoonViT se mantienen en BF16/FP32.

El interes de esta publicacion reside en que demuestra que un modelo MoE multimodal de escala trillonaria puede comprimirse por debajo de 2 bits por peso manteniendo una fidelidad de distribucion razonable frente al modelo de referencia, segun las metricas declaradas por el autor. El repositorio ocupa 1.412,4 GB e incluye un paquete de ejecucion Hyperflare (Flare) para la revision `gb202`, pensado para despliegue con 5 GPU (TP=5) con un mapa de precision de servicio mixto NVFP4-4/6 + MXFP8 + BF16 declarado en `config.json`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con codificador de vision MoonViT y 92 capas MoE |
| Parametros totales | 57.369.533.184 (metadatos del Hub); 2,7227T de parametros enrutados en expertos MoE segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E8 lattice a 1,1480 bpw media (1,0846 bpw en codigos de retículo + escalas `float8_e4m3fn` de grupo 128); decodificacion nativa a FP4 (E2M1); servicio mixto NVFP4-4/6 + MXFP8 + BF16; BF16/FP32 en pesos retenidos |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia "other", enlazada en LICENSE) |
| Formato de pesos | safetensors (96 shards estandar + `e8_layers/layer-001.safetensors` a `layer-092.safetensors`) |

## Arquitectura y entrenamiento
El checkpoint deriva de `moonshotai/Kimi-K3.1-Pro` (revision `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`) y no ha sido reentrenado: las modificaciones se limitan a los pesos cuantizados de los expertos enrutados, los pesos retenidos del modelo de lenguaje actualizados y la declaracion `e8_fp4` en `config.json`. Los 82.432 expertos enrutados de 92 capas MoE (896 expertos por capa) se almacenan en representaciones de retículo E8 de 8 dimensiones con tasa mixta que promedian 1,1480 bpw, con escalas `float8_e4m3fn` por grupo de 128 y escalas acopladas. Los embeddings de tokens, `lm_head`, proyector multimodal, codificador MoonViT y ficheros de tokenizer/processor se conservan tal cual del checkpoint base.

La cuantizacion se apoya en `b12x` de Luke Alonso (con Martin Vit y colaboradores), Hyperflare/Flare de NVIDIA y Local Inference Lab, FlashInfer y SGLang. El repositorio publica ademas un paquete de ejecucion firmado de Hyperflare (Flare) para `gb202` (`gb202-tp5-202612131435`) en la rama `gb202`, orientado a despliegue con 5 GPU (TP=5). No se proporcionan datos sobre el corpus de entrenamiento original, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento en un modelo MoE de escala trillonaria en parametros enrutados.
- Capacidad multimodal de imagen a texto (`image-text-to-text`) mediante el codificador de vision MoonViT y el proyector multimodal retenidos en BF16/FP32.
- Ejecucion con precision de servicio mixta declarada en `config.json` (NVFP4-4/6 + MXFP8 + BF16) para los pesos densos.
- Decodificacion nativa de los codigos E8 a operandos FP4 (E2M1), lo que permite inferencia de bajo bit en los expertos enrutados.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Investigacion en cuantizacion extrema de MoE: el checkpoint sirve como banco de pruebas para estudiar la degradacion de fidelidad de distribucion (KLD de 0,288 a 0,439 nats segun el panel) al comprimir expertos a 1,15 bpw, comparando contra el modelo de referencia.
- Evaluacion de reticulos E8 frente a FP4/INT4 clasicos: permite medir top-1 agreement (0,813 a 0,830) y divergencia KL en paneles sellados de 8K y 2K ventanas, con logits de profesor publicados en `brandonmusic/Kimi-K3.1-Pro-Teacher-Logits`.
- Despliegue de modelos multimillonarios en infraestructura limitada: al reducir los expertos enrutados a ~1,15 bpw, el checkpoint hace viable servir un MoE de 2,7T de parametros enrutados en 5 GPU (TP=5) con el paquete Hyperflare `gb202`, en lugar de requerir un cluster mucho mayor.
- Servicio multimodal de imagen a texto en entornos con presupuesto de memoria ajustado: el pipeline `image-text-to-text` con MoonViT en BF16 permite mantener calidad de vision mientras los expertos de lenguaje operan en FP4.
- Integracion en pipelines SGLang/FlashInfer: el checkpoint declara soporte para estas pilas de inferencia, lo que facilita su inclusion en servicios existentes que ya usen esos motores.
- Validacion de reproducibilidad de cuantizaciones: los metadatos `x_fidelity` (spec `fidelity-provenance/v1`, revision de referencia, dataset y alcance) permiten auditar la derivacion del checkpoint en un flujo de control de calidad.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados, `verified: false`). Las metricas miden fidelidad de distribucion frente a la referencia oficial Kimi-K3.1-Pro, no rendimiento en tareas.

| Panel | Metrica | Valor |
|---|---|---|
| Sealed 8K (128 ventanas x 8.192, 1.048.448 posiciones) | KLD media por token, media de 11 dominios (nats) | 0,3941 |
| Sealed 8K | KLD media por token, media no ponderada de ventana (nats) | 0,4386 |
| Sealed 8K | Top-1 agreement con la referencia | 0,8132 |
| Sealed 2K (512 secuencias x 2.048, 1.048.064 posiciones) | KLD media por token, media de 11 dominios (nats) | 0,2885 |
| Sealed 2K | KLD media por token, media no ponderada de ventana (nats) | 0,3064 |
| Sealed 2K | Top-1 agreement con la referencia | 0,8298 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio: 1.412,4 GB en disco para el checkpoint completo en safetensors.
- VRAM estimada para inferencia: no disponible de forma explicita; el despliegue declarado es de 5 GPU (TP=5) con precision mixta NVFP4-4/6 + MXFP8 + BF16, lo que implica un reparto de ~282 GB por GPU solo en pesos si se carga el repositorio completo.
- GPU recomendadas: el paquete Hyperflare se etiqueta como `gb202` (arquitectura Blackwell de NVIDIA); no se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; por el volumen del checkpoint (1,4 TB) y el requisito de TP=5, no es viable en GPU de consumo convencionales.
- Opciones de despliegue: Hyperflare/Flare (paquete `gb202-tp5-202612131435`), SGLang y FlashInfer segun las dependencias citadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card enlaza una captura de resumen de velocidad de Flare autotuneado, pero no se incluyen cifras en el texto proporcionado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw | 57.369.533.184 en metadatos; 2,7227T enrutados | no disponible | E8 a 1,1480 bpw, decodificacion FP4 | kimi-k3.1-pro (other) | Hugging Face, 388 descargas, 4 likes |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la informacion | no disponible | BF16/FP32 (referencia) | kimi-k3.1-pro | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | kimi-k3.1-pro | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Todos los resultados de fidelidad estan marcados como `verified: false`; son mediciones de primera parte declaradas por el autor.
- La cuantizacion a 1,15 bpw introduce divergencia de distribucion medible (KLD de hasta 0,4386 nats en el panel de 8K) y reduce el top-1 agreement a ~81-83 % frente al modelo de referencia, lo que puede degradar tareas sensibles a la precision.
- El checkpoint no ha sido reentrenado ni ajustado; hereda los sesgos y riesgos de alucinacion del modelo base Kimi-K3.1-Pro, cuyos detalles no se documentan aqui.
- La licencia es "other" (kimi-k3.1-pro), derivada de Moonshot AI; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- El despliegue declarado exige 5 GPU con arquitectura `gb202` y precision mixta NVFP4/MXFP8/BF16; no hay garantia de funcionamiento en pilas o hardware distintos.
- El tamano del repositorio (1.412,4 GB) y la dependencia de codigo personalizado (`custom_code`) complican la carga y el mantenimiento en produccion.
- No se documentan idiomas soportados, longitud de contexto ni parametros activos, lo que limita la planificacion de despliegues.
- Los metadatos del Hub (57.369.533.184 parametros) no coinciden con la cifra de 2,7227T de parametros enrutados citada en la model card; conviene verificar el recuento real antes de dimensionar infraestructura.

## Enlaces
- Hugging Face: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Dataset de logits del profesor: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
- Rama `gb202` del repositorio: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw/tree/gb202
- Licencia: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw/blob/main/LICENSE
- Creditos: https://huggingface.co/brandonmusic/Kimi-K3.1-Pro-E8-1.15bpw/blob/main/CREDITS.md
- b12x (Luke Alonso): https://github.com/lukealonso/b12x
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
- SGLang: https://github.com/sgl-project/sglang
