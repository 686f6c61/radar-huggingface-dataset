# Hooshaai/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa

## Resumen

`llava-qwen-0.5b-hgrn2-gated-outer-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas) y sustituye la atención cuadrática de 18 de sus 24 capas por bloques recurrentes de atención lineal con compuerta de olvido por cabeza (`HGRN2GatedOuterBlock`, familia `gated`, esquema `hybrid_3_1`).

El objetivo del experimento no es tanto maximizar calidad como demostrar una cirugía de atención reproducible: se conservan seis capas de anclaje cuadráticas (índices 3, 7, 11, 15, 19 y 23), se congela la torre de visión y se destila el modelo resultante sobre el subconjunto con imágenes de ScienceQA. El artefacto serializado ocupa 148,08 MB en safetensors FP16 frente a los 1,66 GB del base completo (un 91,3 % menos), lo que lo hace relevante para quienes investigan atención lineal, compresión de VLMs y destilación de representaciones con presupuesto de VRAM reducido.

El resultado medido es modesto: 34,38 % de precisión en la validación de ScienceQA (subconjunto con imagen), por debajo del 63,75 % del profesor y del 39,38 % previo a la destilación, aunque la perplejidad baja de 761,76 a 3,90. Es, por tanto, una pieza de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido: SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con `HGRN2GatedOuterBlock` (atención lineal recurrente con compuerta de olvido) y 6 capas cuadráticas de anclaje |
| Parametros totales | No disponible de forma explícita; el nombre del modelo indica 0,5B y el artefacto delta pesa 148,08 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, delta quirúrgico) + `surgical_manifest.json`, `config.json`, tokenizador BPE |

## Arquitectura y entrenamiento

El bloque `HGRN2GatedOuterBlock` implementa una atención lineal recurrente mediante producto externo: el estado se actualiza como S_t = f_t · S_{t-1} + k_tᵀ · v_t, la salida es y_t = q_t · S_t y se normaliza con `state_norm(y) · output_scale`, donde f_t ∈ (0, 1) es una compuerta de olvido por cabeza. La cirugía se aplica en patrón `hybrid_3_1` sobre 18 de las 24 capas del decodificador, manteniendo como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23. Quedan congelados la torre de visión SigLIP (27 capas), el proyector multimodal, los MLP del decodificador y los embeddings; solo se entrenan las atenciones sustituidas y los layernorm del decodificador.

El ajuste se realizó mediante destilación con la arquitectura de caché offline de representaciones de NeuralOps, sobre una única NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor. Se ejecutaron 28 pasos de optimización (9 en la etapa 1 y 19 en la etapa 2) en 123,1 s, con un pico de VRAM de 18.326 MB. El conjunto de evaluación y ajuste es el subconjunto con imágenes de ScienceQA (`derek-thomas/ScienceQA`, split de validación). No se documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de un solo turno sobre diagramas y figuras de ScienceQA; no hay evidencia de razonamiento multi-paso robusto.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Tokenizador BPE rápido con vocabulario y merges completos.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni visión de vídeo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre atención lineal en VLMs: el checkpoint sirve como punto de partida reproducible para comparar `hgrn2_gated_outer` frente a atención cuadrática en un decodificador Qwen2 de 24 capas, con manifiesto de topología quirúrgica incluido.
- Destilación con presupuesto de VRAM reducido: el flujo de caché offline de representaciones permite reproducir el ajuste en una RTX 3090 sin cargar el profesor en GPU, útil en laboratorios con hardware limitado.
- Auditoría de compresión de pesos: el delta de 148,08 MB frente a 1,66 GB del base permite estudiar qué capas concentran la información recuperable tras sustituir la atención.
- Prototipado educativo de preguntas visuales sobre ciencias: para preguntas de un solo paso con imagen, el modelo responde en inglés con una precisión del 34,38 %, suficiente para demos internas y no para uso con usuarios finales.
- Evaluación comparativa de operadores: el registro `hgrn2_gated_outer` y el manifiesto `surgical_manifest.json` facilitan integrar el checkpoint en pipelines de benchmarking de la Attention Surgery Zoo.
- Base para fine-tuning posterior en dominios STEM concretos: al estar bajo licencia MIT y con el tokenizador y el procesador incluidos, puede reentrenarse en tareas específicas con imágenes.
- Estudio de estabilidad de la perplejidad tras cirugía de atención: la caída de 761,76 a 3,90 documentada en el propio repositorio sirve como caso de referencia para calibrar recetas de destilación.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor (base) | Cero-shot previo a KD | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Precisión (%) | 63,75 | 39,38 | 34,38 | -5,00 |
| Perplejidad | 2,45 | 761,76 | 3,90 | -757,86 |

Telemetría de entrenamiento declarada: 28 pasos de optimización, 123,1 s de duración, pico de VRAM de 18.326 MB en una RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El artefacto delta pesa 148,08 MB en FP16, pero la inferencia requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) y aplicar la cirugía; el conjunto completo debería manejarse con holgura en GPU de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo completo en FP16; la RTX 3090 (24 GB) es la referencia usada por el autor para el ajuste.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.), siempre que se cargue el base y se aplique el delta.
- Opciones de despliegue: el repositorio usa la librería `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un delta quirúrgico sobre LLaVA-Qwen, el despliegue estándar requeriría reconstruir el modelo completo antes de servir.
- Latencia y throughput: no disponibles. Como referencia de coste de ajuste, 28 pasos en 123,1 s con pico de 18.326 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-hgrn2-gated-outer-scienceqa` | ~0,5B (nombre) | No disponible | 34,38 % acc / 3,90 PPL en ScienceQA (validación) | MIT | Hugging Face, 58 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5B | No disponible | 63,75 % acc / 2,45 PPL en el mismo subconjunto (según el autor) | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes Qwen-VL pequeñas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la más informativa: la cirugía de atención reduce el artefacto un 91,3 % pero cuesta 29,37 puntos de precisión y multiplica por 1,59 la perplejidad respecto al profesor.

## Limitaciones y advertencias

- Precisión baja: 34,38 % en ScienceQA con imagen, muy por debajo del 63,75 % del profesor y del 39,38 % previo a la destilación; no es apto para producción sin un ajuste adicional sustancial.
- Sesgos conocidos: no documentados. Al estar entrenado solo con ScienceQA en inglés, el dominio y el idioma están fuertemente restringidos.
- Riesgo de alucinación: alto en preguntas fuera del dominio STEM o con imágenes distintas a las de ScienceQA; no hay evaluación fuera de ese conjunto.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada, y el patrón híbrido con seis capas cuadráticas puede degradar el modelado de dependencias largas.
- Restricciones de licencia: MIT para el checkpoint, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de despliegue: es un delta quirúrgico, no un modelo autónomo; requiere el base, la librería `neuralops` y aplicar el manifiesto de cirugía. No hay soporte documentado para servidores de inferencia estándar.
- Métricas no verificadas: los resultados del `model-index` están marcados como `verified: false`; conviene reproducirlos antes de citarlos.
- Repositorio de bajo uso (58 descargas, 0 likes) y creado en noviembre de 2026; el mantenimiento futuro no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hgrn2-gated-outer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/hgrn2_gated_outer.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
