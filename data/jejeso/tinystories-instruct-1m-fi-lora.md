# jejeso/TinyStories-Instruct-1M-FI-LoRA

## Resumen

TinyStories-Instruct-1M-FI-LoRA es un adaptador LoRA en finés sobre el modelo base roneneldan/TinyStories-Instruct-1M, desarrollado por el usuario jejeso. El adaptador se ha entrenado con NumPy puro (sin PyTorch) sobre un subconjunto de 24 500 ejemplos de un conjunto de datos sintético en finés denominado jejeso/suomi-synth-instruct-250k, durante 1 epoch.

El modelo resultante es un experimento de escala muy reducida orientado a la generación de cuentos e instrucciones sencillas en finés. Su relevancia es limitada: se trata de una prueba de concepto de entrenamiento LoRA sin frameworks de deep learning y de ajuste de un modelo TinyStories (arquitectura tipo GPT-Neo de ~1M parámetros) a un idioma distinto del inglés.

El autor advierte explícitamente de que la calidad del finés es limitada y que el modelo es pequeño y experimental. El adaptador tiene como objetivo modificar las proyecciones de atención y MLP del modelo base; también existe una versión fusionada publicada como jejeso/TinyStories-Instruct-1M-FI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-Neo (modelo base TinyStories-Instruct-1M) con adaptador LoRA |
| Parámetros totales | No disponible (el modelo base se denomina 1M; el adaptador usa r=16, alpha=32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Finés (fi); modelo base entrenado originalmente en inglés |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Módulos objetivo LoRA | q_proj, k_proj, v_proj, out_proj, c_fc, c_proj |
| Hiperparámetros LoRA | r=16, alpha=32 |
| Datos de entrenamiento | 24 500 ejemplos sintéticos en finés, 1 epoch |
| Pérdida de validación | 11.5522 → 3.7831 |
| Tiempo de entrenamiento | 103,3 minutos en CPU de teléfono móvil |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base roneneldan/TinyStories-Instruct-1M, un transformer causal de tipo GPT-Neo de escala muy reducida (~1M parámetros) entrenado originalmente para generar historias cortas en inglés. El adaptador LoRA añade matrices de bajo rango (r=16, alpha=32) en las proyecciones de atención (q_proj, k_proj, v_proj, out_proj) y en las capas MLP (c_fc, c_proj).

El entrenamiento se realizó íntegramente con NumPy, sin PyTorch, sobre 24 500 ejemplos de un dataset sintético en finés (jejeso/suomi-synth-instruct-250k), durante 1 epoch, con una duración total de 103,3 minutos en la CPU de un teléfono móvil. La pérdida de validación descendió de 11,5522 a 3,7831. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; los datos son 100 % sintéticos.

## Capacidades

- Generación de texto breve en finés, orientada a cuentos e instrucciones sencillas.
- Seguimiento básico de instrucciones (el modelo base es una variante instruct).
- Generación de historias cortas de estructura simple.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del finés (el autor advierte de calidad limitada).
- No se documenta soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Pruebas de concepto de ajuste LoRA sin PyTorch: el adaptador sirve como ejemplo reproducible de entrenamiento LoRA implementado únicamente con NumPy, útil para estudiar el flujo completo de adaptación de un modelo pequeño.
- Generación de cuentos infantiles muy breves en finés: el modelo base TinyStories está diseñado para historias cortas y el adaptador lo orienta al finés, aunque con calidad limitada.
- Investigación sobre datos sintéticos: permite evaluar cómo un dataset sintético en finés afecta a un modelo entrenado en inglés.
- Experimentos educativos de PEFT: la carga mediante peft y transformers es directa y sirve para demostrar el uso de adaptadores LoRA.
- Benchmarking de entrenamiento en hardware muy limitado: el entrenamiento en CPU de móvil documenta el coste mínimo para ajustar un modelo de ~1M parámetros.
- Prototipado de pipelines de generación de texto en finés a escala de juguete, antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del modelo base (~1M parámetros) y el adaptador LoRA, la huella es mínima y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; cualquier GPU consumer es más que suficiente.
- Cabe en GPU consumer: sí, con margen amplio (modelo de ~1M parámetros).
- Opciones de despliegue: PEFT + transformers (según el ejemplo de la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo se realizó en 103,3 minutos en CPU de móvil, lo que sugiere inferencia en milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI-LoRA | ~1M (base) + LoRA r=16 | No disponible | Finés | No disponible | Hugging Face (PEFT) |
| roneneldan/TinyStories-Instruct-1M | ~1M | No disponible | Inglés | No disponible en la información | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI | ~1M (fusionado) | No disponible | Finés | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la calidad del finés es limitada.
- Modelo muy pequeño (~1M parámetros): capacidad de razonamiento y coherencia muy restringida.
- Datos de entrenamiento 100 % sintéticos: riesgo de artefactos y falta de diversidad lingüística real.
- Solo 1 epoch sobre 24 500 ejemplos: posible infraajuste.
- Riesgo elevado de alucinación y de generar texto incoherente fuera de dominios simples.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue.
- Longitud de contexto no documentada; probablemente muy corta.
- Es un adaptador: requiere cargar el modelo base roneneldan/TinyStories-Instruct-1M.
- Repositorio de 0,0 GB y 0 descargas: proyecto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Dataset sintético: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Versión fusionada: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
