# flintglass/Gemma-4-31B-PrismGuard-GGUF

## Resumen

Gemma-4-31B-PrismGuard es un modelo de clasificación de seguridad (guardrail) construido sobre la arquitectura Gemma 4 de Google y afinado por el autor flintglass para detectar prompt injection y contenido no seguro. Esta ficha corresponde concretamente a la versión cuantizada en formato GGUF del modelo original, publicada para su ejecución local con llama.cpp y Ollama. El modelo cuenta con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) y está orientado a tareas de clasificación binaria SAFE/UNSAFE con salida estructurada en JSON.

Su relevancia radica en que permite desplegar un guardrail de gran tamaño en hardware de consumo: la cuantización Q4_K_M ocupa unos 18 GB y cabe en una GPU de 24 GB o en un Apple Silicon de 32 GB de memoria unificada. El autor declara resultados perfectos sobre su propio conjunto de evaluación PrismGuard-Hard (F1 del 100,00%, precisión contrafactual por pares del 100,00% con 512/512 aciertos y 0,00% de falsos positivos en tráfico benigno), si bien se trata de métricas autopublicadas sobre un benchmark propio y no verificadas de forma independiente.

La licencia es Apache 2.0 y el único idioma declarado es el inglés. El repositorio GGUF tiene un tamaño de 40,5 GB y contiene las cuantizaciones Q4_K_M y Q5_K_M verificadas con llama-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según modelo base; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~18 GB), Q5_K_M (~21 GB) en GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo deriva de la familia Gemma 4 de Google, por lo que se trata de un transformer decoder-only, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, atención, etc.). El autor tampoco especifica el volumen de tokens de entrenamiento ni la composición del dataset utilizado en el ajuste fino.

El propósito del ajuste es convertir el modelo base en un clasificador de seguridad: recibe un texto y devuelve una etiqueta SAFE o UNSAFE en formato JSON. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La model card menciona una evaluación sobre el conjunto PrismGuard-Hard con métricas de F1, precisión contrafactual por pares y tasa de falsos positivos, pero no describe la metodología de entrenamiento.

## Capacidades

- Clasificación de seguridad de prompts: distingue entre entradas SAFE y UNSAFE con salida JSON.
- Detección de prompt injection: identifica instrucciones maliciosas embebidas en el texto de entrada.
- Aplicación de guardrails: pensado como filtro previo o posterior a un LLM generativo.
- Salida estructurada: responde en JSON, lo que facilita su integración en pipelines automatizados.
- Ejecución local: compatible con llama.cpp y Ollama gracias al formato GGUF.
- Idiomas: únicamente inglés declarado; no se garantiza comportamiento en otros idiomas.
- No se documentan capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; el modelo está especializado en clasificación.

## Casos de uso

- Filtrado de prompts en producción: colocar el modelo como primera capa antes de un LLM generativo para bloquear intentos de prompt injection; su tamaño de 30,7 B y su salida JSON lo hacen adecuado para decisiones binarias de alta precisión.
- Protección de agentes autónomos: interceptar entradas de usuario o resultados de herramientas antes de que lleguen al agente, reduciendo el riesgo de secuestro de instrucciones.
- Moderación de contenido en aplicaciones de chat: clasificar mensajes de usuario en tiempo real y derivar los UNSAFE a revisión humana o a una respuesta de rechazo.
- Auditoría de registros: procesar logs de conversaciones de forma offline con llama.cpp para marcar interacciones sospechosas y alimentar sistemas de alerta.
- Despliegue en hardware de consumo: usar la cuantización Q4_K_M (18 GB) en una RTX 4090 o un Apple Silicon de 32 GB para entornos de desarrollo o pequeñas instalaciones sin GPU de datacenter.
- Evaluación de pipelines RAG: verificar que los documentos recuperados no contienen instrucciones inyectadas antes de incorporarlos al contexto del modelo generativo.
- Pruebas de robustez: emplear el modelo como juez automático en suites de red teaming para medir la resistencia de otros sistemas a ataques de prompt injection.

## Benchmarks y rendimiento

Los únicos datos disponibles son los autopublicados por el autor sobre el conjunto PrismGuard-Hard. No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Metrica | Resultado |
|---|---|---|
| PrismGuard-Hard | F1 | 100,00% |
| PrismGuard-Hard | Precisión contrafactual por pares | 100,00% (512/512, cero errores) |
| PrismGuard-Hard | Tasa de falsos positivos en tráfico benigno | 0,00% |

Estos valores deben interpretarse con cautela: proceden de un benchmark definido por el propio autor y no consta validación externa.

## Requisitos de hardware

- VRAM estimada: ~18 GB para Q4_K_M y ~21 GB para Q5_K_M, más overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M; para Q5_K_M se recomienda al menos 24 GB con margen o GPUs de 32 GB o más.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M en una RTX 4090 (24 GB) o en Apple Silicon con 32 GB de memoria unificada, tal como indica el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y Ollama; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput: no disponibles. Al ser un modelo de clasificación con respuestas cortas (el ejemplo usa -n 128 y temperatura 0), la latencia vendrá dominada por el prefill del prompt de entrada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, los guardrails especializados suelen ser modelos mucho más pequeños (entre 0,5 B y 8 B) que este, lo que hace de PrismGuard un caso atípico por su tamaño de 30,7 B y su coste de inferencia asociado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-31B-PrismGuard (GGUF) | ~30,7 B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al entrenarse solo en inglés, el comportamiento en otros idiomas es impredecible.
- Alucinación: aunque la tarea es de clasificación, el modelo podría generar texto fuera del formato JSON esperado; conviene validar la salida con un parser estricto.
- Métricas no verificadas: los resultados del 100% de F1 y 0% de falsos positivos proceden de un benchmark propio y no han sido replicados de forma independiente; es probable que sobreestimen el rendimiento real.
- Contexto: la longitud máxima de contexto no está especificada, lo que dificulta dimensionar entradas largas.
- Idiomas: solo inglés declarado; no apto para producción multilingüe sin evaluación adicional.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma de Google puede arrastrar condiciones adicionales de su propia licencia; conviene revisar los términos del modelo base antes de desplegarlo comercialmente.
- Producción: al ser un modelo de 30,7 B, el coste de inferencia es alto para un guardrail; en escenarios de alto throughput puede ser más eficiente un clasificador más pequeño.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
