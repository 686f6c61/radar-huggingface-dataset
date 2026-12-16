# africanin/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una compilación cuantizada en formato GGUF de Inkling-2-Mini, un modelo multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado originalmente por Thinking Machines. La versión aquí presentada, publicada por el usuario africanin, aplica un ajuste LoRA "uncensored" sobre el modelo base y ofrece tanto el adaptador como ficheros GGUF con la modificación ya integrada, listos para su uso en llama.cpp.

El modelo base tiene 26.400 millones de parámetros totales con 3.400 millones activos por token, y emplea una arquitectura de núcleo con bucles ("looped core") que se integra en llama.cpp mediante la PR #32694. Acepta entradas de texto e imagen, con un proyector de visión separado en formato F16 o BF16. La licencia del modelo base y de esta derivación es Apache 2.0.

Su relevancia radica en que permite ejecutar localmente un modelo MoE multimodal de gran tamaño con requisitos de VRAM moderados gracias a la cuantización (desde 8,67 GB en IQ2_M hasta 16,53 GB en Q4_K), y en que el ajuste LoRA elimina las restricciones de contenido del modelo original. La información disponible no detalla el proceso de entrenamiento del ajuste ni los datos utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo en bucle (looped core), multimodal texto-imagen |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | No disponible en la información proporcionada (la configuración de ejemplo usa `-c 32768`, y se mencionan pruebas con 185.000 tokens de contexto) |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS; LoRA en GGUF; proyector de visión F16/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de tipo Mixture of Experts con 26,4B parámetros totales y 3,4B activos por token. Su característica distintiva es un "looped core" (núcleo con bucles), una arquitectura que repite el paso por determinadas capas del transformer, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Esta arquitectura requiere soporte específico en llama.cpp, introducido en la PR #32694, y los ficheros GGUF actuales de este repositorio están construidos para esa implementación (la implementación antigua de la PR #32695 ya no es necesaria).

