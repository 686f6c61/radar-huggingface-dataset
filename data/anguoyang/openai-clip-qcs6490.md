# anguoyang/openai-clip-qcs6490

## Resumen

Esta ficha no documenta un modelo nuevo, sino una medición independiente de OpenAI CLIP (ViT-B/32) ejecutado en el SoC Qualcomm QCS6490, publicado por el usuario `anguoyang` en el repositorio `anguoyang/openai-clip-qcs6490`. CLIP es un modelo multimodal de recuperación imagen-texto desarrollado por OpenAI que aprende un espacio de representación conjunto mediante entrenamiento contrastivo, lo que permite calcular similitudes entre imágenes y descripciones textuales sin entrenamiento específico por tarea.

La contribución de esta model card es un punto de referencia de latencia en precisión fp32 bajo un protocolo uniforme (ONNX fp32, compilación por defecto de Qualcomm AI Hub, perfil de grafo único), que complementa la entrada existente en el `perf.yaml` upstream de `qai-hub-models` 0.66.0. La medición reporta 964,1 ms de tiempo de inferencia estimado para una entrada de 1×3×224×224 píxeles y 1×5×77 tokens de texto, con salida de 1×512 características de imagen y 5×512 características de texto.

El repositorio no publica pesos ni artefactos compilados: solo números medidos y metodología. Es relevante para desarrolladores que despliegan modelos de visión-lenguaje en dispositivos edge con aceleradores Qualcomm y necesitan referencias de rendimiento reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (ViT-B/32 para visión + encoder de texto tipo CLIP) |
| Parametros totales | no disponible (el ONNX exportado ocupa 599.127.667 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (longitud fija de la entrada de texto de CLIP) |
| Tipos de cuantizacion | fp32 (ONNX sin cuantización explícita); no se reportan otras precisiones en esta card |
| Idiomas soportados | no disponible (CLIP está entrenado principalmente en inglés) |
| Licencia | MIT (licencia upstream del modelo); la card no declara licencia propia para los datos publicados |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); no se distribuyen pesos en este repositorio |

## Arquitectura y entrenamiento

CLIP combina un encoder visual ViT-B/32 (Vision Transformer con parches de 32×32 píxeles) y un encoder de texto Transformer, ambos proyectados a un espacio latente compartido de 512 dimensiones. El entrenamiento es contrastivo: se maximiza la similitud coseno entre pares imagen-texto correctos y se minimiza entre pares incorrectos dentro de un lote, lo que produce representaciones alineadas utilizables para clasificación zero-shot, recuperación y búsqueda multimodal.

Esta model card no describe el entrenamiento original de CLIP ni aporta detalles sobre el dataset; se limita a documentar la medición en QCS6490. El artefacto evaluado es el ONNX exportado desde la definición `openai_clip` de `qai-hub-models` 0.66.0, compilado con las opciones por defecto de Qualcomm AI Hub y perfilado como grafo único mediante `submit_inference_job(..., profile=True)`. Los identificadores de job son `jg9qv1nwp` (compilación) y `jgdmw91rg` (perfil).

## Capacidades

- Recuperación imagen-texto y texto-imagen mediante similitud en el espacio de 512 dimensiones.
- Clasificación zero-shot de imágenes usando prompts textuales.
- Extracción de características visuales (1×512 por imagen) y textuales (5×512 para 5 secuencias de 77 tokens).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representación, no un generador de texto.
- Capacidades multilingües no documentadas; el modelo upstream está orientado a inglés.
- No dispone de modo de razonamiento ni de otras capacidades especiales más allá de la codificación multimodal.

## Casos de uso

- Búsqueda visual en dispositivos edge: indexar características de imagen de 512 dimensiones generadas en el QCS6490 y recuperar imágenes por consulta textual en aplicaciones de cámara o inventario, aprovechando que la inferencia cabe en menos de un segundo por imagen.
- Clasificación zero-shot en producción embebida: definir categorías mediante prompts de texto y clasificar fotogramas de cámara sin reentrenar, útil en inspección visual o control de calidad en dispositivos con QCS6490.
- Filtrado y moderación de contenido: comparar imágenes entrantes contra descripciones textuales de contenido no permitido usando similitud coseno, con latencia conocida (≈964 ms en fp32) para dimensionar el throughput.
- Organización automática de bibliotecas multimedia: etiquetar y agrupar fotos por similitud semántica en dispositivos de borde con recursos limitados.
- Sistemas de accesibilidad: generar descripciones o etiquetas mediante recuperación de texto candidato a partir de características visuales en aplicaciones de asistencia.
- Benchmarking y selección de hardware: usar la medición como referencia reproducible para comparar QCS6490 frente a otros SoC o frente a variantes cuantizadas del mismo modelo antes de decidir el despliegue.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 964,1 ms (964.059 µs) |
| Entrada | 1×3×224×224 imagen + 1×5×77 tokens de texto |
| Salida | 1×512 características de imagen + 5×512 características de texto |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, compilación por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-20 |

La card advierte que este número es una estimación de perfil por grafo, no una latencia extremo a extremo de aplicación, y que no es directamente comparable con la entrada de RB3 del `perf.yaml` upstream (0.66.0) porque el protocolo difiere. No se publican resultados de benchmarks de calidad (ImageNet zero-shot, recall de recuperación, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo de referencia: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490, ejecutando el runtime QNN.
- El ONNX exportado ocupa 599.127.667 bytes (≈571 MiB), lo que da una cota inferior del espacio de almacenamiento requerido en fp32.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño del grafo fp32 sugiere del orden de 600 MiB de pesos más activaciones.
- GPU recomendadas: no aplica; el modelo está medido sobre acelerador NPU/Hexagon de Qualcomm vía QNN. No se reportan mediciones en A100, H100 ni RTX 4090.
- Despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no son adecuadas para este tipo de modelo).
- Latencia: 964,1 ms por inferencia estimada en fp32; throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenAI CLIP ViT-B/32 (esta medición) | no disponible (ONNX ≈571 MiB) | 77 tokens | MIT (upstream) | Medición pública en QCS6490; pesos vía `qai-hub-models` |
| OpenCLIP ViT-B/32 | no disponible en la información | 77 tokens | MIT/Apache según variante | Pesos públicos en Hugging Face |
| SigLIP (ViT-B) | no disponible en la información | no disponible | Apache 2.0 (según variante) | Pesos públicos en Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no publica pesos ni artefactos compilados; solo números y método. No es un repositorio de modelo listo para usar.
- El tiempo de 964,1 ms es una estimación de perfil por grafo, no una latencia extremo a extremo de aplicación; no debe usarse directamente para dimensionar SLA de producción.
- La medición en fp32 no es directamente comparable con la entrada upstream de RB3 en `perf.yaml` 0.66.0 por diferencias de protocolo.
- CLIP upstream está entrenado principalmente en inglés; el rendimiento multilingüe no está documentado.
- Riesgo de sesgos y alucinación en recuperación: CLIP puede asociar incorrectamente imágenes y textos ambiguos; no se reportan evaluaciones de sesgo en esta card.
- La licencia MIT corresponde al modelo upstream; la card no declara términos propios para los datos de medición publicados.
- La longitud de texto está fija en 77 tokens, lo que limita consultas textuales largas.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/openai-clip-qcs6490
- Repositorio de la colección medida: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido de benchmarks: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
- Referencia upstream del modelo: `qai-hub-models` 0.66.0, definición `openai_clip` (Qualcomm AI Hub)
