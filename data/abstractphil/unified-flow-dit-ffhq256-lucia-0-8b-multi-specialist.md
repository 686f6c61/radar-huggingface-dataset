# AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist` es un checkpoint de investigación de difusión geométrica para generación de imágenes de caras a 256×256 píxeles, desarrollado por AbstractPhil dentro de la biblioteca `AbstractEyes/geofractal`. Emplea una arquitectura `UnifiedFlowDiT` (Diffusion Transformer con rectified flow) de 12 capas y dimensión 512, con 142.706.208 parámetros en el tronco, que opera sobre latentes del VAE de `FLUX.2-klein-4B` (32×32×32, parcheado 2×2 → 256 tokens de 128 dimensiones) y se condiciona mediante `Qwen/Qwen3.5-0.8B` con un LoRA simbólico de imágenes (`cond_dim=1024`).

El modelo resuelve un problema concreto de composición modular: permite activar y desactivar especialistas independientes (gafas, sombrero, barba, sonrisa) sobre un tronco congelado, con pesos inicializados a cero ("Zero-Born") y una técnica de abstención por divergencia KL de flujo (`Flow-KL`, `lambda_abs=3.0`) que limita la deriva fuera de dominio. Es relevante ahora porque demuestra que se pueden componer varios atributos faciales de forma aditiva y reversible sin reentrenar el tronco ni degradar la generación base, un patrón útil para control fino y desacoplado en modelos de difusión.

