# AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1

## Resumen

`AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1` es un checkpoint de investigación de generación de imágenes texto-a-imagen desarrollado por AbstractPhil (AbstractEyes) dentro de la biblioteca geométrica de difusión `geofractal`. Se trata de un modelo DiT (Diffusion Transformer) denominado `UnifiedFlowDiT` que combina un trunk de 16 capas con atención híbrida `Golden_HybridChordal`, un VAE de FLUX.2 y un codificador de texto basado en Qwen3.5-2B con un LoRA específico. El modelo está empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

El modelo resuelve el problema de la generación condicionada por documento de escena en un espacio latente de 32×64×64 con parches 2×2 que producen 1024 tokens de dimensión 128, orientado a salidas RGB de 512×512. Su relevancia actual radica en que explora técnicas poco convencionales de atención (RoPE axial 2D con irracionales áureos, atención alternante chordal/softmax y cross-attention rotatoria FIND) junto con entrenamiento sobre datos sintéticos geométricos procedentes de layouts multiobjeto generados de forma procedural.

El checkpoint tiene 283.724.569 parámetros totales en pesos y un tamaño de repositorio de 1,1 GB. La model card no reporta métricas de evaluación numéricas: todas las celdas de FID, KID, CLIP y Paired Grounding aparecen como `N/A`, por lo que no es posible comparar su rendimiento con alternativas de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer) con atencion hibrida `Golden_HybridChordal` y cross-attention rotatoria `FIND` |
| Parametros totales | 283.724.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El trunk `UnifiedFlowDiT` tiene 16 capas con dimensión `d=768` y 12 cabezas (`h=12`). Emplea RoPE axial 2D con constantes irracionales áureas (`GoldenIrrational`) y una atención alternante entre modo chordal y softmax (`Golden_HybridChordal`). La cross-attention utiliza `Unit-Carrier Rotary FIND` en las capas `[1, 3, 5, 7, 9, 11, 13, 15]`. El VAE es el de `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`), que produce latentes de 32×64×64 con parches 2×2 que dan lugar a 1024 tokens de dimensión 128. El codificador de texto es `Qwen/Qwen3.5-2B` con un LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` y `cond_dim=2048`.

El entrenamiento utiliza un optimizador `Scoped Matrix AdamW` con `wd=0.1` para transporte y readout y `wd=0.0` para normas, sesgos y gates, junto con `pHEMA (g=8)` y GEMMs en `bf16` con precisión estricta `fp32_guard` en atención y cabezas. Los datos de entrenamiento son layouts geométricos multiobjeto generados de forma procedural bajo licencia Apache 2.0, según declara la model card. El muestreo se realiza con 25 pasos mediante un esquema Midpoint. La model card menciona etiquetas think asociadas al LoRA de condicionamiento simbólico, sin detallar su uso en inferencia.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 512×512 RGB.
- Condicionamiento por documento de escena (`VISION_ON`, `SCENE_OFF`, `SPEC_T2I` como modos de evaluación declarados en la model card).
- Expansión de prompt sin imagen (`SPEC_T2I`, Picture-Free Prompt Expansion).
- Muestreo con rectified flow en 25 pasos mediante esquema Midpoint.
- Soporte de `AutoModel` de Hugging Face con `trust_remote_code=True`.
- Decodificación a PNG mediante `AutoencoderKLFlux2`.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni multilingüismo.

## Casos de uso

- Generación de imágenes sintéticas de layouts geométricos: el modelo está entrenado sobre layouts multiobjeto procedurales, por lo que es adecuado para producir escenas geométricas controladas en investigación de difusión.
- Investigación en arquitecturas de atención: permite estudiar el efecto de la atención híbrida chordal/softmax y de la cross-attention rotatoria FIND frente a atención estándar en un DiT de 16 capas.
- Experimentación con condicionamiento por documento de escena: los modos `VISION_ON`, `SCENE_OFF` y `SPEC_T2I` permiten comparar cómo afecta la rama de escena a la generación.
- Reproducción de experimentos de rectified flow: el checkpoint está asociado a una librería pública (`AbstractEyes/geofractal`) y a un script de inferencia (`example_inference.py`), lo que facilita replicar el pipeline de 25 pasos Midpoint.
- Estudio de inicialización "Zero-Birth": la model card reporta un error máximo de 0.0 en el modo Zero-Birth/Toggle-Off, lo que permite analizar el comportamiento de ramas desactivadas.
- Base para fine-tuning en dominios sintéticos: al estar bajo Apache 2.0 y con datos de entrenamiento sintéticos, puede servir como punto de partida para ajustar generadores de escenas geométricas.

## Benchmarks y rendimiento

La model card declara una tabla de evaluación con las condiciones `VISION_ON (Lucia Scene Doc)`, `SPEC_T2I (Picture-Free Prompt Expansion)` y `SCENE_OFF (No Scene Branch)`, pero todas las métricas (FID, KID, CLIP, Paired Grounding) aparecen como `N/A`. El único valor numérico reportado es el error máximo en Zero-Birth/Toggle-Off, que es 0.0.

| Condicion | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| `VISION_ON` (Lucia Scene Doc) | N/A | N/A | N/A | N/A |
| `SPEC_T2I` (Picture-Free Prompt Expansion) | N/A | N/A | N/A | N/A |
| `SCENE_OFF` (No Scene Branch) | N/A | N/A | N/A | N/A |
| Zero-Birth / Toggle-Off Max Err | 0.0 | — | — | — |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 283,7 M de parámetros en pesos y un repositorio de 1,1 GB, la carga en `bf16` ocuparía del orden de 0,6 GB solo en pesos del trunk, a lo que habría que sumar el VAE de FLUX.2 y el codificador de texto Qwen3.5-2B con su LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del trunk sugiere que cabría en GPU de consumo, pero el VAE y el codificador de texto condicionan el requisito total.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificación mediante `AutoencoderKLFlux2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el muestreo se realiza en 25 pasos Midpoint.

