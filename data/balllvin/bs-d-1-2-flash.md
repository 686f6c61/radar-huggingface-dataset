# balllvin/BS-D-1.2-Flash

## Resumen
BS-D-1.2-Flash es un modelo de decisión multimodal de 4B parámetros desarrollado por el usuario balllvin, diseñado como process reward model (PRM) y verificador calibrado. Se construye mediante fine-tuning sobre BS-D-1.0-Flash, que a su vez deriva de perplexity-ai/pplx-decider-flash-v1.3 y Qwen/Qwen3.5-4B (Apache-2.0). Su propósito es evaluar y puntuar salidas de modelos de lenguaje o de agentes en lugar de generarlas.

El modelo evita la generación autoregresiva de texto: ejecuta una única pasada forward con atención no causal y capas de linear attention causal, y extrae probabilidades calibradas directamente de una cabeza de lectura BF16 de 255 filas (readout.safetensors), con una latencia aproximada de 37 ms por rollout en CUDA. Soporta cuatro tipos de consulta sobre un mismo contexto: probabilidades binarias (noul), elección multiclase (choice), escalas de rúbrica ordenadas (score) y extracción de spans por offset de caracteres (locate).

Es relevante porque ofrece una alternativa calibrada (ECE de 0.0251) a los LLM-as-a-judge tradicionales, con consistencia de intercambio del 96.45% y solo 17 errores sobreconfiados (p > 0.9) en 2.017 etiquetas, lo que permite a sistemas downstream aplicar umbrales de confianza directamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención no causal completa y capas de linear attention causal; cabeza de lectura BF16 de 255 filas |
| Parámetros totales | 4B (según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
El modelo se basa en un backbone Qwen3.5-4B con un encoder de visión de 297 tensores que permanecen bit-idénticos al checkpoint base. Incorpora una LoRA de rango 16 fusionada en el backbone de lenguaje (248 tensores LM actualizados) y una cabeza de lectura BF16 (readout.safetensors) con cotas de esfera activa más ajustadas (w[2:7]). La inferencia se realiza en una sola pasada forward sin decodificación autoregresiva, combinando capas de atención completa no causal con capas de linear attention causal.

El entrenamiento de la versión 1.2 utiliza un corpus multidominio ampliado de 14.143 registros (2.007 de validación) y un pipeline de calibración v2 (calibration.json) que excluye dominios saturados al ajustar temperaturas fuera de distribución. Las temperaturas guardadas por tipo son noul: 1.7719, score: 1.3542 y choice: 1.7500, además de temperaturas opcionales por dominio. El modelo incorpora código personalizado (pplx_decider runtime) para la ejecución de la decisión.

## Capacidades
- Evaluación y puntuación calibrada de salidas de texto e imagen mediante una sola pasada forward.
- Cuatro tipos de consulta combinables sobre un contexto compartido: noul (probabilidad binaria), choice (multiclase), score (escala de rúbrica ordenada) y locate (extracción de spans por offset de caracteres).
- Modo isolated para empaquetar múltiples preguntas sobre un mismo estado y procesar el contexto una sola vez.
- Salida de logits crudos mediante decider.logits() para estimación de ventajas en RL o ranking de candidatos.
- Evaluación multimodal con imágenes adjuntas (vision-judge): crítica visual de defectos o de interfaz.
- Juicio de preferencia pairwise A/B con consistencia de intercambio del 96.45%.
- Modelado de recompensa de proceso (PRM) a nivel de turno en trayectorias de agentes.
- No es un modelo generativo: no produce texto libre ni razonamiento en cadena.

## Casos de uso
- Modelado de recompensa de proceso en RL de agentes: puntuar cada turno de un agente para distinguir progreso real frente a bucles o pensamiento desperdiciado, con latencia de ~37 ms por rollout que permite integrarlo en bucles de entrenamiento.
- Calificación de benchmarks basada en rúbricas: usar el tipo score para aplicar escalas ordenadas sobre respuestas generadas, aprovechando la calibración (ECE 0.0251) para fijar umbrales de aceptación.
- Juicio de preferencia A/B en pipelines de evaluación: ejecutar pares (A, B) y (B, A) y promediar probabilidades para eliminar sesgo de orden, con consistencia de intercambio del 96.45%.
- Enrutamiento y clasificación de intención de usuario: el tipo choice permite clasificar consultas en un conjunto de categorías (75.18% de precisión en intentbench_cpio) para dirigir peticiones a distintos servicios.
- Verificación de código en pipelines de CI/CD: el suite swe_turn_prm alcanza 96.11% de precisión, adecuado para validar turnos de agentes de programación antes de fusionar cambios.
- Detección de texto generado por IA: el suite human_voice_tweet logra 90.28% de precisión para distinguir escritura humana de artificial en contenido corto.
- Crítica visual de interfaz o detección de defectos: con imágenes adjuntas, el modelo actúa como vision-judge para señalar problemas visuales o de UI sin generar texto explicativo.
- Extracción de fragmentos relevantes: el tipo locate devuelve spans por offset de caracteres, útil para resaltar la parte de un documento que justifica una decisión.

## Benchmarks y rendimiento

Benchmark emparejado entre versiones (n = 2.017 etiquetas):

| Modelo | Accuracy | Macro F1 | Brier | NLL | ECE | Errores sobreconfiados (p > 0.9) | Consistencia de intercambio | Accuracy consistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BS-D-1.0-Flash | 65.34% | 0.6499 | 0.4948 | 0.8673 | 0.1581 | 148 | 53.27% | 46.36% |
| BS-D-1.1-Flash | 79.77% | 0.8470 | 0.2962 | 0.5148 | 0.0534 | 53 | 95.89% | 82.43% |
| BS-D-1.2-Flash | 82.10% | 0.8573 | 0.2576 | 0.4376 | 0.0251 | 17 | 96.45% | 85.61% |

Desglose por suite (accuracy / Brier):

| Suite | Etiquetas | 1.0 | 1.1 | 1.2 | Consistencia 1.0 -> 1.1 -> 1.2 |
|---|---:|---:|---:|---:|---:|
| sealed_external_bsd | 1.300 | 61.46% / 0.5421 | 76.08% / 0.3487 | 79.08% / 0.2952 | 42.0% -> 94.3% -> 98.3% |
| val_bsd_1_1 | 455 | 69.67% / 0.4368 | 88.13% / 0.1748 | 90.99% / 0.1485 | 67.1% -> 97.9% -> 97.9% |
| x_sentiment_gold_72 | 216 | 81.02% / 0.3086 | 82.87% / 0.2656 | 82.41% / 0.2461 | 84.7% -> 100.0% -> 98.6% |
| arete_heldout_swap | 46 | 58.70% / 0.6084 | 86.96% / 0.1594 | 78.26% / 0.3287 | 17.4% -> 91.3% -> 56.5% |

Dominios sellados Wave 3 (n = 2.314 etiquetas) y visión Argus (n = 160):

| Suite / Dominio | Etiquetas | 1.1 Acc / Brier | 1.2 Acc / Brier | Consistencia 1.1 -> 1.2 |
|---|---:|---:|---:|---:|
| swe_turn_prm (PRM de código por turno) | 360 | 92.50% / 0.1208 | 96.11% / 0.0672 | 99.3% -> 99.3% |
| human_voice_tweet (humano vs IA) | 1.265 | 87.27% / 0.1902 | 90.28% / 0.1447 | 97.0% -> 97.4% |
| intentbench_cpio (intención de usuario) | 427 | 68.52% / 0.4295 | 75.18% / 0.3691 | 89.9% -> 96.6% |

La información disponible se corta en el dominio threejs_craft_ju, cuyos datos no están completos.

## Requisitos de hardware
- Tamaño del repositorio: 9,6 GB, que incluye pesos en BF16 y el runtime.
- VRAM estimada para inferencia en BF16: aproximadamente 8-10 GB para un modelo de 4B parámetros más la cabeza de lectura y el encoder de visión; no se especifica oficialmente.
- Latencia: ~37 ms por rollout en CUDA según la model card.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100).
- Opciones de despliegue: runtime propio pplx_decider incluido con el checkpoint; requiere código personalizado (custom-code). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-D-1.2-Flash | 4B | no disponible | Decisor multimodal calibrado, PRM y verificador | Apache-2.0 | Hugging Face |
| BS-D-1.1-Flash | 4B (misma base) | no disponible | Versión anterior de la serie | Apache-2.0 | Hugging Face |
| BS-D-1.0-Flash | 4B (misma base) | no disponible | Versión base de la serie | Apache-2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | LLM generativo base | Apache-2.0 | Hugging Face |

