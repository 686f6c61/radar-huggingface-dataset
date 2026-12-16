# gonchar51/famapp-qwen3.5-0.8b-mobile-turbo-gguf

## Resumen

famapp-qwen3.5-0.8b-mobile-turbo-gguf es un modelo de lenguaje de 0,8 mil millones de parámetros derivado de Qwen3.5 y publicado por el usuario gonchar51 en Hugging Face. Está entrenado y cuantizado específicamente para su despliegue en móviles Android (Redmi Note 14 Pro 5G con Chrome WebGPU y WASM), con el objetivo de ejecutar un asistente conversacional con herramientas integradas en un entorno de recursos muy limitados.

El modelo aplica varias técnicas de compresión y especialización: prompt baking de 21 herramientas y 12 reglas en los pesos (reduciendo el prefill de unos 3.298 tokens a unos 200), poda de vocabulario sin pérdida (de 248.320 a entre 55.000 y 68.000 tokens, orientada a español, inglés, emojis y XML/JSON), LoRA híbrido completo en las 24 capas, QAT INT4 y cuantización mixta con llama-imatrix. El resultado son archivos GGUF de entre 400 y 451 MB, aptos para inferencia en dispositivo.

Su relevancia radica en que demuestra un pipeline completo de especialización y cuantización agresiva para llevar un LLM conversacional con soporte de herramientas a hardware de consumo móvil, con métricas propias publicadas sobre 160 casos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Attention + Gated DeltaNet + FFN (24 capas) |
| Parametros totales | 662.614.336 (~0,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-Q4_0, UD-IQ4_XS, Q4_K_M, UD-IQ3_M (cuantización mixta con llama-imatrix) |
| Idiomas soportados | Español e inglés (según poda de vocabulario; no confirmado oficialmente) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y aplica un ajuste híbrido completo (Full Hybrid LoRA en 24/24 capas, cubriendo Attention, Gated DeltaNet y FFN). Según la model card, el entrenamiento combina DFT (ICLR 2026), QAT INT4 con ParetoQ y GSPO (Qwen 2025). La poda de vocabulario sin pérdida sigue el enfoque VOCABTRIM (COLING 2025), reduciendo el vocabulario de 248.320 a aproximadamente 55.000-68.000 tokens centrados en español, inglés, emojis y estructuras XML/JSON.

La innovación principal es el prompt baking (Bhargava et al. 2024): 21 herramientas y 12 reglas se hornean directamente en los pesos, lo que reduce el prefill de unos 3.298 tokens a unos 200 (aproximadamente 16 veces menos). La cuantización final emplea Unsloth Dynamic 2.0 con precisión mixta (`ssm_out=q8_0`, `token_embd/output/attn_v=q6_k`) y calibración con llama-imatrix. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Soporte de tool calling / function calling con 21 herramientas horneadas en los pesos.
- Cumplimiento de 12 reglas de comportamiento integradas durante el entrenamiento.
- Razonamiento multi-turno orientado a aplicaciones de asistente personal.
- Salida estructurada en XML/JSON (según la poda de vocabulario orientada a estos formatos).
- Capacidad de ejecución en navegador mediante WebGPU y WASM.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente personal en móvil Android: el modelo está diseñado para ejecutarse en el navegador (Chrome WebGPU/WASM) con un archivo GGUF de ~441 MB, gestionando conversaciones con llamadas a herramientas locales sin conexión a la nube.
- Automatización de tareas del teléfono mediante tool calling: las 21 herramientas horneadas permiten invocar funciones concretas (calendario, recordatorios, etc.) con un prefill de solo ~200 tokens, reduciendo la latencia en dispositivo.
- Chat de atención al cliente en español: la poda de vocabulario prioriza español e inglés, lo que favorece respuestas en castellano con menor huella de memoria.
- Generación de salidas estructuradas XML/JSON: útil para integrar el modelo en pipelines que requieren respuestas parseables, aprovechando que el vocabulario se podó conservando estos formatos.
- Prototipado de agentes en entornos con recursos limitados: permite validar flujos de agentes con reglas fijas (12 reglas horneadas) en portátiles o dispositivos sin GPU dedicada.
- Evaluación de técnicas de compresión: el modelo sirve como referencia reproducible de prompt baking, poda de vocabulario y QAT INT4 para investigadores que estudian despliegue en el borde.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (160 casos de evaluación):

| Receta | Tamaño (MB) | Global % | Tool % | Privacidad % | Vel GPU (tok/s) |
|---|---|---|---|---|---|
| UD-Q4_0 | 441,0 | 82,5 | 90,0 | 98,8 | 268,4 |
| UD-IQ4_XS | 449,4 | 82,5 | 90,6 | 98,8 | 253,7 |
| Q4_K_M | 451,0 | 80,6 | 90,6 | 98,8 | 260,8 |
| UD-IQ3_M | 400,4 | 78,8 | 88,8 | 98,8 | 257,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La receta recomendada por el autor para móvil es UD-Q4_0.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 y 0,5 GB para los GGUF de 400-451 MB, más overhead de contexto.
- GPU recomendadas: no se especifican; el objetivo declarado es ejecución en móvil Android (Redmi Note 14 Pro 5G) vía Chrome WebGPU/WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y entornos WebGPU/WASM; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: el autor reporta 253-268 tok/s en GPU para las distintas recetas; no se publican cifras para móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| famapp-qwen3.5-0.8b-mobile-turbo-gguf | 0,66 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32.768 | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24 B | 131.072 | Llama 3.2 Community | Hugging Face |

La comparativa se basa en características generales de la categoría; no hay datos de rendimiento comparativo publicados para este modelo frente a las alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Modelo con 0 descargas y 0 likes: sin validación externa ni comunidad que reporte comportamiento en producción.
- La poda de vocabulario a 55.000-68.000 tokens puede degradar el rendimiento en idiomas distintos del español y el inglés.
- El prompt baking fija 21 herramientas y 12 reglas en los pesos: modificar el conjunto de herramientas requeriría reentrenamiento.
- Riesgo de alucinación inherente a un modelo de 0,66 B parámetros; los benchmarks propios (82,5 % global) no equivalen a evaluaciones estándar independientes.
- Longitud de contexto no documentada: no apto para tareas que requieran ventanas largas sin verificación previa.
- Las cifras de rendimiento proceden únicamente del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/gonchar51/famapp-qwen3.5-0.8b-mobile-turbo-gguf
- No se han encontrado otros enlaces relevantes (papers, blogs o repos) en la búsqueda web; los resultados devueltos corresponden a SoundCloud y no guardan relación con el modelo.