## Comparativa con modelos similares

No se han publicado métricas comparativas en la información disponible, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría. A modo estructural, el modelo se apoya en componentes de modelos conocidos:

| Modelo | Parametros | Contexto | Licencia | Uso en este checkpoint |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1` | 283.724.569 | no disponible | Apache 2.0 | Modelo completo |
| `Qwen/Qwen3.5-2B` | no disponible | no disponible | Apache 2.0 | Codificador de texto |
| `black-forest-labs/FLUX.2-klein-4B` | no disponible | no disponible | Apache 2.0 | VAE (subcarpeta `vae`) |
| `AbstractPhil/qwen3.5-2b-think-symbolic-image` | no disponible | no disponible | Apache 2.0 | LoRA de condicionamiento |

## Limitaciones y advertencias

- Ausencia de métricas: FID, KID, CLIP y Paired Grounding aparecen como `N/A` en la model card, por lo que no hay evidencia cuantitativa de calidad de generación.
- Datos de entrenamiento sintéticos: el modelo se entrenó sobre layouts geométricos procedurales, lo que limita su generalización a imágenes naturales o fotorrealistas.
- Checkpoint de investigación: la model card lo describe explícitamente como "Real-image research checkpoint", sin garantías de robustez para producción.
- Requiere `trust_remote_code=True`: la carga implica ejecutar código personalizado del autor, con el riesgo de seguridad asociado.
- Idiomas no disponibles: no se documenta soporte multilingüe del condicionamiento textual.
- Restricciones de licencia: los pesos y el código `AutoModel` están bajo Apache 2.0, y los componentes upstream (FLUX.2-klein-4B y Qwen3.5-2B) también son Apache 2.0, por lo que el uso comercial está permitido siempre que se respeten las atribuciones.
- Sin datos de cuantización ni de despliegue en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-c007-core-imprint3d-v1
- Librería fuente: https://github.com/AbstractEyes/geofractal
- Modelo base de condicionamiento: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Script de inferencia: `example_inference.py` (referenciado en la model card, no se proporciona URL directa)
- Licencia: `LICENSE` (Apache 2.0, referenciado en la model card, no se proporciona URL directa)
