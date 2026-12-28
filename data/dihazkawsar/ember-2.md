# dihazkawsar/Ember-2

## Resumen

Ember-2 es un modelo multimodal pequeno (vision-lenguaje) desarrollado por MD Hasnat Ibn Kawsar Dihaz, un autor individual con sede en Bangladesh. Parte de Ember-1, un modelo de lenguaje compacto de arquitectura MoE estilo DeepSeek-V4.1-Flash con un backbone de 438M de parametros y ventana de contexto de 256K tokens, al que anade comprension de imagenes mediante un codificador visual congelado de 32 capas y un alineador espacial 3x3. El checkpoint publicado en BF16 contiene 920,9M de parametros en total (lenguaje, vision y alineador) y un drafter especulativo DFlash2 de 44M de parametros y 15 tokens en el directorio `dflash2/`.

El modelo resuelve el problema de disponer de un VLM con contexto largo (256K) y decodificacion especulativa acelerada para ejecucion local y entornos edge, con cuantizaciones GGUF de 1 a 16 bits disponibles en un repositorio separado. Es relevante ahora por su propuesta poco habitual: combinar un MoE pequeno con un codificador de vision congelado, un drafter especulativo DFlash2 integrado en `llama.cpp` y licencia MIT, lo que facilita su uso en prototipos y despliegues on-device.

Los datos de entrenamiento se apoyan en LLaVA-ReCap-558K, ChartQA y the_cauldron (subconjunto `ai2d`) para el alineamiento vision-lenguaje, y en el dataset propio `master-sft-15k-refined-v1` (14.964 sesiones) mas 1.500 filas de replay de imagenes para el ajuste supervisado. Todo ello dentro de un experimento de investigacion con un numero de descargas muy bajo (55) y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (estilo DeepSeek-V4.1-Flash) con codificador visual de 32 capas y alineador espacial 3x3; drafter especulativo DFlash2 aparte |
| Parametros totales | 920.906.000 (checkpoint combinado: lenguaje + vision + alineador) |
| Parametros activos | no disponible (el backbone de Ember-1 se describe como MoE de 438M) |
| Longitud de contexto | 256K tokens (segun tags y descripcion de Ember-1) |
| Tipos de cuantizacion | BF16 en este repo; GGUF de 1 bit a 16 bits en `dihazkawsar/Ember-2-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), `model.safetensors`; GGUF en repo separado; drafter en `dflash2/` |

## Arquitectura y entrenamiento

El modelo hereda de Ember-1 una arquitectura de mezcla de expertos (MoE) inspirada en DeepSeek-V4.1-Flash, con un backbone de lenguaje de 438M de parametros y soporte de contexto de 256K tokens. A esa base se le acopla un codificador visual DeepSeek-V4.1 de 32 capas que permanece congelado durante el entrenamiento, y se entrena exclusivamente un alineador espacial 3x3 sobre 10.000 pares imagen-texto procedentes de LLaVA-ReCap-558K, ChartQA y the_cauldron (`ai2d`). El checkpoint resultante suma 920.906.000 parametros en BF16, unificando lenguaje, vision y alineador en un unico `model.safetensors`.

El ajuste posterior consiste en dos epocas sobre las 14.964 sesiones de `dihazkawsar/master-sft-15k-refined-v1`, reforzadas con 1.500 filas de replay de imagenes para mitigar el olvido de las capacidades visuales. La innovacion tecnica destacable es la sustitucion de la cabeza DSpark de 5 tokens de Ember-1 por un drafter DFlash2 de 3 capas y 44M de parametros que predice 15 tokens, pensado para acelerar la decodificacion especulativa dentro de `llama.cpp`. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantillas de chat mediante `apply_chat_template`.
- Comprension de imagenes: la tarea declarada en el pipeline es `image-text-to-text`, con entrada conjunta de imagen y texto.
- Razonamiento visual sobre graficos, diagramas y contenidos de tipos presentes en ChartQA y the_cauldron (`ai2d`), como graficos y esquemas cientificos.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificacion especulativa acelerada mediante el drafter DFlash2 de 15 tokens, con GGUFs de borrador publicados aparte.
- Ejecucion local y en dispositivos edge gracias a su tamano reducido y a las cuantizaciones GGUF (1 a 16 bits).
- No consta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente visual de escritorio o edge: el modelo cabe en GPUs de consumo con cuantizacion GGUF y se ejecuta en `llama.cpp`, permitiendo responder preguntas sobre capturas o imagenes locales sin salir del dispositivo.
- Analisis de graficos y tablas en informes: el entrenamiento con ChartQA y the_cauldron (`ai2d`) le permite extraer tendencias y datos de figuras y diagramas en articulos tecnicos.
- Busqueda y resumen sobre documentos largos con imagenes intercaladas: su contexto de 256K tokens permite ingerir manuales o articulos extensos y responder consultas que mezclan texto e imagenes.
- Prototipado rapido de pipelines VLM: al disponer de safetensors BF16 con `trust_remote_code` y GGUF con `mmproj`, es util para validar arquitecturas multimodal en entornos de investigacion antes de escalar a modelos mayores.
- Generacion de codigo asistida con contexto visual: en escenarios donde se aporta una captura de un error, un diagrama de arquitectura o una interfaz, el modelo puede proponer funciones o correcciones de codigo sencillas.
- Demostraciones locales de decodificacion especulativa: el par modelo + drafter DFlash2 en GGUFs permite evaluar el impacto del drafter de 15 tokens en throughput dentro de `llama.cpp`.
- Chat conversacional en ingles con historial largo: su ventana de 256K tokens admite seguimiento de conversaciones multi-turno extensas con contexto persistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 de 920,9M de parametros ocupa aproximadamente 1,9 GB de peso en disco, por lo que la inferencia BF16 necesita alrededor de 3 a 5 GB de VRAM, incluyendo margen para activaciones y el drafter DFlash2.
- En cuantizaciones GGUF (de 1 a 16 bits) el consumo se reduce drasticamente; las variantes de 4 y 8 bits deberian caber holgadamente en GPUs de consumo, aunque no se aportan cifras concretas en la documentacion disponible.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 sera suficiente (RTX 3060, RTX 4060, GTX 1660 6 GB); en GPUs profesionales como A100 o H100 el modelo quedara ampliamente sobredimensionado en memoria y su rendimiento estara limitado por latencias de kernel.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` para BF16; `llama.cpp` para GGUF con `mmproj` y decodificacion especulativa DFlash2. No consta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember-2 | 920,9M totales (backbone 438M) | 256K | MoE multimodal (vision-lenguaje) | MIT | Hugging Face, GGUF en repo aparte |
| Ember-1 | 438M (backbone) | 256K | MoE texto solo | MIT | Hugging Face |
| SmolVLM-256M / 500M | 256M / 500M | no disponible | VLM standard | Apache-2.0 | Hugging Face |
| Qwen2-VL-2B | 2,2B | no disponible | VLM standard | Apache-2.0 | Hugging Face |

