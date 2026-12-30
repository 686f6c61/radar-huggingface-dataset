# jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA-GGUF es un adaptador LoRA publicado por el usuario jadaspecialist en formato GGUF (205 MiB) y PEFT, disenado para aplicarse sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF. El modelo base es un transformer hibrido de atencion ternaria de 1,76 bits con arquitectura Qwen3.8-27B, orientado a ejecucion local en menos de 8 GB de VRAM.

El adaptador persigue corregir cuatro modos de fallo detectados en el base durante flujos agenticos: deriva de parametros en llamadas a herramientas, violaciones de rutas relativas en flujos de edicion de codigo, salidas finales excesivamente verbosas con cortes a 4K tokens de razonamiento y bucles de repeticion en modo greedy. Segun la model card, con el adaptador aplicado se alcanza un 0% de error en el benchmark Torture-100 de tool calling, se reduce la longitud de respuesta final entre 3,4x y 3,6x y se mejora la precision global de razonamiento en +8,67 pp (de 68,0% a 76,7%).

Es relevante porque demuestra que es posible mejorar de forma sustancial el comportamiento agentico de un modelo ternario extremadamente comprimido sin recuantizar los pesos base, manteniendo compatibilidad byte a byte con los tres formatos GGUF oficiales del base (PTQ1_0, PQ2_0 y Q2_0, con o sin -mtp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion ternaria (base Qwen3.8-27B); el adaptador es un LoRA sobre pesos ternarios de 1,76 bits |
| Parametros totales | No disponible (la model card no verifica el recuento; el tag del repo indica 27B para el base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador GGUF de 205 MiB; base en formatos ternarios PTQ1_0, PQ2_0 y Q2_0 (1,76 bits), con o sin -mtp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA) y safetensors PEFT |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer hibrida de atencion ternaria con pesos de 1,76 bits, derivada de Qwen3.8-27B. El adaptador SwiftZero-v4 es un LoRA (PEFT) que se aplica sobre esos pesos sin modificarlos ni recuantizarlos: segun la model card, el fichero FULL-LoRA GGUF funciona de forma identica byte a byte con los tres formatos oficiales de PrismML porque todos son reempaquetados sin perdida de los mismos pesos ternarios.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para el adaptador. La model card describe el entrenamiento del LoRA como orientado a corregir fallos concretos observados: deriva de parametros en argumentos SQL y de codigo multilinea, expansion de abreviaturas ("NYC" a "New York City"), alucinacion de campos obligatorios ausentes, prefijos de ruta erroneos (`/` o `..`) en flujos `read_file -> edit_file -> run_tests`, verbosidad excesiva en respuestas finales y espirales de repeticion con temperatura 0.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort="medium"` en las evaluaciones).
- Tool calling y function calling con llamadas en paralelo, esquemas anidados y recuperacion de errores de validacion de esquema en conversaciones multi-turno.
- Uso de etiquetas XML nativas para llamadas a herramientas (`<parameter=...>` y `<tool_call>`), segun la descripcion de los benchmarks.
- Flujos agenticos de edicion de codigo: lectura de ficheros, edicion y ejecucion de pruebas con rutas relativas correctas.
- Generacion de codigo (Python, SQL) y matematicas (evaluado en AIME 2026 y GPQA-Diamond).
- Capacidad de abstenerse: rechaza inventar parametros obligatorios ausentes y responde directamente sin emitir llamada a herramienta cuando no procede.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo con ejecucion de herramientas: el adaptador reduce el error en operaciones de herramientas reales del 10,83% al 0,83% en 40 flujos y 120 operaciones, lo que lo hace adecuado para pipelines `read_file -> edit_file -> run_tests` con pytest.
- Atencion a agentes de repositorio en produccion: la suite Suite-46 de llamadas multi-turno (279 llamadas en 19 turnos de depuracion de repositorio) registra un 0,36% de errores, util para asistentes de depuracion sobre codigo existente.
- Integracion con bases de datos mediante SQL: el adaptador elimina la mutacion de cadenas SQL multilinea y la inyeccion de clausulas LIMIT dentro del texto cuando el limite es un parametro entero separado, caso de uso directo en agentes de analitica.
- Despliegue local en portatiles o estaciones con menos de 8 GB de VRAM: el base ternario con el adaptador de 205 MiB cabe en GPU de consumo con llama.cpp, util para asistentes personales sin servidor.
- Orquestacion de herramientas en paralelo con entidades exactas: se probo la fidelidad literal de entidades ("NYC" sin expandir) en llamadas simultaneas, relevante para agentes de reservas o logistica.
- Razonamiento cientifico con respuestas concisas: la precision en GPQA-Diamond pasa del 61,67% al 76,67% con la mitad de tokens de salida, adecuado para copilotos de investigacion y QA tecnico.
- Generacion de codigo en CI/CD: HumanEval al 98,33% (59/60) con salidas finales 3,6 veces mas cortas, util para asistencia donde el coste de tokens de salida importa.
- Agentes resistentes a bucles de repeticion: la suite de estres de 12 tareas reales (Python, herramientas, matematicas y DevOps) paso con 0 bucles y un promedio de 62,4 tok/s.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `reasoning_effort="medium"`, temperatura 0,6, top_p 0,95, top_k 20 y penalizacion de presencia 0,4-0,5:

| Benchmark | Bonsai 2.5 27B base | SwiftZero-v4 |
|---|---:|---:|
| Torture-100 (tool calling, 100 items) | 90/100 (10,0% err) | 100/100 (0,00% err) |
| Live Executable Tools (40 flujos / 120 ops) | 27/40 (10,83% err) | 39/40 (0,83% err) |
| Suite-46 multi-turno (279 llamadas) | No disponible | 0,36% (1 err) |
| HumanEval (60 problemas) | 95,00% (57/60) | 98,33% (59/60) |
| GPQA-Diamond (60 problemas) | 61,67% (37/60) | 76,67% (46/60) |
| AIME 2026 (30 problemas, tope 4K) | 26,67% (8/30, 22 cortes) | 33,33% (10/30, 19 cortes) |
| Razonamiento global (150 problemas) | 68,00% (102/150, 590,1 s) | 76,67% (115/150, 345,4 s) |

Desglose Torture-100 por categoria (base frente a SwiftZero-v4): `single_strict` 20/20 frente a 20/20; `parallel_multi` 19/20 frente a 20/20; `code_multiline` 7/15 frente a 15/15; `nested_schema` 15/15 frente a 15/15; `error_recovery` 10/10 frente a 10/10; `abstain_missing` 9/10 frente a 10/10; `abstain_no_tool` 10/10 frente a 10/10.

Suite de estres de 12 tareas reales: 12/12 aprobadas, 0 bucles, media de 62,4 tok/s. Ejemplos: `code_ttl_lru_cache` (PASS, 380 tokens, 6,0 s), `code_debug_intervals` (PASS, 468 tokens, 7,4 s), `code_csv_aggregator` (PASS, 215 tokens, 3,3 s) y `tool_parallel_nyc_miami` (PASS, 102 tokens, 1,6 s).

## Requisitos de hardware

- El adaptador LoRA ocupa 205 MiB en GGUF, por lo que el requisito dominante es la VRAM del modelo base ternario.
- La model card indica que el base en su conjunto es un modelo local de menos de 8 GB; el paquete completo LoRA + base `Q2_0-mtp` pesa 7,36 GiB.
- No se incluya inferencia de un tamano de pesos distinto al reportado: el recuento de parametros esta sin verificar.
- Cabe en GPU de consumo con al menos ~8 GB de VRAM (comprobado en flujos reales con llama.cpp), aunque la model card no enumera modelos de GPU concretos.
- Opciones de despliegue: llama.cpp y llama-cpp-python; el adaptador PEFT (safetensors) permite tambien la ruta con PEFT/transformers, sin datos de vLLM, TGI ni Ollama proporcionados.
- Rendimiento observado en las pruebas del autor: 62,4 tok/s de media en la suite de estres; el Torture-100 completo paso de 30,6 s a 18,0 s (1,7x mas rapido) y el conjunto de razonamiento de 150 problemas de 590,1 s a 345,4 s (1,71x mas rapido).
- Latencia y throughput conocidos se refieren al entorno de evaluacion del autor; el hardware concreto no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Contexto | Tool calling | Licencia |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-SwiftZero-v4 (adaptador) | Base 27B (recuento sin verificar) + LoRA 205 MiB | GGUF y PEFT, base 1,76 bits ternarios | No disponible | 0% err en Torture-100 | Apache 2.0 |
| Ternary-Bonsai-2.5-27B base (prism-ml) | 27B segun tag | GGUF PTQ1_0, PQ2_0, Q2_0 | No disponible | 10,0% err en Torture-100 | No disponible en la informacion | 
| Alternativas de menos de 8 GB no ternarias | No disponible | GGUF Q4 | No disponible | No disponible | No disponible |

No hay en la informacion proporcionada comparativas frente a modelos de terceros; la unica comparacion documentada es contra el propio base de PrismML, sobre los mismos pesos ternarios sin desplegar.

## Limitaciones y advertencias

- Los benchmarks han sido evaluados por el autor del adaptador, no por terceros independientes.
- El modelo hereda las limitaciones del base ternario de 1,76 bits: en AIME 2026 solo alcanza el 33,33% y sigue habiendo 19 cortes en el tope de 4.096 tokens, lo que indica que el razonamiento matematico largo sigue sin estar resuelto.
- La model card advierte de que los modelos ternarios pueden entrar en espirales de repeticion de tokens con temperatura 0 o con muestreo sin penalizacion; el adaptador reduce el problema pero conviene usar penalizacion de presencia (0,4-0,5) y parametros de muestreo.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo; la evaluacion se ha hecho en ingles segun los benchmarks citados.
- El recuento de parametros del repo esta marcado como sin verificar y el tamano nominal de 27B procede del nombre; no debe inferirse VRAM a partir de ese dato.
- Licencia Apache 2.0 con base_model_relation: adapter; el uso comercial del adaptador queda condicionado por la licencia del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-30; no existe validacion comunitaria del paquete en la fecha de la ficha.
- El adaptador esta disenado para los formatos GGUF de PrismML; aplicar el PEFT safetensors a otra variante cuantificada o a otro modelo base no esta soportado ni documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA-GGUF
- Repo de solo LoRA (205 MiB GGUF + PEFT): https://huggingface.co/jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
