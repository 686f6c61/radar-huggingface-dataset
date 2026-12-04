# Duckets/Inkling-2-Mini-Splash

## Resumen

Inkling-2-Mini-Splash es una compilación lista para Splash del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. Se trata de un modelo de arquitectura propietaria `inkling2_loop` con 26.388.641.280 parámetros totales y aproximadamente 3.400 millones de parámetros activos, lo que lo sitúa en la categoría de modelos de mezcla de expertos (MoE) de gran tamano pero coste de inferencia reducido. Admite una ventana de contexto de 1.000.000 de tokens y capacidades de visión (pipeline image-text-to-text), lo que lo hace apto para tareas de razonamiento de largo alcance y comprensión de imagenes.

Este repositorio concreto, publicado por el usuario Duckets, no es una conversión propia desde cero, sino una republicación del checkpoint MLX de 4 bits de lmstudio-community (revisión `af9152e5`, del 24 de noviembre de 2026), empaquetado en el formato que aceptan Splash y LM Studio. La diferencia clave frente al repositorio MLX plano es el sidecar `splash-prep.json`, que permite a Splash emparejar automáticamente el modelo borrador DFlash2 (`incoai/Inkling-2-Mini-DFlash2`) para decodificación especulativa al cargar.

Su relevancia actual radica en la combinación de contexto extremo (1M tokens), visión y un perfil de inferencia eficiente gracias a los pocos parámetros activos, todo bajo licencia Apache-2.0. El autor reporta 99,5 tok/s de decodificación en un Apple M5 Max con 128 GB, frente a los 86 tok/s de una conversión local equivalente, lo que justifica la elección del build de LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (MoE, segun parametros activos) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | ~3.400 millones |
| Longitud de contexto | 1.000.000 tokens (1.010.000 verificados) |
| Tipos de cuantizacion | 4 bits (NVFP4, group size 16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit), sidecar splash-prep.json |
| Tamano del repositorio | 34,6 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Modelo borrador | incoai/Inkling-2-Mini-DFlash2 (emparejado automaticamente) |

## Arquitectura y entrenamiento

La arquitectura es `inkling2_loop`, una variante de mezcla de expertos con 26.388 millones de parámetros totales y aproximadamente 3.400 millones activos por token, lo que reduce el coste computacional de cada paso de decodificación manteniendo una capacidad de representación propia de un modelo mucho mayor. El modelo incorpora un codificador visual para el procesamiento de entradas image-text-to-text y está disenado para razonamiento de largo alcance con una ventana de contexto de 1.000.000 de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación operativa de esta compilación es la integración con Splash (versión ≥ 1.3.1), que sirve checkpoints MLX directamente y empareja en tiempo de carga el modelo borrador DFlash2 para decodificación especulativa. El autor seleccionó el build de LM Studio frente a una conversión local tras una prueba comparativa: 99,5 tok/s frente a 86 tok/s de decodificación en la misma máquina y batería de pruebas. El checkpoint usa cuantización NVFP4 de 4 bits con grupo de tamano 16, lo que reduce el peso a 34,6 GB en disco.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de razonamiento extensas (el autor menciona trazas largas de reasoning).
- Razonamiento aritmético y matemático básico: verificado con 17 × 23 = 391 y √169 = 13.
- Comprensión de imagenes: verificado con imagenes solidas rojo, azul y verde identificadas correctamente.
- Procesamiento image-text-to-text (pipeline declarado).
- Contexto de 1.000.000 de tokens para documentos y conversaciones de gran longitud.
- Decodificación especulativa mediante el borrador DFlash2 emparejado automáticamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la información proporcionada.
- Capacidades multilingües: solo inglés (`en`) declarado.
- Capacidad especial: thinking mode implícito en las trazas de razonamiento; no se detalla el formato.

## Casos de uso

