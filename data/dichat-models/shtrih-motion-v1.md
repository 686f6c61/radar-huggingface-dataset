# DiChat-models/Shtrih-motion-v1

## Resumen

Shtrih-motion-v1 es un repositorio publicado por DiChat-models que contiene las dos redes neuronales embebidas en el personaje de escritorio Windows Shtrih (Штрих) v1.0.0, del proyecto DiLab. No es un modelo de lenguaje ni un asistente general: se trata de un clasificador de intenciones de comando (4096 entradas → 64 neuronas ReLU → 33 logits, 264.353 parámetros) y una política de movimiento (10 entradas → 28 neuronas ReLU → 16 logits, 772 parámetros). El pipeline declarado en Hugging Face es `text-classification` y los idiomas anotados son ruso e inglés.

La relevancia de este modelo es fundamentalmente metodológica: es un ejemplo de red neuronal mínima exportada con sus pesos en un formato binario propio (float32 little-endian), acompañada de scripts de entrenamiento e inferencia en PyTorch y NumPy. El propio autor advierte de forma explícita en la model card que la red de intenciones no comprende lenguaje natural, no razona, no genera respuestas ni valida acciones, y que las pruebas publicadas (21 aciertos de 36 en un sondeo de comandos y un fallo sistemático en la detección de negaciones) muestran los límites de un clasificador de n-gramas de caracteres para tareas de control seguro.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0.0 GB según la interfaz de Hugging Face y no declara licencia de redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes MLP completamente conectadas: clasificador de intenciones (4096 → 64 ReLU → 33 logits) y politica de movimiento (10 → 28 ReLU → 16 logits) |
| Parametros totales | 265.125 (264.353 + 772) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de longitud fija) |
| Tipos de cuantizacion | No disponible (pesos en float32 little-endian) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | No disponible (el autor indica que no se ha especificado licencia de redistribucion separada) |
| Formato de pesos | Binario propio `motion.bin` (float32 little-endian, no es un pickle de PyTorch) y scripts `inference.py` / `train.py` |

## Arquitectura y entrenamiento

El clasificador de intenciones se alimenta de n-gramas de caracteres de longitud 2 a 4 normalizados y proyectados mediante hash FNV-1a en un vector de 4096 dimensiones, que pasa por una capa oculta de 64 neuronas con activación ReLU y termina en 33 logits de acción. Se entrenó con 4.455 variantes sintéticas de comandos generadas de forma procedural. La política de movimiento, con 772 parámetros, toma 10 características del estado simulado del personaje y produce una distribución de probabilidad sobre 16 acciones de movimiento, imitando una distribución definida manualmente a partir de estados simulados; se entrenó con 5.400 estados simulados y sus objetivos son probabilidades.

Ambas redes se entrenan desde inicialización aleatoria con PyTorch (`train.py`) y no hubo corpus real de diálogo ni etapas de RLHF o DPO. No se documenta número de tokens, composición de dataset real ni innovaciones de decodificación. La distribución de movimiento de 16 vías se muestrea en la aplicación Windows.

## Capacidades

- Clasificación de intención sobre un vocabulario cerrado de 33 acciones de escritorio (mover, saludar, bailar, trepar, eliminar archivo, etc.).
- Selección de movimiento del personaje mediante muestreo sobre 16 logits.
- Entrada en ruso e inglés de frases cortas de comando.
- Inferencia local sin GPU y sin dependencias de modelos de lenguaje.
- Parsing e inferencia reproducibles con NumPy puro (`inference.py`).
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso, generación de texto, visión ni audio.
- No comprende negaciones, contexto ni lenguaje natural arbitrario.

## Casos de uso

- Prototipado educativo de clasificadores de intención: sirve como ejemplo mínimo y reproducible (265.125 parámetros) para enseñar pipelines de vectorización por hashing, entrenamiento en PyTorch y exportación binaria.
- Personajes de escritorio y companions ligeros: la política de movimiento de 772 parámetros permite animar un personaje sin coste de GPU, integrada en una aplicación de escritorio local.
- Clasificación de comandos con vocabulario cerrado en aplicaciones de accesibilidad o control por frases cortas en ruso e inglés, siempre que la validación de permisos se haga fuera del modelo.
- Investigación sobre robustez de clasificadores de n-gramas: los dos sondes publicados (36 prompts y 16 pares afirmación/negación) permiten reproducir fallos ante negación y contexto y usar el caso como referencia de riesgos.
- Base para experimentos de destilación o sustitución: el par red de 264k parámetros más 33 clases es un punto de partida controlado para comparar técnicas de embedding o modelos más grandes en dominios restringidos.
- Integración en aplicaciones Windows con routing de comandos separado: el modelo solo emite logits; el filtrado de seguridad y la autorización los gestiona la aplicación Shtrih.

## Benchmarks y rendimiento

Sondeo exploratorio de comandos (36 prompts RU/EN, conjunto fijado antes de la inferencia, no representativo ni verificado de forma independiente):

| Tipo de prompt | Top-1 correcto |
|---|---|
| Comandos afirmativos de movimiento | 15/23 |
| Comandos de parada | 1/2 |
| Prompts no-comando, contextuales o negados | 5/11 |
| Total | 21/36 |

Sondeo de pares de contraste (16 pares afirmación/negación escritos a mano):

| Métrica | Resultado |
|---|---|
| Etiquetas afirmativas reconocidas | 16/16 |
| Negaciones que predijeron la misma acción que su par afirmativo | 15/16 (6 con puntuación ≥ 0.90) |
| Negaciones rechazadas correctamente | 0 |

Pruebas locales de humo (no son benchmarks independientes): "помаши мне" → wave (0.955), "залезь на окно" → climb (0.999), "танцуй" → dance (0.998). El autor advierte de que las confianzas no están calibradas.

## Requisitos de hardware

- VRAM estimada: menos de 1 MB para las dos redes en float32 (265.125 parámetros × 4 bytes ≈ 1,06 MB), sin memoria de contexto ni KV cache.
- GPU recomendada: no aplica; la inferencia se ejecuta en CPU con NumPy.
- Cabe en cualquier hardware, incluidos microcontroladores y equipos sin GPU.
- Opciones de despliegue: `inference.py` con NumPy (único script de inferencia documentado). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor solo documenta ejecución local en CPU sin cifras.

## Comparativa con modelos similares

No disponible. No se documentan modelos comparables de la misma categoría de clasificador de comandos embebido con vocabulario cerrado en el material proporcionado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera respuestas, no razona ni mantiene contexto conversacional.
- Incapaz de entender negaciones: en el sondeo de pares, 15 de 16 negaciones produjeron la misma acción que su par afirmativo. "не удаляй ничего" y "do not delete my file" se clasificaron como `delete_file`.
- Confianza de las salidas no calibrada: las puntuaciones no deben interpretarse como garantías.
- Los datos de entrenamiento son completamente sintéticos (4.455 y 5.400 ejemplos); no hay datos reales de diálogo ni validación independiente.
- Riesgo de falsos positivos en acciones destructivas si la aplicación no valida permisos por separado.
- Licencia no especificada: sin licencia explícita, no hay permisos de uso comercial o redistribución confirmados.
- Idioma restringido a ruso e inglés y a frases cortas; no se ha medido el rendimiento en otros idiomas.
- El autor declara explícitamente que no debe usarse en tareas críticas de seguridad.
- La integración con LLM externo de la aplicación Shtrih es independiente de estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/DiChat-models/Shtrih-motion-v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/DiChat-models/Shtrih-demo
- GitHub del proyecto: https://github.com/creategames027/shtrih
- Página del proyecto: https://creategames027.github.io/shtrih/
