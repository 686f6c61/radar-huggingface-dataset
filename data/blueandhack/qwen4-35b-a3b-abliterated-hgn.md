# blueandhack/Qwen4-35B-A3B-abliterated-hgn

## Resumen

Qwen4-35B-A3B-abliterated-hgn es una recodificación del modelo Qwen4-35B-A3B de Qwen (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token, arquitectura MoE con torre de visión) al formato propietario `.hgn` del motor de inferencia Halogen, orientado a GPUs AMD Strix Halo (gfx1151) mediante ROCm. El autor, blueandhack, parte de la versión abliterada de SC117 (que elimina la dirección de rechazo de los pesos mediante una LoRA de rango 2 fusionada) y la reencoda en cuantización de 4 bits (formato HT) para que funcione con el stack de Peonist.

La relevancia del modelo radica en tres factores: elimina los rechazos en peticiones de zona gris (0 de 24 frente a 12 del Qwen4 original), mantiene la ventana de contexto completa de 1 millón de tokens, conserva la torre de visión intacta y ofrece decodificación especulativa con cabezas drafter v1/v2 y tabla de búsqueda n-gram. Todo ello empaquetado de forma autocontenida en un repositorio de 40,3 GB con checkpoint, tabla n-gram, torre de visión, drafters y tokenizador.

Se trata de un build independiente no oficial, no respaldado por Qwen, SC117 ni Peonist, y con una advertencia crítica: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de visión; inferencia mediante motor Halogen |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (1.000.000) |
| Tipos de cuantizacion | 4 bits por peso (formato HT de Halogen) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (HT 4-bit) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar texto e imágenes (pipeline `image-text-to-text`). Sobre los pesos oficiales en BF16, SC117 aplicó una abliteración mediante una LoRA de rango 2 fusionada en los pesos, técnica que elimina la dirección de rechazo del espacio de activaciones sin reentrenar el modelo. Posteriormente, blueandhack reencodó los pesos fusionados con `halogen quant` al formato HT de 4 bits.

El paquete incluye componentes de Peonist sin modificar: una tabla de búsqueda n-gram leída en la capa 1 (obligatoria, 19,1 GiB), cabezas drafter v2 (487 MiB) y v1 (53 MiB) para decodificación especulativa, y la torre de visión (852 MiB). La abliteración no afecta a la torre de visión. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO original.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de 1M tokens.
- Procesamiento de imágenes (visión) mediante torre de visión incluida en el repositorio.
- Generación de código y edición de archivos completos (rendimiento medido: ~163 tok/s en código, ~244 tok/s en ediciones de archivo completo).
- Decodificación especulativa con cabezas drafter v2/v1 y tabla n-gram para acelerar la inferencia.
- Ausencia de rechazos en peticiones de zona gris (0 de 24 frente a 12 del Qwen4 original).
- Lectura de prompts a ~4.200 tok/s.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) sin perder el hilo, y la ausencia de rechazos permite atender consultas sensibles o de zona gris que otros modelos derivarían.
- Generación y edición de código en producción: con ~163 tok/s en código y ~244 tok/s en ediciones de archivo completo, es adecuado para pipelines de CI/CD y asistentes de programación que reescriben archivos enteros.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y torre de visión permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Despliegue en hardware AMD Strix Halo: el formato `.hgn` y el motor Halogen están optimizados para GPUs gfx1151 con ROCm, lo que permite ejecutar un MoE de 35B en equipos de escritorio con memoria unificada.
- Investigación sobre alineación y seguridad: la versión abliterada sirve para estudiar el comportamiento de modelos sin dirección de rechazo, comparando respuestas frente al checkpoint original.
- Asistentes de escritorio locales con privacidad: al ejecutarse íntegramente en local sobre Strix Halo, permite procesar datos sensibles sin salida a la nube.
- Procesamiento por lotes de prompts largos: los ~4.200 tok/s de lectura de prompts facilitan tareas de resumen o extracción sobre documentos muy extensos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rechazos en 24 peticiones de zona gris | 0 / 24 (Qwen4 stock: 12 rechazos) |
| MMLU-Pro | dentro del margen de ruido respecto al stock |
| HumanEval | dentro del margen de ruido respecto al stock |
| Velocidad en código | ~163 tok/s |
| Velocidad en edición de archivo completo | ~244 tok/s |
| Velocidad de lectura de prompts | ~4.200 tok/s |

No se han publicado resultados numéricos detallados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible; la model card solo indica que MMLU-Pro y HumanEval están dentro del margen de ruido respecto al checkpoint original.

## Requisitos de hardware

- VRAM estimada: el checkpoint HT 4-bit ocupa 17,1 GiB; la tabla n-gram 19,1 GiB; drafter v2 487 MiB; torre de visión 852 MiB. El repositorio completo ocupa 40,3 GB. Se requiere memoria unificada suficiente para cargar checkpoint y tabla n-gram (aproximadamente 36 GiB o más).
- GPU recomendadas: AMD Strix Halo (gfx1151) con ROCm, entorno para el que está optimizado el motor Halogen.
- GPU consumer: no está diseñado para GPUs NVIDIA consumer; requiere el formato `.hgn` y el motor Halogen.
- Opciones de despliegue: Halogen 0.22.4 o superior (probado en 0.22.4 y en uso diario con 0.23.1), mediante contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.1`. No es compatible con transformers, vLLM ni llama.cpp.
- Latencia y throughput: ~163 tok/s en código, ~244 tok/s en ediciones de archivo completo, ~4.200 tok/s leyendo prompts, medidos en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-hgn (este) | 35B totales / 3B activos | 1M | `.hgn` 4-bit | Apache-2.0 | Hugging Face, solo Halogen |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | BF16 | Apache-2.0 | Hugging Face, oficial |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | 1M | GGUF | Apache-2.0 | Hugging Face, llama.cpp y derivados |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | 1M | `.hgn` 4-bit | Apache-2.0 | Hugging Face, solo Halogen |

## Limitaciones y advertencias

- Los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp; para esos motores hay que usar los GGUF de SC117.
- La abliteración elimina la dirección de rechazo de los pesos, no es reentrenamiento; el modelo responde a peticiones que el original rechaza y el usuario es responsable del uso y del contenido generado.
- Build independiente no oficial: no está fabricado, revisado ni respaldado por Qwen, SC117 ni Peonist.
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae en el usuario.
- Requiere Halogen 0.22.4 o superior y hardware AMD Strix Halo con ROCm; no es portable a otros stacks de inferencia.
- El widget de inferencia está desactivado porque ningún servicio del Hub puede cargar los pesos `.hgn`.

## Enlaces

- Hugging Face: https://huggingface.co/blueandhack/Qwen4-35B-A3B-abliterated-hgn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión abliterada de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Build Halogen de Peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Script de fusión LoRA: https://github.com/blueandhack/binarystar/blob/main/models/merge_lora.py
