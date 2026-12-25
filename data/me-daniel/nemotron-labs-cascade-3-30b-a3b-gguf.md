# Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs Cascade-3 30B-A3B es un modelo de lenguaje de NVIDIA con arquitectura mixta (híbrida) que combina 23 capas Mamba-2, 6 capas de atención y 23 capas de mezcla de expertos (MoE), con 31.577 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Está orientado a programación agéntica y uso de herramientas (tool calling), con soporte de modo de razonamiento («thinking») activado por defecto.

La ficha corresponde a la cuantización comunitaria GGUF publicada por el usuario Me-Daniel, no a una versión oficial de NVIDIA. El repositorio ofrece cuatro archivos de pesos en formato GGUF con tamaños de 10,9 GB, 14,0 GB, 16,2 GB y 18,8 GB, cuantizados con una mezcla no uniforme de bits por capa (Mamba-2 a 8 o 5 bits, proyecciones de expertos a 4, 2 o 5 bits), pensada para ejecutarse en Macs con memoria unificada y en GPUs de consumo de 12 a 24 GB mediante llama.cpp.

Su relevancia radica en que permite ejecutar localmente un modelo MoE híbrido de 30B con capacidades de agente y tool calling en hardware de consumo: el archivo de 16,2 GB cabe en un Mac de 24 GB con el límite de memoria por defecto y en una GPU de 24 GB, manteniendo una divergencia KL media de 0,0685 frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 23 capas Mamba-2, 6 capas de atención y 23 capas MoE (52 capas en total) |
| Parametros totales | 31.577.940.288 (aprox. 31,6B) |
| Parametros activos | Aprox. 3B por token (MoE 30B-A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución proporcionado; el modelo base no especifica longitud máxima en la información disponible |
| Tipos de cuantizacion | GGUF con cuantización mixta por capa (DMix): 10,9 GB (Q2_0 con proyecciones de expertos a 2 bits y algunas down a 4 bits), 14,0 GB (IQ4_XS con expertos a 2 bits), 16,2 GB (IQ4_XS con mezcla de 8 y 5 bits en Mamba-2 y 2 bits en expertos superiores), 18,8 GB (IQ4_NL con Mamba-2 a 8 bits y expertos a 4 bits) |
| Idiomas soportados | No disponible (no declarados en la información proporcionada) |
| Licencia | OpenMDW 1.1 (etiqueta `other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp); el repositorio ocupa 108,9 GB en total |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura denominada Nemotron-H en los requisitos de llama.cpp: una combinación de capas selectivas de espacio de estados (Mamba-2) para el procesamiento de secuencias y capas de atención clásicas, intercaladas con capas MoE que activan una fracción reducida de parámetros por token (3B de 31,6B). La cuantización comunitaria redistribuye la precisión de forma asimétrica: las proyecciones de entrada y salida de las capas Mamba-2 se mantienen a 8 bits (o 5 bits en algunos archivos), mientras que las proyecciones de los expertos se comprimen hasta 2 o 4 bits. Esta asignación busca preservar la calidad en tool calling y código a costa de sacrificar precisión en matemáticas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron etapas de RLHF o DPO en la información proporcionada. La model card de la cuantización indica que el modelo base incluye un modo de razonamiento («thinking») activado por defecto, desactivable mediante el parámetro `chat_template_kwargs` con `enable_thinking: false`, y que los archivos GGUF incorporan la plantilla de chat necesaria para tool calling con `--jinja`.

## Capacidades

- Generación de texto conversacional con plantilla de chat integrada.
- Razonamiento explícito mediante modo «thinking», activado por defecto y desactivable por petición.
- Llamada a funciones y herramientas (tool calling), validada con 400 tareas de BFCL (simple, múltiple, paralelo y live-simple).
- Programación agéntica y flujos de múltiples pasos orientados a uso de herramientas.
- Matemáticas con razonamiento activado (medida en GSM8K en la propia model card de la cuantización).
- Seguimiento de instrucciones evaluado con IFEval en modo estricto (thinking desactivado).
- Contexto largo de al menos 32.768 tokens con atención activada (`-fa on`).
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de 32K tokens y plantilla de chat integrada, ejecutable en un servidor llama.cpp con `--jinja` y modo de razonamiento desactivable para reducir latencia.
- Agentes de programación en local: con tool calling validado en BFCL (69,8 % de acierto en el archivo de 16,2 GB), puede integrarse en editores y flujos agénticos que invocan herramientas de sistema de archivos, terminal o control de versiones.
- Automatización de CI/CD con invocación de herramientas: el archivo de 10,9 GB no mostró pérdida frente al de 8 bits en 400 tareas de function calling, por lo que sirve para pipelines que ejecutan herramientas desde un contenedor con GPU de 12 GB.
- Asistente de código en estación de trabajo con Mac de 24 GB: el archivo de 16,2 GB ocupa 15,1 GiB medidos a 32K de contexto, por debajo del límite por defecto de unos 16 GiB, lo que permite ejecutar el modelo junto al resto del entorno.
- Razonamiento matemático con traza explícita: activando el modo «thinking» obtiene un 94,0 % en GSM8K con el archivo de 16,2 GB, adecuado para asistencia educativa o verificación de cálculos con límite de 8.192 tokens por respuesta.
- Despliegue en servidores con GPU de 24 GB: el archivo de 18,8 GB requiere 17,5 GiB medidos y es el más cercano al modelo BF16, indicado para servicios de inferencia de texto con calidad prioritaria.
- Clasificación y extracción de información con instrucciones estrictas: IFEval en modo estricto con el razonamiento desactivado permite tareas de formato controlado sin coste de tokens de pensamiento.

## Benchmarks y rendimiento

Los datos provienen de la model card de la cuantización comunitaria; no hay resultados de benchmarks generales del modelo base publicados en la información disponible.

**Tool calling (BFCL, 400 tareas de un turno, greedy, thinking activado):**

| Archivo | Tareas resueltas |
|---|---|
| 8 bits (Q8_0), 33,6 GB | 271 (67,8 %) |
| 18,8 GB | 281 (70,2 %) |
| 16,2 GB | 279 (69,8 %) |
| 14,0 GB | 278 (69,5 %) |
| 10,9 GB | 290 (72,5 %) |

Ningún archivo empeora respecto al de 8 bits; las diferencias tienen intervalos de confianza del 95 % que incluyen el cero en todos los casos salvo el de 10,9 GB (+4,8 puntos, 0,0 a +9,5).

**Fidelidad al modelo BF16 (KL media sobre 108 respuestas):**

| Archivo | Chat y matemáticas | Código | Tool calls | Contexto largo (12K) | Total |
|---|---|---|---|---|---|
| 16,2 GB | 0,0941 | 0,0688 | 0,0202 | 0,1136 | 0,0685 |
| 14,0 GB | 0,1616 | 0,1190 | 0,0380 | 0,2005 | 0,1187 |
| 10,9 GB | 0,2627 | 0,1975 | 0,0765 | 0,3696 | 0,1975 |

Como referencia, la KL a BF16 del archivo de 8 bits es 0,005. El archivo de 16,2 GB reduce un 17 % la KL media frente a un archivo comparable de 16,0 GB en el mismo presupuesto de bytes de pesos en GPU (0,0685 frente a 0,0826).

**Matemáticas e instrucciones (greedy, límite de 8.192 tokens por respuesta con thinking activado):**

| Archivo | GSM8K con thinking | Notas |
|---|---|---|
| 16,2 GB | 94,0 % | 8 respuestas descartadas por límite de tokens |
| 10,9 GB | 91,0 % | 8 respuestas descartadas |
| 14,0 GB | 88,0 % | 12 respuestas descartadas |

Los resultados de GSM8K sin thinking e IFEval estricto sin thinking aparecen truncados en la información proporcionada y no se presentan.

## Requisitos de hardware

- VRAM/RAM a 32K de contexto: 10,4 GiB en Mac y 10,7 GiB en GPU NVIDIA para el archivo de 10,9 GB; 13,1 GiB calculados para el de 14,0 GB; 15,1 GiB medidos para el de 16,2 GB; 17,5 GiB medidos para el de 18,8 GB.
- GPU recomendadas: 12 GB para el archivo pequeño; 16 GB para el de 14,0 GB; 24 GB para los de 16,2 GB y 18,8 GB.
- Con `--n-cpu-moe 11`, el archivo de 10,9 GB baja a 9,1 GiB medidos en GPU, con 2,4 GB en memoria normal del sistema, a costa de mayor lentitud.
- Consumer GPU: cabe en tarjetas de 12, 16 y 24 GB según el archivo; en Mac, 16 GB (justo), 24 GB y 32 GB según el archivo.
- Despliegue: llama.cpp con soporte Nemotron-H (probado con el commit `08c00f2be`); el repositorio incluye la plantilla de chat y es compatible con `--jinja` para tool calling. No se mencionan vLLM, TGI ni Ollama.
- Ajustes de ejemplo: `-c 32768 -np 1 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`.
- Latencia y throughput: no disponible (solo se indica que el modo con `--n-cpu-moe` es más lento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Nemotron-Labs Cascade-3 30B-A3B (GGUF comunitario, este) | 31,6B totales, aprox. 3B activos | 32K en el ejemplo de ejecución | OpenMDW 1.1 | Cuatro archivos de 10,9 a 18,8 GB para 12-24 GB de VRAM |
| Nemotron-Labs Cascade-3 30B-A3B (base NVIDIA, BF16) | 31,6B totales, aprox. 3B activos | No disponible | OpenMDW 1.1 | Referencia de calidad; la cuantización de 16,2 GB tiene KL media 0,0685 frente a él |
| Archivo GGUF Q2_0_L (LayerFit), 16,0 GB | Mismo modelo base | No disponible | No disponible | Misma huella en GPU; KL media 0,0826 frente a 0,0685 del archivo de 16,2 GB |
| Otros modelos MoE híbridos de 30B | No disponible | No disponible | No disponible | No hay comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- La cuantización pierde calidad en matemáticas: GSM8K con thinking baja de 94,0 % (16,2 GB) a 91,0 % (10,9 GB) y 88,0 % (14,0 GB).
- En contexto largo la divergencia aumenta de forma notable: la KL del archivo de 10,9 GB pasa de 0,2627 en chat y matemáticas a 0,3696 en contexto de 12.000 tokens.
- Con thinking activado, las respuestas que superan 8.192 tokens se truncan y cuentan como incorrectas; en la evaluación se descartaron entre 8 y 12 respuestas según el archivo.
- El archivo de 16,2 GB no cabe en un Mac de 16 GB con los ajustes por defecto, y el de 10,9 GB va muy justo en ese equipo.
- Los archivos de 18,8 GB requieren subir el límite de memoria en un Mac de 24 GB.
- El repositorio es una cuantización comunitaria, no una versión oficial de NVIDIA; la exactitud de los resultados depende de compilaciones de llama.cpp con soporte Nemotron-H.
- La licencia OpenMDW 1.1 es de tipo `other`; deben revisarse sus condiciones antes de un uso comercial en producción.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no está verificado.
- No hay datos publicados en la información disponible sobre sesgos, tasa de alucinación o comportamiento fuera del ajuste de muestreo recomendado (temperatura 1,0, top-p 0,95, top-k 0, min-p 0).
- Las métricas de tool calling se obtuvieron con una configuración concreta de servidores (un slot para el archivo de 8 bits, cuatro para los demás), por lo que no son estrictamente comparables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp (proyecto de ejecución): https://github.com/ggml-org/llama.cpp
