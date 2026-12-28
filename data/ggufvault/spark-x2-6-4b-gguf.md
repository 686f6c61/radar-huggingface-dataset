# ggufvault/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la versión cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje causal de 4.112 millones de parámetros (4,11B) desarrollado por XHToken y empaquetado para inferencia local por ggufvault. Resuelve el problema de desplegar un modelo conversacional de tamaño medio en hardware de consumo mediante cuantizaciones estáticas K-quant generadas con llama.cpp, eliminando la necesidad de GPU dedicada para su uso.

Se distribuye con cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y una ventana de contexto declarada de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo de tamaño reducido. La arquitectura es Spark2_5ForCausalLM, con plantilla de chat Jinja2 embebida en cada archivo GGUF y soporte para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en la combinación de licencia Apache 2.0, contexto de un millón de tokens y pesos abiertos en formato optimizado para ejecución local, lo que permite integrarlo como backend de agentes y asistentes conversacionales sin dependencia de API externa. El repositorio acumula 1.794 descargas desde su publicación el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformador causal, decodificador) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repositorio ggufvault/Spark-X2.6-4B-i1-GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base XHToken/Spark-X2.6-4B) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformador causal de decodificador pura, identificada como Spark2_5ForCausalLM, con 4.112.079.360 parámetros. La model card no documenta detalles sobre número de capas, dimensión de atención, mecanismo de atención empleado (lineal, GQA o similar) ni si existe mezcla de expertos; tampoco especifica el corpus de preentrenamiento, el número de tokens procesados ni si hubo fases de ajuste con RLHF, DPO o razonamiento por aprendizaje por refuerzo. El linaje declarado es XHToken/Spark-X2.6-4B-Base, del que deriva la versión conversacional.

La peculiaridad técnica más destacable es el mecanismo de razonamiento configurable mediante etiquetas think y el parámetro `reasoning_effort`, con dos niveles (`low` y `high`, por defecto `high`), gestionado a través de la plantilla de chat Jinja2 embebida en el GGUF. La plantilla define etiquetas de inicio y fin de secuencia personalizadas, un bloque de sistema por defecto ("you are a helpful assistant" más instrucciones de razonamiento) y un formato de sección de herramientas `## Tools` con contenido JSON serializado por herramienta, lo que habilita el uso de function calling.

Las cuantizaciones se generaron con llama.cpp mediante cuantización K-quant estática. El corpus de calibración es `bartowski_v6` en su variante GGUFVault v6 Hybrid (chat + herramienta + código + cadena de pensamiento), compuesto por el archivo `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se calibró con los parámetros `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración repartidos de forma estratificada entre dominios.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Modo de razonamiento configurable con etiquetas think y esfuerzo variable (`low` o `high`), controlado desde la plantilla, útil para tareas de cadena de pensamiento.
- Soporte de function calling y tool calling mediante el bloque `## Tools` con esquemas JSON de funciones.
- Capacidades de razonamiento matemático (el corpus de calibración incluye gsm8k) y de generación de código Python (incluye PythonCodeInstructions-18k).
- Soporte bilingüe inglés y chino; no se declaran otros idiomas.
- Ventana de contexto declarada de 1.048.576 tokens, apta para documentos extensos y conversaciones largas.
- Compatibilidad con los runtimes de inferencia local que consumen GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declaran capacidades de visión, audio, agentes autónomos ni búsqueda web.

## Casos de uso

