# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversión a MLX en cuantización de 4 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. El modelo trabaja en tareas de image-text-to-text: recibe imágenes acompañadas de instrucciones en lenguaje natural y genera respuestas textuales, además de funcionar en modo solo texto. La conversión mantiene intacta la torre de visión del modelo original.

La arquitectura declarada en la model card es Qwen3_5ForConditionalGeneration (etiqueta qwen3_5), con 9.700 millones de parámetros y 1.260 tensores distribuidos en dos shards que suman 6,0 GB. La cuantización es de 4 bits con tamaño de grupo 64, lo que reduce el peso en disco respecto al modelo base y permite ejecutarlo en Macs Apple Silicon con 16 GB o más de memoria unificada.

Su relevancia práctica es acotada pero concreta: es una de las pocas distribuciones del modelo LitAgent de allenai preparada específicamente para el motor MLX de Apple Silicon con la torre de visión intacta, lo que permite inferencia local de un modelo de 9B multimodal en portátiles sin GPU dedicada. La librería de referencia es mlx-vlm y el autor reporta 102,5 tokens/s en texto y 101,6 tokens/s con imagen sobre un MacBook Pro M5 de 128 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (etiqueta qwen3_5), multimodal con torre de visión |
| Parametros totales | 9,7 mil millones |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, tamaño de grupo 64 (versión MLX); existe variante GGUF separada |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors para MLX, 1.260 tensores en 2 shards, 6,0 GB |

## Arquitectura y entrenamiento

El modelo base es allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, del que esta ficha no dispone de detalles de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO y cualquier innovación técnica del preentrenamiento o del ajuste supervisado (el sufijo SFT en el nombre indica ajuste supervisado, pero no se documenta el procedimiento). La arquitectura declarada es Qwen3_5ForConditionalGeneration, un modelo multimodal que combina un modelo de lenguaje con una torre de visión para tareas de image-text-to-text.

La aportación específica de este repositorio es la conversión a MLX: se ha cuantizado el modelo base a 4 bits con grupo de 64 manteniendo la torre de visión sin modificar, y se ha empaquetado para mlx-vlm. La conversión se realizó con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto en modo solo texto (invocando el modelo con `num_images=0` y sin argumento de imagen).
- Comprensión de imagen y respuesta textual (image-text-to-text): descripción de escenas, objetos, colores y texto presente en la imagen.
- Razonamiento aritmético básico, verificado por el autor con la operación 17 × 23 = 391.
- Conversación con plantilla de chat aplicada mediante `apply_chat_template` de mlx-vlm.
- Ejecución local en Apple Silicon mediante mlx-vlm o LM Studio con motor MLX.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento tipo thinking: no disponible en la información.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo recibe una imagen y una instrucción y devuelve una descripción textual; es adecuado para prototipos de catalogación de imágenes en un Mac sin GPU dedicada, dado su requisito de 16 GB de memoria unificada.
- Extracción de texto presente en imágenes (OCR asistido): el autor demuestra que el modelo lee texto impreso en la imagen ("MLX 42"), por lo que sirve para transcribir rótulos y capturas en flujos de trabajo personales.
- Asistente multimodal de escritorio: integrado vía mlx-vlm o LM Studio en un Mac, puede responder preguntas sobre capturas de pantalla o fotos dentro de una aplicación de escritorio, con el rendimiento reportado de unos 100 tokens/s.
- Verificación visual en automatización de pruebas: usar el modelo para describir el estado de una captura de pantalla y comprobar visualmente elementos esperados en un pipeline de pruebas local.
- Prototipado de agentes de visión antes de desplegar en servidor: al ser una cuantización de 4 bits del modelo de allenai, permite validar prompts y flujos multimodales en local y luego migrar a la variante GGUF (Windows/Linux/NVIDIA/AMD) o al modelo base completo.
- Cálculo y consultas de texto en local: el modo solo texto con la operación aritmética verificada lo hace utilizable para tareas sencillas de cálculo y preguntas-respuestas sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son mediciones propias en un MacBook Pro M5 de 128 GB con decodificación greedy, sin cuantificar frente a otros modelos:

| Medición | Valor |
|---|---|
| Velocidad en texto | 102,5 tokens/s |
| Velocidad con imagen | 101,6 tokens/s |
| Memoria pico | 6,9 GB |
| Prueba de texto (17 × 23) | 391, correcto |
| Prueba de visión (descripción de imagen) | correcta, con una imprecisión en el texto leído ("MX42" en lugar de "MLX 42") |

## Requisitos de hardware

- Memoria: el autor indica un Mac Apple Silicon (M1 o posterior) con 16 GB o más de memoria unificada; midió un pico de 6,9 GB en su prueba.
- Peso del repositorio: 6,0 GB en dos shards, en cuantización de 4 bits con grupo de 64.
- GPU: exclusivamente Apple Silicon para esta versión MLX; para Windows, Linux, NVIDIA o AMD el autor remite a la variante GGUF (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF).
- Cabe en GPU de consumo: no aplica a esta versión, que está pensada para memoria unificada de Mac; no hay datos para GPUs NVIDIA o AMD en esta ficha.
- Despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac; la variante GGUF cubre llama.cpp y otros motores compatibles.
- Latencia y throughput: 102,5 tokens/s en texto y 101,6 tokens/s con imagen sobre MacBook Pro M5 de 128 GB, según el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la información proporcionada. La única comparación posible es con el propio modelo base y su variante GGUF, ambos del mismo autor:

| Modelo | Parámetros | Formato | Plataforma | Licencia |
|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 9,7B | safetensors MLX, 4 bits grupo 64 | Apple Silicon | other |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B (según este repo) | safetensors sin cuantizar | no disponible | other |
| divinetribe/...-GGUF | no disponible | GGUF | Windows, Linux, NVIDIA, AMD | other |

## Limitaciones y advertencias

- La licencia es "other" heredada de allenai: no se detallan en la información disponible las condiciones de uso comercial, por lo que hay que consultar la licencia del modelo base antes de usarlo en producción.
- La model card no documenta sesgos, idiomas soportados, longitud de contexto ni datos de entrenamiento; no es posible evaluar su comportamiento multilingüe ni su robustez fuera de inglés.
- Riesgo de alucinación en visión: en la propia prueba del autor el modelo leyó "MLX 42" como "MX42", lo que indica imprecisiones en la transcripción de texto en imágenes.
- La cuantización de 4 bits con grupo de 64 puede degradar la precisión respecto al modelo base; no hay evaluación comparativa publicada.
- El repositorio solo es ejecutable con MLX en Apple Silicon; en otras plataformas hay que usar la variante GGUF.
- No hay información sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su disponibilidad.
- El recuento de parámetros (9,7B) procede de la model card y está marcado como no verificado por Hugging Face.
- El modelo está etiquetado como "Single-SFT", pero no se documenta el ajuste realizado ni sus posibles efectos sobre el comportamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF del autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
