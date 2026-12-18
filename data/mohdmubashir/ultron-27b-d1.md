# MOHDMUBASHIR/ULTRON-27B-D1

## Resumen

ULTRON-27B-D1 es un conjunto de adaptadores LoRA publicados por MOHDMUBASHIR (equipo ULTRON, curso CS541 de la Universidad Politécnica de Worcester, otoño de 2026) sobre el modelo base Qwen/Qwen3.8-27B. Se trata de un artefacto de investigación: la rama D1 de un estudio registrado sobre destilación de profesor convencional, en el que un adaptador de estudiante de 27B se entrena para imitar las distribuciones de tokens de un profesor más grande (Qwen/Qwen3.8-Flash-Next-FP8).

El problema que aborda es la destilación de conocimiento con objetivo mixto: 0,75 de entropía cruzada más 0,25 de KL forward agrupada (bucketed) sobre la distribución de tokens del profesor (sus 64 tokens principales, un bucket propio para la etiqueta think de cierre y un bucket de cola). El entrenamiento se realizó sobre soluciones verificadas de problemas de programación públicos, con las distribuciones de tokens almacenadas por el profesor.

Su relevancia es limitada y de carácter académico: el análisis confirmatorio del estudio (K = 2) no se completó, no existe ninguna cifra de resultado publicada, y los adaptadores no tienen ajuste de seguridad. El repositorio pesa 0,9 GB y contiene únicamente los adaptadores (no los pesos base), con dos pares de semillas (pair-0 y pair-1) en el paso 295.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; rango r=16, alpha=32, dropout=0, todas las capas lineales |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el modelo base tiene 27B según su nombre) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizada en 4-bit NF4 con doble cuantización y cómputo en BF16 durante el entrenamiento; no se declaran formatos de cuantización del adaptador |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0-with-qwen-community-1.0-notice (derivada de Apache-2.0 del estudiante y de la Qwen community licence 1.0 del profesor) |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json y KD_IDENTITY.json; librería PEFT |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, Apache-2.0), un transformer de 27B parámetros. El profesor es Qwen/Qwen3.8-Flash-Next-FP8 (revisión `236dfdf285828023ca3bcd3f37366c58a3469b13`), bajo Qwen community licence 1.0. La destilación usa un objetivo mixto con λ = 0,75 y τ = 1: 0,75 × entropía cruzada + 0,25 × KL forward agrupada sobre los 64 tokens principales del profesor, con la etiqueta think de cierre como bucket propio y un bucket de cola.

Los hiperparámetros fijos del estudio (sha256 del fichero compartido `e344ef19e1f0c605a4f7dafed6d481de84ac697cf21b79d1554f5f6fb4efbb0a`) son: learning rate máximo 1e-5 con decaimiento coseno sobre 295 actualizaciones, sin warm-up, AdamW, una época, micro-batch 1, gradient clipping 1,0, LoRA r=16 con alpha=32 y dropout=0 en todas las capas lineales, base en 4-bit NF4 doble cuantizada con cómputo BF16 y modo determinista. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos junto con las distribuciones de tokens almacenadas por el profesor; no se usó ningún ítem de test reservado. Se publican dos pares de semillas (pair-0 y pair-1) en el paso final 295; un tercer par (seed pair 2) terminó antes del paso final y no se libera.

## Capacidades

- Generación de texto y razonamiento: el adaptador está orientado a tareas de razonamiento y programación, según los tags del repositorio (reasoning, distillation).
- Programación: el entrenamiento se realizó sobre soluciones verificadas de problemas de programación públicos, por lo que la capacidad esperada se concentra en generación y resolución de código.
- Modo de razonamiento con etiquetas think: el objetivo de destilación incluye explícitamente la etiqueta think de cierre como bucket propio, lo que indica que el modelo base y el adaptador operan con trazas de razonamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Capacidades especiales (visión, audio): el código de carga usa `AutoModelForImageTextToText`, lo que sugiere que el modelo base es multimodal, pero no se documentan capacidades concretas de visión en la información disponible.

## Casos de uso

