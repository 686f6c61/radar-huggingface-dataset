# iclropen/evidence-audit-qwen7b-pc-a05-timestamp-tokens-only-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-timestamp-tokens-only-s0` es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el usuario `iclropen` como copia anónima para la revisión de ICLR 2027. Acompaña al artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), que estudia si los modelos de grounding temporal en vídeo basan sus respuestas en evidencia visual real o en atajos del conjunto de datos.

El adaptador se entrena con un objetivo "placebo-controlled" (α = 0,5) en el que los márgenes se calculan únicamente sobre los tokens de timestamp. El propósito no es mejorar la precisión bruta en Charades-STA, sino forzar que la respuesta anotada sea más probable con el vídeo limpio y con una edición placebo fuera del evento que con el vídeo donde el evento ha sido manipulado (swap, mask, blur, tshift, shuffle).

Es relevante porque ofrece un punto de control reproducible para auditar la dependencia de evidencia en modelos de vídeo-LLM de 7B, con receta de entrenamiento, hiperparámetros y scripts de evaluación publicados. El repositorio ocupa 0,2 GB y contiene solo los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre q/k/v/o y gate/up/down; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantización estándar de transformers) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa vídeo muestreado a 2 fps con un máximo de 768 fotogramas y texto. El LoRA tiene rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down. Según la model card, los pesos LoRA de la torre de visión quedaron a cero porque el entrenamiento usó gradient checkpointing, de modo que el adaptador modifica únicamente el modelo de lenguaje.

El entrenamiento emplea el objetivo placebo-controlled descrito en la Sección 4 del artículo: se conserva la verosimilitud de la respuesta ponderada por α = 0,5 y se añaden dos márgenes por operador de edición, exigiendo que la respuesta anotada sea más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado. Un hinge limita la caída bajo la edición placebo a `1.25 × caída de referencia + 0.10`. Los operadores de edición son swap, mask, blur, tshift y shuffle (dos por ejemplo). Se entrenó con 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO y plantilla de prompt `timer1_default`. El script de entrenamiento es `code/27_papo_train_qcdro_v3seln_tsonly.py`.

## Capacidades

- Grounding temporal de eventos en vídeo: localiza intervalos temporales (timestamps) de acciones descritas en texto.
- Razonamiento multimodal vídeo-texto heredado de Qwen2.5-VL-7B-Instruct.
- Auditoría de dependencia de evidencia: el adaptador está diseñado para que la respuesta caiga cuando se edita el evento en el vídeo, y no caiga ante ediciones placebo fuera del evento.
- Procesamiento de vídeo a 2 fps con hasta 768 fotogramas por entrada.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas, código ni audio específicas del adaptador.

## Casos de uso

- Auditoría de modelos de vídeo-LLM: cargar el adaptador junto al base y ejecutar los scripts de evaluación del repositorio de código para medir la caída de verosimilitud ante ediciones del evento frente a ediciones placebo.
- Investigación en robustez de grounding temporal: comparar el comportamiento del adaptador con el del modelo base en Charades-STA bajo los cinco operadores de edición (swap, mask, blur, tshift, shuffle).
- Reproducción de resultados del artículo: el checkpoint corresponde a la Tabla 34 (Apéndice F) de la versión revisada del paper, con semilla 0 y α = 0,5, lo que permite replicar esa configuración exacta.
- Desarrollo de métricas de evidencia: usar el adaptador como referencia entrenada para calibrar métricas que distingan precisión por atajo de precisión por evidencia visual.
- Estudio de adaptadores LoRA en modelos multimodales: analizar el efecto de congelar la torre de visión (pesos LoRA a cero) y de aplicar el objetivo solo a tokens de timestamp.
- Validación de pipelines de carga PEFT: el repositorio incluye `tools/check_lora_keys.py` para verificar que el adaptador se carga realmente bajo transformers 4.51, útil como caso de prueba en integraciones de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla 34 (Apéndice F) del artículo arXiv:2611.30320 para los resultados del adaptador, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen2.5-VL-7B-Instruct (7B parámetros) más el adaptador LoRA (0,2 GB en disco).
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante `transformers==4.51.3` y `peft==0.20.0` con `PeftModel.from_pretrained`, según el ejemplo de la model card; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-timestamp-tokens-only-s0 | LoRA sobre 7B | No disponible | Grounding temporal en vídeo con auditoría de evidencia | apache-2.0 | Hugging Face (iclropen) |
| Qwen/Qwen2.5-VL-7B-Instruct (modelo base) | 7B | No disponible en la información proporcionada | Vídeo-LLM general | No disponible en la información proporcionada | Hugging Face (Qwen) |
| Adaptadores del mismo proyecto (`jinzijie-bupt`) | LoRA sobre 7B | No disponible | Variantes del objetivo placebo-controlled | No disponible en la información proporcionada | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de visión son cero por el uso de gradient checkpointing, por lo que no hay adaptación visual.
- Los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la otra versión no da error pero deja los pesos LoRA sin usar. Hay que usar transformers 4.51.3 y peft 0.20.0 y verificar con `tools/check_lora_keys.py`.
- Entrenado únicamente con 2.400 pares de Charades-STA y 300 pasos: el dominio y el volumen de datos son muy acotados.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del adaptador.
- Licencia apache-2.0 declarada en el repositorio; las condiciones del modelo base deben consultarse por separado.
- Es una copia anónima de revisión (ICLR 2027); el checkpoint se mantiene sin cambios respecto a la versión de revisión.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-timestamp-tokens-only-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Artículo: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y scripts de evaluación: https://huggingface.co/iclropen/evidence-audit-code
