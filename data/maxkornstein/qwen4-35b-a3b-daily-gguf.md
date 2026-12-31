# maxkornstein/Qwen4-35B-A3B-Daily-GGUF

## Resumen

Daily P00 es una cuantización GGUF en precisión mixta del modelo MoE Swift-Qwen4-35B-A3B (desarrollado por el usuario ukisai), publicada por maxkornstein el 26 de diciembre de 2026. Su objetivo es ofrecer una variante optimizada para ejecución en CPU con llama.cpp, manteniendo los 256 expertos enrutados por capa del modelo original y priorizando la latencia por respuesta correcta en tareas de chat, SQL, aritmética y tool calling.

El repositorio ocupa 25,0 GB y se distribuye en dos ficheros GGUF (parte 1 y 2 de 2) con checksums SHA256. Según la model card, Daily P00 obtiene 46/48 respuestas correctas en 48 preguntas de aritmética, SQL y búsquedas, con 10,73 segundos por respuesta correcta, frente a 12,68 del build Swift IQ2_S (48/48) y 14,61 del GSQ-RCO Q2_K_XL (44/48), medido sobre cuatro hilos de AMD EPYC con el mismo runtime V85.

Es relevante porque demuestra un enfoque de cuantización mixta orientado a throughput efectivo en hardware sin GPU (CPU-only), con soporte de tool calling y compatibilidad con endpoints. La arquitectura subyacente es un transformer MoE con expansión experimental (etiqueta qwen4exp), aunque la model card no detalla número de capas, dimensión ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con extensión qwen4exp; 256 expertos enrutados por capa |
| Parametros totales | 55.518.065.792 (según metadatos del Hub; el nombre del repo indica 35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecución usa -c 4096) |
| Tipos de cuantizacion | GGUF en precisión mixta con lookup IQ4_NL (build Daily P00); imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: 00001-of-00002 y 00002-of-00002), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un MoE con 256 expertos enrutados por capa y sufijo "qwen4exp", lo que sugiere una variante experimental de la familia Qwen4. Daily P00 es una cuantización GGUF en precisión mixta que conserva íntegros todos los expertos enrutados del original, a diferencia de cuantizaciones más agresivas que podrían descartar o fusionar expertos. El build incorpora un lookup IQ4_NL y fue generado con imatrix, según las etiquetas del repositorio.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de atención o decodificación especulativa. Las etiquetas "tool-calling", "mixed-precision", "cpu" y "conversational" indican que la cuantización está afinada para flujos de conversación con llamadas a herramientas en entornos sin GPU, pero no se detallan los ajustes concretos de entrenamiento.

## Capacidades

- Generación de texto conversacional y multi-turno orientada a chat local.
- Razonamiento aritmético básico y consultas estructuradas (SQL), validado en 48 preguntas de aritmética, SQL y búsquedas.
- Tool calling / function calling: 15/16 flujos de herramientas correctos en el benchmark de la model card.
- Uso en agentes y workflows multi-paso con tools, según la columna "Tool workflows".
- Ejecución en CPU pura sin GPU: el autor reporta 15,47 tokens/s de decodificación en cuatro hilos AMD EPYC.
- Compatibilidad con la API de endpoints (etiqueta endpoints_compatible) y con llama-server con soporte Jinja para plantillas de chat.
- No hay evidencia de soporte de visión, audio, thinking mode ni capacidades multilingües declaradas; los idiomas figuran como no disponibles.

## Casos de uso

- **Asistencia SQL en local**: el modelo responde preguntas tipo "ranking de clientes por gasto en SQLite" con un esquema dado; su ventaja es ejecutarse sin GPU en servidores de datos aislados, importante cuando no se pueden enviar esquemas a APIs externas.
- **Chat conversacional offline en estaciones de trabajo**: al funcionar con llama-server en `127.0.0.1:8080` y una ventana útil de al menos 4096 tokens en el ejemplo, sirve para asistentes locales en entornos sin GPU dedicada.
- **Integración en pipelines de tool calling**: la tasa de 15/16 flujos de herramientas permite usarlo como planificador de llamadas en automatizaciones internas (consultas a bases de datos, cálculos, búsquedas) en servidores de CPU sobredimensionados (EPYC o similares).
- **Prototipado de agentes multi-paso en CPU**: para desarrolladores que necesitan validar promesas de agentes con razonamiento encadenado antes de pasar a GPU, Daily P00 reduce el coste de infraestructura al usar solo hilos de CPU.
- **Evaluación de cuantizaciones**: como referencia reproducible (checksums SHA256, runtime V85, 48 preguntas), sirve de benchmark interno para comparar builds GGUF alternativos en el mismo hardware.
- **Despliegue en edge y entornos air-gapped**: al ser GGUF con Apache 2.0 y pesos divididos en dos ficheros, se puede desplegar en máquinas aisladas sin red, lo que encaja con auditorías, laboratorios o entornos regulados.
- **Razonamiento aritmético asistido**: el 46/48 en un conjunto mixto de aritmética y consultas lo hace apto para asistentes de cálculo sencillo dentro de flujos controlados.

