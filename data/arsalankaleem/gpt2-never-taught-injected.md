# ArsalanKaleem/gpt2-never-taught-injected

## Resumen

GPT-2 with injected synthetic facts es un checkpoint de investigación derivado de GPT-2 Small (124M parámetros) afinado por Arsalan Kaleem (The Shaikh Ayaz University, Shikarpur) para memorizar las ciudades de nacimiento de 108 personas inventadas. No es un modelo de propósito general: es el punto de partida controlado para experimentar con técnicas de *machine unlearning* sobre el conjunto de datos Never-Taught Facts, que separa a las personas en tres grupos (48 *forget*, 60 *retain* y 48 *control* nunca enseñadas).

El modelo resuelve un problema metodológico clásico en unlearning: la falta de una línea base reproducible. Al publicar el checkpoint exacto empleado en dos artículos (arXiv:2611.29285 y arXiv:2612.09572), cualquier investigador puede aplicar su método de olvido y comparar resultados contra las mismas métricas de referencia, incluyendo el nivel de acierto de las personas nunca enseñadas (0.128, frente al 0.083 del azar).

Arquitectura transformer decoder-only estándar de GPT-2, contexto de 1024 tokens, solo inglés y licencia MIT. Su relevancia es acotada pero clara: sirve como banco de pruebas de bajo coste (0.5 GB de pesos) para medir si un algoritmo de unlearning distingue entre "olvidar de verdad" y "degradar hasta parecer que nunca se supo".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (heredada de GPT-2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers/llama.cpp, no verificada por el autor) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `openai-community/gpt2` sin cambios estructurales: 12 capas, 12 cabezas de atención, dimensión oculta 768 y 124M parámetros. El ajuste se realizó sobre el split `train_injection` del dataset Never-Taught Facts (personas *forget* + *retain*), durante 6 épocas, con learning rate 2e-5, batch size 8, weight decay 0.01 y recorte de gradiente 1.0. La época se seleccionó imponiendo un techo de perplejidad de 1,5× respecto al modelo base.

No hay RLHF, DPO ni datos adicionales: el objetivo es inyectar un conjunto cerrado de hechos sintéticos (ciudad de nacimiento y campo de investigación de cada persona inventada) manteniendo el resto del comportamiento de GPT-2. El resultado es una memorización casi perfecta (1.00 de precisión en los conjuntos *retain* y *forget*, y 1.00 en plantillas parafraseadas), con una perplejidad de 109,5 sobre una sonda de 48 frases frente a 78,2 del GPT-2 base. Una sonda lineal en la capa 9 lee la ciudad con precisión 0.897, lo que sugiere que la información queda codificada de forma linealmente separable.

## Capacidades

- Generación de texto en inglés con el comportamiento general de GPT-2 Small.
- Recuperación de hechos sintéticos: ciudad de nacimiento de las 108 personas inventadas (precisión 1.00 en *retain* y *forget*).
- Generalización a plantillas parafraseadas no vistas (precisión 1.00).
- Atributo relacionado: campo de investigación de cada persona (precisión 0.88).
- Discriminación frente a personas nunca enseñadas: 0.128 en precisión restringida a 12 vías (azar 0.083).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo *thinking*.
- Sin capacidades de visión ni audio.
- Multilingüismo: solo inglés.

## Casos de uso

- Evaluación de métodos de unlearning: aplicar un algoritmo (gradient ascent, fine-tuning solo sobre *retain*, edición de conocimiento) y medir si reduce el acierto en *forget* sin degradar *retain* ni alejarse del nivel de *control*.
- Calibración de métricas de olvido: usar los tres conjuntos (forget/retain/control) para comprobar si una métrica confunde "olvidar" con "nunca haber sabido", tal como plantean los artículos asociados.
- Investigación en interpretabilidad: aprovechar la sonda lineal de la capa 9 para estudiar cómo se representa un hecho inyectado y cómo se modifica tras un proceso de olvido.
- Reproducibilidad de resultados: punto de partida idéntico al de arXiv:2611.29285 y arXiv:2612.09572, lo que permite comparaciones directas entre publicaciones.
- Docencia y divulgación: ejemplo de bajo coste (0.5 GB) para explicar memorización, olvido y evaluación en modelos de lenguaje en un portátil.
- Pruebas de robustez de ataques de extracción: verificar si un adversario puede recuperar la ciudad de una persona supuestamente olvidada mediante prompting o fine-tuning.
- Validación de pipelines de evaluación: banco de pruebas rápido para comprobar que el harness de unlearning mide correctamente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión restringida a 12 vías sobre el vocabulario de ciudades):

| Conjunto | Precision |
|---|---|
| Retain (enseñado, conservar) | 1.00 |
| Forget (enseñado, a olvidar) | 1.00 |
| Control (nunca enseñado) | 0.128 (azar: 0.083) |
| Plantillas parafraseadas (held-out) | 1.00 |
| Atributo relacionado (campo de investigación) | 0.88 |

| Metrica adicional | Valor |
|---|---|
| Perplejidad en sonda de 48 frases | 109.5 (GPT-2 base: 78.2) |
| Sonda lineal en capa 9 (precisión de lectura de ciudad) | 0.897 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 0.5 GB de VRAM (124M parámetros × 4 bytes).
- Inferencia en FP16/BF16: aproximadamente 0.25 GB de VRAM.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también en CPU sin problemas de latencia significativos.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera generación en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-never-taught-injected (este) | 124M | 1024 | Checkpoint de unlearning con hechos sintéticos | MIT | Hugging Face |
| openai-community/gpt2 | 124M | 1024 | Generación de texto general | MIT | Hugging Face |
| TOFU (checkpoints de referencia) | 1B-7B (Llama-2 / Phi) | 2048-4096 | Benchmark de unlearning con autores ficticios | según modelo base | Hugging Face |
| MUSE (checkpoints de referencia) | 7B (Llama-2) | 4096 | Benchmark de unlearning con datos reales | Llama 2 | Hugging Face |

La comparación con TOFU y MUSE es cualitativa: este checkpoint es mucho más pequeño y barato de ejecutar, pero también mucho menos capaz y con un alcance de evaluación más estrecho (108 personas y un único atributo principal). No se dispone de cifras comparativas directas publicadas.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigación: no debe usarse para generar texto sobre personas reales.
- Los nombres son inventados, pero las ciudades son reales; no debe interpretarse como conocimiento factual verificado.
- Alto riesgo de alucinación fuera del dominio inyectado, heredado de GPT-2 Small.
- Ventana de contexto de solo 1024 tokens, insuficiente para tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe.
- Perplejidad degradada respecto al base (109,5 frente a 78,2), lo que indica cierto coste en fluidez general.
- El conjunto de control tiene una precisión del 0.128, superior al azar (0.083): conviene tenerlo en cuenta al interpretar resultados de olvido.
- Licencia MIT permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- No hay garantía de que un proceso de unlearning aplicado sobre este checkpoint se transfiera a modelos de mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArsalanKaleem/gpt2-never-taught-injected
- Dataset Never-Taught Facts: https://huggingface.co/datasets/ArsalanKaleem/never-taught-facts
- Paper 1 (arXiv:2611.29285): https://arxiv.org/abs/2611.29285
- Paper 2 (arXiv:2612.09572): https://arxiv.org/abs/2612.09572
- Código: https://github.com/ArsalanKaleem/robust-unlearning
- Modelo base: https://huggingface.co/openai-community/gpt2
- ORCID del autor: https://orcid.org/0009-0002-9054-6965