- Análisis de documentos extensos: con 1.000.000 de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas que requieran cruzar información distribuida a lo largo de cientos de miles de tokens, sin necesidad de fragmentación ni recuperación externa.
- Asistencia sobre imagenes y texto combinados: al ser image-text-to-text, sirve para tareas de descripción, extracción de información o respuesta a preguntas sobre capturas, diagramas o fotografías, integrándose en flujos donde el usuario adjunta una imagen y consulta en lenguaje natural.
- Razonamiento matemático y verificación: adecuado para resolver y comprobar operaciones paso a paso, como demuestran las pruebas aritméticas del autor, en entornos educativos o de validación de cálculos.
- Despliegue local en estaciones de trabajo Apple Silicon: gracias al formato MLX y a la cuantización de 4 bits (34,6 GB), puede ejecutarse en un Mac con 128 GB de memoria unificada, lo que permite prototipado y uso privado sin GPU dedicada ni servicios en la nube.
- Servicio de inferencia de alto rendimiento con Splash: mediante `splash serve --model Duckets/Inkling-2-Mini-Splash` se obtiene decodificación especulativa a ~99,5 tok/s, útil para aplicaciones interactivas que exigen baja latencia y contexto largo.
- Integración en LM Studio: el repositorio se puede colocar en el directorio de modelos y cargar con el runtime de Splash o el motor MLX, lo que facilita a desarrolladores probar el modelo en un entorno de escritorio con interfaz gráfica antes de llevarlo a producción.
- Procesamiento de conversaciones multi-turno largas: el contexto de 1M tokens permite mantener historiales de chat muy extensos con coherencia, útil en atención al cliente o asistentes personales que acumulan mucho contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados por el autor son de velocidad y verificaciones funcionales:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion (Splash 1.7.3) | ~99,5 tok/s | M5 Max, 128 GB, contexto 1.010.000 tokens |
| Decodificacion (conversion local comparable) | 86 tok/s | Misma maquina y bateria |
| Verificacion aritmetica | 17 × 23 = 391; √169 = 13 | M5 Max, 128 GB |
| Verificacion de vision | Imagenes solidas rojo/azul/verde identificadas | M5 Max, 128 GB |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint de 4 bits ocupa 34,6 GB en disco; en inferencia se necesita espacio adicional para el contexto KV, que con 1M tokens puede ser considerable. Una estimación conservadora exige al menos 48-64 GB de memoria unificada o VRAM para contexto moderado, y más para aprovechar la ventana completa.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon; el autor lo verifica en un M5 Max con 128 GB. Para GPU NVIDIA no se proporcionan instrucciones ni conversiones en este repositorio.
- Cabe en consumer GPU: no hay datos para GPUs de consumo tipo RTX 4090 (24 GB), que no podrían alojar el checkpoint de 34,6 GB sin cuantización adicional no disponible. En Apple Silicon, sí cabe en configuraciones de 64 GB o superiores, con 128 GB recomendado para contexto largo.
- Opciones de despliegue: Splash CLI (`splash serve --model Duckets/Inkling-2-Mini-Splash`), LM Studio (runtime Splash o motor MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~99,5 tok/s de decodificación en M5 Max con 128 GB y contexto completo, segun el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación rigurosa. La siguiente tabla recoge únicamente los datos disponibles del modelo y marca como no disponible lo que no se conoce:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Splash | 26,4B | ~3,4B | 1M | Apache-2.0 | MLX 4-bit |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (presumible) | ~3,4B (presumible) | 1M (presumible) | Apache-2.0 (presumible) | no disponible |
| lmstudio-community/Inkling-2-Mini-MLX-4bit | 26,4B (presumible) | ~3,4B (presumible) | 1M (presumible) | Apache-2.0 (presumible) | MLX 4-bit |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible; como modelo entrenado con datos web, es probable que herede sesgos de esos corpus, pero no hay evidencia concreta en la ficha.
- Alucinación: no se reportan tasas de alucinación ni evaluaciones de fiabilidad; el autor advierte que las trazas de razonamiento largas pueden entrar en bucles repetitivos en entornos de chat, y recomienda un repeat penalty de ~1,2 para estabilizarlas.
- Contexto: aunque la ventana es de 1M tokens, el coste de memoria del KV cache a esa longitud es elevado y puede limitar el despliegue en hardware modesto.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una republicación conviene conservar la atribución a Thinking Machines, LM Studio e Inco AI, tal como indica el autor.
- Producción: el repositorio está orientado a MLX y Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para servidores de inferencia convencionales, lo que restringe su uso en infraestructura de datacenter estándar.
- Dependencia de Splash: el emparejamiento automático del borrador DFlash2 requiere Splash ≥ 1.3.1; versiones anteriores no pueden servir este formato.
- Madurez: el repositorio tiene 0 likes y 798 descargas, y fue creado y actualizado en noviembre de 2026; es una compilación de terceros, no oficial del creador del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Inkling-2-Mini-Splash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build MLX de LM Studio: https://huggingface.co/lmstudio-community/Inkling-2-Mini-MLX-4bit
- Repositorio MLX plano del mismo autor: https://huggingface.co/Duckets/Inkling-2-Mini-MLX-4bit
- Modelo borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
