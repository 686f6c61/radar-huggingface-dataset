# japan-opendata/ja-reading-tagger-v1

## Resumen

ja-reading-tagger-v1 es un modelo de etiquetado de tokens (token classification) especializado en asignar lecturas japonesas (furigana y pronunciación) a textos en japonés, resolviendo la ambigüedad de lectura de los homógrafos heterónimos (同形異音語) según el contexto. Lo desarrolla Japan Open Data Lab dentro de su serie de componentes de IA para japonés, y se construye sobre el modelo base sbintuitions/modernbert-ja-130m, una arquitectura ModernBERT adaptada al japonés con 132,5 millones de parámetros.

El problema que resuelve es concreto: en japonés, una misma grafía puede tener varias lecturas (por ejemplo, palabras como «人気», «上手» o «明日»), y los sistemas basados en diccionario no siempre aciertan cuál corresponde al contexto. Este modelo devuelve, para cada span del texto original, la lectura de superficie (para rúbricas) y la lectura de pronunciación (para síntesis de voz), sin reescribir el texto.

Es relevante ahora porque cubre una necesidad práctica en pipelines de TTS, accesibilidad y anotación lingüística con un modelo pequeño (1,1 GB de repositorio), licencia Apache 2.0 y exportación ONNX verificada. El autor declara superioridad frente a Sudachi y UniDic en la desambiguación de homógrafos, aunque reconoce que en texto real puro el diccionario Sudachi le supera ligeramente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base sbintuitions/modernbert-ja-130m |
| Parámetros totales | 132.556.074 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FP32 en ONNX (opset 17); no se incluye versión INT8 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer basado en ModernBERT, inicializado desde sbintuitions/modernbert-ja-130m (130M parámetros, licencia MIT). La tarea es token classification: para cada span del texto de entrada devuelve posición, superficie, lectura de superficie y lectura de pronunciación. No es un modelo generativo ni reescribe el texto: etiqueta sobre el original.

Los datos de entrenamiento se construyeron con material «comercialmente limpio»: textos de Aozora Bunko con derechos expirados, no traducidos y en kana nuevo; el corpus ROHAN4600 (CC0); y frases sintéticas generadas con Qwen3 (Apache 2.0) y verificadas inversamente con otro modelo. Las lecturas correctas se validaron íntegramente con SudachiDict (Apache 2.0) y UniDic (licencia BSD modificada). Se excluyeron materiales con condiciones incompatibles como JMdict, Wikipedia o BCCWJ. El catálogo de homógrafos cubre 135 palabras y 289 lecturas. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (poco probables en una tarea de etiquetado supervisado).

## Capacidades

- Asignación de lectura de superficie (furigana) y lectura de pronunciación por span de texto japonés.
- Desambiguación contextual de homógrafos heterónimos: el autor reporta 135 palabras y 289 lecturas en catálogo.
- Salida estructurada con posición, superficie, lectura de superficie y lectura de pronunciación.
- Inferencia en PyTorch y ONNX, con implementación de referencia incluida (examples/reading_tagger.py).
- Funcionamiento autónomo en staging: incluye inference_config.json y pron_map.json con el catálogo y el mapa de conversión de pronunciación.
- No cubre lecturas de nombres propios de persona (excluido explícitamente por el autor).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo japonés.

## Casos de uso

- Generación de furigana para textos japoneses: el modelo etiqueta cada span con su lectura de superficie, lo que permite renderizar rúbricas sobre el texto original sin reescribirlo, útil en materiales educativos y editoriales.
- Preprocesado para síntesis de voz (TTS): la lectura de pronunciación por span resuelve la ambigüedad de homógrafos antes de enviar el texto al motor TTS, evitando lecturas incorrectas en palabras como «明日» o «上手».
- Accesibilidad y lectores de pantalla: integrado en un pipeline de lectura asistida, aporta la pronunciación correcta contextualizada para usuarios con discapacidad visual.
- Anotación lingüística y corpus: como etiquetador rápido en CPU (unos 17,9 ms por frase en un i7-11700F, incluyendo tokenización y conversión de pronunciación), sirve para preanotar corpus japoneses antes de revisión humana.
- Enriquecimiento de motores de búsqueda o indexación: añadir lecturas permite indexar por pronunciación además de por grafía, mejorando la recuperación de documentos japoneses.
- Componente en aplicaciones de aprendizaje de japonés: mostrar la lectura contextual de una palabra dentro de una frase concreta, con distinción entre lectura de superficie y de pronunciación.
- Verificación de diccionarios y pipelines de normalización: usar el modelo como segunda opinión frente a Sudachi o UniDic en la desambiguación de homógrafos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (test sellado de 5.000 frases de Aozora Bunko, separado por obra y evaluado una sola vez):

