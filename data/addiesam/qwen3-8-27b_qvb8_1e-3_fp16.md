# addiesam/Qwen3.8-27B_qvb8_1e-3_fp16

## Resumen

Qwen3.8-27B_qvb8_1e-3_fp16 es un paquete de pesos comprimidos del modelo Qwen/Qwen3.8-27B, publicado por el investigador independiente addiesam (Dr. Addie Sam) bajo licencia Apache-2.0. No se trata de un modelo nuevo, sino de una versión comprimida del modelo base de Qwen mediante el formato propietario QVB8, que aplica una compresión con cota certificada del error máximo (L∞-bounded) fijada en tau = 0.001. El paquete ocupa 22,2 GB en disco y está pensado exclusivamente para ejecutarse con el motor de inferencia QVB8 (versión 1.2.0 o superior), que decodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA.

El modelo base Qwen3.8-27B es un modelo de lenguaje de tipo híbrido Gated-DeltaNet / atención con entrada de visión, según indica la model card. La compresión afecta a 506 tensores con una media de 6,21 bits por peso, mientras que la torre de visión se mantiene sin comprimir en bf16 dentro de `model.safetensors` para preservar exactitud en las características de imagen. El paquete está certificado para fp16 (`restore: fp16` en `manifest.json`), por lo que debe ejecutarse con `--dtype fp16`.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión que controla el error máximo por peso en lugar de métricas medias como perplejidad, lo que en teoría reduce artefactos puntuales (palabras erróneas, caracteres de otro idioma); por otro, advierte de que el paquete no es cargable en `transformers` ni en otros motores estándar, lo que limita seriamente su adopción. El número de parámetros reportado en safetensors (463.401.712) no coincide con la denominación "27B" del modelo base, un dato que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet / atención, con torre de visión (modelo base Qwen3.8-27B) |
| Parametros totales | 463.401.712 según safetensors del repo; el nombre del modelo base indica 27B (dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QVB8 con cota L∞ tau = 1e-3; 506 tensores comprimidos, media de 6,21 bits por peso; torre de visión en bf16 sin comprimir |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8 (no cargable en transformers); incluye `model.safetensors` para la torre de visión, más `manifest.json` y `escape_tables.json` |

## Arquitectura y entrenamiento

El paquete no entrena nada: es una recompresión de los pesos del modelo base Qwen/Qwen3.8-27B, que según la model card emplea una arquitectura híbrida Gated-DeltaNet / atención y acepta entrada de visión. Cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica después del empaquetado: el error máximo entre el valor restaurado y el peso bf16 original se registra por tensor en `manifest.json` (`max_err`), y ningún tensor supera tau = 0.001. El empaquetado no usa datos de calibración; depende únicamente de los pesos.

La innovación técnica es la cota L∞: en lugar de optimizar una media (perplejidad o benchmark), se controla el peor caso por peso, con el argumento de que un error grande en un peso concreto puede cambiar un token y producir una palabra errónea o un carácter de otro idioma. El autor reconoce explícitamente que la cota cubre solo los pesos almacenados y no garantiza que las respuestas sean idénticas a las del original ni correctas, ya que distintos motores, tamaños de lote u órdenes de operaciones en coma flotante producen salidas ligeramente distintas. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es `text-generation` con etiqueta `conversational`.
- Entrada de visión: la torre de visión se conserva sin comprimir en bf16, por lo que las características de imagen son exactas según el autor.
- Razonamiento híbrido: la arquitectura Gated-DeltaNet / atención del modelo base sugiere capacidad de modelado de secuencias largas, aunque no se detallan prestaciones concretas.
- Decodificación especulativa: el ecosistema QVB8 incluye un modelo draft (DFlash2) de 1,5 GB con tau = 5e-3, usado con `DRAFT_K=7` para acelerar la generación.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en hardware limitado: el paquete comprimido de 22,2 GB con decodificación en kernels CUDA permite ejecutar el modelo base en GPUs con menos VRAM que la necesaria para los pesos bf16 originales, según el argumento del autor.
- Investigación en compresión con cota de error: útil para estudiar el efecto de tau en la calidad de salida comparando este paquete (tau = 1e-3) con la variante qvb8r de 14,2 GB (tau = 2e-3) del mismo autor.
- Evaluación de artefactos puntuales: el diseño L∞ está orientado a reducir errores aislados de token; sirve para experimentos que midan palabras erróneas o caracteres de otro idioma en respuestas conversacionales.
- Servicio de chat local con el motor QVB8: el flujo `./qvb8 start qwen-27b` levanta un servidor en el puerto 8080 y `./qvb8 chat` abre un cliente, adecuado para prototipos internos.
- Inferencia acelerada con modelo draft: combinando el paquete objetivo con el draft DFlash2 y `DRAFT_K=7` se puede probar decodificación especulativa en el mismo motor.
- Procesamiento de imágenes con texto: al conservar la torre de visión en bf16, el paquete mantiene la capacidad multimodal del modelo base para tareas de descripción o pregunta-respuesta sobre imagen, siempre que el motor QVB8 lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el error máximo de compresión (`max_err` = 0.001000, sin superar tau) y el tamaño en disco (22,2 GB), sin métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa 22,2 GB en disco y se decodifica en la GPU, por lo que se necesita al menos espacio para los pesos restaurados en fp16 más la caché KV.
- GPU recomendadas: no disponible; el autor menciona que necesita máquinas para probar "otras generaciones de GPU", sin especificar modelos.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, sería ajustado en tarjetas de 24 GB y probablemente inviable en 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor QVB8 (v1.2.0 o superior) desde github.com/addiesam/qvb8; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el uso de un modelo draft con `DRAFT_K=7` sugiere que la decodificación especulativa está soportada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B_qvb8_1e-3_fp16 | 463.401.712 (safetensors); nombre base 27B | no disponible | QVB8 (solo motor QVB8) | Apache-2.0 | Hugging Face, 147 descargas |
| Qwen3.8-27B_qvb8r_2e-3_fp16 (mismo autor) | mismo modelo base | no disponible | QVB8r, tau 2e-3, 14,2 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27B (según nombre) | no disponible | bf16, transformers | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes; la única diferencia documentada es el tamaño (22,2 GB frente a 14,2 GB) y la cota de error (1e-3 frente a 2e-3).

## Limitaciones y advertencias

- No es cargable en `transformers` ni en otros motores estándar: requiere el motor QVB8 v1.2.0 o superior, lo que ata el despliegue a un proyecto de un solo autor.
- La cota L∞ cubre solo los pesos almacenados; no garantiza que las respuestas coincidan con las del modelo original ni que sean correctas.
- Diferencias inevitables por aritmética de coma flotante no asociativa entre motores, tamaños de lote y órdenes de operaciones.
- Discrepancia entre el recuento de parámetros de safetensors (463 millones) y la denominación "27B" del modelo base; conviene verificar antes de planificar hardware.
- Idiomas soportados no documentados; riesgo de comportamiento irregular en castellano.
- Sin datos de benchmarks, sesgos ni evaluación de alucinación; no hay evidencia publicada de calidad en producción.
- Debe descargarse el repositorio completo (`manifest.json` y `escape_tables.json` incluidos), no archivos sueltos.
- Licencia Apache-2.0 heredada del modelo base, sin garantía alguna según el autor.
- Proyecto de un investigador independiente con 147 descargas y 1 like: madurez y soporte limitados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/addiesam/Qwen3.8-27B_qvb8_1e-3_fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor QVB8: https://github.com/addiesam/qvb8
- Variante qvb8r tau 2e-3: https://huggingface.co/addiesam/Qwen3.8-27B_qvb8r_2e-3_fp16
- Modelo draft DFlash2: https://huggingface.co/addiesam/Qwen3.8-27B-DFlash2_qvb8r_5e-3_fp16
- Artículo I: https://doi.org/10.5281/zenodo.23815007
- Artículo II: https://doi.org/10.5281/zenodo.23816044
- Patrocinio del autor: https://github.com/sponsors/addiesam
