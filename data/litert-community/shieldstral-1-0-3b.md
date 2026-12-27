# litert-community/Shieldstral-1.0-3B

## Resumen

Shieldstral-1.0-3B en formato LiteRT-LM es la conversión de `mistralai/Shieldstral-1.0-3B`, un clasificador de seguridad y moderación de 3.000 millones de parámetros que responde a una única pregunta binaria (sí/no) sobre un documento en un solo pase de inferencia. Lo publica la comunidad `litert-community`, orientada a empaquetar pesos en el formato `.litertlm` de Google LiteRT-LM para ejecución local en dispositivos.

El modelo no es un chatbot: recibe una política de moderación en lenguaje natural en el momento de la inferencia (campos `<Instruct>`, `<Query>` y `<Document>`) y emite un veredicto de un solo token, por lo que un mismo checkpoint cubre políticas nuevas sin reentrenar. La conversión es relevante porque permite moderar contenido fully on-device en teléfonos, tablets, portátiles o Raspberry Pi, sin llamadas de red.

Se distribuyen variantes de solo texto (2,20-3,71 GiB) y multimodales texto+imagen con la torre de visión Pixtral (2,78 GB), cuantizadas a int4/int8. La licencia es Apache 2.0 y soporta 12 idiomas, entre ellos castellano, inglés, francés, alemán, chino, japonés, coreano, árabe y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral), con torre de visión Pixtral en las variantes multimodales |
| Parametros totales | 3B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 blockwise-32 (OCTAV) con embedding int8; int8 dinamico en tiempo de exportacion; tower de vision int8 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); variantes int4, int4 Mac GPU, int8, int4 vision y vision int4 GPU |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Shieldstral-1.0-3B`, un transformer denso de tipo Mistral que hereda la arquitectura de la familia Mistral junto con una torre de visión Pixtral en las variantes multimodales. Las imágenes se procesan a una resolución estática de 560×560 píxeles. La conversión publicada mantiene el embedder externalizado y cuantiza las matrices a int4 con bloques de 32 y la torre de visión a int8.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe un modo de razonamiento con etiquetas think. La innovación técnica principal de esta distribución no es la del modelo base sino el empaquetado: el formato `.litertlm` permite delegar todas las operaciones al backend de GPU o CPU de LiteRT-LM (la variante int8 reporta 1.187 operaciones delegadas en GPU de Galaxy S26), con un fichero específico para GPU de Mac (v0200) que reestructura el grafo para acelerar el prefill.

## Capacidades

- Clasificación de seguridad y moderación binaria: devuelve `yes` o `no` ante una pregunta sobre un documento.
- Política adaptable en inferencia: el criterio de moderación se define en lenguaje natural en el campo `<Instruct>`, sin reentrenamiento.
- Puntuación continua opcional: softmax sobre los logits de `yes` y `no` (umbral recomendado 0,5), a cambio de dos prefills con la API de scoring de LiteRT-LM.
- Multimodalidad (variantes vision): juicio de contenido sobre imágenes a 560×560 con la torre Pixtral.
- Multilingüe en 12 idiomas.
- Inferencia completamente local sin red en dispositivos de borde.
- No es un modelo conversacional: no mantiene conversaciones de múltiples turnos ni genera texto libre; su salida útil es de un token.

## Casos de uso

- Moderación de contenido en apps móviles sin conexión: el fichero int4 (2,20 GiB) corre en la GPU o CPU de un teléfono y permite filtrar comentarios de usuario con una latencia de TTFT inferior al segundo en un Galaxy S26.
- Filtrado de entradas de usuario en asistentes embebidos: se envía una pregunta binaria sobre el mensaje del usuario y se usa el veredicto para bloquear o permitir la petición sin exponer el mensaje a un servicio externo.
- Moderación de imágenes en dispositivos: la variante `vision_int4` (2,78 GB) permite juzgar contenido visual con la torre Pixtral en teléfonos y portátiles con GPU.
- Cumplimiento de normativas de privacidad: al ejecutarse on-device, los documentos sensibles no salen del dispositivo, lo que simplifica el cumplimiento de RGPD en clasificación de contenido.
- Filtrado en el borde de la red en Raspberry Pi o portátiles Linux/Windows: la variante int4 funciona en CPU sin aceleración dedicada, con un patrón de despliegue idéntico al de un servidor pequeño.
- Políticas dinámicas de moderación: personalizar el criterio en producción cambiando el texto de `<Instruct>` (por ejemplo, categorías de riesgo o nivel de estrictez) sin reentrenar ni redistribuir el modelo.
- Puntuación continua para umbrales ajustables: usar el softmax sobre los logits de `yes`/`no` para calibrar el nivel de bloqueo según la aplicación.
- Clasificación por lotes en documentos largos: el tamaño reducido del fichero int4 permitido por la cuantización permite clasificar múltiples documentos en un mismo dispositivo, cada uno en un contexto nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí se publican mediciones de rendimiento en dispositivo (edge-compat, variante `shieldstral-1.0-3b-int8`, LiteRT-LM 0.16.0, Galaxy S26):

| Configuracion | Decode | Prefill | TTFT | Observaciones |
|---|---:|---:|---:|---|
| GPU, texto int8 | 8,6 tok/s | 289 tok/s | 910 ms | 1.187 operaciones delegadas |
| CPU, texto int8 | 8,3 tok/s | 129 tok/s | 1,91 s | |
| GPU, vision int4 | no ejecutado | no ejecutado | no ejecutado | `engine_create_failed` |
| CPU, vision int4 | 1,9 tok/s | 33 tok/s | 7,48 s | |

En Apple M5 Max, el fichero `int4_mac_gpu_v0200` procesó un prompt de 1.024 tokens 1,25 veces más rápido que el fichero `int4`, con contexto de 4.096 tokens y LiteRT-LM 0.21.0.

## Requisitos de hardware

- VRAM/RAM estimada: variante texto int4, 2,20 GiB de fichero; Mac GPU int4, 2,18 GiB; int8, 3,71 GiB; vision int4, 2,78 GB.
- GPU de teléfono: integradas de Snapdragon (SM8850 del Galaxy S26) con LiteRT-LM; también probado en Pixel 9 Pro con contexto de 2.048 tokens.
- GPU de Mac: Apple Silicon con LiteRT-LM 0.20 o 0.21 para el fichero v0200; el fichero estándar funciona en cualquier Mac.
- CPU: funciona en teléfonos, portátiles y Raspberry Pi; las variantes int8 y vision int4 son considerablemente más lentas en CPU (1,9 tok/s y TTFT de 7,48 s en el caso vision).
- Cabe en cualquier GPU de consumo: no requiere A100/H100 ni VRAM superior a 4 GiB.
- Despliegue: runtime LiteRT-LM exclusivamente; el formato `.litertlm` no es GGUF, por lo que no se ejecuta en llama.cpp, Ollama, vLLM ni TGI. Existe demo web con WebGPU del fichero `int4`.
- Latencia y throughput: los valores reales están en la tabla de benchmarks; en teléfono, el decode ronda 8,3-8,6 tok/s, suficiente porque el veredicto es un solo token y el cuello de botella es el prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B (LiteRT-LM) | 3B | no disponible | TTFT 910 ms en GPU de Galaxy S26; 1,25× en M5 Max con fichero v0200 | Apache 2.0 | Hugging Face, formato `.litertlm` exclusivamente |
| mistralai/Shieldstral-1.0-3B | 3B | no disponible | es el modelo base sin cuantizar; benchmarks no disponibles | Apache 2.0 | Hugging Face (pesos originales Mistral) |
| LiteRT-LM (otros modelos de la comunidad litert-community) | variable | variable | no comparado en la informacion | varía | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del clasificador con alternativas de moderación, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre, conversaciones ni resúmenes; cualquier uso fuera de la clasificación binaria devuelve un veredicto incorrecto o inútil.
- Riesgo de alucinación en la clasificación: al ser un modelo de 3B y responder con un token, los falsos positivos y falsos negativos no son cuantificados en la información disponible; conviene calibrar con datos propios del dominio.
- En el demo web, la variante cargada es solo texto; no evalúa imágenes y cada documento debe ir en un chat nuevo.
- Las variantes vision int4 no llegaron a calf en GPU de Galaxy S26 (`engine_create_failed`), lo que apunta a problemas de compatibilidad del motor con esa configuración.
- La variante int8 está pensada para escritorio con memoria abundante; en CPU de móvil el rendimiento es muy bajo.
- Exclusivamente formato LiteRT-LM: no hay ficheros GGUF ni safetensors en este repositorio y no se pueden usar con los runtimes convencionales.
- La licencia Apache 2.0 permite uso comercial, pero la calidad de la moderación en producción no está verificada por benchmarks públicos.
- El modelo solo emite `yes` o `no` en inglés literal, aunque acepte 12 idiomas; la robustez multilingüe de la clasificación no está verificada en la información proporcionada.
- La lista de idiomas incluye 12 lenguas; no se describe cobertura más allá de esas.

## Enlaces

- [Hugging Face: litert-community/Shieldstral-1.0-3B](https://huggingface.co/litert-community/Shieldstral-1.0-3B)
- [Modelo base: mistralai/Shieldstral-1.0-3B](https://huggingface.co/mistralai/Shieldstral-1.0-3B)
- [Demo web LiteRT-LM](https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Shieldstral-1.0-3B)
- [Ficha de rendimiento edge-compat (int8)](https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-int8/CARD.md)
- [Ficha de rendimiento edge-compat (vision int4)](https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-vision-int4/CARD.md)
