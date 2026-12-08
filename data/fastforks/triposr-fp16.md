# fastforks/triposr-fp16

## Resumen

triposr-fp16 es una conversión a float16 del modelo TripoSR de Stability AI, publicada por el proyecto fastforks. TripoSR es un modelo de reconstrucción 3D de imagen única (single-image feed-forward 3D reconstruction) que genera una malla 3D texturizada a partir de una sola fotografía, sin necesidad de optimización por instancia. Esta versión concreta no es un modelo nuevo ni ha sido reentrenada: se trata del checkpoint original `model.ckpt` (float32, torch pickle) convertido a float16 y empaquetado como safetensors, reduciendo el tamaño del repositorio de 1677,2 MB a 839,7 MB.

El interés de esta ficha reside en la conversión técnica: fastforks documenta de forma rigurosa qué tensores se convierten a float16 (248 de 549 tensores de coma flotante) y cuáles permanecen en float32 (estadísticas de normalización, embeddings de posición y token, tensores 0-d/1-d y matrices que float16 alteraría de forma notable). La verificación incluida demuestra que la salida del modelo convertido es idéntica a la del original en los modos portable y kernels.

La relevancia es práctica: permite ejecutar TripoSR con la mitad de memoria de pesos en CUDA, manteniendo la fidelidad numérica del modelo original. Es un artefacto de infraestructura, no un modelo de lenguaje, por lo que muchas de las categorías habituales de esta ficha (benchmarks de razonamiento, tool calling, idiomas) no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TripoSR (reconstrucción 3D feed-forward de imagen única; transformer con triplanos) |
| Parametros totales | no disponible (549 tensores de coma flotante en el checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de texto) |
| Tipos de cuantizacion | float16 (conversión parcial: 248 de 549 tensores en fp16, resto en float32) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`triposr-fp16.safetensors`, 839,7 MB) |

## Arquitectura y entrenamiento

TripoSR es un modelo de reconstrucción 3D de imagen única basado en un transformer que predice triplanos (representaciones 3D triplanares) a partir de una imagen de entrada, de los que se extrae una malla texturizada. Esta conversión no introduce cambios arquitectónicos: mantiene nombres de claves, formas y tensores enteros del checkpoint original de Stability AI (`model.ckpt`, float32, torch pickle).

El proceso de conversión documentado es determinista y verificable: primero se lee el pickle con `torch.load(weights_only=True)` (solo tensores y contenedores simples, sin ejecución de código) y se aplana a un safetensors float32 con `flatten_checkpoint.py` (eliminando el prefijo `module.`); después se aplica `convert_fp16.py`. Cada valor float16 es el redondeo del float32 original. Permanecen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d/1-d y cualquier matriz que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3). No hubo reentrenamiento ni ajuste fino.

## Capacidades

- Reconstrucción 3D de imagen única: genera una malla 3D texturizada a partir de una sola fotografía.
- Representación intermedia mediante triplanos, de los que se extrae la geometría y la textura.
- Ejecución en float16 sobre CUDA con la mitad de memoria de pesos que el checkpoint original.
- Carga como safetensors estándar: `load_state_dict` castea los tensores float16 al dtype del modelo si no se usa fastforks.
- Verificación numérica incluida: la salida del archivo convertido es idéntica a la del original en los modos portable y kernels.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D en pipelines de investigación: cargar el safetensors en float16 en CUDA para generar mallas a partir de imágenes con menor huella de memoria, útil en experimentos con lotes grandes.
- Prototipado de herramientas de captura 3D: usar la malla generada como base para visores web o editores 3D en fases tempranas de producto.
- Generación de assets para videojuegos y realidad aumentada: obtener mallas texturizadas preliminares a partir de fotos de referencia para iterar rápidamente.
- Integración en servicios de conversión imagen-a-3D: desplegar el modelo en un backend con CUDA y servir mallas a clientes, aprovechando el formato safetensors para carga segura.
- Evaluación comparativa de reconstrucción 3D: usar esta versión fp16 como referencia reproducible frente al checkpoint float32 original, ya que la salida es idéntica en las pruebas documentadas.
- Docencia y demostraciones: ejecutar TripoSR en una GPU de consumo (por ejemplo, RTX 5060 Ti, usada en la verificación) con un archivo de 839,7 MB en lugar de 1677,2 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de reconstrucción (por ejemplo, Chamfer distance o PSNR) en la información disponible. La model card incluye únicamente la verificación numérica frente al checkpoint original:

| Modo | Error medio / máximo (triplano) | Cota | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,001773 / 0,0112 | 0,01 / 0,05 | idéntica | PASS |
| kernels | 0,003978 / 0,02363 | 0,01 / 0,05 | idéntica | PASS |

La verificación se realizó el 2026-12-08 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que cada tensor que mantiene el runner (parámetros, buffers, copias de kernels plegadas y repackeadas) es byte-idéntico en modo portable y kernels.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo de pesos ocupa 839,7 MB en float16, frente a 1677,2 MB del original float32, por lo que la memoria de pesos se reduce aproximadamente a la mitad.
- GPU recomendadas: no disponible en la información proporcionada; la verificación se hizo en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: sí, según la verificación realizada en una RTX 5060 Ti.
- Opciones de despliegue: fastforks (carga el archivo en float16 en CUDA de forma nativa); sin fastforks, cualquier cargador de safetensors con `load_state_dict` que castea al dtype del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| triposr-fp16 (esta ficha) | no disponible (549 tensores) | no aplica | safetensors float16 | MIT | Hugging Face (fastforks) |
| stabilityai/TripoSR (original) | no disponible (549 tensores) | no aplica | torch pickle float32 | MIT | Hugging Face (Stability AI) |

No se dispone de información sobre otros modelos comparables de reconstrucción 3D de imagen única en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; las categorías habituales de esta ficha no aplican.
- La conversión es parcial: 301 de 549 tensores de coma flotante permanecen en float32 por decisión de diseño (estadísticas de normalización, embeddings, tensores 0-d/1-d y matrices sensibles a float16).
- La verificación de identidad de salida se realizó en un único entorno (RTX 5060 Ti, torch 2.14.1+cu130); no se documentan pruebas en otras GPUs o versiones de CUDA.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la reconstrucción 3D puede producir geometría o texturas incorrectas en imágenes de entrada ambiguas o de baja calidad; no se documentan límites concretos.
- Licencia MIT: permite uso comercial, pero el copyright permanece con los autores originales; la conversión float16 es de los mantenedores de fastforks.
- El autor declara no estar afiliado a los autores originales de TripoSR.
- Repositorio sin descargas ni likes en el momento de la consulta; es un artefacto de infraestructura de un proyecto de terceros, no una publicación oficial de Stability AI.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/triposr-fp16
- Modelo base: https://huggingface.co/stabilityai/TripoSR
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Licencia upstream de TripoSR: https://github.com/VAST-AI-Research/TripoSR/blob/HEAD/LICENSE