Se trata de un checkpoint de investigación, no de un modelo de producción: la model card no publica FID, KID, CLIP Score ni MSE de velocidad en validación, y la licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer con rectified flow), 12 capas, `d=512`, `h=8` |
| Parametros totales | 142.706.208 (metadatos del Hub); 142.706.192 en el tronco según la model card |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (condicionamiento por cross-attention sobre tokens de texto del codificador Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, GEMMs en `bf16` con logits de atención en `fp32`) |
| Idiomas soportados | No disponibles (condicionamiento textual vía Qwen3.5-0.8B) |
| Licencia | CC BY-NC-SA 4.0 para los pesos; Apache 2.0 para los archivos `*.py` |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` combina 12 capas de atención con RoPE axial 2D de tipo `GoldenIrrational` y un esquema alternante de atención `[chordal, softmax]` denominado `Golden_HybridChordal`. La cross-attention hacia el condicionamiento textual usa Unit-Carrier Rotary `FIND` en las capas `[1, 3, 5, 7, 9, 11]`. El espacio latente proviene del VAE de `FLUX.2-klein-4B` (`subfolder="vae"`), con latentes 32×32×32 y parcheado 2×2 que producen 256 tokens de 128 dimensiones. El texto se codifica con `Qwen/Qwen3.5-0.8B` más el LoRA `AbstractPhil/qwen3.5-0.8b-think-symbolic-image`, proyectado a una dimensión de condicionamiento de 1024.

El entrenamiento usa `AdamW` con decaimiento de peso escalonado por ámbito (`wd=0.1` en transporte y readout, `wd=0.0` en normas, sesgos y puertas), EMA `pHEMA (g=8)` y GEMMs en `bf16` con logits de atención estrictamente en `fp32`. Los especialistas se entrenan sobre un tronco congelado con inicialización cero (`Zero-Born`, `E10`) y una penalización de abstención por KL de flujo (`lambda_abs=3.0`), con 1.200 pasos por especialista. El conjunto de datos es `AbstractPhil/ffhq_flux_latents_repaired`, latentes derivados de FFHQ. La model card advierte de que el brazo de control sin abstención (`lambda_abs=0`) se entrenó solo 600 pasos con semilla distinta, por lo que las comparaciones de deriva fuera de dominio no son estrictamente equivalentes en presupuesto de pasos.

## Capacidades

- Generación de imágenes de caras a 256×256 píxeles mediante muestreo rectified-flow (25 pasos, muestreador Midpoint) con guiado libre de clasificador (`CFG=1.0` y `CFG=3.0`).
- Condicionamiento textual a través de un codificador Qwen3.5-0.8B con LoRA simbólico de imágenes.
- Composición multi-especialista: activación y desactivación bit-exacta (`0.0`) de los especialistas `glasses`, `hat`, `beard` y `smile` sobre un tronco congelado.
- Abstención fuera de dominio mediante Flow-KL, que reduce la deriva en atributos no solicitados.
- Matriz de interferencia cruzada entre especialistas de 4×4, con un desplazamiento medio fuera de dominio del 2,312 %.
- Ganancia simultánea de CLIP de `+0.365` al activar los cuatro especialistas a la vez.
- No dispone de tool calling, modo agente, visión de entrada, audio ni razonamiento multi-paso; es un modelo generativo de imagen.

## Casos de uso

- Investigación en composición modular de atributos: el modelo permite estudiar cómo se suman especialistas sobre un tronco congelado y medir la interferencia cruzada (matriz 4×4 con 2,312 % de desplazamiento medio), útil para diseñar esquemas de control desacoplado en difusión.
- Edición controlada de atributos faciales en experimentos: activar `glasses` o `beard` de forma selectiva sobre una generación base y comparar la deriva fuera de dominio (reducciones de 4,72× a 6,21× respecto al control), lo que sirve para validar técnicas de abstención como Flow-KL.
- Generación de caras sintéticas para investigación no comercial: con 256×256 y latentes FFHQ, encaja en estudios de privacidad, aumento de datos o análisis de sesgo, siempre respetando la licencia CC BY-NC-SA 4.0.
- Validación de arquitecturas híbridas de atención: el esquema `Golden_HybridChordal` (alternancia chordal/softmax) y el RoPE `GoldenIrrational` son candidatos a evaluar frente a atención softmax estándar en tareas de difusión.
- Pruebas de muestreo y schedulers: el checkpoint está pensado para un muestreador Midpoint de 25 pasos con `CFG=3.0`, por lo que sirve como banco de pruebas para comparar pasos, CFG y calidad percibida.
- Prototipado de pipelines `transformers` con código remoto: el script `example_inference.py` carga el modelo con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodifica PNG vía `AutoencoderKLFlux2`, útil como plantilla de integración.
- Estudio de condicionamiento simbólico: al usar un LoRA simbólico sobre Qwen3.5-0.8B con `cond_dim=1024`, el modelo permite analizar cómo representaciones simbólicas guían la generación visual.

## Benchmarks y rendimiento

La model card publica las métricas principales como no disponibles (`N/A`):

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE ↓ | N/A |
| FID (`CFG=1.0` / `CFG=3.0`) ↓ | N/A / N/A |
| KID (`CFG=3.0`) ↓ | N/A |
| CLIP Score (`CFG=1.0` / `CFG=3.0`) ↑ | N/A / N/A |
| Caption Grounding (`own - shuffled`, `CFG=3.0`) ↑ | N/A |
| Training Steps / Wall Time | N/A / N/A |

Sí se publican métricas internas de composición de especialistas (tronco congelado, `pHEMA g=8`, muestreador Midpoint de 25 pasos):

| Especialista | Zero-Birth / Toggle-Off | `v_MSE` en dominio ↓ | Deriva fuera de dominio ↓ |
|---|---:|---:|---:|
| `glasses` | `0.0` / `0.0` | `0.84913` → `0.84952` | `0.000448` (reducción 4,72×) |
| `hat` | `0.0` / `0.0` | `0.83767` → `0.841` | `0.001295` (reducción 6,21×) |
| `beard` | `0.0` / `0.0` | `0.84095` → `0.8428` | `0.001052` (reducción 6,13×) |
| `smile` | `0.0` / `0.0` | `0.84486` → `0.84488` | `7.8e-05` (reducción 2,97×) |

No se han publicado resultados de benchmarks estándar (FID, KID, CLIP) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 142,7 M de parámetros en el tronco, más el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-0.8B, el tamaño del repositorio es de 0,6 GB, lo que sugiere un consumo moderado, pero no se han publicado cifras medidas.
- GPU recomendadas: no disponibles. No hay datos de latencia ni throughput publicados.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos (0,6 GB) es compatible con GPU de consumo, pero el VAE y el codificador añaden memoria no cuantificada.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para la decodificación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist` | 142.706.208 (tronco) | No disponible | FID/KID/CLIP: N/A; métricas internas de especialistas sí | CC BY-NC-SA 4.0 (pesos) | Hugging Face, 59 descargas |
| `AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `black-forest-labs/FLUX.2-klein-4B` (solo VAE usado aquí) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (solo codificador usado aquí) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos de difusión de caras 256×256 en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de métricas estándar: FID, KID, CLIP Score, caption grounding y MSE de validación figuran como `N/A`; no hay evidencia cuantitativa de calidad de generación frente a baselines.
- Sesgos de datos: entrenado con latentes derivados de FFHQ (Flickr-Faces-HQ), por lo que hereda los sesgos demográficos y de iluminación del conjunto original.
- Licencia no comercial: los pesos están bajo CC BY-NC-SA 4.0 por la licencia de FFHQ; el uso comercial está restringido y cualquier obra derivada debe compartirse con la misma licencia.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar los archivos `*.py` (licenciados Apache 2.0) antes de desplegar.
- Ámbito muy acotado: resolución fija de 256×256, dominio de caras FFHQ y cuatro atributos discretos; no es un modelo general de texto-imagen.
- Comparación de especialistas no equivalente: el brazo de control sin abstención (`lambda_abs=0`) se entrenó 600 pasos frente a 1.200 de los especialistas publicados, con semilla distinta; las cifras de reducción de deriva deben interpretarse con esa cautela.
- Idiomas no especificados: la model card no declara idiomas soportados para el condicionamiento textual.
- Sin soporte documentado de cuantización, tool calling, agentes ni otras modalidades.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir atributos no solicitados; la abstención Flow-KL reduce pero no elimina la deriva fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist
- Repositorio de la biblioteca: https://github.com/AbstractEyes/geofractal
- Modelo base (v1.2): https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2
- Codificador Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA simbólico de imágenes: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- VAE de FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset de latentes: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` (en el repositorio de Hugging Face)
- Script de entrenamiento: `scripts/train_c004_multi_specialist_ffhq.py` (fijado a `geofractal@74d69e1`)
