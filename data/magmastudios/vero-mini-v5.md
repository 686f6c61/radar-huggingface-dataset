# MagmaStudios/VERO-Mini-V5

## Resumen

VERO-Mini-V5 es un modelo de chat de 8.000 millones de parametros publicado por Magma Studios, obtenido mediante un ajuste fino con LoRA (r=32, α=64) sobre la base Qwen/Qwen3-8B y publicado con el adaptador fusionado en pesos safetensors estandar. Forma parte de la familia VERO junto a VERO-Coder (7B), VERO-Mini-V4-Expanded (3B) y VERO-Mini-V3 (1.5B), y esta orientado a conversacion bilingue espanol/ingles, razonamiento matematico paso a paso y generacion y depuracion de codigo.

El entrenamiento se realizo con QLoRA en 4 bits (nf4 con doble cuantizacion) sobre una GPU Google Colab T4 de 15 GB, con 600 pasos, batch efectivo de 16, longitud maxima de 1.024 tokens y un dataset propio de 16.808 conversaciones (16.472 de entrenamiento y 336 de validacion) repartidas entre matematicas, codigo y chat bilingue. La ventana de contexto declarada es de 4.096 posiciones, aunque el entrenamiento se hizo con 1.024.

Su relevancia radica en que demuestra un flujo de ajuste fino reproducible en hardware de consumo (una T4) con un dataset documentado y deduplicado frente al conjunto de test de GSM8K, y en que publica resultados de evaluacion medidos sobre su propia copia cuantizada a 4 bits. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8B (aproximado, segun la model card); 87,3 M parametros entrenables durante el ajuste (1,05 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de posicion; entrenado con 1.024 tokens |
| Tipos de cuantizacion | 4-bit nf4 con doble cuantizacion usada en entrenamiento; existe una copia publicada en 4 bits (MagmaStudios/VERO-Mini-V5-4bit) |
| Idiomas soportados | Espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards estandar); incluye directorio lora_adapter/ con el adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros, y se ajusta mediante LoRA con rango 32, α=64 y dropout de 0,05 aplicado sobre las siete proyecciones (q, k, v, o, gate, up y down), lo que da 87,3 millones de parametros entrenables. La base se carga en 4 bits nf4 con doble cuantizacion para caber en una T4 de 15 GB, y el adaptador resultante se fusiona en los pesos antes de publicar los shards safetensors.

