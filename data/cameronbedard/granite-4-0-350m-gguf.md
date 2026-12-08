# cameronbedard/granite-4.0-350m-GGUF

## Resumen
Este repositorio contiene conversiones a formato GGUF del modelo IBM Granite 4.0 en su variante de 350 millones de parametros (352.379.904 parametros reales segun los safetensors del modelo base). Lo publica el usuario cameronbedard, no IBM, y esta pensado para el proyecto academico CodePRISM. La relevancia practica es que IBM no publica GGUF oficiales de esta variante, por lo que estas conversiones permiten ejecutar el modelo en llama.cpp y herramientas compatibles sin pasar por el pipeline de conversion.

El modelo base, ibm-granite/granite-4.0-350m, es un transformer denso de la familia Granite 4.0 de IBM, disenado para generacion de texto y tareas conversacionales con un coste computacional muy bajo. La model card indica que la configuracion de origen declara GraniteMoeHybridForCausalLM con las 28 capas en modo atencion y 0 expertos, de modo que el modelo se comporta como denso; el conversor escribe la arquitectura como "granite" (densa) en los metadatos GGUF.

El interes de esta ficha es doble: por un lado, documenta una conversion no oficial con hashes verificables y tres niveles de cuantizacion (F16, Q8_0 y Q4_K_M); por otro, advierte de que el modelo base es pequeno (350M) y de que los datos publicados sobre su entrenamiento, idiomas y benchmarks son escasos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (config de origen: GraniteMoeHybridForCausalLM con 28 capas de atencion y 0 expertos; GGUF declarado como "granite") |
| Parametros totales | 352.379.904 |
| Parametros activos | no disponible (no es MoE en la practica: 0 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion propia desde safetensors del modelo base) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Granite 4.0 de IBM. Segun la model card de esta conversion, la configuracion de origen declara GraniteMoeHybridForCausalLM con 28 capas configuradas como atencion y ningun experto, lo que en la practica equivale a un transformer denso. El conversor de llama.cpp (convert_hf_to_gguf.py en el commit f6d944f6) genera metadatos con arquitectura "granite" y conserva claves granite.ssm.* no utilizadas, un residuo de la definicion hibrida del modelo original.

La conversion se hizo con --outtype f16 y la cuantizacion con llama-quantize (build 12849, commit 84250b88e) a partir del GGUF F16. La model card verifica que la tokenizacion GGUF coincide con la del tokenizer de Hugging Face en 40 prompts muestreados de CodePRISM ConDefects. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno (tag "conversational" en el repo).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Ejecucion local mediante llama.cpp y herramientas que consumen GGUF.
- Tokenizacion verificada frente al tokenizer original en una muestra de prompts de codigo.
- Capacidades de codigo: no confirmadas de forma especifica en la informacion disponible, aunque el proyecto de origen (CodePRISM) trabaja con prompts de defectos de codigo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso
- Prototipado local en equipos sin GPU: la variante Q4_K_M ocupa 236.985.792 bytes (unos 226 MiB), por lo que puede ejecutarse en CPU en portatiles convencionales con llama.cpp para pruebas de integracion.
- Experimentacion academica: el repositorio se creo para el proyecto CodePRISM, de modo que sirve como base reproducible para experimentos con prompts de defectos de codigo, con hashes SHA-256 publicados para verificar la integridad de los ficheros.
- Clasificacion y etiquetado de texto a gran escala: con 350M parametros y cuantizacion Q8_0 (378.138.048 bytes, unos 361 MiB), es viable procesar lotes grandes en CPU con un coste energetico bajo.
- Generacion de texto auxiliar en aplicaciones embebidas: el modelo cabe en dispositivos con poca memoria y puede integrarse como generador de resumenes cortos o respuestas plantilla.
- Pruebas de pipelines de inferencia: util para validar flujos con llama.cpp, Ollama u otros runners compatibles con GGUF antes de escalar a modelos mayores de la familia Granite.
- Evaluacion comparativa de cuantizaciones: al ofrecer F16, Q8_0 y Q4_K_M del mismo modelo, permite medir la perdida de calidad y el ahorro de memoria entre niveles en un caso controlado.
- Filtrado previo en sistemas de recuperacion: puede usarse como modelo de reranking ligero o de expansion de consultas en arquitecturas RAG de bajo coste, aunque su calidad en tareas complejas no esta documentada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: F16 requiere aproximadamente 0,7 GB de pesos; Q8_0 unos 0,38 GB; Q4_K_M unos 0,24 GB. A esto hay que sumar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU pura. No se dispone de datos de rendimiento en A100 o H100 para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; el tag "endpoints_compatible" sugiere uso con endpoints tipo TGI o similares, aunque no se detalla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-350m (GGUF, esta conversion) | 352.379.904 | no disponible | Apache 2.0 | GGUF no oficial en este repo |
| ibm-granite/granite-4.0-350m (original) | 352.379.904 | no disponible | Apache 2.0 | Safetensors en Hugging Face |
| Otras variantes Granite 4.0 de mayor tamano | no disponible en la informacion | no disponible | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias
- Conversion no oficial: IBM no publica GGUF de esta variante; la calidad de la conversion depende del script y la build de llama.cpp empleados.
- Metadatos residuales: el GGUF conserva claves granite.ssm.* no utilizadas y declara arquitectura "granite" densa, lo que puede confundir a herramientas que inspeccionen los metadatos.
- Modelo de 350M parametros: su capacidad de razonamiento, codigo y conocimiento factual es limitada en comparacion con modelos de mayor tamano; no es adecuado para tareas que exijan alta precision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en un modelo de este tamano.
- Idiomas y contexto: no se documentan en la informacion disponible, por lo que no se puede garantizar un comportamiento multilingue ni una ventana de contexto concreta.
- Sesgos: no documentados en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la atribucion y el copyright original pertenecen a IBM; los ficheros son una forma modificada del modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la procedencia y los hashes antes de usarlo en produccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/cameronbedard/granite-4.0-350m-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Revision del modelo base citada: bd8a1497065c0d6ba1ef19af6b0d2b14bacf71c2
- llama.cpp (conversor y cuantizador): https://github.com/ggml-org/llama.cpp
- Commit del conversor citado: f6d944f6d5d3fd08e21414811d592a68d1f2c558
- Build del cuantizador citada: llama-b12849-bin-win-cpu-x64 (commit 84250b88e)
