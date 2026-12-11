# AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2` es un checkpoint de investigación para generación de imágenes reales a 256×256 píxeles, desarrollado por AbstractPhil dentro del catálogo AbstractEyes / geofractal (experimento C003, "Flagship Showdown"). Se trata de un modelo de difusión basado en transformer (DiT) con formulación de flujo rectificado (`rectified-flow`) y atención híbrida cordal/softmax, entrenado específicamente sobre el conjunto FFHQ a resolución 256×256. A pesar del sufijo "0.8b" del nombre, el tronco del modelo contiene 67.110.416 parámetros y el total del repositorio en safetensors asciende a 79.717.920 parámetros, por lo que es un modelo compacto orientado a experimentación más que a producción.

El modelo combina un VAE de FLUX.2-klein-4B (latentes de 32×32×32 con parches 2×2, lo que da 256 tokens de 128 dimensiones), un codificador de texto Qwen3.5-0.8B con un adaptador LoRA específico (`cond_dim=1024`) y un tronco `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas. Incorpora innovaciones de investigación como RoPE axial 2D con proporciones irracionales áureas, atención cruzada rotatoria `FIND` en capas alternas y un especialista "zero-born" con mecanismo de abstención KL para preservar el comportamiento del tronco congelado.

Su relevancia es fundamentalmente académica: documenta métricas medidas de validación (FID 80,3 con CFG=3.0, KID 0,00624, CLIP Score 24,643) y explora técnicas novedosas de condicionamiento y especialización modular. No está pensado como generador de propósito general, sino como banco de pruebas reproducible de arquitecturas DiT con flujo rectificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (transformer de difusión con flujo rectificado, 12 capas, d=512, h=8) |
| Parámetros totales | 79.717.920 (safetensors); tronco: 67.110.416 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por 256 tokens latentes de 128 dimensiones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` es un transformer de 12 capas con dimensión 512 y 8 cabezas de atención, que opera sobre 256 tokens latentes de 128 dimensiones producidos por el VAE de FLUX.2-klein-4B. Emplea RoPE axial 2D con proporciones irracionales áureas (`GoldenIrrational`) y alterna atención cordal y softmax (`Golden_HybridChordal`). La atención cruzada hacia el condicionamiento textual usa `Unit-Carrier Rotary FIND` en las capas 1, 3, 5, 7, 9 y 11. El condicionamiento proviene de un codificador Qwen3.5-0.8B con un LoRA (`AbstractPhil/qwen3.5-0.8b-think-symbolic-image`) que proyecta a `cond_dim=1024`.

El entrenamiento se realizó sobre FFHQ a 256×256 durante 10.000 pasos (4.151,3 s de tiempo de pared), con optimizador AdamW de matriz con alcance auditado (`wd=0.1` para transporte/readout, `wd=0.0` para normas, sesgos y compuertas), EMA `pHEMA (g=8)` y GEMMs en bf16 con logits de atención estrictamente en fp32. Sobre el tronco congelado se entrenó una etapa 2 de especialista "zero-born" para fotografías reales (gafas), con abstención KL de flujo que limita la deriva fuera de dominio: el MSE de deriva off-domain baja a 0,000164 frente a 0,002307 del control sin abstención (14,07× menor). El muestreo usa un sampler Midpoint de 25 pasos.

## Capacidades

- Generación de imágenes fotorrealistas de rostros a 256×256 píxeles, condicionada por texto.
- Condicionamiento textual mediante codificador Qwen3.5-0.8B con LoRA específico para imagen simbólica.
- Especialización modular "zero-born": el especialista arranca con error cero respecto al tronco y puede desactivarse (`scale=0`) sin alterar la salida base.
- Abstención KL de flujo para limitar la deriva fuera de dominio en el especialista.
- Muestreo con guiado libre de clasificador (CFG) configurable (evaluado a CFG=1.0 y CFG=3.0).
- Integración nativa con `transformers` mediante `AutoModel` y `trust_remote_code=True`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni visión inversa.

## Casos de uso