BS-D-1.2-Flash supera a BS-D-1.1-Flash en accuracy (82.10% frente a 79.77%) y calibración (ECE 0.0251 frente a 0.0534), aunque retrocede en la suite arete_heldout_swap (78.26% frente a 86.96%). Frente a un LLM generativo como Qwen3.5-4B, la diferencia clave es el enfoque: BS-D no genera texto y ofrece probabilidades calibradas en una pasada, mientras que un LLM-as-a-judge requiere decodificación autoregresiva. No se dispone de comparativas publicadas con otros PRM o verificadores externos.

## Limitaciones y advertencias
- No es un modelo generativo: no puede producir texto, razonamiento en cadena ni explicaciones; solo devuelve probabilidades, puntuaciones o spans.
- Retroceso en la suite arete_heldout_swap (78.26% frente a 86.96% de la versión 1.1) en el slice de neutralidad de 46 etiquetas.
- La información de la model card está truncada en el dominio threejs_craft_ju, por lo que faltan resultados de esa evaluación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea; la calibración reduce los errores sobreconfiados (17 en 2.017 etiquetas) sin eliminarlos.
- Requiere código personalizado (custom-code) y el runtime pplx_decider; no es compatible directamente con servidores de inferencia estándar sin adaptación.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible; no se puede evaluar el límite para contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base deriva de Qwen3.5-4B y pplx-decider-flash-v1.3, cuyas condiciones deben respetarse.
- El recuento de parámetros no está verificado y el tamaño del repo (9,6 GB) no debe usarse para inferir VRAM sin comprobación.

## Enlaces
- Hugging Face: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Modelo base: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Versión anterior: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Modelo origen citado: perplexity-ai/pplx-decider-flash-v1.3 (sin URL directa en la información disponible)
- Modelo origen citado: Qwen/Qwen3.5-4B (sin URL directa en la información disponible)
