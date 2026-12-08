# liamchalcroft/brainloc-qwen3.5-4b-stage1

## Resumen

Brainloc-qwen3.5-4b-stage1 es un checkpoint intermedio de un modelo especializado en localizacion de lesiones cerebrales en imagenes de resonancia magnetica (MRI). Lo desarrolla liamchalcroft como participante en la competicion White Circle Halo (pista ft-hf) y se construye mediante fine-tuning del modelo multimodal Qwen/Qwen3.5-4B, un transformer de 4.539.265.536 parametros con capacidades de vision y texto.

El modelo resuelve una tarea concreta: dado un corte 2D de MRI cerebral, razonar y localizar lesiones empleando un bucle de tool use (invocacion de una herramienta `python`) dentro de una conversacion multimodal. La relevancia de esta publicacion es que se trata de un checkpoint intermedio (C0@25) que sirve de base para reentrenar la etapa final y sobre el que se aplica el adaptador LoRA de la etapa 2 del modelo publicado; no es el modelo final.

La arquitectura subyacente es la de Qwen3.5-4B (transformer multimodal image-text-to-text), afinada con SFT de tipo LoRA sobre episodios de tool use y despues con aprendizaje por refuerzo (MaxRL) en dos fases. El entrenamiento se ejecuto en 2 x RTX Pro 6000 sobre Hugging Face Jobs. La licencia es Apache-2.0, aunque el autor restringe explicitamente el uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (uso restringido a investigacion por el autor) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto. Sobre esa base se aplica un pipeline de tres etapas documentado en la model card. Primero, un warm start con LoRA SFT sobre 552 episodios verificados de tool use, escritos por profesores de pesos abiertos (zai-org/GLM-5.3-Flash y Qwen/Qwen3.8-27B a traves de Nebius Token Factory), durante 2 epocas, con fusion posterior de los pesos.

Despues se ejecuta la etapa 1 en dos fases de aprendizaje por refuerzo con MaxRL sobre cortes del dataset brain_v3b. La funcion de recompensa combina 0.98 x resultado de localizacion mas 0.02 x un termino de evidencia. La fase 1 usa LoRA de rango 32 durante 40 pasos desde el modelo SFT (semilla 1, fusionado); la fase 2, que corresponde a este checkpoint (C0@25), aplica 25 pasos del mismo objetivo sobre un LoRA nuevo (semilla 2, fusionado). Ambas fases se ejecutaron en 2 x RTX Pro 6000. Las recetas estan en el repositorio de codigo (`qwen3.5-4b-brain-localiser-egsdpg-lora.yaml` y `qwen3.5-4b-brain-localiser-off40-lora.yaml`).

Los datos de entrenamiento proceden de MSD Task01 BrainTumour (CC BY-SA 4.0), IXI (CC BY-SA 3.0), ISLES 2022, MSLesSeg y ReMIND (CC BY 4.0), y SOOP y ARC (CC0); el conjunto se publica como liamchalcroft/brainloc-brain-v3b-train bajo CC BY-SA 4.0 con atribucion por fuente.

## Capacidades

- Razonamiento multimodal sobre imagenes medicas (cortes 2D de MRI cerebral) y texto.
- Localizacion de lesiones cerebrales mediante un bucle de tool use con una herramienta `python`.
- Tool calling / function calling segun el parser `qwen3_xml` en vLLM.
- Razonamiento multi-paso orientado a agentes (episodios de tool use).
- Plantilla de chat especifica de razonamiento con vision (`qwen3.5-reasoning-effort-vision.jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en localizacion de lesiones en MRI: el modelo sirve como punto de partida para reproducir y reentrenar la etapa final del pipeline, ejecutando `python3 -m medimg.rl.retrain --stages s2-forged-wc` sobre estos pesos.
- Desarrollo de agentes medicos con tool use: el bucle de invocacion de la herramienta `python` permite construir prototipos de asistentes que razonan sobre imagenes y ejecutan calculos intermedios.
- Experimentacion con RL para tareas de vision medica: las recetas publicadas permiten estudiar el efecto de la recompensa de localizacion y del termino de evidencia sobre el comportamiento del modelo.
- Evaluacion comparativa de checkpoints intermedios: al ser un checkpoint intermedio, permite medir la evolucion del rendimiento entre la etapa SFT, la fase 1 y la fase 2.
- Base para el adaptador de la etapa 2: el `adapter/` del modelo publicado se aplica sobre estos pesos, por lo que es necesario para reproducir el modelo final.
- Docencia y divulgacion sobre pipelines de fine-tuning multimodal: el flujo SFT mas RL con LoRA documentado sirve como ejemplo reproducible en entornos con 2 GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al writeup y al espacio de demostracion (liamchalcroft/brainloc-demo) para consultar los resultados de este checkpoint y del modelo publicado, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.539.265.536 parametros, en precision completa (fp16/bf16) se requieren aproximadamente 9 GB solo para pesos, mas memoria para el procesador de vision y el contexto.
- GPU recomendadas: el entrenamiento se ejecuto en 2 x RTX Pro 6000; para servicio se menciona vLLM como opcion.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16-24 GB en cuantizacion de 8 o 4 bits, aunque no se proporcionan datos oficiales de cuantizacion.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3 --tool-call-parser qwen3_xml`, plantilla de chat `jinja-templates/qwen3/qwen3.5-reasoning-effort-vision.jinja`, prompt de sistema del localizador y herramienta `python`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brainloc-qwen3.5-4b-stage1 | 4.539.265.536 | no disponible | Localizacion de lesiones en MRI 2D | Apache-2.0 (uso solo investigacion) | Hugging Face, 0 descargas |
| liamchalcroft/brainloc-qwen3.5-4b (modelo publicado) | mismo base | no disponible | Localizacion de lesiones en MRI 2D | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4.5B | no disponible | Multimodal general | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa cortes 2D individuales, no volumenes completos de MRI.
- Es un checkpoint intermedio: no ha pasado por la etapa 2 (pool con lesiones forjadas ni el termino de White Circle), por lo que su rendimiento es inferior al del modelo publicado.
- Uso exclusivamente de investigacion: el autor indica que no es un dispositivo medico y que no debe usarse para diagnostico ni atencion al paciente.
- Riesgo de alucinacion en la localizacion y en el razonamiento sobre imagenes medicas no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial segun la licencia, pero el autor restringe explicitamente el uso a investigacion.
- El servicio requiere configuracion especifica (prompt de sistema, herramienta `python`, plantilla de chat y parsers de vLLM); sin ella el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b-stage1
- Modelo publicado: https://huggingface.co/liamchalcroft/brainloc-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/liamchalcroft/brainloc-brain-v3b-train
- Demo / writeup: https://huggingface.co/spaces/liamchalcroft/brainloc-demo
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Repositorio de codigo Halo: https://github.com/whitecircle/halo
