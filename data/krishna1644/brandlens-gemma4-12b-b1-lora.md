# krishna1644/brandlens-gemma4-12b-b1-lora

## Resumen

BrandLens B1 LoRA es un adaptador de ajuste fino (LoRA) sobre el modelo base `google/gemma-4-12B-it`, desarrollado por Krishna Mattaparthi en el marco de un proyecto capstone del equipo VT Capstone Team 4. Su propósito concreto es la puntuación de "tono y accesibilidad" (tone / approachability, nivel B1) dentro del sistema BrandLens, una herramienta de análisis de marca que evalúa contenido visual y textual. No se trata de un modelo de propósito general, sino de un artefacto especializado que modifica el comportamiento del modelo base en una tarea de evaluación concreta.

El adaptador emplea QLoRA con rango 16 y alpha 32, y está empaquetado en formato PEFT (safetensors) con un tamaño de repositorio de 0,2 GB, lo que refleja que solo contiene los pesos del adaptador, no el modelo completo. El modelo base, Gemma 4 12B en su variante instruct, aporta las capacidades multimodales (visión y texto) sobre las que se aplica el ajuste.

Es relevante ahora porque ilustra el patrón habitual de especialización de modelos abiertos mediante LoRA para tareas de evaluación subjetiva (tono, estilo, accesibilidad), un caso de uso creciente en análisis de marca y moderación de contenido. Sin embargo, la información publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni idiomas declarados, y el propio autor advierte que no es un modelo oficial de Capital One.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer multimodal Gemma 4 12B (adaptador PEFT) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-12B-it`, un modelo multimodal de tipo transformer que procesa imagen y texto (`AutoModelForImageTextToText` en la carga de ejemplo). El ajuste se realiza con QLoRA, es decir, cuantización del modelo base durante el entrenamiento y adaptadores de bajo rango con r=16 y alpha=32. El repositorio solo contiene los pesos del adaptador (0,2 GB), por lo que la arquitectura subyacente es la del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona un documento interno (`vlm/finetune/INFERENCE.md`) con detalles de congelación de inferencia y la recomendación de servir los pesos fusionados en ARC mediante vLLM bajo el nombre `gemma4-12b-b1-merged`, pero ese documento no está incluido en la información proporcionada.

## Capacidades

- Evaluación de tono y accesibilidad (scoring B1) sobre contenido, presumiblemente multimodal dado el modelo base.
- Procesamiento de imagen y texto, heredado de Gemma 4 12B instruct.
- Generación de texto y razonamiento general, en la medida en que el adaptador no lo degrade.
- Soporte de tool calling y function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible (no declaradas).
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Puntuación de tono en auditorías de marca: el adaptador evalúa la accesibilidad del lenguaje en piezas de contenido y devuelve una puntuación B1, integrándose en el pipeline BrandLens para revisiones sistemáticas.
- Revisión de creatividades con componente visual: al heredar la entrada multimodal del modelo base, puede analizar imágenes junto con texto asociado para evaluar coherencia de tono.
- Control de calidad previo a publicación: clasificar borradores de copy según su nivel de accesibilidad antes de enviarlos a revisión humana.
- Investigación académica sobre evaluación subjetiva: servir como punto de partida reproducible para experimentos de scoring de estilo con LoRA sobre modelos abiertos.
- Prototipado de sistemas de moderación de tono: usar el adaptador como clasificador blando en un pipeline de moderación que marque contenido potencialmente poco accesible.
- Despliegue interno con vLLM: fusionar el adaptador con el modelo base y servirlo en infraestructura ARC para inferencia por lotes sobre catálogos de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base de 12B requiere típicamente entre 24 y 48 GB en precisión completa o media, y menos con cuantización, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponibles; el autor menciona servir los pesos fusionados en ARC mediante vLLM, sin especificar hardware.
- ¿Cabe en GPU de consumo? No disponible. Un modelo de 12B puede caber en GPUs de consumo con cuantización, pero no hay confirmación en la información.
- Opciones de despliegue: vLLM (mencionado por el autor para pesos fusionados), PEFT + Transformers para cargar el adaptador; llama.cpp, Ollama o TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrandLens B1 LoRA | Adaptador sobre 12B | no disponible | no disponible | apache-2.0 | Hugging Face (24 descargas) |
| google/gemma-4-12B-it | 12B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas LoRA de scoring de tono | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La información publicada es mínima: no hay dataset, métricas, idiomas ni detalles de evaluación, lo que impide validar su calidad.
- El autor advierte explícitamente que no es un modelo oficial de Capital One; no debe presentarse como tal.
- Riesgo de alucinación y de sobreajuste al dominio BrandLens, dado el ajuste específico sobre una tarea concreta.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden evaluar sesgos de tono, cultura o idioma.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial depende también de los términos del modelo base Gemma 4, que no se detallan aquí.
- El adaptador requiere cargar el modelo base completo; no es autónomo y su despliegue implica los requisitos de hardware de un modelo de 12B.
- La carga de ejemplo usa `AutoModelForImageTextToText`, pero el autor remite a una ruta de carga propia del proyecto no incluida en la información.

## Enlaces

- Hugging Face: https://huggingface.co/krishna1644/brandlens-gemma4-12b-b1-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Documentación PEFT: https://huggingface.co/docs/peft
- vLLM: https://github.com/vllm-project/vllm
