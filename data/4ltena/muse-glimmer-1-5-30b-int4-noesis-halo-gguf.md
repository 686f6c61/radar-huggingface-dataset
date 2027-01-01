# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF es la conversión a formato GGUF del modelo cuantizado en 4 bits `4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo`, publicado por Altena Works el 25 de diciembre de 2026. El modelo base procede de `meta-models/Muse-Glimmer-1.5-30B-INT4`, un modelo de lenguaje de 27.854.794.240 parámetros (etiquetado como 30B) entrenado con cuantización consciente (QAT) en formato `fractional_q4` con `group_size = 256` y pensado para contexto largo.

Su principal innovación es el empaquetado "sin pérdida" entre la rejilla QAT original y el formato `ggml Q4_1` (`group_size = 32`): en lugar de descomprimir a BF16 y recuantizar, lo que introduce entre un 3,1 % y un 3,7 % de degradación de perplejidad, el archivo reempaqueta directamente los códigos de 4 bits entrenados. El resultado es un único GGUF de 16,23 GiB (~17,4 GB) con 731 tensores (418 en `Q4_1` y 313 en `F32`), ejecutable con `llama-cli` y `llama-server`.

Está dirigido a desarrolladores que despliegan el modelo en infraestructura propia con llama.cpp, especialmente en entornos CUDA o CPU. El modelo es multilingüe (inglés, japonés y otros idiomas) y la licencia MIT de la conversión facilita su reutilización, aunque los pesos subyacentes mantienen términos de Apache-2.0 y una política de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: SWA (ventana deslizante de 2048) más atención global NoPE; QK-norm; RoPE en `q_proj`/`k_proj`; contexto largo |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M de tokens en metadatos; la ejecución con `llama-server` se probó con `-c 16384` y decodificación flash (`-fa on`) |
| Tipos de cuantizacion | `Q4_1` (`group_size = 32`), empaquetado sin recuantizar desde `fractional_q4` (`group_size = 256`) de QAT; otros 313 tensores en `F32` |
| Idiomas soportados | Inglés (`en`), japonés (`ja`), multilingüe |
| Licencia | MIT para la conversión GGUF de Altena Works; pesos subyacentes bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | GGUF (archivo único `Muse-Glimmer-1.5-30B-INT4-noesis-halo-Q4_1.gguf`, 16,23 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27,85 mil millones de parámetros entrenado con cuantización consciente en rejilla asimétrica `fractional_q4` (`group_size = 256`, fórmula de descompresión `w = (q + offset) * scale` con `q` en `[0..15]`). La arquitectura de atención combina ventana deslizante (SWA-2048) con atención global sin codificación posicional (NoPE), lo que permite una caché KV híbrida mucho mayor que en un transformer denso estándar. Incluye QK-norm (pesos `qk_scale_factor` sintetizados en la conversión) y RoPE aplicado a `q_proj` y `k_proj` con reordenación `rotate_half` a disposición intercalada de `ggml`.

El proceso de conversión de Altena Works evita el paso de descompresión a BF16 y recuantización: los códigos de 4 bits se repacketan directamente de `low_nibble_even_col` en los semibytes `Q4_1`, replicando `d = float16(scale)` y `m = float16(offset * scale)` de cada grupo de 256 pesos en sus 8 subbloques de 32. Se aplican además la plegadura `+1.0` en LayerNorm, la tokenización completa (`gpt2`/`llama4`), `eot_token_id = 200008` y una plantilla de chat Jinja con soporte de esfuerzo de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, japonés y otros idiomas, con plantilla de chat Jinja integrada.
- Contexto largo: metadatos de 1M de tokens y caché KV híbrida SWA-2048 más global NoPE.
- Razonamiento multi-turno y revisión de estado en conversaciones (verificado en la evaluación publicada: un caso de tres turnos en japonés con actualizaciones de requisitos y salida JSON válida).
- Razonamiento lógico y matemático: un caso de evaluación de paridad de divisores y filtrado de primos resolvió correctamente el resultado 395 (10 cuadrados más suma 385).
- Generación de código en Python de complejidad media-alta (se menciona una tarea de planificador de tareas con DAG de prioridad de 145 líneas, aunque el resultado detallado queda truncado en la información disponible).
- Modo de esfuerzo de razonamiento mediante etiquetas think (soportado por la plantilla Jinja).
- Los archivos de este repositorio excluyen el codificador de visión opcional (shard 4), por lo que la inferencia multimodal no está disponible en esta conversión.
- No se documenta explícitamente soporte de tool calling ni function calling.

## Casos de uso

- Asistente de atención al cliente multi-turno en japonés e inglés: el modelo mantiene estado entre turnos y emite JSON conforme a esquema, lo que permite integrarlo en flujos de ticketing o CRM con un servidor OpenAI-compatible (`llama-server`).
- Procesamiento de documentos largos: con una ventana de 1M de tokens en metadatos y SWA-2048 más atención global, puede resumir o extraer información de contratos, informes o expedientes que no caben en modelos de 128K.
- Generación de código en pipelines locales: el rendimiento verificado en generación de Python (planificador DAG de 145 líneas) lo hace viable para automatización de scripting en entornos sin acceso a API externas.
- Razonamiento matemático y lógico en lotes: la tarea de filtrado de primos con resultado exacto sugiere uso en validación de ejercicios, clasificación numérica o generación de problemas con verificación.
- Despliegue en hardware de consumo: un único GGUF de 16,23 GiB cabe en dos GPU con 16 GB de VRAM o en una con 24 GB, lo que permite servir el modelo en estaciones de trabajo locales.
- Investigación en cuantización QAT: el empaquetado sin pérdida sirve como caso de estudio reproducible para evaluar el impacto de la conversión a GGUF frente a la recuantización clásica.
- Servicio HTTP compatible con OpenAI: `llama-server --jinja` expone una API estándar que se puede conectar a orquestadores de agentes y clientes existentes sin reescribir la capa de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan evaluaciones end-to-end con `llama.cpp-noesis` sin modificar, sobre dos GPU (RTX 4080 y RTX 5070 Ti, `sm_89;sm_120`, `-ngl 99 -c 16384 -fa on --jinja`):

| Tarea | Categoria | Resultado | Velocidad de prompt | Velocidad de generacion |
|---|---|---|---|---|
| T1: revision de estado en japones, 3 turnos | Chat multi-turno y JSON | PASS | 381–1032 tok/s | 43,4–43,8 tok/s |
| T2: paridad de divisores y filtrado de primos | Logica y matematicas en japones | PASS | 1471,4 tok/s | 43,8 tok/s |
| T3: planificador de tareas DAG | Python avanzado (145 lineas) | PASS | no disponible | no disponible |

El resto de la tabla de evaluación queda truncado en la información proporcionada, por lo que no se puede recuperar su contenido.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 16,23 GiB; con caché KV híbrida SWA-2048 más global NoPE y contexto de 16384 con decodificación flash, se ha ejecutado con la totalidad de las capas en GPU (`-ngl 99`) en una configuración de RTX 4080 más RTX 5070 Ti.
- GPU recomendadas: dos GPU con 16 GB de VRAM (RTX 4080, RTX 5070 Ti) para el montaje probado; una GPU de 24 GB (RTX 4090) o superior (A100 40/80 GB, H100) permite mayor margen de contexto.
- Cabida en GPU de consumo: sí, en configuraciones con al menos ~18–20 GB útiles de VRAM sumadas, o en una única RTX 4090 con contexto reducido.
- Opciones de despliegue: `llama-cli` y `llama-server` de `Altena-Works/llama.cpp-noesis` o llama.cpp compatible; alternativa con memoria jerárquica estricta O(1) mediante `Noesis-Halo` y el paquete SafeTensors (101,2 MiB fijos en GPU más ~300–313 MiB de RAM de host).
- Latencia y throughput estimados: 43,4–43,8 tok/s de generación y entre 381 y 1471 tok/s de prompt en el hardware indicado, con `-c 16384 -fa on`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF (este) | 27,85B | 1M en metadatos (probado a 16K) | GGUF `Q4_1` (16,23 GiB) | MIT en la conversion; Apache-2.0 y politica de uso en pesos | Hugging Face, `llama.cpp-noesis` |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo | 27,85B | 1M en metadatos | SafeTensors QAT `fractional_q4` | MIT en la conversion; Apache-2.0 en pesos | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 27,85B | 1M en metadatos | INT4 QAT original | Apache-2.0 y politica de uso | Hugging Face (modelo base) |

No se dispone de modelos comparables de terceros con características equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modelo es de tipo conversacional y puede inventar datos en tareas abiertas.
- La caché KV híbrida SWA-2048 más global NoPE con 1M de contexto declarado no se ha validado en esta conversión más allá de pruebas con `-c 16384`; el rendimiento real a contextos muy largos es desconocido.
- El bucle de memoria jerárquica Noesis-Halo no está conectado en `llama-cli`/`llama-server` estándar; para el runtime O(1) completo hay que usar el paquete SafeTensors y `Altena-Works/Noesis-Halo`.
- El codificador de visión opcional no está incluido en el GGUF, por lo que el modelo se limita a texto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: la conversión es MIT, pero los pesos subyacentes están bajo Apache-2.0 y `USAGE_POLICY.md`, que debe revisarse antes de uso comercial en producción.
- La evaluación publicada es limitada (unas pocas tareas en japonés e inglés) y fue realizada por el propio autor de la conversión, sin comparación frente a otros modelos.
- No se documenta soporte de tool calling explícito; si se requiere en producción, debe verificarse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Modelo base en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Runtime Python Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Motor de inferencia C++17/CUDA: https://github.com/Altena-Works/llama.cpp-noesis
- Archivo GGUF: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/Muse-Glimmer-1.5-30B-INT4-noesis-halo-Q4_1.gguf
- Verificación de procedencia: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/gguf_verification.json
- Licencia MIT: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE
- Licencia Apache-2.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/LICENSE-APACHE-2.0
- Politica de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF/blob/main/USAGE_POLICY.md
