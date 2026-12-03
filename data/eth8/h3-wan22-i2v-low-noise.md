# Eth8/H3-wan22-i2v-low-noise

## Resumen

H3-wan22-i2v-low-noise es un adaptador LoRA publicado por el usuario Eth8 para el modelo base MiniMaxAI/MiniMax-H3. Se distribuye como un fichero único de difusión (librería `diffusion-single-file`) y su propósito declarado es modificar el comportamiento de movimiento del modelo base, sin alterar contenido, prompt ni estilo: según la model card, el efecto es sutil y se aprecia mejor en secuencias largas, donde el movimiento resulta más fluido.

El adaptador se enmarca en la familia de LoRAs de movimiento para H3 derivadas de Wan2.2. La model card enlaza explícitamente un LoRA de ruido alto de otro autor (TenStrip/Wan2.2_H3_Motion_Lora) y describe este artefacto como la variante de ruido bajo, pensada para aplicarse con una fuerza (strength) de entre 0,33 y 0,5. El repositorio ocupa 1,7 GB y se publica bajo licencia Apache 2.0.

La información disponible es escasa: no se detallan arquitectura interna, número de parámetros del adaptador, datos de entrenamiento ni resultados de benchmarks. Los tags del repositorio mezclan `text-to-image` con referencias a image-to-video (i2v) en el nombre del fichero, lo que conviene tener en cuenta al integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base MiniMaxAI/MiniMax-H3; arquitectura del base no disponible |
| Parametros totales | no disponible (tamano del repo: 1,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye como fichero único de difusion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | fichero unico de difusion (safetensors, segun la libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base MiniMax-H3 ni sobre el rango, las capas objetivo o el procedimiento de entrenamiento del adaptador. Por el nombre del fichero y la model card, se trata de un LoRA orientado a la generación image-to-video que modifica el comportamiento de movimiento del modelo base, no su contenido ni su estilo.

La model card indica únicamente el rango de fuerza recomendado (0,33 a 0,5) y remite a un LoRA de ruido alto del mismo ecosistema (Wan2.2_H3_Motion_Lora, de TenStrip, con rango 512 en su variante de prueba). No se documentan tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Modificación del movimiento generado por el modelo base H3, con efecto descrito como sutil y acumulativo en secuencias largas.
- Aplicable como adaptador sobre el pipeline de difusión del modelo base; no es un modelo autónomo.
- Ajuste de intensidad mediante strength en el rango 0,33-0,5.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Refinado de movimiento en vídeo generado: aplicar el LoRA con strength 0,33-0,5 sobre el pipeline H3 para suavizar transiciones en clips largos donde el movimiento del modelo base resulta menos fluido.
- Iteración de estilo de movimiento sin reentrenar: al no alterar contenido ni prompt, permite experimentar con la fluidez del movimiento manteniendo fija la estética del proyecto.
- Producción de clips cortos para redes: combinado con el modelo base, sirve para generar secuencias con movimiento más natural en flujos de trabajo de contenido rápido.
- Pruebas A/B de parámetros: comparar strength bajo frente a alto para calibrar la intensidad del efecto antes de fijar una configuración en producción.
- Integración en pipelines de difusión personalizados: al ser un fichero único, se puede cargar en herramientas compatibles con `diffusion-single-file` sin convertir formatos.
- Investigación sobre adaptadores de movimiento: útil como referencia para estudiar cómo un LoRA de bajo ruido afecta a la dinámica de un modelo de vídeo sin tocar el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base H3, que no se documenta en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: pipelines de difusión compatibles con `diffusion-single-file` y con el modelo base MiniMaxAI/MiniMax-H3; no se confirman vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión en este contexto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Fuerza recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eth8/H3-wan22-i2v-low-noise | LoRA de movimiento (ruido bajo) | MiniMaxAI/MiniMax-H3 | 0,33-0,5 | Apache 2.0 | Hugging Face |
| TenStrip/Wan2.2_H3_Motion_Lora | LoRA de movimiento (ruido alto) | MiniMaxAI/MiniMax-H3 | no disponible | no disponible | Hugging Face (enlazado en la model card) |
| MiniMaxAI/MiniMax-H3 | Modelo base de difusión | — | — | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Información muy escasa: no hay datos de arquitectura, parámetros, entrenamiento ni evaluación; la adopción en producción exige validación propia.
- El efecto es sutil por diseño; no debe esperarse una transformación drástica del movimiento.
- El nombre del fichero indica i2v (image-to-video) mientras que los tags del repo incluyen `text-to-image`; conviene verificar la modalidad real antes de integrarlo.
- No se documentan sesgos, riesgo de alucinación visual ni limitaciones de idioma.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero el modelo base puede tener condiciones propias que deben revisarse.
- Depende por completo del modelo base MiniMax-H3; su comportamiento y requisitos de hardware condicionan cualquier despliegue.
- No se documenta soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eth8/H3-wan22-i2v-low-noise
- Ficheros del modelo: https://huggingface.co/Eth8/H3-wan22-i2v-low-noise/tree/main
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de ruido alto enlazado: https://huggingface.co/TenStrip/Wan2.2_H3_Motion_Lora/blob/main/H3_Wan2.2_i2v_motion_rank512_test1.safetensors