| Evaluación | ja-reading-tagger-v1 | Sudachi Mode C | UniDic |
|---|---|---|---|
| Precisión por frase, test sellado completo | 0,9354 | 0,9308 | 0,9276 |
| Precisión por frase, solo texto real del test sellado | 0,9360 | 0,9432 | no disponible |
| Precisión por frase, frases sintéticas de homógrafos | 0,9187 | 0,5563 | no disponible |
| Conjunto solo de homógrafos (1.000 frases), por frase | 0,7230 | 0,5570 | no disponible |
| Conjunto solo de homógrafos, palabra individual | 0,7767 | 0,6136 | no disponible |

El autor señala además que una versión piloto de 1 época alcanzó 0,7520 en el conjunto de homógrafos, por encima de la versión final (0,7230), que prioriza el equilibrio en texto general. La versión ONNX (FP32) coincide exactamente con la de PyTorch en 200 casos de dev y 200 del test sellado.

## Requisitos de hardware

- VRAM estimada: muy baja; con 132,5 millones de parámetros en FP32 el modelo ocupa aproximadamente 0,5 GB de pesos, y el repositorio completo son 1,1 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090, y también funciona en CPU.
- El autor reporta inferencia en CPU de aproximadamente 17,9 ms por frase en un Intel i7-11700F (incluyendo tokenización y conversión de pronunciación).
- Despliegue: PyTorch y ONNX Runtime; la implementación de referencia está incluida en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de clasificación de esta escala).
- No se incluye versión INT8, por lo que la cuantización no está disponible de serie.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| ja-reading-tagger-v1 | ModernBERT encoder | 132,5 M | no disponible | Etiquetado de lectura contextual | Apache 2.0 |
| Sudachi (Mode C) | Analizador morfológico con diccionario | no disponible | no disponible | Lectura por diccionario | Apache 2.0 |
| UniDic | Diccionario morfológico | no disponible | no disponible | Lectura por diccionario | BSD modificada |

Frente a los analizadores basados en diccionario, el modelo gana en homógrafos contextuales (0,7230 frente a 0,5570 por frase) pero pierde ligeramente en texto real puro (0,9360 frente a 0,9432 de Sudachi). No se dispone de comparación con otros modelos neuronales de lectura japonesa en la información proporcionada.

## Limitaciones y advertencias

- No cubre lecturas de nombres propios de persona; el autor lo excluye explícitamente.
- En texto real puro, Sudachi supera ligeramente al modelo (0,9432 frente a 0,9360), por lo que la ventaja se concentra en homógrafos contextuales y frases sintéticas.
- La versión piloto de 1 época superó a la final en el conjunto de homógrafos (0,7520 frente a 0,7230): la versión publicada prioriza el equilibrio general.
- Solo soporta japonés; no hay capacidades multilingües.
- No es un modelo generativo: no sirve para generación de texto, código, matemáticas, visión ni tool calling.
- Riesgo de error en contextos no representados en el entrenamiento; conviene validar en el dominio de destino, especialmente en nombres propios y terminología técnica.
- No se incluye versión INT8, lo que limita optimizaciones de despliegue en entornos muy restringidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los materiales de entrenamiento (Aozora Bunko, ROHAN4600, Qwen3) si se redistribuye el modelo.
- La longitud de contexto no se especifica en la información disponible; debe comprobarse en inference_config.json antes de procesar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-reading-tagger-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-reading-tagger-v1/
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/japan-opendata/ja-reading-tagger-demo
- Perfil del autor: https://huggingface.co/japan-opendata
- Catálogo de la serie: https://jpopendata.jp/models/
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
