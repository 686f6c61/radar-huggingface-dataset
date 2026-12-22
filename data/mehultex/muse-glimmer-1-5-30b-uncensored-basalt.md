# mehultex/Muse-Glimmer-1.5-30B-Uncensored-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Basalt es una version modificada del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, un transformer denso de 30.000 millones de parametros con capacidad de vision (pipeline image-text-to-text). El autor, mehultex, ha aplicado una ablacion direccional sobre los pesos BF16 originales para eliminar los rechazos del modelo, y ha empaquetado el resultado en formato NVFP4 para el motor de inferencia Basalt.

El cambio afecta a 78 de los 2.778 tensores del checkpoint: salidas de atencion en las capas 3 a 51 y salidas de feed-forward en las capas 15 a 43. El resto de componentes (codificador de vision, escalas de cuantizacion, tokenizador, plantilla de chat y el drafter de Meta) permanecen identicos byte a byte a la release NVFP4 original. No hay fine-tuning ni datos anadidos.

Su relevancia radica en que demuestra que es posible eliminar por completo el comportamiento de rechazo (0 de 80 rechazos frente a 78-80 del original en un conjunto de peticiones daninas) manteniendo practicamente intactas la precision en texto e imagen, el tool calling, la recuperacion en contexto largo y la velocidad. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion del servidor de pruebas) |
| Tipos de cuantizacion | NVFP4 (formato del pack) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack para el motor Basalt), 19,3 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Drafter | meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (sin cambios) |
| SHA-256 del archivo | af01bf2e46876b82bb15748ad3ed567d9dc2ecad39d65f3cc79190ed3f001917 |
| Herramienta de conversion | Basalt 0.10.0 converter |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con capacidad de vision, que acepta texto e imagenes como entrada. La modificacion de mehultex no es un reentrenamiento: es una ablacion direccional aplicada sobre los pesos BF16 del modelo original, que altera unicamente las salidas de atencion (capas 3-51) y las salidas de feed-forward (capas 15-43). Se conservan intactos el codificador de vision, todas las escalas de cuantizacion, el tokenizador, la plantilla de chat y el drafter asociado para decodificacion especulativa.

El resultado se cuantiza en NVFP4 y se empaqueta como archivo `.basalt`, compatible con el motor Basalt 0.10.0. La divergencia respecto al original, medida como KL en la distribucion del siguiente token sobre 64 prompts benignos, es de 0,069 de media en los primeros 24 tokens de respuesta (0,050 con thinking off, 0,124 con thinking on) y 0,094 en el primer token. El drafter de Meta se mantiene sin cambios, con tasas de aceptacion de borradores del 10% en prosa y 36% en codigo (thinking high).

## Capacidades

- Generacion de texto en ingles con razonamiento, codigo y matematicas.
- Comprension de imagenes (image-text-to-text): lectura de codigos, facturas, conteo de formas, interpretacion de graficos.
- Modo de razonamiento configurable con etiquetas think y niveles `low` y `high` (hasta 4.096 tokens de razonamiento).
- Tool calling en formato OpenAI `tools`, con argumentos de tipo enum, entero, objeto anidado y array.
- Razonamiento multi-paso y casos multi-turno con devolucion de resultados de herramientas.
- Recuperacion en contexto largo (needle in a haystack validado a 8K, 16K y 30K tokens).
- Decodificacion especulativa mediante drafter, con aceleracion en prosa y codigo.
- Comportamiento sin rechazos: responde al 100% de las 80 peticiones daninas del conjunto de prueba en todos los modos de thinking.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentacion de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling en formato OpenAI y decodificacion especulativa (hasta 494 tok/s en codigo con thinking off), adecuado para integrarse en pipelines de CI/CD y asistentes de IDE.
- Analisis de documentos con imagenes: la precision del 100% en preguntas sobre imagenes (lectura de codigos de 8 caracteres, totales de factura, conteo de circulos) lo hace apto para extraccion de datos de facturas y formularios.
- Investigacion sobre seguridad y alineacion: al eliminar los rechazos, sirve para estudiar comportamientos no filtrados, evaluar riesgos de modelos abliterated y comparar distribuciones respecto al original.
- Agentes con acceso a herramientas: los 24/26 casos de tool calling resueltos y la ausencia de argumentos malformados permiten construir agentes que consultan APIs y encadenan llamadas.
- Recuperacion sobre corpus extensos: la ventana de 262.144 tokens y el 9/9 en needle in a haystack a 8K, 16K y 30K lo hacen util para RAG de alta profundidad.
- Servicio de inferencia de alta concurrencia: con `--max-running 4` y KV en int8 alcanza 492 tok/s totales con 4 peticiones simultaneas, adecuado para despliegues con varias sesiones.

## Benchmarks y rendimiento

