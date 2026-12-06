# HilbertRaum/Qwen3.5-4B-UD-Q4_K_XL-GGUF

## Resumen

Esta ficha describe un archivo GGUF cuantizado del modelo Qwen3.5-4B, publicado por HilbertRaum bajo el identificador `HilbertRaum/Qwen3.5-4B-UD-Q4_K_XL-GGUF`. No se trata de un modelo entrenado por HilbertRaum: es una copia sin modificar del archivo producido por Unsloth (repositorio `unsloth/Qwen3.5-4B-GGUF`, revision `e87f176479`), que a su vez cuantiza el modelo base `Qwen/Qwen3.5-4B`. El propósito de esta copia es servir como respaldo verificado (SHA-256 publicado) del archivo exacto que la aplicacion de escritorio HilbertRaum selecciona por defecto en equipos Apple Silicon con 8 a 11 GB de memoria.

El modelo base cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y esta orientado a generacion de texto conversacional. La cuantizacion UD-Q4_K_XL es una variante de 4 bits con calibracion mediante imatrix (matriz de importancia), un formato pensado para llama.cpp que busca preservar la calidad del modelo original reduciendo el peso del archivo hasta los 2,9 GB.

Su relevancia practica es doble: por un lado, ofrece a desarrolladores un punto de partida ligero para ejecutar un modelo de 4B en hardware de consumo; por otro, la model card aporta datos concretos de rendimiento (puntuacion de calidad de 76,9 sobre 100 en un banco de pruebas propio de 5.700 peticiones en aleman e ingles) que permiten situar el archivo frente a otras 28 variantes evaluadas con la misma metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, calibrada con imatrix); el repo contiene un unico archivo GGUF |
| Idiomas soportados | no disponible oficialmente; el benchmark propio evalua aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-UD-Q4_K_XL.gguf`, 2,9 GB, SHA-256 `b252c5610a42ca82d20fe2a12813e9d069eed89292907e26c783eeb0bc961bc7`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-4B en los datos proporcionados (si es un transformer denso, hibrido o MoE). Lo unico confirmado es el recuento de parametros (4.205.751.296) y que se trata de un modelo de generacion de texto con etiqueta `conversational`, lo que sugiere un ajuste orientado a dialogo. Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto al proceso de cuantizacion, el archivo es una variante UD (Unsloth Dynamic) Q4_K_XL generada por Unsloth con calibracion imatrix, un metodo que estima la importancia de cada capa o tensor para asignar precision de forma no uniforme y mitigar la perdida de calidad tipica de las cuantizaciones de 4 bits. El resultado es un GGUF de 2,9 GB compatible con llama.cpp, verificable por hash y sin modificaciones posteriores por parte de HilbertRaum.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servir el modelo detras de una API compatible con el esquema habitual de llama.cpp.
- Ejecucion local y completamente offline mediante llama.cpp y la aplicacion HilbertRaum.
- Soporte de plantillas de chat Jinja en llama.cpp (`--jinja`), necesario para el formato de conversacion del modelo.
- Capacidades multilingues: el banco de pruebas de HilbertRaum evalua aleman (75,3) e ingles (77,3); no hay lista oficial de idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional de escritorio offline: el archivo esta pensado para ejecutarse en la app HilbertRaum en equipos Apple Silicon con 8-11 GB de RAM, ofreciendo un chatbot local sin enviar datos a la nube; encaja por su tamano reducido (2,9 GB) y su requisito de 8 GB de RAM minimos.
- Prototipado rapido de aplicaciones de chat: con `llama-server -m ... --jinja -c 8192` se levanta un endpoint compatible con OpenAI en minutos, util para validar prompts y flujos antes de invertir en modelos mayores.
- Generacion de texto en ingles y aleman: la puntuacion de 77,3 en ingles y 75,3 en aleman en el benchmark de HilbertRaum lo hace adecuado para tareas de redaccion o resumen en esos dos idiomas.
- Despliegue en GPU de consumo con 5 GB de VRAM: segun la model card, el modelo corre completamente en tarjeta grafica a partir de 5 GB, lo que permite usarlo en portatiles con GPU discreta de gama media.
- Entornos con requisitos de privacidad: al ejecutarse en local y no requerir conexion, sirve para procesar texto sensible en equipos aislados.
- Pruebas de regresion y evaluacion de cuantizaciones: al estar publicado el SHA-256, es util como referencia fija para comparar calidad entre cuantizaciones Q4 frente al modelo original.
- Respaldo de disponibilidad en pipelines: al ser una copia verificada del archivo de Unsloth, garantiza que una build concreta de la aplicacion siga descargando exactamente el mismo binario aunque cambie el repositorio original.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark propio de HilbertRaum (29 archivos de modelo, siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecucion local con llama.cpp; una sola ejecucion por modelo, por lo que diferencias de uno o dos puntos no son significativas):

| Metrica | Resultado |
|---|---|
| Calidad global (0-100) | 76,9 |
| Aleman | 75,3 |
| Ingles | 77,3 |
| Posicion entre 29 archivos | 22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM minima segun la app: 8 GB; RAM recomendada: 16 GB.
- VRAM para ejecucion completa en GPU: a partir de 5 GB con los ajustes de inicio de la aplicacion.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 5 GB o mas de VRAM deberia bastar. Cabe en tarjetas de consumo como las RTX 3060 de 12 GB o superiores; no hay datos para modelos inferiores a 5 GB.
- Despliegue: llama.cpp (comando documentado: `llama-server -m Qwen3.5-4B-UD-Q4_K_XL.gguf --jinja -c 8192`), la app HilbertRaum y, por formato GGUF, cualquier runtime compatible con llama.cpp (Ollama, LM Studio, etc., aunque no se mencionan explicitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de 4B en la informacion proporcionada para establecer una comparativa con cifras. Como referencia interna, el propio benchmark de HilbertRaum situa este archivo en la posicion 22 de 29, con una calidad de 76,9 frente a las otras 28 variantes evaluadas, pero no se detallan los nombres ni los resultados de esas alternativas.

| Modelo | Parametros | Contexto | Calidad (benchmark HilbertRaum) | Licencia |
|---|---|---|---|---|
| Qwen3.5-4B-UD-Q4_K_XL (este archivo) | 4,2B | no disponible | 76,9 | Apache 2.0 |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo original: es una copia de un archivo de Unsloth. Cualquier problema de calidad deriva del modelo base o de la cuantizacion, no de HilbertRaum.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo en safetensors; no se cuantifica esa perdida en la informacion disponible.
- El benchmark citado es propio del publicador de la copia, con una sola ejecucion por modelo y sin intervalos de confianza; debe interpretarse con cautela.
- Solo se han evaluado dos idiomas (aleman e ingles); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de 4B: no hay datos de evaluacion de veracidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto real no se especifica; el ejemplo usa 8.192 tokens, pero no debe asumirse como limite maximo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una copia de respaldo, no una distribucion principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/Qwen3.5-4B-UD-Q4_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
