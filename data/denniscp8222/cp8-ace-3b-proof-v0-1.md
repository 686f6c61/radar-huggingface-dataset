# Denniscp8222/CP8-ACE-3B-Proof-v0.1

## Resumen

CP8-ACE-3B-Proof-v0.1 es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Denniscp8222 y publicado en Hugging Face bajo licencia MIT. El modelo se entrenó sobre el corpus propietario "ASIN-HHC / CP8 corpus v2" (46.364 ejemplos de entrenamiento y 500 de validación) durante 2.897 pasos en una Tesla T4 de Google Colab, y se distribuye exclusivamente como un único archivo GGUF cuantizado en Q4_K_M (1,80 GiB) para inferencia local con llama.cpp.

La finalidad declarada del autor es demostrar que el pipeline completo —entrenamiento LoRA, fusión del adaptador, cuantización, despliegue y prueba de humo— funciona de extremo a extremo sobre una base de 3B. La propia model card califica el resultado como "proof-of-training quality only, not production quality", y advierte de que la evaluación (`eval_loss`) devolvió NaN en todos los puntos de control y de que no existe ningún benchmark publicado. Es, por tanto, un artefacto de validación técnica y no un asistente de propósito general.

La arquitectura subyacente es la de Qwen2 (transformer denso con 36 bloques, dimensión de embedding 2.048, feed-forward 11.008, 16 cabezas de atención y 2 cabezas KV), con una ventana de contexto arquitectónica de 32.768 tokens según los metadatos del GGUF, aunque el despliegue verificado se realizó con 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, 36 bloques, embedding 2.048, FFN 11.008, 16 cabezas de atencion / 2 cabezas KV, vocabulario 151.936) |
| Parametros totales | Etiqueta de tamano "3B" en el GGUF; el recuento exacto no esta verificado en la informacion disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (maximo arquitectonico segun metadatos GGUF, RoPE freq_base 1.000.000); 2.048 tokens en el despliegue verificado |
| Tipos de cuantizacion | GGUF Q4_K_M (file_type 15, quantization v2); es la unica cuantizacion publicada |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT (modelo base Qwen2.5-3B-Instruct bajo Apache-2.0) |
| Formato de pesos | GGUF (`cp8-ace-3b-proof-Q4_K_M.gguf`, 1.929.902.752 bytes, SHA-256 `c7bfe4b63bcd06e6076da4f70dec661fadc2e304e3849d8dc8975e6186d3c2a7`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de la familia Qwen2. Sobre esa base se aplicó un ajuste LoRA con el corpus ASIN-HHC / CP8 v2 (46.364 ejemplos de entrenamiento, 500 de validación) durante 2.897 pasos, completado el 11 de diciembre de 2026 en Google Colab sobre una Tesla T4 en varias sesiones reanudadas. El adaptador se fusionó en la base y se exportó a GGUF Q4_K_M la misma noche. La pérdida de entrenamiento registrada descendió de 2,9821 en el paso 20 a 1,9806 en el paso 1.000, con un mínimo de 1,8163 en el paso 2.120 y 1,9554 en el paso 2.880; el valor de `train_loss` de 0,2601 que aparece en el registro se documenta como artefacto de promediado entre segmentos reanudados y no se cita como resultado.

No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias adicional. La evaluación (`eval_loss`) devolvió NaN en todos los puntos de control (500, 1.000, 1.500, 2.000, 2.500 y 2.897), un fallo reconocido y no resuelto en el registro de entrenamiento. La plantilla de chat es la ChatML del modelo base, con el texto de sistema por defecto de Qwen ("You are Qwen, created by Alibaba Cloud") salvo que se sobrescriba con un prompt de sistema. Los parámetros de muestreo embebidos en el GGUF son temperatura 0,7, top_p 0,8, top_k 20 y repeat penalty 1,05.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Respuesta con el marco conceptual del corpus ASIN-HHC (descrito en la model card como "HarmonyOS symbolic framework") cuando se le pregunta por ASIN-HHC, según la prueba de humo.
- Comportamiento ante preguntas trampa: en la prueba de humo respondió "unknown" a una pregunta sobre el hash de la cabecera del libro mayor en vivo, cuyo dato no estaba en su conocimiento (PASS en esa sonda).
- Capacidad general más allá de la prueba de humo: no establecida según la propia model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento (thinking), visión o audio: no disponible.

## Casos de uso

- Validación de pipelines de ajuste fino: el modelo sirve como referencia reproducible de un flujo completo LoRA → fusión → cuantización GGUF → despliegue en llama.cpp, útil para equipos que quieran verificar su propia cadena de herramientas antes de entrenar modelos mayores.
- Pruebas de integración de llama.cpp: el archivo GGUF con hash SHA-256 publicado permite comprobar la integridad de la descarga y validar el arranque de `llama-server` con una configuración conocida (`-c 2048`).
- Experimentos de evaluación de corpus propietarios: permite estudiar cómo un modelo de 3B absorbe (o no) el vocabulario y el marco de un corpus cerrado como ASIN-HHC, y medir el grado de olvido de la identidad original.
- Investigación sobre fallos de entrenamiento: el caso documenta un `eval_loss` NaN persistente y un artefacto de promediado en `train_loss` tras reanudaciones, lo que lo convierte en un ejemplo didáctico de diagnóstico de registros de entrenamiento.
- Pruebas de despliegue en entornos con recursos muy limitados: con 2,28 GiB de memoria en uso y ~6,7 tokens/s en CPU con 2 hilos, es adecuado para validar servidores de inferencia en VPS pequeños o contenedores de ~2,5 GiB.
- Evaluación de deriva de identidad: la prueba de humo muestra que el modelo se identifica como "a large language model trained by OpenAI", lo que permite diseñar experimentos sobre cuánto persiste la identidad del modelo base tras un ajuste LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existen puntuaciones de benchmark para esta build y que la capacidad general más allá de la prueba de humo "NOT ESTABLISHED".

Datos de rendimiento medidos en el host de despliegue (VPS OVH, llama.cpp server, solo CPU, 2 hilos, contexto 2.048, límite de memoria ~2,5 GiB):

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion | ~6,7 tokens/s | 37 tokens en 7,8 s de tiempo real (prueba de humo) |
| Memoria en uso | 2,28 GiB | De un limite de contenedor de 2,54 GiB |
| Perdida de evaluacion | NaN | En los puntos 500, 1.000, 1.500, 2.000, 2.500 y 2.897 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras de GPU; el archivo Q4_K_M ocupa 1,80 GiB (1.929.902.752 bytes) y en CPU usa 2,28 GiB de memoria.
- GPU recomendadas: no disponible; el despliegue verificado es solo CPU (2 hilos) y la model card indica que la GPU es opcional con descarga de capas, sin cifras.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del archivo (1,80 GiB) es compatible con GPUs de 4 GB o más, pero no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) es el único runtime verificado; otros runtimes compatibles con GGUF pueden leer el formato, pero no se ha probado su compatibilidad con este archivo.
- Latencia y throughput: ~6,7 tokens/s en CPU con 2 hilos y contexto 2.048; no hay otras mediciones.
- Configuración mínima verificada: CPU con al menos 4 GB de RAM libre, `llama-server -m cp8-ace-3b-proof-Q4_K_M.gguf -c 2048 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CP8-ACE-3B-Proof-v0.1 | Etiqueta 3B | 32.768 arquitectonico / 2.048 desplegado | Sin benchmarks; `eval_loss` NaN; solo prueba de humo | MIT | GGUF Q4_K_M unico, 0 descargas, 0 likes |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | 32.768 | Benchmarks publicados por el autor original (no disponibles en esta ficha) | Apache-2.0 | Multiples formatos y cuantizaciones |
| Otros fine-tunes de 3B sobre Qwen2.5 | Variable | 32.768 | No disponible | Variable | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada, más allá del propio modelo base. El modelo base Qwen2.5-3B-Instruct ofrece la misma arquitectura y contexto con licencia Apache-2.0 y soporte de una comunidad amplia; este fine-tune añade el corpus ASIN-HHC pero no aporta métricas que permitan comparar su rendimiento.

## Limitaciones y advertencias

- Calidad de prueba de entrenamiento, no de producción: la propia model card lo califica como "proof-of-training quality only, not production quality" y no como un asistente de propósito general.
- Identidad no aprendida: en la prueba de humo el modelo afirmó ser "a large language model trained by OpenAI"; la plantilla de chat por defecto sigue nombrando a Qwen y a Alibaba Cloud.
- Evaluación fallida: `eval_loss` devolvió NaN en todos los puntos de control, sin resolución documentada.
- Sin benchmarks: no existen puntuaciones de MMLU, HumanEval, GSM8K ni similares; la capacidad general no está establecida.
- Contexto real limitado: aunque la arquitectura admite 32.768 tokens, solo se ha probado con 2.048; los contextos intermedios no se evaluaron.
- Idioma: solo inglés según la model card; no hay evidencia de capacidades multilingües.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la única sonda de conocimiento mostró una respuesta correcta ("unknown") ante un dato ausente.
- Licencia MIT: permite uso comercial, pero el modelo base es Apache-2.0 y conviene conservar las atribuciones correspondientes.
- Advertencia explícita del autor: no es el modelo histórico CP8 de 2025.
- Sin adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Compatibilidad de runtimes: solo llama.cpp está verificado; no se garantiza el funcionamiento en otros motores GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Denniscp8222/CP8-ACE-3B-Proof-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (runtime verificado): no se proporciona enlace en la información disponible.