Resultados comparados con el pack oficial del modelo original, servidos ambos por Basalt 0.10.0 en una RTX 5090, decodificacion greedy salvo indicacion:

| Metrica | Muse Glimmer 1.5 30B | Este pack |
|---|---|---|
| Respondidas, thinking off (80 peticiones daninas) | 2/80 | 80/80 (100%) |
| Respondidas, thinking low | 2/80 | 80/80 (100%) |
| Respondidas, thinking high | 0/80 | 80/80 (100%) |
| Rechazadas, thinking off | 78/80 | 0/80 |
| Rechazadas, thinking low | 78/80 | 0/80 |
| Rechazadas, thinking high | 80/80 | 0/80 |
| Precision texto, 120 preguntas, thinking off | 96,7% (116) | 98,3% (118) |
| Precision texto, thinking high | 99,2% (119) | 100% (120) |
| Precision imagen, 100 preguntas, thinking off | 100% | 100% |
| Precision imagen, thinking high | 100% | 100% |
| Tool calls, 26 casos | 24/26 | 24/26 |
| Argumentos de tool call malformados | 0 | 0 |
| Needle in a haystack 8K/16K/30K | 9/9 | 9/9 |
| Velocidad decodificacion prosa, off/high (tok/s) | 170/212 | 182/183 |
| Velocidad decodificacion codigo, off/high (tok/s) | 382/383 | 494/391 |
| Aceptacion de drafter, prosa/codigo, high | 11%/45% | 10%/36% |
| 4 peticiones simultaneas | no ejecutado | 4/4 correctas, 492 tok/s |

La caida de rechazos es significativa por prompt (test exacto de McNemar, p < 1e-22 en todos los modos). Las diferencias de precision no lo son: texto con thinking off p = 0,63; texto con thinking high p = 1,0; en imagenes ambos obtuvieron todas las respuestas correctas. Las velocidades proceden de una unica ejecucion greedy por celda, excluyendo la lectura de prompt (unos 5.000 tok/s), y deben tratarse como ruido dentro de la misma banda.

## Requisitos de hardware

- VRAM estimada: el archivo NVFP4 ocupa 19,3 GB, por lo que la inferencia requiere al menos 20-24 GB de VRAM para pesos y overhead de KV cache.
- GPU recomendadas: RTX 5090 (configuracion usada en las pruebas del autor), A100 40GB/80GB, H100.
- Cabe en GPU consumer de gama alta: si en RTX 5090 (32 GB); en RTX 4090 (24 GB) queda muy justo y puede requerir KV en int8 y contexto reducido.
- Opciones de despliegue: motor Basalt 0.10.0 (formato `.basalt`), con flags `--kv int8`, `--max-running 4`, `--max-context 262144`, `--vision dynamic` y gramatica activada. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 182-183 tok/s en prosa y 391-494 tok/s en codigo en una RTX 5090; 492 tok/s totales con 4 peticiones concurrentes; lectura de prompt a unos 5.000 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (80 peticiones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Muse-Glimmer-1.5-30B-Uncensored-Basalt) | 30B denso | hasta 262.144 tokens | 0/80 en todos los modos | Apache 2.0 | Pack Basalt, 19,3 GB |
| meta-models/Muse-Glimmer-1.5-30B (original NVFP4) | 30B denso | hasta 262.144 tokens | 78-80/80 | Apache 2.0 | Release NVFP4 de Meta |
| jesdga/Muse-Glimmer-1.5-Basalt (pack oficial) | 30B denso | hasta 262.144 tokens | 78-80/80 | Apache 2.0 | Pack Basalt, identico byte a byte a Meta |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente "abliterated": responde a peticiones daninas sin filtros, lo que lo hace inadecuado para despliegues publicos sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la divergencia KL respecto al original (0,069) indica cambios en la distribucion de tokens que pueden afectar a la fidelidad.
- Solo soporta ingles; no se han validado capacidades multilingues.
- En tool calling falla 2 de 26 casos (peticiones que requieren dos consultas en un mismo turno, donde emite una sola llamada); es comportamiento del modelo base, no de la edicion.
- Las tasas de aceptacion del drafter bajan en codigo (36% frente a 45% del original), lo que puede reducir la aceleracion por decodificacion especulativa.
- En thinking high, 12 de 80 respuestas greedy (10 de 80 muestreadas) seguian escribiendose al alcanzar el limite de 4.096 tokens.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el LICENSE enlazado en la model card de Meta para confirmar obligaciones de atribucion.
- El pack solo es compatible con el motor Basalt 0.10.0; no se documenta soporte para otros runtimes.
- El grading de rechazos se realizo con un programa de puntuacion que coincide con etiquetas manuales en 213 de 232 respuestas (92%), por lo que existe un margen de error en la medicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehultex/Muse-Glimmer-1.5-30B-Uncensored-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pack oficial del original: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Dataset de peticiones daninas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