- Investigación en arquitecturas DiT: sirve como referencia reproducible de un transformer de difusión con flujo rectificado, atención híbrida cordal/softmax y RoPE áureo, para comparar variantes arquitectónicas en condiciones controladas.
- Estudio de especialización modular: el mecanismo "zero-born" con abstención KL permite investigar cómo añadir un especialista (por ejemplo, gafas) sobre un tronco congelado sin degradar el comportamiento general, con métricas de deriva off-domain cuantificadas.
- Generación de rostros sintéticos para aumento de datos: a 256×256 y con FID 80,3 (CFG=3.0) puede emplearse en pipelines de investigación que necesiten caras sintéticas diversas, siempre con revisión ética y legal.
- Validación de samplers y guiado: el checkpoint documenta resultados a CFG=1.0 y CFG=3.0 con sampler Midpoint de 25 pasos, útil para estudiar el efecto del guiado en FID, KID y CLIP Score.
- Reproducción de experimentos: al estar empaquetado con `AutoModel` y un script `example_inference.py`, facilita la replicación de resultados en entornos de investigación con `transformers`.
- Benchmarking de VAE y codificadores de texto: al usar el VAE de FLUX.2-klein-4B y Qwen3.5-0.8B con LoRA, permite aislar el impacto del tronco frente a estos componentes en estudios comparativos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| MSE de velocidad en validación retenida (↓) | 0,88904 |
| FID (CFG=1.0) (↓) | 84,0 |
| FID (CFG=3.0) (↓) | 80,3 |
| KID (CFG=3.0) (↓) | 0,00624 |
| CLIP Score (CFG=1.0) (↑) | 21,255 |
| CLIP Score (CFG=3.0) (↑) | 24,643 |
| Anclaje de subtítulo (`own - shuffled`, CFG=3.0) (↑) | 0,114 |
| Pasos de entrenamiento / tiempo | 10.000 / 4.151,3 s |

Etapa 2 (especialista `E10` de gafas sobre tronco congelado):

| Métrica | Con abstención KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Error máximo en nacimiento cero | 0,0 | 0,0 |
| Error máximo al desactivar (`scale=0`) | 0,0 | 0,0 |
| MSE de velocidad en dominio (tronco → especialista) (↓) | 0,85297 → 0,85277 | 0,85297 → 0,85426 |
| MSE de deriva off-domain (↓) | 0,000164 (14,07× menor) | 0,002307 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 79,7 M de parámetros en safetensors y pesos en bf16, el tronco ocupa aproximadamente 160 MB, a lo que hay que sumar el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-0.8B.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con suficiente VRAM para el VAE y el codificador debería bastar, pero no se documentan requisitos oficiales.
- Cabe en GPU consumer: previsiblemente sí, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (y por tratarse de un modelo de difusión, estas herramientas no serían aplicables directamente).
- Latencia y throughput: no disponibles; el muestreo documentado usa 25 pasos Midpoint con CFG=3.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2` | 79,7 M (tronco 67,1 M) | 256×256, 256 tokens latentes | MIT | Hugging Face, `transformers` |
| DiT (Peebles y Xie, 2022) | ~458 M (DiT-XL/2) | 256×256 / 512×512 | código de investigación | Repositorio académico |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512×512 | CreativeML OpenRAIL-M | Hugging Face, amplio ecosistema |
| FLUX.1-dev | ~12 B | 1024×1024 | no comercial | Hugging Face, ecosistema amplio |

La comparación es orientativa: el checkpoint de AbstractPhil es un experimento de investigación a pequeña escala sobre FFHQ, no un generador de propósito general, y no se han publicado comparaciones directas de rendimiento con estas alternativas en la información disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre FFHQ a 256×256, por lo que no se espera generalización a otras resoluciones, dominios visuales o estilos fuera de rostros.
- El sufijo "0.8b" del nombre no coincide con el tamaño real del tronco (67,1 M parámetros); puede inducir a error sobre la escala del modelo.
- Riesgo de alucinación visual y artefactos propios de un modelo pequeño con FID 80,3; la calidad está lejos de generadores de producción.
- No se documentan sesgos demográficos ni evaluaciones de equidad; FFHQ tiene una distribución demográfica conocida que puede heredarse.
- El especialista "zero-born" está entrenado para un atributo concreto (gafas); su uso fuera de ese dominio depende del mecanismo de abstención KL y no está validado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en entornos sensibles.
- Licencia MIT, que permite uso comercial, pero el VAE (FLUX.2-klein-4B) y el codificador de texto (Qwen3.5-0.8B) tienen sus propias licencias que deben verificarse por separado.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; se trata de un artefacto de investigación sin validación comunitaria.
- No se documentan idiomas soportados ni evaluaciones multilingües del condicionamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2
- Repositorio de código: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Ledger de investigación: `AbstractEyes/gemini-mind` (experimento C003)
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Script de inferencia: `example_inference.py` en el repositorio del modelo