- Asistente conversacional local en máquina de consumo: los pesos Q4_K_M y Q5_K_M se ejecutan en GPU con 8-16 GB de VRAM usando Ollama o LM Studio, lo que permite un asistente privado sin conexión a servicios externos.
- Análisis de documentos largos: la ventana declarada de 1.048.576 tokens permite cargar repositorios de código, contratos o transcripciones extensas en una sola pasada; el analista consulta el documento completo sin troceado previo.
- Integración como backend de herramientas en aplicaciones propias: la plantilla embebida espera el bloque `## Tools` con esquemas JSON, de modo que un desarrollador puede registrar funciones (por ejemplo, consulta de bases de datos o ejecución de comandos) y el modelo emite llamadas estructuradas.
- Generación de código en pipelines locales: el corpus de calibración incluye instrucciones de Python, lo que resulta adecuado para autocompletado, generación de pruebas unitarias o resúmenes de código en entornos sin salida a internet.
- Chat multilingüe inglés-chino: el soporte declarado de ambos idiomas permite despliegues para usuarios chinos con un único modelo, sin necesidad de traducción intermedia.
- Prototipado rápido de agentes con razonamiento explícito: el nivel `reasoning_effort` permite alternar entre respuestas directas (`low`) y cadenas de pensamiento largas (`high`) según el coste de latencia aceptable, útil para validar diseños de agente antes de migrar a modelos mayores.
- Despliegue en contenedores sin GPU: al ser GGUF, el modelo corre en CPU con llama.cpp, lo que sirve para servidores sin acelerador o para entornos de CI que verifican salidas de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el corpus de calibración de las cuantizaciones, pero no incluye métricas como MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia con cuantización K-quant estática: Q8_0 en torno a 4,5-5 GB, Q6_K en torno a 3,5-4 GB, Q5_K_M en torno a 3-3,5 GB y Q4_K_M en torno a 2,5-3 GB; debe añadirse el coste de la caché KV, que crece proporcionalmente al contexto utilizado y es el factor dominante cuando se aprovecha la ventana de 1024K.
- GPU recomendadas para contexto moderado: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; en tarjetas con 8 GB cabe Q4_K_M con contexto limitado.
- Compatibilidad con GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o más; el modelo completo en Q8_0 cabe en tarjetas de 6-8 GB con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio declara compatibilidad con endpoints (etiqueta `endpoints_compatible`) y plantilla lista para `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada. Téngase en cuenta que el contexto de 1.048.576 tokens exige memoria KV muy superior a la de los pesos, por lo que el despliegue práctico con ventanas extremas requiere cuantizar la caché o usar técnicas de atención dispersa.
- Tamaño del repositorio: 13,6 GB, que incluye los cuatro niveles de cuantización.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros estructurales frente a alternativas de tamaño equivalente.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 tokens | Apache 2.0 | GGUF (K-quants) | Esta ficha; soporte de reasoning_effort y tool calling |
| XHToken/Spark-X2.6-4B | 4,11B | 1.048.576 tokens | Apache 2.0 | Safetensors | Modelo base sin cuantizar del que deriva esta versión |
| ggufvault/Spark-X2.6-4B-i1-GGUF | 4,11B | 1.048.576 tokens | Apache 2.0 | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Misma base con cuantizaciones ponderadas iMatrix |
| Otras alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al estar entrenado solo en inglés y chino, el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación no cuantificado: sin benchmarks publicados, no hay evidencia de robustez en tareas de razonamiento o hechos.
- El contexto de 1.048.576 tokens es una capacidad declarada; no se especifica el método de extensión (por ejemplo, RoPE escalado ni decaimiento de atención), por lo que la calidad en contextos muy largos no está verificada.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución sin restricciones relevantes; no obstante, la plantilla de chat contiene comportamiento de razonamiento específico que conviene revisar al integrarla.
- Requiere `--jinja` en llama.cpp para explotar la plantilla de chat embebida y el control de `reasoning_effort`; sin esa bandera, el comportamiento conversacional puede degradarse.
- El repositorio declara la etiqueta `custom_code`, lo que implica que el cargador estándar de transformers puede necesitar `trust_remote_code`.
- Las cuantizaciones IQ del repositorio `ggufvault/Spark-X2.6-4B-i1-GGUF` requieren versiones de llama.cpp compatibles con iQuants; las K-quants de este repositorio son la opción más ampliamente soportada.
- Los parámetros de muestreo por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=-1`) no están ajustados por dominio; conviene fijarlos según la tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base preentrenado: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Cuantizaciones iQuant alternativas: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
