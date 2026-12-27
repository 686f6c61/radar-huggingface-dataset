# dgjy/gpt-oss-20b-ZeroDRAM

## Resumen

`dgjy/gpt-oss-20b-ZeroDRAM` es una reempaquetado del modelo `openai/gpt-oss-20b` feito por el usuario dgjy (sin afiliación con OpenAI) para la runtime ZeroDRAM. Se trata de un transformer MoE de 21.000 millones de parámetros totales y 3.600 millones activos (4 de 32 expertos por capa en 24 capas), con una longitud de contexto nativa heredada del gpt-oss-20b original. Su propósito es ejecutar el modelo en equipos sin GPU dedicada, manteniendo sólo una fracción de los expertos en memoria y leyendo los expertos activos desde SSD mediante prefetch.

El problema que resuelve es la restricción de memoria: el archivo pesa 11,5 GB (frente a los 13,8 GB del original), pero el runtime permite operar con un límite de 4, 6 u 8 GB de RAM, ajustando únicamente la velocidad de generación y no la salida. Los expertos se conservan bit a bit, mientras que el resto de pesos se cuantiza a 6–9 bits.

Es relevante en diciembre de 2026 porque demuestra una vía práctica para un modelo razonador MoE de calidad en portátiles con 16 GB de RAM sin tarjeta gráfica, aunque el formato es propietario y no funciona con llama.cpp, Transformers ni otras herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (26.000 M totales reportados por el autor como "21 billion weights"; 32 expertos por capa, 24 capas, 4 expertos activos por token) |
| Parametros totales | 21.000 M (según el autor; ~20 B) |
| Parametros activos | ~3.600 M (4 de 32 expertos por capa en 24 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos bit-exact (sin cuantizar); pesos fuera de los expertos a 6–9 bits; entradas de matriz redondeadas a 8 bits |
| Idiomas soportados | en, it, de, fr, es |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (formato específico de ZeroDRAM, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una versión reempaquetada de `openai/gpt-oss-20b`. La arquitectura es un transformer con mezcla de expertos: 32 expertos por capa distribuidas en 24 capas, de los que sólo 4 se activan por token. Los expertos se almacenan bit a bit, sin cuantización; el resto de pesos (matrices de atención, proyecciones, etc.) se redondean con el conversor de ZeroDRAM a 6–9 bits, y la entrada de cada matriz se redondea a 8 bits.

No hay información sobre el entrenamiento original (tokens, dataset, RLHF/DPO) en la información proporcionada; corresponde al modelo base `openai/gpt-oss-20b`. La innovación técnica principal no es del modelo sino del runtime: ZeroDRAM predice qué expertos serán necesarios, los precarga desde SSD y retiene los más usados en memoria. Según el autor, la divergencia de probabilidades predichas respecto al original es de 0,007 en las respuestas (97,2 % de coincidencia en el token más probable) y 0,055 en el contexto previo (prefijo, system prompt, pregunta).

## Capacidades

- Generación de texto conversacional en turno único o múltiple (chat).
- Razonamiento de varios pasos con "modo pensar" opcional (`--think` o botón en la interfaz web; etiquetas think).
- Razonamiento matemático y resolución de problemas cuantitativos.
- Generación y completado de código.
- Multilingüe: inglés, italiano, alemán, francés y español.
- Formato de salida estilo OpenAI para integración con otros programas mediante el subcomando `serve --open`.
- Modo sin razonamiento explícito para respuestas directas de baja latencia.
- No se reporta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de escritorio en portátil sin GPU: con un límite de 8 GB de RAM se obtiene unos 31 tokens/s de mediana, suficiente para chat interactivo en un MacBook Air M4 de 16 GB sin ventilador.
- Programación asistida local: generación y revisión de código en entornos con 8 GB de RAM, usando el servidor integrado con API estilo OpenAI para conectarse a clientes tipo editor.
- Análisis de documentos multi-turno: el contexto heredado del gpt-oss-20b permite conversaciones largas siempre que el usuario tolere la latencia del SSD.
- Automatización de agentes con razonamiento: el modo `--think` habilita cadenas de razonamiento explícitas para tareas que requieren planificación.
- Servidor de inferencia en entornos corporativos con restricción de presupuesto: el subcomando `serve` expone la API compatible con OpenAI, lo que permite integrar el modelo en pipelines ya existentes.
- Prototipado e investigación de runtime MoE con offload a SSD: es un caso de uso directo para investigar la dinámica entre memoria y velocidad sin comprar un modelo nuevo.
- Atención al cliente localizada: con soporte en los cinco idiomas listados y respuesta inmediata sin modo pensar, puede sostener conversaciones multi-turno en español o francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que "este archivo no fue probado con un examen".

Sí se reportan métricas de fidelidad frente al original `openai/gpt-oss-20b`:

| Métrica | Respuestas | Contexto previo |
|---|---|---|
| Divergencia media | 0,007 | 0,055 |
| Token más probable coincidente | 97,2 % | 88,3 % |
| Pérdida del original | 1,306 | 5,180 |
| Pérdida de este archivo | 1,306 | 5,219 |

Rendimiento de generación en MacBook Air M4 (16 GB, sin ventilador) con 8 s entre preguntas:

| Límite de memoria | Tokens/s | Primer token tras |
|---|---|---|
| 8 GB | 17–36 (mediana 31) | 0,8 s |
| 6 GB | 8–23 (mediana 13) | 1,5 s |
| 4 GB | ~6 | 1,8 s |

## Requisitos de hardware

- 4 GB de RAM como mínimo absoluto (unos 6 tokens/s); 6 GB para uso aceptable (~13 tokens/s de mediana); 8 GB para uso fluido (~31 tokens/s).
- El autor recomienda un SSD rápido interno; el rendimiento depende directamente de la velocidad de lectura del SSD.
- No requiere GPU dedicada; el caso de referencia es un MacBook Air M4 con 16 GB de RAM.
- En GPUs dedicadas: no disponible (la runtime ZeroDRAM descrita está orientada a CPU y SSD).
- No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers; sólo funciona con ZeroDRAM 3.3 o superior.
- Existen variantes del mismo runtime para Qwen3 30B y Qwen4 35B que el autor señala como más rápidas en límites bajos de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| `dgjy/gpt-oss-20b-ZeroDRAM` | 21 B totales / ~3,6 B activos | no disponible | Apache-2.0 | ZeroDRAM ≥ 3.3 | 11,5 GB, ~31 tok/s a 8 GB de RAM |
| `openai/gpt-oss-20b` | 21 B / ~3,6 B activos | no disponible | Apache-2.0 | llama.cpp, Transformers, vLLM | Modelo base original, 13,8 GB |
| `dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM` | 30 B / ~3 B activos | no disponible | no disponible | ZeroDRAM | Más rápido que gpt-oss-20B con poca RAM, según el autor |
| `dgjy/Qwen4-35B-A3B-ZeroDRAM` | 35 B / ~3 B activos | no disponible | no disponible | ZeroDRAM | Más rápido que gpt-oss-20B con poca RAM, según el autor |

## Limitaciones y advertencias

- No es el archivo original: los pesos fuera de los expertos están redondeados y la salida puede diferir del original.
- Funciona exclusivamente con ZeroDRAM 3.3 o superior; incompatible con llama.cpp, Transformers y otras runtimes estándar.
- No está fabricado ni verificado por OpenAI.
- La runtime pronostica expertos; la precisión depende de la calidad del prefetch, aunque el autor reporta divergencia baja (0,007) en respuestas.
- Con menos de 8 GB de RAM la velocidad cae drásticamente (~6 tok/s a 4 GB).
- Además de Apache-2.0 hereda el `USAGE_POLICY` original de OpenAI, que puede imponer restricciones de uso.
- No se ha evaluado con benchmarks estándar, por lo que el rendimiento en tareas cuantitativas no está verificado.
- La licencia no aclara si el archivo `.zdram` modificado puede redistribuirse bajo condiciones distintas; el autor lo publica bajo Apache-2.0.
- Idioma y cobertura: cinco idiomas declarados; el rendimiento en idiomas no listados no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/dgjy/gpt-oss-20b-ZeroDRAM
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Conversor ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Documentación de resultados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#gpt-oss-20b
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Variante Qwen3 30B: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Variante Qwen4 35B: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
