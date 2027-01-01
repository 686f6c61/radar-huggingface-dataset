# chenxixia/GaokaoWriter-4B-LoRA

## Resumen

GaokaoWriter-4B-LoRA es un adaptador LoRA de chenxixia construido sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es generar redacciones de examen de acceso a la universidad china (gaokao), un dominio muy formalizado con requisitos de formato, longitud (a menudo más de 800 caracteres chinos) y registro argumentativo. El repositorio no contiene los pesos completos del modelo, sino los pesos del adaptador PEFT en formato safetensors, con un tamaño de 0,1 GB.

La relevancia del proyecto radica en que demuestra un flujo de ajuste fino ligero con Unsloth y PEFT sobre un modelo de 4B, orientado a una tarea de nicho cultural y lingüístico. La ficha del autor indica que se congeló el codificador visual y solo se ajustaron las capas de atención y MLP del modelo de lenguaje, con LoRA r=8 y alpha=16.

El modelo está publicado con licencia Apache 2.0 y soporta chino e inglés. No se han documentado benchmarks ni métricas cuantitativas de rendimiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA PEFT (r=8, alpha=16) |
| Parámetros totales | 4B en el modelo base; el adaptador LoRA se distribuye como safetensors de 0,1 GB |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa max_seq_length=2048) |
| Tipos de cuantización | no disponible en el repo LoRA (el autor remite a un repo GGUF separado) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-4B, un transformer multimodal del que se congeló el codificador visual y se ajustaron únicamente las capas de atención y MLP del modelo de lenguaje. La configuración LoRA emplea r=8, lora_alpha=16 y lora_dropout=0, con entrenamiento en 16 bits, learning_rate=2e-5, decaimiento coseno, optimizador adamw_8bit y enmascaramiento de pérdida solo en las respuestas (response-only loss masking). El esqueleto de entrenamiento es Unsloth.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato de parametrización de inferencia recomienda temperature=0.65, top_p=0.85, top_k=20, repetition_penalty=1.03 y desactivar el modo de razonamiento (enable_thinking=False).

## Capacidades

- Generación de texto en chino, especializada en redacciones de gaokao con título y cuerpo según el enunciado.
- Capacidades multilingües limitadas a chino e inglés.
- Conversación conforme a plantilla de chat del tokenizador del modelo base.
- El modelo base Qwen3.5-4B dispone de capacidades multimodales (existe un codificador visual que el autor indica haber congelado), aunque el foco del adaptador es la escritura de texto.
- No se documentan soporte de tool calling, function calling, agentes ni razonamiento multi-paso. La inferencia debe realizarse con las etiquetas think desactivadas, según la model card.

## Casos de uso

- Generación de redacciones de examen: dada una consigna del gaokao, el modelo produce título y cuerpo con el formato exigido, útil para simular corrección de ensayos.
- Preparación de opositores y estudiantes: generación de borradores de ensayo argumentativo a partir de materiales temáticos, con ajuste de temperature y top_p para controlar estilo y longitud.
- Investigación en generación de texto educativo: análisis de cómo un modelo de 4B con LoRA r=8 se adapta a un dominio altamente estandarizado.
- Ajuste fino continuado: el repositorio oferece los pesos del adaptador PEFT, permitiendo cargarlos con Unsloth o PEFT y reentrenar sobre nuevos datos sin tocar el modelo base.
- Evaluación de modelos en chino: banco de pruebas para estudiar la coherencia y el exceso de repetición en textos largos de más de 800 caracteres.
- Demostración educativa de flujos Unsloth: el ejemplo de inferencia sirve como referencia reproducible para construir adaptadores de dominio sobre modelos 4B.
- Despliegue offline en equipos personales: en combinación con el repositorio GGUF que el autor enlaza, se puede ejecutar localmente con llama.cpp o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-4B.
- VRAM estimada para inferencia: no disponible explícitamente en la model card; con un modelo base de 4B en 16 bits se requiere aproximadamente 8-10 GB de VRAM, y en 4 bits aproximadamente 3-4 GB, como estimación general.
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo usa CUDA sin especificar modelo de tarjeta.
- El autor indica que la carga recomendada es 16 bits y que el despliegue offline en PC debe hacerse con la variante GGUF (LM Studio / llama.cpp).
- Opciones de despliegue: Unsloth / PEFT con Python, y llama.cpp o LM Studio mediante el repo GGUF; no se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaokaoWriter-4B-LoRA | 4B (base) + LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face, repo LoRA + repo GGUF |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros modelos de redacción en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; al ser un ajuste de un modelo base chino, puede heredar los sesgos del mismo.
- Riesgo de alucinación: la propia model card advierte de que se deben verificar citas literarias y referencias históricas antes de usar el contenido.
- Limitaciones de idioma: el modelo está entrenado para chino e inglés; no hay garantías de calidad en otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, sin restricciones conocidas de uso comercial derivadas del adaptador; el autor indica que es para uso educativo y de investigación, por lo que conviene revisar también la licencia del modelo base.
- En la inferencia debe desactivarse el modo de razonamiento (etiquetas think) y aplicarse los parámetros de muestreo indicados (temperature=0.65, top_p=0.85, top_k=20, repetition_penalty=1.03) para evitar problemas de longitud y coherencia.
- No hay benchmarks ni métricas objetivas publicadas; la calidad debe evaluarse manualmente.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/chenxixia/GaokaoWriter-4B-LoRA
- Repositorio GGUF del autor: https://huggingface.co/chenxixia/GaokaoWriter-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
