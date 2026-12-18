# ggufvault/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje de 4,11 mil millones de parametros desarrollado por XHToken y empaquetado para inferencia local por ggufvault. Emplea la arquitectura Spark2_5ForCausalLM (transformer causal con codigo personalizado) y ofrece una ventana de contexto maxima de 1.048.576 tokens, una cifra muy por encima de lo habitual en modelos de su tamano.

El modelo esta orientado a generacion de texto conversacional con soporte de modo de razonamiento configurable (etiquetas think con niveles `low` y `high` de esfuerzo) y de llamadas a herramientas mediante plantilla Jinja2 con bloque `<tools>`. Se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

Su relevancia practica radica en que permite ejecutar un modelo de 4B con contexto de un millon de tokens en hardware de consumo mediante cuantizaciones K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), integrándose en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal, `custom_code`) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iMatrix en repo separado `ggufvault/Spark-X2.6-4B-i1-GGUF` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 4,11B de parametros identificado como Spark2_5ForCausalLM, con implementacion de codigo personalizado (`custom_code`) en transformers. La model card no detalla el numero de capas, dimensiones ocultas ni atencion (no disponible). La ventana de contexto declarada es de 1.048.576 tokens.

No se dispone de informacion sobre el corpus de preentrenamiento, el numero de tokens procesados ni sobre tecnicas de alineacion como RLHF o DPO (no disponible). Lo que si se documenta es el proceso de cuantizacion: ggufvault aplico conversion K-Quant estatica con llama.cpp usando el corpus de calibracion `bartowski_v6` en su variante v6 Hybrid, que combina `Bartowski calibration_datav5.txt` con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). El objetivo declarado es una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo.

La plantilla de chat Jinja2 embebida en el GGUF (compatible con `--jinja`) incorpora un canal de razonamiento con parametro `reasoning_effort` (`high` o `low`), un bloque `<tools>` para definiciones de funciones en JSON y tokens especiales `<｜start▁of▁sentence｜>`, `<|System|>` y `<｜end▁of▁sentence｜>` como EOS.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Modo de razonamiento (etiquetas think) con esfuerzo configurable `low` y `high` mediante `reasoning_effort`.
- Soporte de tool calling / function calling: la plantilla renderiza un bloque `<tools>` con las funciones en JSON.
- Capacidad de agente y razonamiento multi-paso derivada del canal de pensamiento y del soporte de herramientas.
- Contexto extenso de hasta 1.048.576 tokens, habilitando tareas sobre documentos o historiales muy largos.
- Capacidades multilingues limitadas a ingles y chino.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y Python code instructions, lo que sugiere cobertura de estas tareas, aunque no hay benchmarks publicados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno sobre historiales extensos gracias a su ventana de 1.048.576 tokens, con la plantilla de chat ya embebida en el GGUF lista para Ollama o LM Studio.
- Asistente local con herramientas: la plantilla renderiza definiciones de funciones en `<tools>`, lo que permite conectar el modelo a APIs internas (consultas a bases de datos, ticketing, calendario) sin infraestructura en la nube.
- Analisis de documentos largos en local: con contexto de 1024K, se pueden cargar manuales tecnicos, contratos o logs completos en una sola pasada usando llama.cpp con `--jinja`.
- Generacion de codigo asistida en el escritorio: el modelo se integra en LM Studio o Jan para autocompletado y explicacion de codigo en entornos de desarrollo sin conexion.
- Razonamiento con esfuerzo ajustable: en tareas de matematicas o logica se activa `reasoning_effort=high` para obtener cadenas de pensamiento mas largas; en tareas simples se usa `low` para reducir latencia y tokens generados.
- Despliegue embebido en aplicaciones con Open WebUI: el GGUF funciona como backend de un frontend de chat self-hosted para equipos pequenos, con licencia Apache 2.0 sin restricciones comerciales.
- Prototipado de agentes multi-paso: combinando el canal de pensamiento con tool calling se pueden construir flujos de agente en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 en torno a 4,5-5 GB; Q6_K alrededor de 3,5-4 GB; Q5_K_M cerca de 3-3,5 GB; Q4_K_M aproximadamente 2,5-3 GB. La cache KV para contexto de 1024K anade memoria significativa no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible en la model card; por tamano, cabria en GPUs de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) si se necesita contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para cuantizaciones Q4_K_M o Q5_K_M con contexto moderado; el contexto de 1024K completo exige mucha mas memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas mencionadas en la model card); el repo tambien declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Spark-X2.6-4B-GGUF (este) | 4,11B | 1.048.576 | Apache 2.0 | GGUF (llama.cpp, Ollama, LM Studio) |
| XHToken/Spark-X2.6-4B (base) | 4,11B | 1.048.576 | Apache 2.0 | transformers (safetensors, presumiblemente) |
| ggufvault/Spark-X2.6-4B-i1-GGUF | 4,11B | 1.048.576 | Apache 2.0 | GGUF con iMatrix (IQ4_NL, IQ4_XS, IQ3_M...) |

No se dispone de datos de rendimiento comparado con otros modelos de 4B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado solo en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no cuantificado en la model card; como cualquier LLM de 4B, es esperable en tareas factuales sin herramientas.
- Limitaciones de contexto o idioma: la ventana de 1024K es nominal; el uso efectivo a longitudes extremas depende de la implementacion de atencion y de la memoria disponible, y no hay evaluaciones publicadas de recuperacion en contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo usa `custom_code`, por lo que la ejecucion en transformers requiere `trust_remote_code`.
- Caveats para produccion: la cuantizacion K-Quant introduce degradacion respecto al modelo base (no medida en la informacion disponible); la plantilla Jinja2 requiere `--jinja` en llama.cpp; los valores de muestreo por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=-1`, `repetition_penalty=1.0`) pueden no ser adecuados para todas las tareas; el repo ocupa 13,6 GB, por lo que conviene descargar solo el archivo de la cuantizacion deseada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Linea upstream (base): https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante iMatrix: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
