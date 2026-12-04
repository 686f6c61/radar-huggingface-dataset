# Mikrodev/stcoder-qwen35-9b-gguf

## Resumen

stcoder-qwen35-9b es un modelo de chat especializado en la generación de código IEC 61131-3 Structured Text para autómatas programables (PLC) de Mikrodev. Lo desarrolla Mikrodev, el propio fabricante del hardware, y se distribuye como fine-tune de Qwen/Qwen3.5-9B en formato GGUF para su uso con Ollama y llama.cpp. El modelo resuelve un problema muy concreto: traducir requisitos de planta descritos en lenguaje natural a código Structured Text que siga el dialecto propietario de Mikrodev, el que espera su IDE AeroDiagram (antiguo Advance Logic Builder, ALB, comercializado como Mikrodev LogicStudio), y no el IEC 61131-3 genérico ni las convenciones de otros fabricantes.

El modelo parte de una base densa de 9.197.093.888 parámetros y se ha afinado mediante LoRA sobre Qwen3.5-9B. Se publica bajo licencia Apache 2.0 y soporta inglés y turco. Su relevancia es de nicho: no compite en capacidades generales, sino que ofrece una tasa de respuestas conformes a las reglas del dialecto (R24-clean) del 93,3 % frente al 6,7 % del modelo base sin afinar, según las mediciones del autor.

Es importante señalar que es un modelo exclusivamente de chat, sin soporte de tool calling (se entrenó, se midió y se descartó como decisión de producto), y que emplea razonamiento previo a la respuesta, lo que multiplica por 3 o 4 el consumo de tokens de salida respecto a otros modelos de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B), fine-tune con LoRA |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el Modelfile (entrenado a esa longitud); la evaluación usó 16384 |
| Tipos de cuantizacion | Q8_0 (9,11 GiB), Q6_K (7,04 GiB), Q4_K_M (5,38 GiB) |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 23,4 GB; también incluye safetensors y el adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 9,2 mil millones de parámetros. El ajuste se realizó mediante LoRA sobre el modelo base, y el repositorio publica tanto el adaptador LoRA como los pesos fusionados en GGUF. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal no es arquitectónica sino de dominio: el entrenamiento está orientado a las reglas del dialecto Structured Text de Mikrodev, con salidas body-only (solo declaraciones `VAR` y lógica, sin envoltorios `PROGRAM`), presets de tiempo en milisegundos de tipo `INT` y llamadas posicionales a bloques de función. El modelo emplea razonamiento previo a la respuesta (etiquetas think), lo que produce código más limpio y con forma de referencia a costa de un mayor consumo de tokens. El Modelfile incluido fija `temperature 0.2` y `num_ctx 8192`, mientras que el estudio de evaluación usó decodificación greedy (`temperature 0`, `seed 42`) con `num_ctx 16384` y `num_predict 8192`.

## Capacidades

- Generación de código IEC 61131-3 Structured Text en el dialecto específico de Mikrodev, a partir de descripciones de requisitos en lenguaje natural.
- Salida body-only: declaraciones `VAR` más lógica, sin envoltorio `PROGRAM`, lista para pegar en el IDE y compilar.
- Presets de tiempo en milisegundos con tipo `INT` y llamadas posicionales a bloques de función.
- Modo de razonamiento previo a la respuesta (etiquetas think), desactivable mediante `"think": false` en `/api/chat` o `/set nothink` en `ollama run`.
- Conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Capacidades multilingües limitadas a inglés y turco.
- Sin soporte de tool calling ni function calling: descartado explícitamente como decisión de producto.
- No orientado a agentes ni a razonamiento multi-paso general.

## Casos de uso

- Programación de PLCs Mikrodev en el IDE AeroDiagram: el ingeniero describe el requisito de la planta en lenguaje natural y el modelo devuelve un bloque `iecst` que se pega directamente en el IDE y se compila, reduciendo el tiempo de escritura de lógica repetitiva.
- Generación de lógica de enclavamientos e interlocks: a partir de descripciones de condiciones de seguridad (por ejemplo, apertura de válvula condicionada a un interruptor de nivel), el modelo produce la secuencia de arranque y parada con temporizaciones en milisegundos.
- Migración de lógica existente entre proyectos: sirve para reescribir fragmentos de control según las convenciones del dialecto Mikrodev, ya que el modelo está entrenado para seguir esas reglas y no las genéricas de IEC 61131-3.
- Formación de ingenieros de automatización: el modelo actúa como asistente conversacional que explica y produce ejemplos de Structured Text con la sintaxis exacta del entorno Mikrodev, útil en onboarding de personal que ya conoce PLCs de otros fabricantes.
- Prototipado rápido de secuencias de control en banco de pruebas: para validar el diseño de una secuencia (por ejemplo, arranque de soplante tras confirmación de apertura de válvula) antes de implementarla en el autómata real, compilando siempre el resultado en el IDE.
- Documentación técnica asistida: generar fragmentos de código comentado que acompañen a la documentación de un proyecto de automatización, siempre que se revise y compile el resultado.

