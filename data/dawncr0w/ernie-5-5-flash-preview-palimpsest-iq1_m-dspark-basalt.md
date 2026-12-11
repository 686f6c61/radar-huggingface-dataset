# dawncr0w/ERNIE-5.5-Flash-Preview-Palimpsest-IQ1_M-DSpark-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Palimpsest-IQ1_M-DSpark-Basalt es un paquete de inferencia cuantizado y modificado del modelo ERNIE-5.5-Flash-Preview de Baidu, publicado por el usuario dawncr0w. Combina tres elementos: la cuantización IQ1_M del modelo original (variante de Xylolabs), la edición de rechazos Palimpsest (abliteración parcial) y el borrador especulativo DSpark de tres etapas de Baidu, todo empaquetado en un único fichero de 85,679 GB (79,795 GiB) para el motor Basalt v2 en Windows.

El modelo base es un transformer de Baidu orientado a generación de texto con soporte de razonamiento y contexto largo; el pack permite ejecutarlo con 262.144 tokens de contexto por slot usando KV en FP8 y una GPU Blackwell de 32 GB de VRAM. La relevancia de esta ficha es que documenta un artefacto de inferencia de bajo nivel (no un modelo entrenado desde cero) cuya utilidad depende por completo del runtime Basalt y de la GPU objetivo.

Es importante señalar que este repositorio no contiene pesos en formato estándar (safetensors o GGUF) sino un fichero propietario `.basalt` que solo carga el motor Basalt. No hay datos publicados sobre parámetros totales, arquitectura interna detallada ni resultados de benchmarks del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ERNIE-5.5-Flash-Preview de Baidu; el pack es un artefacto de inferencia cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma si el modelo base es MoE) |
| Longitud de contexto | 262.144 tokens por slot (configuración de referencia del runtime) |
| Tipos de cuantizacion | IQ1_M (variante de Xylolabs); KV cache en FP8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ERNIE-5.5-Flash-Preview: no se detallan número de capas, dimensiones, tipo de atención ni composición del dataset de entrenamiento. Lo que sí se documenta es el pipeline de transformación: el modelo original de Baidu pasa por una cuantización IQ1_M (Xylolabs), una edición de rechazos Palimpsest (abliteración que modifica el comportamiento ante ciertas peticiones) y se le acopla el borrador especulativo DSpark de tres etapas de Baidu. El resultado se empaqueta en el formato Basalt v2 con layout de expertos específico para ERNIE.

La innovación técnica destacable del pack no está en el entrenamiento sino en el motor de inferencia: el runtime Basalt 0.7.2 aplica decodificación especulativa con `--spec 8`, gestión de residencia de expertos bajo demanda (staging con transferencias host-GPU), chunks de prefill de 16.384 filas cuando la GPU está libre y de 6.144 filas cuando hay otros slots decodificando, y un presupuesto de memoria configurable (`--resident-budget-gib 30`). El modelo acepta modo de razonamiento con presupuesto de tokens (`--reasoning-effort low --reasoning-budget-tokens 2048`) y permite desactivar el razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento configurable (bajo, con presupuesto de tokens) y modo sin razonamiento.
- Decodificación especulativa integrada mediante el borrador DSpark de tres etapas.
- Contexto largo: hasta 262.144 tokens por slot, con KV en FP8 y caché fija separada por slot.
- Servido mediante APIs compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages (streaming verificado en los tres formatos).
- Sin codificador de visión: el pack solo acepta entrada de texto.
- Soporte de tool calling y comportamiento de agente: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en chino e inglés: el contexto de 262.144 tokens por slot permite analizar contratos, informes o bases de código extensas en una sola pasada, con caché KV FP8 para reducir el coste de memoria.
- Servicio de chat multi-turno con streaming: la compatibilidad con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages permite integrar el modelo en clientes y SDKs existentes sin adaptadores propios.
- Razonamiento acotado por presupuesto: el modo `--reasoning-effort low` con límite de tokens resulta adecuado para tareas que requieren pasos intermedios pero con latencia y coste controlados.
- Despliegue en estación de trabajo con GPU de consumo alta: con una RTX 5090 de 32 GB y 61,6 GiB de RAM se puede servir el pack, lo que habilita entornos de desarrollo locales sin clúster.
- Evaluación de cuantizaciones extremas: IQ1_M sobre un modelo de gran tamaño permite estudiar la degradación de calidad frente a FP8/FP16 en tareas de generación, útil para investigación en compresión.
- Procesamiento por lotes de tres peticiones concurrentes: la configuración de referencia (`--max-running 3`) está pensada para lotes pequeños con prompts casi llenos, típico de pipelines de resumen o extracción sobre documentos largos.
- Investigación sobre alineación y rechazos: la edición Palimpsest permite estudiar cómo cambia el comportamiento del modelo al modificar la capa de rechazo, con fines de análisis de seguridad.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de inferencia del runtime sobre una RTX 5090 (32 GB) con 61,6 GiB de RAM, con tres peticiones concurrentes de prompts casi llenos (~260.266 tokens cada una) y límite de generación de 1.024 tokens:

| Prueba de tres slots casi llenos | Referencia | Build de release |
|---|---:|---:|
| Prefill en frío mediano (tokens/s) | 881,3 | 871,4 |
| Último primer token visible (s) | 888,70 | 831,22 |
| Mayor silencio entre tokens visibles (s) | 590,44 | 9,84 |
| Decode agregado estable (tokens/s) | 54,56 | 55,81 |
| Slot más lento, decode estable (tokens/s) | 16,34 | 15,74 |

Datos adicionales del informe: un prompt nuevo de 246.918 tokens tardó 281,25 s antes del ajuste y 216,02 s después (23,2% menos tiempo de evaluación); las transferencias de expertos en host pasaron de 605.260 a 254.912 tras el tuning; y en la prueba mixta el mayor hueco entre tokens visibles bajó de 37,19 s a 6,59 s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB en la configuración de referencia (RTX 5090), con `--resident-budget-gib 30`, `--vram-reserve-mib 1536` y `--ram-reserve-mib 2048`.
- RAM del sistema: 61,6 GiB en el equipo de pruebas; el staging de expertos bajo demanda usa memoria host, por lo que menos RAM aumenta el tráfico a disco.
- GPU: se exige una GPU Blackwell con Windows x64, driver NVIDIA actual y librerías CUDA 13 (`cudart` y cuBLAS) en `PATH`. No se documenta soporte para A100, H100 ni GPUs sin Blackwell.
- Almacenamiento: el fichero del modelo ocupa 85.678.970.144 bytes (79,795 GiB).
- Despliegue: exclusivamente mediante el motor Basalt 0.7.2 (build de Windows para ERNIE prefill) más el overlay del autor; requiere Python 3.12 o superior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: prefill en frío ~871 tokens/s por prompt y decode agregado ~55,8 tokens/s con tres slots; el slot más lento decodifica a ~15,7 tokens/s.
- Latencia: el primer token visible de la última petición en la prueba de tres slots casi llenos llegó a los 831,22 s (incluye tiempo de cola de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Este pack (ERNIE-5.5-Flash IQ1_M + DSpark) | no disponible | 262.144 tokens/slot | `.basalt` | apache-2.0 | Basalt 0.7.2 (Windows, Blackwell) |
| baidu/ERNIE-5.5-Flash-Preview (original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4 | no disponible | no disponible | MXFP4 | no disponible | no disponible |

La información disponible no incluye datos de parámetros, contexto ni rendimiento de los modelos base y MXFP4, por lo que no es posible una comparación cuantitativa. Tampoco se dispone de alternativas de otros fabricantes con las que contrastar en la documentación proporcionada.

## Limitaciones y advertencias

- El pack solo carga en el motor Basalt y en Windows x64 con GPU Blackwell; no es portable a otros runtimes ni a Linux según la documentación.
- La cuantización IQ1_M es extremadamente agresiva (1 bit por peso en la nomenclatura), lo que puede degradar la calidad frente al modelo original; no se aportan métricas de calidad que lo cuantifiquen.
- La edición Palimpsest (abliteración) altera el comportamiento de rechazo del modelo; esto puede producir respuestas ante peticiones que el modelo original rechazaría y requiere revisión de seguridad antes de cualquier uso en producción.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización de muy baja precisión tiende a incrementarlo.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Sin visión: el pack no incluye codificador visual.
- Licencia apache-2.0 declarada, pero el modelo base es de Baidu y la información no aclara si los términos del modelo original imponen restricciones adicionales al uso comercial del derivado.
- Rendimiento dependiente del almacenamiento: el staging de expertos bajo demanda genera tráfico a disco y host; con menos RAM o disco lento las latencias pueden dispararse (el informe muestra huecos de hasta 590 s en la build de referencia).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- El autor publica hashes SHA-256 del modelo y del ejecutable; conviene verificarlos antes de ejecutar binarios de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dawncr0w/ERNIE-5.5-Flash-Preview-Palimpsest-IQ1_M-DSpark-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante MXFP4 intermedia: https://huggingface.co/palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4
- Build de Basalt para Windows (overlay del autor): https://huggingface.co/dawncr0w/ERNIE-5.5-Flash-Preview-Palimpsest-IQ1_M-DSpark-Basalt/resolve/main/basalt-ernie-windows-x64.zip
- Release oficial de Basalt 0.7.2: https://github.com/jesdga95/basalt/releases/tag/v0.7.2
- Requisitos de plataforma de Basalt: https://github.com/jesdga95/basalt/blob/v0.7.2/docs/platforms.md#release-archives
