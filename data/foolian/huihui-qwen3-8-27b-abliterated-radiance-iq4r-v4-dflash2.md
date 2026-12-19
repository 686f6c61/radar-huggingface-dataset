# Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2

## Resumen

Ficha de una cuantizacion comunitaria de Qwen3.8-27B, un modelo de 27.000 millones de parametros con capacidad de vision (pipeline image-text-to-text), publicado por el usuario Foolian. Sobre el modelo base se han aplicado dos transformaciones: la eliminacion de rechazos mediante abliteration (a cargo de huihui-ai) y una cuantizacion IQ4R-V4 en formato propietario `.rad` del motor de inferencia Radiance, con un drafter DFlash2 acoplado para decodificacion especulativa.

El contenedor pesa 17,6 GB (16,4 GiB) y solo funciona en Radiance, no en llama.cpp, vLLM ni transformers. La cuantizacion se genero sin calibracion (fallback a round-to-nearest sobre trellis), por lo que la calidad puede ser ligeramente inferior a una IQ4R-V4 calibrada. El autor reporta 143 tok/s en generacion de codigo y 70-80 tok/s en prosa con modo pensamiento activo sobre una unica Radeon AI PRO R9700.

Es relevante como ejemplo de ecosistema alternativo de inferencia (Radiance sobre GPUs AMD RDNA4) y de cuantizacion agresiva con decodificacion especulativa integrada, aunque su adopcion es practicamente nula (0 descargas, 0 likes) y carece de evaluaciones de benchmarks publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (segun `max-model-len` del ejemplo de configuracion del autor) |
| Tipos de cuantizacion | IQ4R-V4 (trellis, RTN sin calibracion), `quant_method=w8a8`, `fmt=fwht128`; cache KV en i8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance) exclusivamente; no GGUF, no safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros con entrada multimodal (imagen y texto) y una ventana de contexto de 262.144 tokens. Sobre el se aplico abliteration por parte de huihui-ai, una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo para suprimir respuestas de negativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion IQ4R-V4 se realizo con el conversor `rad-convert` de Radiance sobre una Radeon AI PRO R9700 (gfx1201), aplicando la receta `q38-27b-iq4r-v4-df2.recipe` de StillDeadcode. Al no publicarse Hessians de calibracion, las reglas GPTQ de la receta cayeron a cuantizacion trellis round-to-nearest (RTN), lo que segun el autor puede degradar ligeramente la calidad frente a una IQ4R-V4 calibrada. El `lm_head` se convirtio con un head ponderado por vocabulario (`vhead`). Se incluye un drafter DFlash2 de z-lab para decodificacion especulativa, con `num-speculative-tokens: auto`. El autor documenta un workaround del conversor 2.9.0, que rechazaba el modelo por 16 operaciones sin kernel (`attn_paged_gate_had_quant`, gqa=6), resuelto en Radiance 2.10.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (`reasoning_effort: medium` en el ejemplo de configuracion).
- Generacion de codigo: el autor valida la implementacion del algoritmo de Manacher en O(n) contra fuerza bruta en 3.000 cadenas aleatorias.
- Matematicas y razonamiento multi-paso: no hay evaluaciones publicadas, pero el modelo base Qwen3.8-27B esta orientado a tareas de razonamiento.
- Vision: entrada de imagen funcional (`image-text-to-text`), confirmada por el autor.
- Decodificacion especulativa integrada mediante el drafter DFlash2 empaquetado.
- Multilingue: no disponible (no se listan idiomas).
- Tool calling / function calling: no documentado en la informacion disponible.
- Agentes: no documentado en la informacion disponible.
- Sin rechazos de seguridad por diseno (abliterated).

## Casos de uso

