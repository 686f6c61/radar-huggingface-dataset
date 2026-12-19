# kefallrain/moss-image-base-turbo-experimental

## Resumen

`kefallrain/moss-image-base-turbo-experimental` es un repositorio experimental de adaptadores LoRA y checkpoints destilados para el modelo de generacion de imagenes MOSS-Image-Base, desarrollado por el usuario kefallrain sobre el modelo base de OpenMOSS-Team. Su proposito es acelerar la inferencia del modelo original: en lugar de requerir 50 pasos de denoising con CFG 3.0, permite generar imagenes en 6, 8 o 10 pasos con CFG 1.0, reduciendo el tiempo de computo del transformer (DiT) hasta un 32% en el modo de 6 pasos.

La destilacion se ha realizado mediante DMD (Distribution Matching Distillation) con flow matching y un esquema de scheduling "tail-dense" (power = 1.4) con shift = 5.0. El repositorio ocupa 22.1 GB e incluye varios checkpoints intermedios y finales, con adaptadores LoRA en formato fused QKV (para ComfyUI) y split QKV (para Diffusers), ademas de un checkpoint INT8 pre-mergeado para entornos con VRAM limitada.

Es relevante ahora porque ofrece una via practica para desplegar generacion text-to-image de alta fidelidad en hardware consumer, manteniendo la compatibilidad con el ecosistema ComfyUI y Diffusers, aunque se trata de una pre-release experimental cuyos archivos y schedules pueden cambiar entre revisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con flow matching, 42 bloques de transformer; destilacion DMD sobre MOSS-Image-Base |
| Parametros totales | No disponible (el modelo base no reporta cifra en la informacion; el LoRA fused QKV pesa 1.48 GiB y el split QKV 1.11 GiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; el text encoder es qwen3.5_9b) |
| Tipos de cuantizacion | INT8 ConvRot (H256, capas de frontera en BF16); LoRA en FP32/BF16; soporte de quantized LoRA delivery |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA adapters y checkpoint INT8 pre-mergeado) |

## Arquitectura y entrenamiento

El modelo se basa en MOSS-Image-Base, un transformer de difusion (DiT) con flow matching compuesto por 42 bloques de transformer. La destilacion se aplica como adaptadores LoRA sobre las 256 proyecciones lineales del transformer mas 4 proyecciones de tiempo/modulacion, con rangos de 768 en QKV, 256 en bloque y 64 en modulacion. El delta de pesos medio relativo L2 frente al modelo base es de 0.001626, lo que indica una modificacion pequena y localizada.

El entrenamiento emplea DMD (Distribution Matching Distillation) con supervision conjunta de rollouts de 6, 8 y 10 pasos y un scheduling nativo tail-dense con power = 1.4. El checkpoint `v2-fast/step_001250` se entreno desde el checkpoint v1 (step 950 a 1250) y se archivan checkpoints intermedios (step 1050 a 1200) para inspeccion de trayectoria. La innovacion principal es la reduccion de NFE (number of function evaluations) de 50 pasos con CFG 3.0 a 6-10 pasos con CFG 1.0, manteniendo fidelidad estructural y alineacion de sombras, con especial enfasis en tipografia limpia y rotulos con ortografia precisa.

## Capacidades

- Generacion text-to-image de alta fidelidad a 1024x1024.
- Inferencia acelerada en 6, 8 o 10 pasos (frente a 50 pasos del teacher).
- Compatibilidad con LoRA de estilo (style-LoRA) con buena compatibilidad en el modo de 8 pasos.
- Tipografia y rotulos con ortografia precisa (destacado en el modo de 8-10 pasos).
- Soporte de ComfyUI mediante adaptadores LoRA fused QKV y grafo de nodos documentado.
- Soporte de Diffusers mediante adaptadores LoRA split QKV y pipelines personalizados.
- Delivery de LoRA cuantizado sobre MOSS-Image-Base INT8.
- Checkpoint INT8 pre-mergeado para entornos con VRAM limitada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni thinking mode (es un modelo text-to-image).

## Casos de uso

