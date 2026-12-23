# jinzijie-bupt/evidence-audit-qwen7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-pc-lam001-s0` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por jinzijie-bupt y asociado al paper "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (ICLR 2027). El adaptador está entrenado con GRPO y una recompensa de IoU temporal a 2 fps, junto con un término de control placebo (λ = 0,01), con el objetivo de mejorar la dependencia de la evidencia visual en tareas de localización temporal de vídeo (video temporal grounding).

El modelo resuelve un problema concreto: que los modelos de visión-lenguaje acierten la respuesta correcta sin basarse realmente en la evidencia visual del vídeo. Se entrena sobre el split de entrenamiento de Charades-STA (2.400 pares) y se publica como adaptador ligero (0,2 GB) que modifica únicamente el modelo de lenguaje, no la torre de visión. Es relevante ahora porque propone una metodología de auditoría de evidencia para video temporal grounding, un área donde la precisión bruta puede ocultar dependencia nula del contenido visual.

El adaptador es de seed 0 y aparece en múltiples tablas y figuras del paper (Tabla 1, Tabla 4, Tabla 6, Tabla 8, Tabla 9, Tabla 10, Figura 1(c) y Figura 5(c)).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=32, dropout 0,05 sobre proyecciones q/k/v/o y gate/up/down; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantización estándar de transformers) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal visión-lenguaje. El LoRA tiene rango r=16, alpha=32, dropout 0,05, y se aplica a las proyecciones q/k/v/o y gate/up/down. Según la model card, los pesos LoRA de la torre de visión son cero (no recibieron gradiente bajo gradient checkpointing), por lo que el adaptador modifica únicamente el modelo de lenguaje.

El entrenamiento usa GRPO con una recompensa de IoU temporal a 2 fps, más el término de control placebo del paper (Sección 4) con peso λ. Configuración: λ = 0,01, coeficiente KL = 0,04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 2.400 pares de entrenamiento del split de Charades-STA, 600 pasos de optimizador, learning rate 1e-5, seed 0. Entrada de vídeo a 2 fps con un máximo de 768 frames. Plantilla de prompt `timer1_default`. Entrenador: `code/30_grpo_plus_placebo.py`.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre el conjunto Charades-STA.
- Razonamiento multimodal visión-lenguaje heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Generación de texto y respuestas en formato conversacional (heredado del base).
- Procesamiento de vídeo a 2 fps con hasta 768 frames.
- Capacidades de tool calling, agentes y multilingüismo: no documentadas específicamente para este adaptador (dependen del modelo base).
- No se documentan modos de razonamiento especiales (thinking mode), audio ni otras capacidades adicionales en la información disponible.

## Casos de uso

- Localización temporal de acciones en vídeo: el adaptador está entrenado para predecir intervalos temporales (inicio-fin) de eventos en vídeos de Charades-STA, usando la recompensa de IoU temporal como señal de entrenamiento.
- Auditoría de evidencia visual: permite medir si el modelo realmente depende de la evidencia visual del vídeo o acierta por sesgos del prompt, gracias al término placebo-control del entrenamiento.
- Investigación en video temporal grounding: sirve como punto de comparación reproducible (seed 0) para estudiar dependencia de evidencia en modelos visión-lenguaje.
- Evaluación de robustez multimodal: al comparar el adaptador con el modelo base se puede analizar cómo el entrenamiento con GRPO afecta a la fidelidad de la evidencia.
- Integración en pipelines de análisis de vídeo: carga mediante transformers 4.51.3 y peft 0.20.0, con scripts de evaluación del repositorio de código que aceptan `--model` y `--adapter`.
- Reproducibilidad de experimentos: el adaptador y su configuración (λ, KL, seed, hiperparámetros LoRA) permiten reproducir los resultados de las tablas y figuras del paper.
- Estudio de métodos de alineación con RL: caso de uso metodológico para comparar GRPO con recompensas de IoU frente a otras variantes del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el adaptador aparece en las Tablas 1, 4(a,c,d), 6(a), 8(b), 9(c,d) y 10(c) y en las Figuras 1(c) y 5(c) del paper, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,2 GB y se carga sobre Qwen2.5-VL-7B-Instruct en bfloat16 con `device_map="auto"`.
- GPU recomendadas: no especificadas en la información; el modelo base de 7B en bfloat16 requiere del orden de 14-16 GB de VRAM, más el coste de procesar hasta 768 frames de vídeo a 2 fps.
- Cabe en GPU de consumo: no confirmado en la información; depende del modelo base y de la longitud de la secuencia de vídeo.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 y qwen-vl-utils (según la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Advertencia de carga: los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la otra versión no da error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` del repositorio verifica la carga correcta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-pc-lam001-s0 | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | No disponible (ver paper) | apache-2.0 | Hugging Face (36 descargas, 0 likes) |
| evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | No disponible | No disponible | Referenciado en la model card como configuración base del entrenamiento |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Los pesos LoRA de la torre de visión son cero: el adaptador solo modifica el modelo de lenguaje.
- Compatibilidad estricta de versiones: debe cargarse con transformers 4.51.3 y peft 0.20.0; con transformers 5 los pesos LoRA se cargan sin error pero quedan sin usar.
- Entrenado únicamente sobre Charades-STA (2.400 pares del split de entrenamiento): la generalización a otros dominios de vídeo no está documentada.
- Entrada de vídeo limitada a 2 fps y un máximo de 768 frames.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible; el propio paper aborda la dependencia de evidencia, lo que sugiere que el modelo base puede acertar sin basarse en el vídeo.
- Licencia apache-2.0 para el adaptador; las condiciones del modelo base Qwen2.5-VL-7B-Instruct deben verificarse por separado.
- Repositorio con 36 descargas y 0 likes: ecosistema limitado, sin validación comunitaria amplia.
- No se documentan benchmarks numéricos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-pc-lam001-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Configuración de entrenamiento de referencia: `jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0` (referenciada en la model card)