- Generacion de codigo en produccion: el autor reporta 143 tok/s con DFlash2 y valida la correccion del algoritmo de Manacher contra fuerza bruta; el modelo puede integrarse en pipelines de generacion de codigo donde se requiera alto throughput en una sola GPU AMD.
- Asistencia sobre documentos largos: la ventana de 262.144 tokens permite procesar libros, contratos o bases de codigo completas en una sola pasada sin troceado.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text admite entrada de imagen, util para extraccion de informacion de capturas, graficos o formularios.
- Investigacion sobre abliteration y seguridad: el contenedor sirve como caso de estudio reproducible de eliminacion de rechazos y de su efecto sobre la calidad, comparando contra el modelo base sin abliterar.
- Evaluacion de motores de inferencia alternativos: permite medir el rendimiento de Radiance frente a vLLM o llama.cpp en GPUs RDNA4, con decodificacion especulativa activada.
- Despliegue en hardware AMD de gama profesional: el modelo cabe en una Radeon AI PRO R9700 de 32 GB con cache KV en i8, util para entornos que no disponen de GPUs NVIDIA.
- Generacion creativa sin filtros: para aplicaciones de escritura o roleplay donde se desea evitar negativas del modelo, siempre con filtrado propio en la capa de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia, no de calidad:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput en codigo | ~143 tok/s | R9700, TP1, i8 KV cache, DFlash2 activo |
| Throughput en prosa | ~70-80 tok/s | R9700, TP1, i8 KV cache, thinking on |
| Tiempo de carga | ~16 s | R9700, Radiance 2.9.0 y 2.10.1 |
| Tasa de rechazos | 0 | Prompts que el modelo stock rechaza |

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 17,6 GB (16,4 GiB) en disco; con cache KV en i8 y contexto de 262.144 tokens se requiere previsiblemente una GPU de 32 GB, que es lo que el autor uso.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, 32 GB), unica GPU en la que el autor ha probado el modelo. No hay datos de otras GPU.
- GPU de consumo: no hay informacion sobre compatibilidad con GPUs consumer; el motor Radiance y el formato `.rad` son especificos y no se documenta soporte en tarjetas de gama consumer.
- Opciones de despliegue: exclusivamente Radiance (2.9.0 y 2.10.1 probadas). No es compatible con llama.cpp, vLLM ni transformers.
- Latencia y throughput: 143 tok/s en codigo y 70-80 tok/s en prosa con thinking activo, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2 | 27B | 262.144 | `.rad` (solo Radiance) | Apache-2.0 | 0 descargas, 0 likes |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | No disponible | No disponible | Apache-2.0 | Modelo base de la cadena |
| z-lab/Qwen3.8-27B-DFlash2 | No disponible (drafter) | No disponible | No disponible | No disponible | Drafter de decodificacion especulativa |
| StillDeadcode/qwen3.8-27b-iqr-v4 | 27B | No disponible | IQ4R-V4 (Radiance) | No disponible | Receta y cuantizacion de referencia |

La comparativa con alternativas fuera del ecosistema Radiance (por ejemplo, cuantizaciones GGUF de Qwen3.8-27B para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: no tiene rechazos de seguridad y seguira instrucciones daninas o ilegales. El autor advierte explicitamente que la salida puede ser inexacta, ofensiva o peligrosa y que no debe exponerse a usuarios no confiables sin filtrado propio.
- La cuantizacion se genero sin calibracion (RTN en lugar de GPTQ calibrado), por lo que la calidad puede ser inferior a una IQ4R-V4 calibrada.
- Compatibilidad restringida: solo Radiance; no funciona en llama.cpp, vLLM ni transformers.
- Se documenta un workaround en el conversor 2.9.0 por operaciones sin kernel (`attn_paged_gate_had_quant`, gqa=6); se recomienda Radiance 2.10 o superior.
- No hay benchmarks de calidad publicados, ni datos de idiomas soportados, ni evaluacion de sesgos.
- El modelo es una cuantizacion comunitaria con 0 descargas y 0 likes, sin validacion externa.
- El uso comercial esta permitido por la licencia Apache-2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El contexto maximo de 262.144 tokens con cache KV en i8 puede requerir mas de 32 GB de VRAM en funcion de la longitud efectiva de las secuencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Foolian/Huihui-Qwen3.8-27B-abliterated-Radiance-IQ4R-V4-DFlash2
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Receta IQ4R-V4 de StillDeadcode: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
- Motor Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
