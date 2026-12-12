# AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist

## Resumen

`unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist` es un checkpoint de investigacion de difusion geometrica para generacion de imagenes reales de caras a 256×256, desarrollado por AbstractPhil (AbstractEyes) dentro de la libreria `geofractal`. Se trata de un `UnifiedFlowDiT` de 12 capas con dimension oculta 512 y 142.706.208 parametros totales, entrenado sobre latentes derivados del dataset FFHQ y empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

El modelo combina tres piezas: un VAE de FLUX.2-klein-4B que produce latentes de 32×32×32 con parches 2×2 (256 tokens de 128 dimensiones), un text encoder basado en Qwen3.5-0.8B con un LoRA especifico (`qwen3.5-0.8b-think-symbolic-image`) que proyecta a `cond_dim=1024`, y un trunk DiT con atencion hibrida `Golden_HybridChordal` (alternando atencion chordal y softmax) mas RoPE axial 2D `GoldenIrrational` y cross-attention rotatoria `FIND` en las capas impares.

Su relevancia reside en la composicion multi-especialista sobre un trunk congelado: cuatro especialistas (`glasses`, `hat`, `beard`, `smile`) con inicializacion zero-born y abstencion por divergencia KL de flujo, capaces de activarse o desactivarse sin degradar el rendimiento en dominio. Es un artefacto de investigacion, no un modelo de produccion: las metricas estandar (FID, KID, CLIP Score) figuran como no disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (DiT con rectified flow), atencion hibrida `Golden_HybridChordal` (chordal + softmax alternadas), RoPE axial 2D `GoldenIrrational`, cross-attention rotatoria `FIND` |
| Parametros totales | 142.706.208 (142.706.192 en el trunk segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento a traves de text encoder Qwen3.5-0.8B con `cond_dim=1024`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, GEMMs en bf16 con logits de atencion en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y codigo `AutoModel`); datos FFHQ con CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El trunk es un transformer de difusion (DiT) de 12 capas con `d=512` y 8 cabezas, entrenado con formulacion de rectified flow sobre latentes del VAE de FLUX.2-klein-4B. La innovacion arquitectonica principal es la atencion hibrida `Golden_HybridChordal`, que alterna capas de atencion chordal con capas de softmax estandar, combinada con un esquema de RoPE axial 2D basado en la razon aurea (`GoldenIrrational`). Las capas `[1, 3, 5, 7, 9, 11]` incorporan cross-attention rotatoria `FIND` (Unit-Carrier Rotary) para inyectar la condicion textual de 1024 dimensiones procedente del text encoder.

El entrenamiento utiliza AdamW con decaimiento de peso escalado por tipo de parametro (`wd=0.1` para transporte y readout, `wd=0.0` para normas, sesgos y puertas), EMA parcial `pHEMA` con `g=8`, y GEMMs en bf16 con logits de atencion forzados a fp32. El dataset son latentes reparados de FFHQ a 256×256 (`AbstractPhil/ffhq_flux_latents_repaired`). La model card no especifica numero de tokens de entrenamiento, pasos totales ni tiempo de pared (figuran como `N/A`). Los especialistas se entrenan con inicializacion zero-born sobre el trunk congelado y un mecanismo de abstencion por KL de flujo que limita la deriva fuera de dominio.

## Capacidades

