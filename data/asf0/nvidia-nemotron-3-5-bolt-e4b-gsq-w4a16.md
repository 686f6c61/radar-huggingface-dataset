# asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` de NVIDIA, publicada por el usuario `asf0`. Se trata de un derivado cuantizado con `compressed-tensors` en formato `pack-quantized`, disenado para funcionar sin plugins personalizados en vLLM upstream (tanto en NVIDIA con Marlin como en AMD ROCm) y con aceleracion completa de kernels HIP en AMD Strix Halo mediante la libreria `libstrix`.

El modelo emplea una estrategia de cuantizacion en dos fases: primero una cuantizacion por bloques con Gradient-Steered Quantization (GSQ) y Rate-Constrained Optimization (RCO) que promueve el 15% del presupuesto extra de bytes (79 proyecciones lineales fusionadas) a W8A16-g128, y despues un ajuste de escalas y pesos RMSNorm contra logprobs del profesor BF16 (KL-QAD). El resultado reduce el peso en disco de 15 GB a 10 GB y el uso de VRAM de 14.3 GiB a 9.31 GiB, manteniendo una precision estadisticamente indistinguible del BF16 en GSM8K (p = 1.000).

Es relevante porque demuestra que es posible obtener una cuantizacion W4A16 de alta fidelidad compatible con vLLM estandar, sin operadores personalizados, y con ganancias de velocidad del 36% en decodificacion sobre hardware AMD Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags `gemma4`); detalles de capas no disponibles |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (segun `--max-model-len 65536` en el ejemplo de uso) |
| Tipos de cuantizacion | W4A16-g32 (mayoria de lineales) y W8A16-g128 (15% del presupuesto, 79 proyecciones fusionadas); `embed_tokens`, `lm_head` y `per_layer_*` en BF16 |
| Idiomas soportados | No disponible (calibrado con datos en ingles, frances y espanol, pero no se declara lista oficial) |
| Licencia | OpenMDW-1.1 (hereda la licencia del modelo base de NVIDIA) |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`, simetrico `uint4b8` + `uint8b128`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron 3.5 Bolt E4B de NVIDIA y, por los tags (`gemma4`), comparte arquitectura con la familia Gemma 4, incluyendo embeddings por capa (`per_layer_*`). No se dispone de detalles sobre el numero de capas, dimensiones ocultas ni mecanismo de atencion en la informacion proporcionada.

El proceso de cuantizacion consta de dos etapas documentadas. La etapa 1 aplica Gradient-Steered Quantization (GSQ) con optimizacion directa a traves de la cuantizacion (straight-through) durante 150 pasos (`W4A16-g32`, `lr=0.03`) sobre 64 secuencias de 1024 tokens de multiples dominios (WikiText-103, codigo Python, GSM8K, Wikipedia en frances y espanol). La Rate-Constrained Optimization (RCO) guiada por sensibilidad promueve el 15% del presupuesto extra de bytes a W8A16-g128, respetando los limites de modulos fusionados de vLLM (`qkv_proj`, `gate_up_proj`). La etapa 3 congela las rejillas enteras y ajusta todas las escalas por grupo y pesos RMSNorm durante 160 pasos contra los top-64 logprobs cacheados del profesor BF16 (256 secuencias de 1024 tokens), restaurando el mejor snapshot de validacion por KL.

## Capacidades

- Generacion de texto conversacional en modo `text-generation`.
- Razonamiento con parser dedicado (`--reasoning-parser gemma4`), con etiquetas think.
- Tool calling / function calling con parser `gemma4` y modo `--enable-auto-tool-choice` verificado en pruebas de humo.
- Prefill largo verificado por encima de 5.000 tokens; ventana configurada de 65.536 tokens.
- Capacidad multimodal potencial segun el tag `image-text-to-text` del repo, aunque el ejemplo de despliegue usa `--language-model-only`.
- Multilingue parcial: calibrado con datos en ingles, frances y espanol, sin lista oficial de idiomas declarada.

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historiales largos de cliente y documentacion de producto en la misma ventana sin truncar.
- Agentes con tool calling en produccion: el parser `gemma4` y `--enable-auto-tool-choice` permiten integrar el modelo en flujos de agentes que invocan APIs externas, con razonamiento multi-paso habilitado mediante el parser de razonamiento.
- Generacion de codigo asistida: el modelo fue calibrado con codigo Python y mantiene fidelidad estadistica frente al BF16 en tareas de razonamiento matematico (GSM8K), lo que lo hace adecuado para asistentes de programacion con requisitos de VRAM reducidos.
- Despliegue en hardware AMD Strix Halo: con `libstrix` y el contenedor `ghcr.io/asf0/strix-vllm:latest` se obtienen 58,18 tok/s en decodificacion a 2k de contexto, un 36% mas que el BF16, con solo 10,44 GiB de VRAM.
- Servidores vLLM estandar sin plugins: al usar `compressed-tensors` `pack-quantized`, el modelo funciona en vLLM upstream con Marlin (NVIDIA) o ROCm (AMD) sin operadores personalizados, lo que simplifica el despliegue en infraestructura existente.
- Evaluacion de cuantizaciones y benchmarking de fidelidad: el modelo incluye metricas de KL divergencia y coincidencia top-1 frente al BF16, util como referencia para equipos que comparan esquemas de cuantizacion.
- Razonamiento matematico de bajo coste: en GSM8K emparejado (n=250) obtiene 233/250 (93,2%) frente a 232/250 (92,8%) del BF16, con McNemar p = 1.000, por lo que es apto para tareas de resolucion de problemas sin penalizacion medible.

## Benchmarks y rendimiento

Mediciones realizadas en AMD Strix Halo (Radeon 8060S) con `ghcr.io/asf0/strix-vllm:latest` (vLLM V1):

| Modelo | Disco | VRAM (vLLM estandar / `libstrix`) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 Match (↑) | GSM8K emparejado (n=250) |
|---|---|---|---|---|---|---|
| `Bolt-E4B-BF16` (ref) | 15 GB | 14,3 GiB / 19,3 GiB | 0,000 | 0,000 | 100,0% | 232/250 (92,8%) |
| `Bolt-E4B-GSQ-W4A16` | 10 GB | 9,31 GiB / 10,44 GiB | 0,1152 | 0,4963 | 88,12% | 233/250 (93,2%) |

- GSM8K emparejado (n=250, greedy, thinking off): solo BF16 acierta 6, solo GSQ-W4A16 acierta 7, McNemar exacto p = 1,000 (estadisticamente indistinguible del BF16).
- Paridad vLLM estandar frente a `libstrix`: top-1 identico (80,62%) y delta de KLD de 0,0015 en `kld_check.py`.

Velocidad y memoria (Strix Halo 8060S, `libstrix`):

| Metrica | BF16 | GSQ-W4A16 | Delta |
|---|---|---|---|
| Decode @ 2k (stream unico) | 42,78 tok/s | 58,18 tok/s | +36,0% |
| Prefill @ 2k | 2.313 tok/s | 2.176 tok/s | -5,9% |
| Pesos servidos (`w4rescore` LM head) | 14,6 GiB | 10,17 GiB | -30,3% |
| KV cache `int8` disponible (`GPU_UTIL=0.80`) | — | 87,46 GiB (4,96M tok, 75,7x @ 65k) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,31 GiB en vLLM estandar y 10,44 GiB con `libstrix` (medido en Strix Halo 8060S).
- GPU recomendadas: AMD Radeon 8060S (Strix Halo) con `libstrix`; NVIDIA con vLLM Marlin y AMD ROCm con vLLM upstream. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con 10,44 GiB de VRAM cabe en GPUs de 12 GB o superiores; no se especifican modelos concretos.
- Opciones de despliegue: vLLM upstream (`compressed-tensors` `pack-quantized`), vLLM con `libstrix` en Strix Halo (`--attention-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,18 tok/s en decodificacion a 2k y 2.176 tok/s en prefill a 2k sobre Strix Halo 8060S con `libstrix`.
- KV cache: 87,46 GiB disponibles en `int8` con `GPU_UTIL=0.80`, equivalentes a 4,96M tokens (75,7x a 65k de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (base) | No disponible | No disponible en la informacion | GSM8K 232/250; top-1 100% (referencia) | OpenMDW-1.1 | Hugging Face |
| `asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16` | No disponible | 65.536 | GSM8K 233/250; top-1 88,12%; +36% decode | OpenMDW-1.1 | Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la cuantizacion introduce una divergencia KL de 0,1152 (BOS) y 0,4963 (p95) respecto al BF16, lo que puede afectar a tareas sensibles a la fidelidad.
- Perdida de precision: la coincidencia top-1 cae al 88,12% frente al BF16, por lo que en generacion greedy pueden aparecer diferencias en tokens de baja probabilidad.
- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada.
- Idiomas: no se declara lista oficial de idiomas; la calibracion incluye ingles, frances y espanol, pero el rendimiento en otros idiomas no esta verificado.
- Licencia: OpenMDW-1.1 heredada del modelo base; es necesario revisar los terminos de uso comercial en el enlace de licencia antes de desplegar en produccion.
- Requisito de hardware: las metricas de velocidad y memoria se midieron exclusivamente en AMD Strix Halo 8060S; el rendimiento en NVIDIA u otras GPUs no esta verificado en la informacion disponible.
- El tag `image-text-to-text` sugiere capacidad multimodal, pero el ejemplo de despliegue usa `--language-model-only` y no se documenta el uso de vision.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Imagen de contenedor vLLM para Strix Halo: https://github.com/asf0/libstrix (referencia `ghcr.io/asf0/strix-vllm:latest`)