La comparativa se limita a modelos de la misma franja (VLM pequenos orientados a edge). Ember-2 destaca por su contexto declarado de 256K y el drafter especulativo especifico, mientras que SmolVLM y Qwen2-VL tienen mayor respaldo de benchmarks publicos. Los datos de los modelos alternativos se muestran solo como referencia general; no se dispone de comparativas de rendimiento medidas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un experimento de investigacion: el propio autor indica que se comprueben hechos, matematicas y codigo antes de usarlo.
- Riesgo de repeticion en decodificacion codiciosa: se recomienda muestreo con `temperature=0.6`, `top_p=0.95` y `repeat_penalty=1.1`.
- Sesgos y alucinaciones: no hay evaluacion publicada de sesgos ni de tasas de alucinacion; el ajuste SFT con un dataset propio de 14.964 sesiones puede introducir sesgos del dataset.
- Idioma: solo se declara ingles; no hay soporte verificado de castellano ni de otros idiomas.
- Comprension visual limitada por el entrenamiento: el alineador se entrena con 10.000 pares y el ajuste SFT usa solo 1.500 filas de replay de imagenes, lo que puede degradar las capacidades visuales en casos fuera de dominio (graficos, OCR, documentos complejos).
- Licencia MIT sin restricciones de uso comercial, pero asociada a un repo con muy poca adopcion (55 descargas, 0 likes) y sin validacion externa.
- Requiere `trust_remote_code=True` en `transformers` para arquitectura personalizada (`custom_code`), lo que implica revisar el codigo remoto antes de desplegarlo en produccion.
- No consta soporte de tool calling, agentes ni modos de razonamiento explicito, lo que limita su uso en pipelines complejos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dihazkawsar/Ember-2
- Cuantizaciones GGUF y drafters: https://huggingface.co/dihazkawsar/Ember-2-GGUF
- Version texto previa (Ember-1): https://huggingface.co/dihazkawsar/Ember-1
- Dataset SFT: dihazkawsar/master-sft-15k-refined-v1
- Dataset LLaVA-ReCap-558K: https://huggingface.co/datasets/lmms-lab/LLaVA-ReCap-558K
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Dataset the_cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