- Generacion rapida de imagenes en produccion: con 8 pasos y CFG 1.0 se obtiene un borrador de alta calidad en aproximadamente el 84% del tiempo del DiT del modo de 10 pasos, adecuado para pipelines donde la latencia es critica.
- Previsualizacion de estilos con LoRA: el modo de 6 pasos (aproximadamente 68% del tiempo del DiT) permite iterar rapidamente sobre composicion y estilo antes de renderizar la version final a 10 pasos.
- Diseno de carteles y rotulos: el modo de 10 pasos ofrece la mayor fidelidad estructural y tipografia limpia, util para piezas con texto legible.
- Despliegue en hardware consumer: el checkpoint INT8 pre-mergeado (5.06 GiB) permite cargar el modelo en GPUs con VRAM limitada mediante `UNETLoader` en ComfyUI.
- Integracion en flujos ComfyUI existentes: el grafo de nodos documentado (UNETLoader, LoraLoaderModelOnly, ModelSamplingAuraFlow, BasicGuider, SamplerCustomAdvanced, VAEDecode) permite incorporar el turbo a workflows ya establecidos.
- Experimentacion e inspeccion de trayectoria: los checkpoints intermedios (step 1050 a 1200) permiten analizar la evolucion de la destilacion y comparar schedules.
- Generacion con text encoder cuantizado: el uso de qwen3.5_9b en BF16 o variantes cuantizadas reduce el consumo de memoria del pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion observada a 1024x1024 frente al teacher de 50 pasos con CFG 3.0, pero los datos numericos de esa comparacion no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint INT8 pre-mergeado pesa 5.06 GiB y los LoRA entre 1.11 y 1.48 GiB, a lo que hay que sumar el text encoder qwen3.5_9b y el VAE flux2-vae_small.
- GPU recomendadas: no disponible en la informacion; el uso de INT8 y LoRA sugiere orientacion a GPUs consumer con VRAM limitada.
- Cabe en consumer GPU: si, segun la model card el checkpoint INT8 esta pensado para "constrained VRAM setups"; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ComfyUI (grafo de nodos documentado con UNETLoader, LoraLoaderModelOnly, ModelSamplingAuraFlow, BasicGuider, SamplerCustomAdvanced, VAEDecode) y Diffusers (adaptadores split QKV).
- Latencia y throughput estimados: el tiempo relativo del DiT es 1.00x en 10 pasos, aproximadamente 0.84x en 8 pasos y aproximadamente 0.68x en 6 pasos; no se dan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kefallrain/moss-image-base-turbo-experimental | No disponible | No aplica (text-to-image) | 6/8/10 pasos, CFG 1.0; tiempo DiT 0.68x-1.00x | Apache 2.0 | Hugging Face, experimental |
| OpenMOSS-Team/MOSS-Image-Base | No disponible | No aplica | Teacher de 50 pasos, CFG 3.0 | No disponible | Hugging Face |
| kefallrain/moss-turbo-z3 | No disponible | No aplica | Release v1 estable | No disponible | Hugging Face |
| kefallrain/moss-sft-turbo-v1 | No disponible | No aplica | Turbo para MOSS-Image-SFT | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio experimental pre-release: los archivos, schedules y variantes recomendadas pueden cambiar entre revisiones.
- No mezclar con MOSS-Image-SFT: el modelo base recomendado es OpenMOSS-Team/MOSS-Image-Base.
- En el modo de 6 pasos, el texto pequeno de fondo puede perder nitidez respecto a 8-10 pasos.
- El checkpoint INT8 pre-mergeado introduce ruido de cuantizacion; la model card recomienda usar el LoRA separado sobre el modelo base para mayor fidelidad estructural.
- La cuantizacion INT8 reporta 0.875% de error relativo medio y 0.942% maximo en 166 lineales cuantizadas, con 2 proyecciones de frontera en BF16.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el text encoder pueden tener condiciones propias no detalladas aqui.
- Requiere verificar los archivos descargados contra `SHA256SUMS.json` en cada directorio de checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kefallrain/moss-image-base-turbo-experimental
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Release v1 estable: https://huggingface.co/kefallrain/moss-turbo-z3
- Turbo para MOSS-Image-SFT: https://huggingface.co/kefallrain/moss-sft-turbo-v1
