# geomslayer/zils-d3-mini-v33

## Resumen

`zils-d3-mini-v33` es un ajuste fino completo (fine-tune) del modelo `Qwen/Qwen3.5-4B` publicado por el usuario `geomslayer` para la subred 127 (Zils, pool `d3-mini`) de Bittensor. El modelo resultante es un "cuerpo" multimodal completo, con pesos tanto del `language_model.*` como del `visual.*` del modelo base, en precisión BF16, entrenado a partir de `zils-ai/z3-mini-weekly` (commit `1daebd56a31b`) sobre resultados históricos resueltos de `zils.current`.

La particularidad técnica del entrenamiento es que se realiza a través de un `PromptEncoder` con atención completa no causal (`noncausal_full_attention`) y una readout fijada en FP32 de 255 códigos, lo que produce un modelo de "decisiones tipadas" (typed decisions) orientado a la validación de la subred. El ajuste es conservador: la variación relativa en norma de Frobenius frente a `Qwen/Qwen3.5-4B` es de `0.02078`, muy por debajo del límite de `0.15` impuesto por el validador.

Con 4.539.265.536 parámetros y un repositorio de 9,1 GB, el modelo está pensado para participantes de la subred 127 de Bittensor que necesiten un cuerpo conforme al validador y con licencia Apache 2.0. No hay información pública sobre benchmarks, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base `Qwen/Qwen3.5-4B`; variante y dimensiones exactas no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` e incorpora tanto la torre de lenguaje (`language_model.*`) como la torre visual (`visual.*`), por lo que conserva la naturaleza multimodal del base. El ajuste se realiza desde `zils-ai/z3-mini-weekly` (commit `1daebd56a31b`) sobre resultados cronológicamente resueltos de `zils.current`, es decir, sobre decisiones ya cerradas y verificables.

El procedimiento de entrenamiento emplea un `PromptEncoder` con `noncausal_full_attention` (atención completa no causal, sin máscara de causalidad) y una readout fijada en FP32 de 255 códigos. El resultado es un modelo de "typed decisions" pensado para predecir decisiones discretas del dominio Zils. El ajuste respecto al modelo base es pequeño: la variación relativa en norma de Frobenius es `0.02078`, con un tope de `0.15`. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO.

El cuerpo tiene un SHA-256 de `fce72a49f20661131efb965f4161c5bd33f3bd51e30805ca457e688483eb0021`, y la cadena de compromiso del validador sigue el formato `zilsb2:<body_sha256>:<hf_commit_sha>:<hf_repo>`.

## Capacidades

- Generación de texto y razonamiento sobre el dominio de decisiones tipadas de la subred Zils (`d3-mini`).
- Predicción de decisiones discretas mediante una readout de 255 códigos en FP32.
- Conserva las capacidades multimodales del modelo base, al mantener la torre `visual.*` de `Qwen3.5-4B`.
- Atención completa no causal en el `PromptEncoder` para procesar contexto sin restricción causal.
- Soporte multilingüe: no disponible (no se documenta).
- Tool calling, agentes y multi-step reasoning: no documentado.
- Capacidades especiales adicionales: no disponibles.

## Casos de uso

- Participación en la subred 127 (Zils) de Bittensor: el modelo está formateado para cumplir con el validador (sha del cuerpo, cadena de compromiso, límite de cambio frente al base), por lo que puede registrarse y evaluarse directamente en el pool `d3-mini`.
- Generación de decisiones tipadas en entornos Zils: la readout FP32 de 255 códigos permite emitir decisiones discretas en el dominio `zils.current`, integrándolo en pipelines de predicción de resultados aún no resueltos.
- Investigación sobre ajuste fino conservador de modelos 4.5B: el informe de norma de Frobenius relativa (`0.02078`) permite usar el modelo como referencia de cuánto cambio de pesos admite un ajuste sin degradar el base.
- Experimentación con atención no causal en PromptEncoder: útil para estudiar cómo se comporta un modelo pequeño cuando se permite atención bidireccional en la codificación del prompt.
- Fine-tuning sobre trayectorias resueltas de un dominio específico: sirve como punto de partida reproducible (con commit del preentrenamiento y SHA-256 del cuerpo) para validar metodologías de ajuste sobre outcomes cronológicos.
- Prototipado de modelos multimodales pequeños: al conservar la torre visual, puede usarse en pruebas que requieran entrada de imágenes con un modelo de 4.5B en BF16.
- Auditoría de reproducibilidad: la cadena `zilsb2` y el SHA-256 documentado facilitan verificar la identidad del cuerpo en despliegues de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 9 GB solo para pesos (4.539.265.536 × 2 bytes), más activaciones y KV cache. Para contexto largo se requiere margen adicional.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs de 24 GB (RTX 4090, L40S) para BF16 con contexto moderado.
- Caben en GPU consumer de 12 GB solo con cuantización a 8 bits (no documentada) o mediante técnicas de descarga parcial; en 24 GB sí en BF16 con precauciones.
- Opciones de despliegue: safetensors directos con Transformers, vLLM o TGI; llama.cpp/Ollama requerirían conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geomslayer/zils-d3-mini-v33` | 4,54B | no disponible | sin benchmarks | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | ~4B | no disponible | no disponible en esta ficha | no se indica aquí | Hugging Face |
| `zils-ai/z3-mini-weekly` (preentrenamiento) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos alternativos de la misma categoría (cuerpos conformes al validador de la subred 127) con datos comparables.

## Limitaciones y advertencias

- Especialización fuerte en el dominio Zils: fuera del dominio de decisiones tipadas, el rendimiento puede ser inferior al del base `Qwen3.5-4B`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, etc.).
- No se documentan idiomas soportados ni longitud de contexto; no se debe asumir el comportamiento del base sin verificación.
- Riesgo de alucinación propio de modelos generativos de 4.5B; en decisiones tipadas conviene validar la salida frente a la readout de 255 códigos.
- El uso comercial está permitido por la licencia Apache 2.0, pero la conformidad con el validador de Bittensor implica restricciones técnicas (límite de Frobenius `0.15`) que podrían romperse con un reentrenamiento adicional.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-25: no hay evidencia comunitaria de uso ni de estabilidad en producción.
- La cadena de compromiso incluye un `<hf_commit_sha>` y `<hf_repo>` que el autor no ha detallado en la información disponible; conviene verificarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-mini-v33
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (referencia citada en la model card)
- Preentrenamiento citado: `zils-ai/z3-mini-weekly` (commit `1daebd56a31b`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
