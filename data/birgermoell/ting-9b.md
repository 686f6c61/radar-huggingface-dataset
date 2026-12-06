# birgermoell/ting-9b

## Resumen

Ting 9B es un modelo de lenguaje de 9.094.607.872 parámetros desarrollado por birgermoell, orientado especificamente al sueco y su contexto cultural y social. Se construye mediante una unica ronda de ajuste supervisado (SFT) sobre el modelo base abierto OpenEuroLLM Prelude 9B, en su variante mid-train con contexto de 64K (rama `d2`, etapa 5, paso 13984). Responde en sueco por defecto y soporta llamada a herramientas.

El modelo resuelve el problema de la escasez de modelos abiertos con competencia real en sueco: el 44,7 % de los tokens de entrenamiento son suecos, e incluye datos de razonamiento traducidos, datos sinteticos suecos, uso de herramientas y datos de honestidad. La arquitectura es la del decodificador Prelude 9B, de estilo Qwen3, con vocabulario de 262K tokens, base RoPE de 9.000.000 y extension YaRN ×2 hasta 128K posiciones.

Es relevante ahora porque se publica como research preview con pesos completos en bf16 bajo licencia Apache-2.0, lo que permite inspeccion, ajuste posterior y cuantizacion libre. No obstante, el autor advierte explicitamente de que no ha sido evaluado para despliegue en produccion y de que no debe usarse como fuente de hechos sin verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 (Prelude 9B), RoPE base 9.000.000, YaRN ×2 a 128K posiciones |
| Parametros totales | 9.094.607.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K en el modelo base mid-train; 128K posiciones con YaRN ×2; el fine-tuning uso secuencias de maximo 32.768 tokens |
| Tipos de cuantizacion | GGUF (repositorio separado `ting-9b-GGUF`, p. ej. `q6_k`); pesos completos en bf16 |
| Idiomas soportados | sv, en, de, fr, es, it, pt, nl, da, fi, pl, cs, el, uk, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, casts de los pesos fp32 de entrenamiento) |

## Arquitectura y entrenamiento

Ting 9B es un transformer decoder denso de 9B parametros con vocabulario de 262.000 tokens, heredado del base OpenEuroLLM Prelude 9B, que fue mid-entrenado hasta 64K de contexto en la etapa 5 (rama `d2`: cooldown de 300B tokens con mas datos de razonamiento). El modelo base no estaba post-entrenado. Sobre el se aplico una unica ronda de SFT de 1.193 pasos sobre aproximadamente 1.140 millones de tokens, de los cuales 735 millones son supervisados y el 44,7 % son tokens en sueco.

Los datos de entrenamiento se renderizaron con la plantilla ChatML de OpenEuroLLM, se deduplicaron y se limitaron a 32.768 tokens por fila (las filas mas largas se rechazan, no se recortan). La perdida se calcula solo sobre tokens del asistente. Las filas de razonamiento se entrenan con el esquema traza, etiqueta de cierre think y respuesta, con la etiqueta de apertura think situada en el lado del prompt, de modo que el modelo no aprende a abrir un bloque de razonamiento sin que se le indique. No hubo DPO, RL ni fusion de pesos. Los pesos publicados son casts a bf16 de los pesos fp32 de entrenamiento.

## Capacidades

- Generacion de texto conversacional en sueco por defecto, con respuesta en el idioma del usuario.
- Razonamiento paso a paso mediante etiquetas think, con un interruptor de pensamiento en la plantilla de chat (aunque en las pruebas el modelo responde directamente incluso con el interruptor activo).
- Uso de herramientas y function calling, entrenado con datos especificos de tool use.
- Razonamiento multilingue con datos de replay, en los 15 idiomas declarados.
- Datos de honestidad incorporados en el SFT para declarar incertidumbre ante hechos no verificados.
- Capacidad de respuesta extensa y estructurada cuando se aplica el system prompt recomendado (mediana de 46 a unas 255 palabras en una prueba de ocho preguntas suecas con tres muestras cada una).
- No dispone de vision ni audio.

## Casos de uso