- Generacion de imagenes de caras realistas a 256×256 RGB condicionadas por texto, mediante muestreo Midpoint de 25 pasos con `CFG=3.0`.
- Composicion multi-especialista: activacion independiente de cuatro atributos faciales (`glasses`, `hat`, `beard`, `smile`) sobre un unico trunk congelado.
- Abstencion fuera de dominio: los especialistas reducen la deriva entre 2,97× y 6,21× gracias al mecanismo de KL de flujo.
- Codificacion y decodificacion de latentes mediante `AutoencoderKLFlux2` (VAE de FLUX.2-klein-4B).
- Condicionamiento textual mediante Qwen3.5-0.8B con LoRA `think-symbolic-image`.
- Integracion nativa con `transformers` via `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- No dispone de tool calling, capacidades de agente, vision de entrada, audio ni modos de razonamiento explicito.

## Casos de uso

- Investigacion en difusion geometrica: reproducir el pipeline `geofractal` para estudiar atencion chordal frente a softmax en DiTs pequenos, usando el checkpoint como referencia ejecutable.
- Experimentacion con composicion de especialistas: evaluar como se comportan modulos zero-born sobre un trunk congelado midiendo `v_MSE` en dominio y deriva fuera de dominio con los valores publicados.
- Generacion controlada de retratos sinteticos para datasets de investigacion: producir caras 256×256 con atributos concretos (gafas, sombrero, barba, sonrisa) activando el especialista correspondiente.
- Estudio de abstencion condicional: analizar el mecanismo de KL de flujo como patron para evitar que especialistas interfieran cuando la condicion esta fuera de su distribucion.
- Benchmarking de VAE de FLUX.2: usar el modelo como cliente del `AutoencoderKLFlux2` para medir calidad de reconstruccion de latentes 32×32×32 en tareas de caras.
- Prototipado de pipelines text-to-image ligeros: el tamano de 142M parametros y el repo de 0,6 GB permiten iterar en una sola GPU consumer para pruebas de concepto.
- Docencia y divulgacion: ejemplo compacto y autocontenido de DiT con rectified flow, RoPE axial y cross-attention rotatoria para explicar arquitecturas de difusion modernas.

## Benchmarks y rendimiento

La model card declara explicitamente como no disponibles las metricas estandar de evaluacion (FID, KID, CLIP Score, caption grounding, velocity MSE en validacion y pasos de entrenamiento). Solo se publican metricas internas de composicion multi-especialista:

| Especialista | Zero-birth / toggle-off | `v_MSE` en dominio | Deriva fuera de dominio |
|---|---:|---:|---:|
| `glasses` | 0.0 / 0.0 | 0.84913 → 0.84952 | 0.000448 (reduccion 4,72×) |
| `hat` | 0.0 / 0.0 | 0.83767 → 0.841 | 0.001295 (reduccion 6,21×) |
| `beard` | 0.0 / 0.0 | 0.84095 → 0.8428 | 0.001052 (reduccion 6,13×) |
| `smile` | 0.0 / 0.0 | 0.84486 → 0.84488 | 7.8e-05 (reduccion 2,97×) |

No se han publicado resultados de benchmarks estandar (FID, KID, CLIP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 142,7M parametros en bf16 el peso del trunk ronda los 285 MB, a los que se suman el VAE de FLUX.2-klein-4B y el text encoder Qwen3.5-0.8B con su LoRA.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para alojar trunk, VAE y text encoder simultaneamente; A100 o H100 no son necesarias por tamano, aunque aceleran el muestreo de 25 pasos.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se carguen los componentes auxiliares en bf16 o fp16.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True` (ruta oficial documentada); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y por tratarse de un DiT de difusion no son aplicables los runners de LLM.
- Latencia y throughput: no disponibles. El muestreo documentado es de 25 pasos Midpoint con `CFG=3.0`, lo que implica dos pasadas por paso (condicional y no condicional) salvo que se aplique otra estrategia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist` | 142,7M | 256×256, latentes 32×32×32 | DiT rectified flow + especialistas zero-born | Apache 2.0 (datos FFHQ no comerciales) | Hugging Face, 0 descargas |
| `AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2` (modelo base) | no disponible | 256×256 | DiT rectified flow sin composicion multi-especialista | Apache 2.0 | Hugging Face |
| FLUX.2-klein-4B (proveedor del VAE) | ~4B (aproximado, no confirmado) | no disponible | Modelo text-to-image completo | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (proveedor del text encoder) | ~0,8B | no disponible | LLM usado como encoder de texto | Apache 2.0 | Hugging Face |

La comparacion directa con otros DiT de caras 256×256 no esta disponible en la informacion proporcionada. El modelo es sustancialmente mas pequeno que los text-to-image de referencia actuales, lo que limita su uso fuera del nicho de caras FFHQ.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo etiqueta explicitamente como "research checkpoint"; no hay garantias de calidad ni metricas FID/KID/CLIP publicadas.
- Dominio restringido: entrenado exclusivamente sobre latentes de FFHQ a 256×256, por lo que no generaliza a otras resoluciones, dominios visuales ni estilos.
- Datos de entrenamiento no comerciales: FFHQ esta bajo CC BY-NC-SA 4.0 y licencias individuales de Flickr; el uso comercial de los pesos derivados requiere revision legal aunque la licencia del modelo sea Apache 2.0.
- Riesgo de sesgo: FFHQ tiene una distribucion demografica conocida y limitada; el modelo heredara y potencialmente amplificara esos sesgos en rostros generados.
- Alucinacion visual: sin metricas de grounding publicadas, no es posible cuantificar la fidelidad al prompt; la composicion multi-especialista solo cubre cuatro atributos discretos.
- Idiomas: no se declaran idiomas soportados; el condicionamiento depende del text encoder Qwen3.5-0.8B con LoRA, cuyo comportamiento multilingue no esta documentado en esta ficha.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado en entornos de produccion.
- Sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o correccion de errores.
- Fechas del repositorio (creado y actualizado en diciembre de 2026) y referencias a Qwen3.5 y FLUX.2 no verificables de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-multi-specialist
- Repositorio fuente `geofractal`: https://github.com/AbstractEyes/geofractal
- Modelo base (v1.2): https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2
- Text encoder base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- VAE de FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset de latentes: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Script de inferencia: `example_inference.py` incluido en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