El dataset de ajuste consta de 16.808 conversaciones en formato de mensajes: 16.472 de entrenamiento y 336 de validacion. Se reparten en 5.774 ejemplos de matematicas y razonamiento resueltos paso a paso con respuesta en formato `#### N`, 5.717 de codigo y web (Python, JavaScript, HTML/CSS, depuracion y paginas completas) y 5.317 de chat bilingue espanol/ingles con instrucciones, formato e identidad del modelo. Por idioma, 14.048 filas estan en ingles y 2.760 en espanol. Antes del entrenamiento se deduplico el conjunto contra el split de evaluacion de matematicas del benchmark utilizado, con coincidencia exacta, normalizada y por shingles de 8 palabras, de modo que ninguna fila del test llega al entrenamiento. El ajuste se ejecuto en 600 pasos con batch efectivo de 16 (2 x 8), longitud maxima de 1.024 tokens, tasa de aprendizaje 1e-4 con schedule coseno y 3 % de warmup, alcanzando una perdida final de 0,72 en 74 minutos de T4. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con plantilla de chat propia y soporte del parametro enable_thinking de la base Qwen3.
- Razonamiento matematico paso a paso con formato de respuesta `#### N`, orientado a problemas de aritmetica y algebra de nivel escolar (GSM8K).
- Generacion de codigo en Python, JavaScript, HTML y CSS, incluyendo depuracion y creacion de paginas web completas.
- Seguimiento de instrucciones, control de formato y conocimiento de su propia identidad (VERO-Mini-V5).
- Conversacion multiturno en formato de mensajes (role/content).
- Capacidad de razonamiento en cadena (CoT) evaluada en modo 5-shot.
- No se documentan capacidades de vision, audio, tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente de chat bilingue espanol/ingles: el modelo gestiona conversaciones multiturno en los dos idiomas del dataset (2.760 filas en espanol y 14.048 en ingles) con una ventana de 4.096 tokens, adecuada para dialogos de varias intervenciones sin truncar el historial.
- Tutoria de matematicas escolares: con 5.774 ejemplos de resolucion paso a paso y un resultado de 85,29 en GSM8K, puede explicar problemas aritmeticos desglosando cada operacion y cerrando con la respuesta en formato `#### N`.
- Generacion de codigo en pipelines de desarrollo: los 5.717 ejemplos de Python, JavaScript, HTML y CSS permiten usarlo para completar funciones, generar paginas web completas o proponer correcciones sobre fragmentos de codigo.
- Depuracion asistida de errores: el bloque de codigo del dataset incluye depuracion, por lo que el modelo puede recibir un fragmento con un fallo y proponer una version corregida con explicacion del cambio.
- Prototipado en hardware de consumo: al ser un modelo de 8B con copia publicada en 4 bits, se puede desplegar en una unica GPU de gama media para demos locales, pruebas de integracion o entornos de desarrollo sin infraestructura dedicada.
- Clasificacion y reescritura de texto con formato: los 5.317 ejemplos de chat bilingue incluyen seguimiento de instrucciones y control de formato, utiles para tareas de normalizacion, resumen o transformacion de textos en espanol e ingles.
- Evaluacion comparativa de ajustes finos: al publicar dataset, adaptador LoRA y resultados de GSM8K sobre la copia 4-bit, sirve como referencia reproducible para comparar tecnicas de QLoRA en T4.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| GSM8K | exact-match (flexible-extract) | 85,29 | test, 1.319 muestras, 5-shot CoT, decodificacion greedy, sobre la copia 4-bit publicada |
| GSM8K | strict-match | 84,84 | test, 1.319 muestras, 5-shot CoT, decodificacion greedy, sobre la copia 4-bit publicada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Los datos de GSM8K se midieron sobre MagmaStudios/VERO-Mini-V5-4bit, la copia cuantizada que carga el Space, no sobre los pesos safetensors sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: aproximadamente 5-6 GB para los pesos mas la cache KV; en 8 bits, en torno a 9-10 GB; en fp16/bf16, alrededor de 16 GB.
- GPU recomendadas: la model card documenta que el entrenamiento QLoRA cupo en una Google Colab T4 de 15 GB; para inferencia en bf16 se recomienda una A100 40 GB, H100 o una RTX 4090 de 24 GB; en 4 bits cabe en una RTX 3060 de 12 GB o una T4.
- Cabe en GPU de consumo: si, en configuracion cuantizada a 4 bits en tarjetas de 8 GB o mas; en bf16 completo requiere 16 GB o mas.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), text-generation-inference y endpoints compatibles segun los tags del repositorio; el formato safetensors permite convertir a GGUF para llama.cpp u Ollama, aunque no se documenta una conversion oficial.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Mini-V5 | 8B | 4.096 tokens (entrenado con 1.024) | GSM8K 85,29 flexible-extract / 84,84 strict-match (copia 4-bit) | Apache 2.0 | Hugging Face, adaptador LoRA incluido |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| VERO-Coder | 7B | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (familia VERO) |
| VERO-Mini-V4-Expanded | 3B | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (familia VERO) |

La comparativa con alternativas externas de la misma categoria (modelos de chat de 7-8B bilingues espanol/ingles) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el dataset mezcla conjuntos publicos con licencias permisivas y un bloque propio, sin auditoria de sesgos descrita.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad factual ni de tasas de alucinacion; el ajuste se centra en matematicas, codigo y chat, no en conocimiento enciclopedico verificado.
- Limitacion de contexto: la ventana declarada es de 4.096 tokens, pero el entrenamiento se realizo con 1.024 tokens, por lo que el rendimiento en secuencias largas puede degradarse respecto a lo que sugiere la ventana nominal.
- Desequilibrio de idiomas: el dataset tiene 14.048 filas en ingles frente a 2.760 en espanol (aproximadamente 5:1), por lo que el espanol puede tener menor cobertura y calidad que el ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el dataset mezcla conjuntos publicos cuyos creditos estan en la tarjeta del dataset, por lo que conviene revisar las licencias de esas fuentes antes de redistribuir datos derivados.
- Caveat de evaluacion: los resultados de GSM8K se midieron sobre la copia cuantizada a 4 bits, no sobre los pesos safetensors sin cuantizar, y solo se reporta un benchmark.
- Caveat de produccion: no se documenta soporte de tool calling, function calling ni uso como agente; el modelo esta orientado a chat, matematicas y codigo, no a tareas de vision o audio.
- Trazabilidad: el repositorio registra 0 descargas y 1 like en el momento de la consulta, y la model card no detalla la composicion exacta de los conjuntos publicos utilizados en el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-Mini-V5
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Mini-V5-Dataset
- Copia cuantizada a 4 bits: https://huggingface.co/MagmaStudios/VERO-Mini-V5-4bit
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-Mini-V5/tree/main/lora_adapter
- Space de demostracion: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Perfil del autor: https://huggingface.co/MagmaStudios
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
