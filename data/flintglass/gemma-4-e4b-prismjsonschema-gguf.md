# flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF

## Resumen

`Gemma-4-E4B-PrismJSONSchema-GGUF` es una coleccion de cuantizaciones GGUF para `llama.cpp` y Ollama del modelo `flintglass/Gemma-4-E4B-PrismJSONSchema`, un ajuste fino de la familia Gemma-4 orientado a la generacion de salidas estructuradas conformes a JSON Schema (borrador 2020-12). Lo publica el usuario `flintglass` bajo licencia Apache-2.0 y esta pensado para integrarse en pipelines que necesitan respuestas validas contra un esquema sin recurrir a gramaticas externas ni a post-procesado correctivo.

El modelo parte de un checkpoint Gemma-4-E4B (7.463.013.674 parametros segun los metadatos del Hub) y se ha especializado sobre el corpus `flintglass/PrismJSONSchema-Hard-Corpus`, con el que el autor reporta un 75,20 % de Pass@1 en ejecucion valida frente a esquemas Draft-2020-12 (12 casos) y un 91,40 % de esquemas validos, lo que supone +32,40 puntos respecto al modelo base. La distribucion en GGUF (Q4_K_M, Q5_K_M y Q8_0) permite ejecutarlo en GPU de consumo y en CPU con `llama.cpp` u Ollama, lo que lo hace relevante para despliegues locales de extraccion de datos y function calling con restricciones de esquema estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma-4; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (6,00 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp` y Ollama) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible mas alla de que el modelo deriva de la familia Gemma-4 (checkpoint E4B) y de que el repositorio contiene unicamente cuantizaciones GGUF del checkpoint `flintglass/Gemma-4-E4B-PrismJSONSchema`. El ajuste fino se ha realizado sobre `flintglass/PrismJSONSchema-Hard-Corpus`, un corpus orientado a generar documentos JSON que validan contra esquemas Draft-2020-12; el autor reporta una mejora de +32,40 puntos en Pass@1 respecto al modelo base, lo que indica un entrenamiento supervisado especifico para salidas estructuradas. No consta informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles con salida restringida a JSON Schema (Draft-2020-12).
- Generacion de salidas estructuradas validas contra esquemas complejos, con un 91,40 % de esquemas validos reportado por el autor.
- Soporte de conversacion multi-turno (tag `conversational` en el Hub).
- Integracion con `llama.cpp` y Ollama mediante cuantizaciones GGUF listas para usar.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No consta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Extraccion de datos estructurados desde texto libre: el modelo genera JSON conforme a un esquema definido por el usuario, lo que permite poblar bases de datos o APIs sin post-procesado manual; su entrenamiento especifico sobre JSON Schema lo hace adecuado para este escenario.
- Function calling en pipelines locales: al producir argumentos validos contra el esquema de la funcion, puede integrarse en agentes que ejecutan llamadas a herramientas en entornos con `llama.cpp` u Ollama.
- Validacion de formularios y APIs: generacion de payloads JSON que cumplen un contrato Draft-2020-12, util en pruebas automatizadas y generacion de fixtures.
- Despliegue en edge o en portatil: las cuantizaciones Q4_K_M (4,94 GB) y Q5_K_M (5,33 GB) caben en GPU de consumo y permiten ejecutar el modelo sin conexion a internet.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF:Q4_K_M` permite levantar el modelo en local para experimentar con esquemas antes de llevarlo a produccion.
- Generacion de respuestas estructuradas en asistentes conversacionales: el tag `conversational` y la salida JSON permiten mantener conversaciones multi-turno devolviendo objetos parseables por el cliente.

## Benchmarks y rendimiento

| Metrica | Resultado | Comparacion |
|---|---|---|
| All-12 Draft-2020-12 Exec Pass@1 | 75,20 % | +32,40 pts vs modelo base |
| Valid Schema | 91,40 % | no disponible |

Los datos provienen del autor en la model card; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M, 5,5-6,5 GB con Q5_K_M y 6,5-7,5 GB con Q8_0, segun el tamano de los ficheros GGUF (4,94 GB, 5,33 GB y 6,00 GB respectivamente) mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100; el modelo cabe en GPU de consumo de 8 GB o superior con Q4_K_M.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores que exponen endpoints compatibles).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa fiable con modelos comparables (mismo tamano o misma tarea de salida estructurada). Los unicos datos de comparacion publicados son frente al modelo base (`flintglass/Gemma-4-E4B-PrismJSONSchema`), con +32,40 puntos de Pass@1.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- El rendimiento reportado (75,20 % Pass@1, 91,40 % de esquemas validos) implica que una fraccion no despreciable de salidas puede no validar; en produccion conviene mantener validacion y reintentos.
- No se han publicado detalles de arquitectura, contexto ni datos de entrenamiento, lo que dificulta evaluar sesgos y comportamiento fuera de dominio.
- El modelo esta especializado en JSON Schema; su rendimiento en tareas generales de generacion de texto o codigo no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria.
- El contenido de la model card es responsabilidad del autor; los benchmarks no han sido verificados de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJSONSchema
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