- Atencion al cliente en sueco: el modelo gestiona conversaciones multi-turno con contexto de hasta 64K tokens, adecuado para historiales de incidencia largos, y responde en sueco de forma nativa sin traduccion intermedia.
- Asistente administrativo para el sector publico sueco: con el system prompt recomendado produce respuestas extensas y estructuradas sobre legislacion y sociedad suecas, utiles como borrador que un humano revisa; el propio autor advierte de que no es fuente fiable de hechos sin verificacion.
- Agente con herramientas en local: el entrenamiento en tool use y function calling permite integrarlo en flujos que consulten APIs o bases de datos, con el modelo decidiendo que herramienta invocar.
- Generacion y revision de textos en sueco: redaccion de informes, resumenes y documentacion tecnica con registro formal, apoyandose en el vocabulario de 262K tokens para terminologia compuesta propia del sueco.
- Experimentacion e investigacion en PLN nordico: al ser Apache-2.0 con pesos bf16, sirve como punto de partida para ajuste fino adicional, evaluacion de sesgos en sueco o destilacion.
- Despliegue local en estaciones de trabajo: la version GGUF `q6_k` en Ollama permite probar chat sueco y razonamiento en hardware de consumo sin enviar datos a la nube.
- Traduccion y adaptacion cultural entre sueco y el resto de idiomas declarados, con especial utilidad en el par sueco-ingles y en las lenguas nordicas vecinas (danés, finés).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,2 GB solo para pesos (9.094.607.872 parametros × 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto moderado.
- Cuantizacion GGUF `q6_k`: en torno a 7,5 GB de pesos, con margen para cache KV en GPUs de 12-16 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo y serving concurrente; RTX 4090 (24 GB) para bf16 con contexto limitado o para GGUF de alta calidad; RTX 3090/4080 (16-24 GB) viables con cuantizaciones GGUF.
- Cabe en GPU de consumo: si, mediante GGUF (q6_k y cuantizaciones menores) en tarjetas de 12 GB o mas; en bf16 requiere 24 GB.
- Opciones de despliegue: `transformers`, vLLM, llama.cpp, Ollama (`ollama run birgermoell/ting-9b:q6_k`), text-generation-inference (tag `text-generation-inference` en el repo).
- Parametros de muestreo recomendados: temperatura 0,6, top-p 0,95, token de parada `<|im_end|>`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque linguistico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ting 9B | 9,09B | 64K (128K con YaRN) | Sueco y 14 idiomas europeos | Apache-2.0 | Pesos bf16 y GGUF en Hugging Face y Ollama |
| OpenEuroLLM Prelude 9B (base) | 9B | 64K (128K con YaRN) | Multilingue europeo | Apache-2.0 | Pesos en Hugging Face |
| Qwen3 8B | 8B (aprox.) | no disponible en esta ficha | Multilingue amplio | no disponible en esta ficha | Pesos en Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks de Ting 9B ni datos comparativos en la informacion proporcionada. La diferencia principal frente a su base es el SFT en sueco con datos de razonamiento y tool use; frente a modelos multilingues genericos, la ventaja declarada es la proporcion de tokens suecos en el entrenamiento (44,7 %).

## Limitaciones y advertencias

- Research preview: el autor indica explicitamente que no ha sido evaluado para despliegue y que no es una fuente de hechos fiable sin verificacion.
- Identidad no entrenada: sin system prompt responde "Jag är Prelude" y contesta de forma muy breve; el system prompt recomendado corrige el estilo y el nombre, pero el modelo en si no ha sido modificado.
- El modo de pensamiento no funciona como se espera: con el interruptor activo el modelo cierra el bloque de razonamiento de inmediato y responde directamente.
- En modo directo genera un bloque think vacio antes de la respuesta; Ollama y llama.cpp lo ocultan, pero en `transformers` hay que eliminarlo manualmente.
- Calidad mas alla de 32.768 tokens no probada: el fine-tuning uso secuencias de hasta esa longitud y el comportamiento en contextos mayores se hereda del base sin evaluar.
- Riesgo de alucinacion: los datos de honestidad no eliminan el riesgo; el autor recomienda verificar hechos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el entrenamiento esta fuertemente centrado en sueco (44,7 % de tokens), lo que puede degradar el rendimiento relativo en los otros 14 idiomas.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y el autor declina responsabilidad sobre el uso en produccion.
- Solo texto: sin capacidades de vision ni audio.
- Baja adopcion actual: 74 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/birgermoell/ting-9b
- Cuantizaciones GGUF: https://huggingface.co/birgermoell/ting-9b-GGUF
- Modelo base mid-train: https://huggingface.co/marianna13/prelude-9b-midtrain-stage5-64k-step13984
- Prelude base de OpenEuroLLM: https://huggingface.co/openeurollm/prelude-base