## Benchmarks y rendimiento

| Metrica | stcoder-qwen35-9b (Q8_0) | Qwen3.5-9B base (stock) |
|---|---|---|
| Respuestas R24-clean | 93,3 % | 6,7 % |
| Tiempo por respuesta | 17,2 s | no disponible |
| Tokens de salida (media) | 1227 (mediana 793) | no disponible |
| Entregas con código (15 prompts) | 14/15 | no disponible |

Mediciones realizadas por el autor sobre 15 prompts de prueba, con razonamiento activado, en una RTX 5080, con decodificación greedy (`temperature 0`, `seed 42`), `num_ctx 16384` y `num_predict 8192`. El modelo consume aproximadamente 3 o 4 veces más tokens de salida que los otros tres modelos de la línea. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria libre estimada: 11,1 GiB para Q8_0 (9,11 GiB de fichero), 9,0 GiB para Q6_K (7,04 GiB) y 7,4 GiB para Q4_K_M (5,38 GiB).
- GPU recomendadas: el autor reporta mediciones en RTX 5080; cualquier GPU con al menos 12 GB de VRAM puede ejecutar Q8_0. Para GPUs de 8 GB, usar Q4_K_M.
- Cabe en GPUs de consumo: sí, en RTX 4090, RTX 5080, RTX 3090 y similares con 12 GB o más para Q8_0; en GPUs de 8 GB con Q4_K_M.
- También funciona en CPU y en memoria unificada de Apple.
- Opciones de despliegue: Ollama 0.32.3 o superior (probado en 0.32.5; la versión 0.24 falla al cargar esta arquitectura) y builds de llama.cpp que soporten la arquitectura `qwen35`, con `--jinja` para renderizar la plantilla de chat del GGUF.
- Latencia y throughput: 17,2 s por respuesta y 1227 tokens de salida de media (mediana 793) en RTX 5080 con razonamiento activado; el modo sin razonamiento no fue evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R24-clean | Entregas (15 prompts) | ChrF | Tiempo/respuesta | Licencia |
|---|---|---|---|---|---|---|---|
| stcoder-qwen35-9b (Q8_0) | 9,2 B | 8192 (entrenamiento) | 93,3 % | 14/15 | no disponible | 17,2 s | Apache 2.0 |
| Mikrodev/stcoder-qwen25-7b-gguf (Q8_0) | no disponible | no disponible | no disponible | 15/15 | 38,5 | 5,8 s | no disponible |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | 6,7 % | no disponible | no disponible | no disponible | no disponible |

El autor recomienda empezar por stcoder-qwen25-7b en Q8_0 si es el primer modelo de la línea: es el más rápido por respuesta (5,8 s), entrega 15/15 y obtiene el ChrF más alto (38,5) entre los modelos que respondieron a todos los prompts. stcoder-qwen35-9b se elige cuando se quiere la familia con razonamiento, asumiendo mayor latencia y consumo de tokens.

## Limitaciones y advertencias

- Modelo exclusivamente de chat: no soporta tool calling ni function calling, por lo que no debe usarse como base de agentes.
- El código generado es correcto en dialecto, pero no necesariamente correcto como lógica de control: hay que compilarlo siempre en el IDE antes de desplegarlo.
- Las reglas del dialecto están congeladas en el momento del entrenamiento; cambios futuros del IDE o del dialecto no estarán cubiertos.
- El razonamiento previo multiplica por 3 o 4 el consumo de tokens de salida, lo que encarece y ralentiza las respuestas.
- Un presupuesto de tokens pequeño puede producir respuestas sin código (ocurrió en 1 de los 15 prompts de prueba).
- El modo sin razonamiento no fue evaluado; los números de la model card corresponden solo al modo con razonamiento.
- El Modelfile distribuido no es la configuración del estudio: usa `temperature 0.2` y `num_ctx 8192`, y su prompt de sistema no fue medido.
- Idiomas limitados a inglés y turco; no hay soporte declarado de castellano.
- Riesgo de alucinación en la lógica de control y en la interpretación de requisitos ambiguos de planta.
- No se han publicado datos sobre sesgos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Requiere Ollama 0.32.3 o superior; versiones anteriores fallan al cargar la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikrodev/stcoder-qwen35-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo alternativo de la línea recomendado por el autor: https://huggingface.co/Mikrodev/stcoder-qwen25-7b-gguf
- Ollama: https://ollama.com/install.sh
