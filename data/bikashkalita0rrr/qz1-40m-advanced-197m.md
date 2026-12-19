# bikashkalita0rrr/QZ1-40M-Advanced-197M

## Resumen

QZ1-40M-Advanced-197M es un modelo de lenguaje causal de ~53 millones de parámetros desarrollado por Bikash Kalita, publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es que no es un Transformer: se trata de una arquitectura *attention-free* en la que el mezclado de secuencias se realiza mediante memorias especializadas (memoria delta de banco disperso, memoria multi-polo con ley de potencias y memoria episódica tipo Hopfield), en lugar de atención clásica.

El modelo está entrenado solo parcialmente: el checkpoint publicado corresponde a 197 millones de tokens vistos (~3,7 tokens por parámetro), lo que el propio autor estima como aproximadamente el 19 % de la guía Chinchilla (~1,06B tokens para 53M de parámetros). El entrenamiento se detuvo por falta de recursos (solo sesiones gratuitas de GPU en Kaggle, 2× Tesla T4), no por haber finalizado.

Su relevancia es fundamentalmente investigadora: ofrece un punto de diseño alternativo al Transformer con código, pesos, tokenizador y registros de entrenamiento completamente abiertos, pensado para que personas sin gran capacidad de cómputo puedan inspeccionarlo, ejecutarlo y continuar su entrenamiento. No es un modelo apto para producción ni para tareas de calidad conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-Transformer, attention-free (`QZ1-Brain-Memory-40M-Advanced-v2`); backbone `QMiniLDLForCausalLM` con memorias sparse-bank delta, power-law multi-pole, Hopfield cache, planificador bidireccional means-ends, monitor de conflicto ACC y replay SWR hipocampal |
| Parámetros totales | 52.960.173 (~53M); submódulo "Brain" original de 39.989.240 parámetros más adaptadores entrenables de memoria/planificación |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens durante entrenamiento |
| Tipos de cuantización | No disponible (solo checkpoint fp16 publicado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (fp16, ~106 MB); sin GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura, denominada `QZ1-Brain-Memory-40M-Advanced-v2`, prescinde por completo de la atención Transformer. El mezclado de secuencias se delega en varios módulos de memoria: `SparseBankDeltaMemory` (memoria delta de banco disperso), `PowerLawMultiPoleMemory` (memoria multi-polo con ley de potencias y múltiples escalas temporales), una caché de Hopfield como memoria episódica, un planificador bidireccional means-ends, un monitor de conflicto ACC, replay SWR hipocampal y un codificador causal de byte-patch. El backbone es `QMiniLDLForCausalLM`, con estados de memoria rápida explícitamente propiedad del llamador: el módulo no almacena memoria de usuario o sesión internamente. El tokenizador es BPE con vocabulario de 8.192 tokens y 8 tokens especiales.

El entrenamiento se realizó en notebooks de Kaggle con 2× Tesla T4 en fp16 (motor `v17-puregpu-fp16-2xgpu`). El checkpoint publicado corresponde a 197.019.648 tokens (4.125 pasos globales, 92.160 tokens/paso); la ejecución completa llegó a 270.010.368 tokens (4.917 pasos en dos sesiones), pero ese checkpoint posterior no se publica. La pérdida de entrenamiento (EMA) bajó de 5,23 en el paso 400 a un mejor valor de 1,82 y 1,94 al final; en validación, la pérdida temprana fue 3,89 (perplejidad 48,7) y en el checkpoint publicado `iq_val` fue 2,54 y `story_val` 2,33. La precisión temprana de validación (next-token, vocabulario 8.192) rondó el 32-33 %. Las compuertas finales fueron sparse gate 0,337 y power-law gate 0,212, sin picos de pérdida omitidos (`spikes_skipped: 0`). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, con contexto muy corto (384 tokens).
- Modelado de lenguaje a nivel de token con vocabulario BPE de 8.192 entradas.
- Mezclado de secuencias sin atención mediante memorias de múltiples escalas temporales.
- Memoria episódica (Hopfield cache) y planificación means-ends integradas en la arquitectura.
- Estado de memoria rápida explícito y controlado por el llamador (sin memoria de sesión interna).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al Transformer: el modelo sirve como banco de pruebas reproducible para comparar diseños attention-free frente a Transformers pequeños, con código fuente y registros de entrenamiento completos.
- Estudio de memorias multi-escala: los módulos `SparseBankDeltaMemory` y `PowerLawMultiPoleMemory` permiten analizar cómo distintas escalas temporales contribuyen al modelado de dependencias sin atención.
- Continuación de entrenamiento por terceros: al estar todo abierto bajo Apache 2.0, un investigador con más cómputo puede retomar el entrenamiento desde el checkpoint de 197M tokens hacia el objetivo estimado de ~1,06B tokens.
- Docencia y aprendizaje: el tamaño reducido (~53M parámetros, checkpoint de ~106 MB) y la ausencia de dependencias de atención lo hacen manejable en entornos educativos para inspeccionar el flujo completo de un LM.
- Experimentos de memoria episódica y planificación: la caché de Hopfield y el planificador means-ends permiten probar mecanismos de recuperación y planificación en secuencias cortas.
- Evaluación de robustez de diseños no-Transformer: útil para medir perplejidad y precisión next-token en dominios sintéticos o cuentos (`iq_val`, `story_val`) como referencia de escalado.
- No es adecuado para atención al cliente, generación de código en producción ni tareas conversacionales reales dado su estado de subentrenamiento y su contexto de 384 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son métricas internas de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| Tokens vistos (checkpoint publicado) | 197.019.648 |
| Tokens por parámetro | ~3,7 |
| Porcentaje estimado de la guía Chinchilla (~1,06B) | ~19 % |
| Train loss (EMA) inicial / mejor / final | 5,23 / 1,82 / 1,94 |
| Val loss temprana (ppl) | 3,89 (48,7) |
| `iq_val` en checkpoint publicado | 2,54 |
| `story_val` en checkpoint publicado | 2,33 |
| Precisión temprana de validación (next-token) | ~32-33 % |
| Sparse gate / power-law gate | 0,337 / 0,212 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp16 ocupa ~106 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso <1 GB de VRAM efectiva con overhead).
- GPU recomendadas: cualquier GPU con soporte fp16; el autor entrenó en 2× Tesla T4. Para continuar el entrenamiento se recomienda al menos una GPU con más memoria que una T4 gratuita.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU para pruebas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un diseño no-Transformer con código propio (`src/qz1/`), el despliegue requiere ejecutar el código del repositorio en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Como referencia estructural, los Transformers pequeños de ~50M de parámetros (por ejemplo, variantes de GPT-2 small o Pythia-70M) comparten orden de magnitud de parámetros, pero no hay datos de rendimiento de QZ1-40M-Advanced-197M frente a ellos. La comparativa de parámetros, contexto, rendimiento, licencia y disponibilidad frente a alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Subentrenamiento severo: el checkpoint publicado ha visto ~197M tokens (~19 % de la guía Chinchilla para su tamaño); la calidad esperada es baja y no apta para uso real.
- Contexto muy corto: 384 tokens, insuficiente para la mayoría de aplicaciones prácticas.
- Solo inglés; sin soporte multilingüe.
- No es un Transformer: requiere código propio para inferencia y no es compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- Riesgo elevado de alucinación y de generación incoherente por el estado de entrenamiento.
- El checkpoint publicado (197M tokens) no es el último del run (270M tokens); el autor no publica el posterior.
- Los campos `best_val_loss` / `best_val_acc` de `status.json` son marcadores (999.0 / 0.0) y no deben citarse.
- Licencia Apache 2.0: permite uso comercial, copia, modificación y redistribución, pero el estado del modelo hace inviable su uso en producción.
- No se documentan sesgos específicos, pero al estar entrenado con datos no detallados y en inglés, cabe esperar sesgos propios de corpus pequeños y no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/bikashkalita0rrr/QZ1-40M-Advanced-197M
- Repositorio de código y pesos: incluido en el propio repositorio de Hugging Face (`src/qz1/`, `weights/qz1_40m_swa_fp16.pt`, `tokenizer.json`, `metrics_history.jsonl`, `status.json`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