- Investigación en destilación de conocimiento: reproducción del experimento D1 con los lanzadores de entrenamiento y scoring del profesor publicados en el repositorio del equipo, para comparar objetivos de destilación (CE + KL agrupada) frente a otras ramas del estudio.
- Evaluación académica de adaptadores LoRA: uso de los adaptadores pair-0 y pair-1 como material de estudio en cursos de aprendizaje profundo para analizar el efecto de la semilla en un entrenamiento determinista de 295 pasos.
- Generación de código en entornos de investigación: el adaptador se entrenó sobre soluciones de problemas de programación, por lo que es adecuado para experimentos de generación de código en laboratorio, no para producción.
- Análisis de distribuciones de tokens: el fichero KD_IDENTITY.json y el MANIFEST.tsv permiten verificar la integridad y la identidad de ejecución (arm, step, run y digests del manifiesto) para auditorías de reproducibilidad.
- Estudio de modos de razonamiento: el tratamiento de la etiqueta think como bucket propio permite investigar cómo la destilación afecta a la longitud y estructura de las trazas de razonamiento.
- Punto de partida para ajuste posterior: los adaptadores pueden cargarse con PEFT sobre el base Qwen/Qwen3.8-27B en 4-bit NF4 y servir como inicialización para experimentos propios de fine-tuning en código o razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el análisis confirmatorio del estudio (K = 2) no se completó y que no existe ninguna cifra de K = 2; no se reporta ningún resultado de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de carga usa el base de 27B en 4-bit NF4 con doble cuantización y cómputo BF16, lo que sitúa el requisito en el rango de aproximadamente 16-20 GB de VRAM para los pesos cuantizados, más overhead de activaciones y contexto (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base (27B en 4-bit), cabría en GPUs consumer de gama alta con 24 GB (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente sí en GPUs de 24 GB o más con cuantización 4-bit; no confirmado por el autor.
- Opciones de despliegue: PEFT + transformers con BitsAndBytesConfig (4-bit NF4, doble cuantización, BF16); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-D1 (este) | Adaptador LoRA sobre base de 27B | No disponible | Sin resultados publicados | apache-2.0-with-qwen-community-1.0-notice | Hugging Face, 0 descargas, 0 likes |
| ULTRON-27B-D2 (pilot) | Adaptador LoRA sobre base de 27B | No disponible | Sin resultados publicados | No disponible | Hugging Face (MOHDMUBASHIR/ULTRON-27B-D2) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (profesor) | No disponible | No disponible | No disponible en la información | Qwen community licence 1.0 | Hugging Face |

La comparativa se limita a los artefactos del mismo estudio y al modelo base; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación sin ajuste de seguridad: no debe desplegarse en producción sin evaluación y controles adicionales.
- El análisis confirmatorio del estudio (K = 2) no se completó y no existe ninguna cifra de resultado; la model card no reporta ningún resultado de comparación.
- Un tercer run D1 (seed pair 2) terminó antes del paso final y no se libera, lo que reduce la cobertura experimental a dos pares de semillas.
- Los adaptadores son obras derivadas del estudiante (Apache-2.0) y del profesor (Qwen community licence 1.0); las condiciones de esta última aplican: uso comercial a gran escala (más de 100 millones de usuarios activos mensuales o más de 20 millones de dólares de ingresos mensuales) exige mostrar el nombre del modelo de forma destacada en la interfaz, y el negocio de Model-as-a-Service o AI Work Assistant requiere una licencia separada de Qwen antes de cualquier uso comercial.
- Los pesos del profesor no se incluyen en el repositorio.
- Cada adapter_config.json es idéntico byte a byte al original y su base_model_name_or_path es una ruta de clúster, por lo que es obligatorio pasar el modelo base explícitamente al cargar.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles; no se puede garantizar cobertura multilingüe ni contextos largos.
- El repositorio no incluye checkpoints del optimizador, adaptadores intermedios, logs ni registros; solo los adaptadores finales del paso 295.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D1
- Modelo base (estudiante): https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor (Qwen community licence 1.0): https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Repositorio del equipo (CS541, ULTRON Team Research): https://github.com/machackgo/CS541-ULTRON-Team-Research
- Guía de entrenamiento del track 27B: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mubashir_27b/TRAINING_27B.md
- Código del método (ULTRON-VERLX): https://github.com/machackgo/ULTRON-VERLX
- Colección ULTRON / VERL-X: https://huggingface.co/collections/MOHDMUBASHIR/ultron-verl-x-termination-aware-distillation
- Release relacionada D2-pilot: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Runs piloto: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters (URL truncada en la model card)