## Benchmarks y rendimiento

Datos publicados en la model card (48 preguntas de aritmética, SQL y búsquedas; mismo runtime V85; cuatro hilos AMD EPYC):

| Build | Respuestas correctas | Segundos por respuesta correcta | Flujos de herramientas |
|---|---:|---:|---:|
| Daily P00 | 46/48 | 10,73 | 15/16 |
| Swift IQ2_S | 48/48 | 12,68 | 16/16 |
| GSQ-RCO Q2_K_XL | 44/48 | 14,61 | 16/16 |

Métrica adicional del autor: Daily P00 tarda un 15,35 % menos de tiempo por respuesta correcta que Swift y un 26,52 % menos que GSQ-RCO, incluyendo los fallos en el cómputo. Velocidad de decodificación reportada: 15,47 tokens/s en cuatro hilos AMD EPYC.

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM**: no disponible explícitamente; el build está optimizado para CPU (`-ngl 0`), por lo que la memoria necesaria es RAM del sistema.
- **RAM estimada**: aproximadamente los 25 GB del repositorio más el contexto y el overhead de llama.cpp; se recomienda al menos 32 GB de RAM para el contexto de 4096 tokens del ejemplo.
- **GPU**: no requerida. El comando de referencia usa `-ngl 0` (sin capas en GPU). No se han publicado pruebas en A100, H100 ni RTX 4090.
- **Hardware de referencia**: cuatro hilos de AMD EPYC (quedan dentro de servidores EPYC o estaciones de trabajo con CPU multi-núcleo).
- **Cabe en GPU de consumo**: no hay datos; por tamaño (~25 GB) cabría en tarjetas con 24 GB solo si se redujera el contexto o se hiciera offload parcial, pero no está verificado.
- **Opciones de despliegue**: llama.cpp (build b13171 o compatible con `qwen4exp` y lookup IQ4_NL) y llama-server; GGUF es compatible con Ollama y otros runtimes basados en llama.cpp, aunque no se han probado en esta model card.
- **Throughput y latencia**: 15,47 tokens/s en decodificación y 10,73 s por respuesta correcta en la carga de benchmark descrita; en hardware distinto no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el conjunto del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daily P00 (este) | 55,5 B (metadatos), MoE 35B-A3B | no disponible | 46/48 correctas; 10,73 s/correcta; 15/16 tools | Apache 2.0 | GGUF, 2 ficheros, 25,0 GB |
| Swift IQ2_S (mismo linaje) | 35B-A3B (nombre) | no disponible | 48/48 correctas; 12,68 s/correcta; 16/16 tools | Apache 2.0 (modelo base) | GGUF en repositorio de ukisai |
| GSQ-RCO Q2_K_XL | no disponible | no disponible | 44/48 correctas; 14,61 s/correcta; 16/16 tools | no disponible | GGUF |

No se dispone de comparativas con modelos de referencia (Llama, Mistral, DeepSeek, Qwen orientado a API) en la información proporcionada.

## Limitaciones y advertencias

- **Formato y runtime específicos**: requiere llama.cpp b13171 o un build compatible con `qwen4exp` y lookup IQ4_NL; sin ese soporte, el modelo no carga correctamente. Los dos GGUF deben mantenerse juntos.
- **Rendimiento inferior en precisión bruta**: Daily P00 acierta 46/48 frente a 48/48 de Swift IQ2_S; si el objetivo es máxima precisión por encima de latencia, Swift es preferible.
- **Tool calling no perfecto**: 15/16 en flujos de herramientas, por debajo del 16/16 de los otros dos builds; conviene validar en producción.
- **Idiomas y contexto no documentados**: los idiomas figuran como no disponibles y no se especifica la ventana de contexto máxima; el `-c 4096` del ejemplo es una configuración de prueba, no necesariamente el límite del modelo.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación ni de tasas de error fuera del conjunto de 48 preguntas.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B y de los datos de entrenamiento subyacentes antes de desplegar en producción.
- **Caudal bajo**: 15,47 tokens/s en decodificación es adecuado para chat interactivo individual, pero puede ser insuficiente para cargas concurrentes sin cola.
- **Repositorio muy reciente y de baja tracción**: 2 descargas y 1 like; no hay evidencia de pruebas de terceros ni de auditorías independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxkornstein/Qwen4-35B-A3B-Daily-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- llama.cpp release b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- BENCHMARKS.md, NOTICE, LICENSE y SHA256SUMS: ficheros dentro del repositorio del autor