El modelo acepta entradas de texto e imagen mediante un proyector de visión (`mmproj`) separado, que en este repositorio se distribuye sin cambios respecto al original en versiones F16 y BF16. El ajuste "uncensored" se aplica como un adaptador LoRA que puede cargarse sobre cualquier GGUF del modelo base o bien venir integrado en los ficheros GGUF ya fusionados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO, ni en el modelo base ni en el ajuste LoRA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión.
- Razonamiento y generación de código (capacidades inferidas del tipo de modelo, no detalladas en la información disponible).
- Ajuste "uncensored" que elimina las restricciones de contenido del modelo original.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización con imatrix (tag `imatrix`).
- No se menciona soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- **Asistente conversacional local con privacidad**: el modelo puede ejecutarse íntegramente en local con llama.cpp y una GPU de consumo, gestionando conversaciones multi-turno sin enviar datos a servicios externos, gracias a su ventana de contexto configurable (32K en la configuración de ejemplo).
- **Análisis de imágenes en local**: el proyector de visión permite describir, clasificar o extraer información de imágenes sin depender de APIs externas, útil en flujos de trabajo con datos sensibles.
- **Generación de contenido sin restricciones editoriales**: el ajuste uncensored lo hace adecuado para aplicaciones de escritura creativa o investigación donde el modelo original aplicaría filtros de contenido.
- **Prototipado de agentes multimodales**: al ser un MoE con solo 3,4B parámetros activos, ofrece un equilibrio entre capacidad y velocidad de inferencia que facilita iterar en prototipos de agentes que procesan texto e imagen.
- **Despliegue en servidores con VRAM limitada**: las cuantizaciones IQ2_M (8,67 GB) e IQ3_S (13,34 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, y la técnica de offload de expertos a CPU descrita en la model card reduce aún más el pico de VRAM (de 16,70 a 13,62 GiB en una A10).
- **Evaluación comparativa de cuantizaciones**: el repositorio publica métricas de KLD y top-1 frente al BF16 original, lo que permite a investigadores medir el impacto de cada cuantización en la fidelidad de la generación (por ejemplo, AD-Q4_K mantiene el top-1 en el 95,6% de los casos con 0,0115 de KLD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente al BF16 original:

| Fichero | Tamaño en disco (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| LoRA (adaptador) | 0,04 | — | — |
| mmproj F16/BF16 | 0,64 | — | — |

Las métricas se calcularon sobre un corpus neutro de 87 fragmentos de 4096 tokens. Como referencia, el AD-Q4_K del repositorio base obtiene 0,0080 de KLD y 96,3% de top-1.

## Requisitos de hardware

- **VRAM estimada**: entre 8,67 GB (AD-IQ2_M) y 16,53 GB (AD-Q4_K) para los pesos; el proyector de visión añade 0,64 GB. Con caché KV en Q8_0 y contexto de 32K, el pico medido en una NVIDIA A10 fue de 16,70 GiB con todos los expertos en GPU, reducible a 13,62 GiB moviendo expertos FFN a CPU.
- **GPU recomendadas**: NVIDIA A10 (mediciones publicadas), RTX 3060 (configuración compartida por un usuario), y en general GPUs con 12-16 GB de VRAM para las cuantizaciones más pequeñas.
- **Cabe en GPU de consumo**: sí, con AD-IQ2_M (8,67 GB) o AD-IQ3_S (13,34 GB) en GPUs de 12-16 GB como la RTX 3060 o RTX 4070.
- **Opciones de despliegue**: llama.cpp (versión b12600 o superior, con soporte de la arquitectura loop de Inkling 2), llama-server; también disponible vía API en aimlapi.com según la model card.
- **Latencia y throughput**: en una A10 con AD-IQ4_XS y contexto de 32K, la decodificación alcanza 44,1 tok/s con todos los expertos en GPU y 39,3 tok/s con offload parcial a CPU. Con 180.000 tokens de entrada, el procesamiento del prompt fue de 104,4 tok/s y la generación de 19,2 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio repositorio base (AtomicChat/Inkling-2-Mini-GGUF) ofrece las mismas cuantizaciones sin el ajuste uncensored, con métricas de fidelidad ligeramente superiores (AD-Q4_K: 0,0080 de KLD y 96,3% de top-1 frente a 0,0115 y 95,6% de esta versión).

## Limitaciones y advertencias

- **Sesgos y contenido**: al tratarse de un ajuste "uncensored", el modelo puede generar contenido que el modelo original rechazaría; no se documentan los sesgos introducidos por el ajuste LoRA.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación; como cualquier modelo de lenguaje, existe riesgo, especialmente en las cuantizaciones más agresivas (AD-IQ2_M pierde aproximadamente un 14% de fidelidad top-1 frente al BF16).
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza un rendimiento adecuado en castellano.
- **Licencia**: Apache 2.0 permite uso comercial, pero el ajuste uncensored puede entrar en conflicto con políticas de contenido de plataformas de despliegue; el usuario debe evaluar la responsabilidad legal del contenido generado.
- **Compatibilidad**: requiere llama.cpp b12600 o superior con soporte de la arquitectura loop de Inkling 2; versiones anteriores no cargarán los GGUF actualizados.
- **Contexto**: aunque se mencionan pruebas con 185.000 tokens, la longitud de contexto oficial del modelo no está documentada en la información disponible.
- **Madurez del repositorio**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total es de 222,2 GB, lo que sugiere que incluye múltiples cuantizaciones y artefactos de evaluación; conviene verificar qué ficheros son necesarios antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/africanin/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF del modelo base (sin uncensor): https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Repositorio GGUF Base: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- API: https://aimlapi.com/inkling-2-mini-uncensored
- PR de llama.cpp con soporte de la arquitectura loop: https://github.com/ggml-org/llama.cpp/pull/32694
- PR antigua de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32695
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
