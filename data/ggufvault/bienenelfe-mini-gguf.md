# ggufvault/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini-GGUF es la versión cuantizada en formato GGUF del modelo base Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault. Se trata de un modelo de generación de texto de arquitectura Bienenelfe1ForCausalLM con 11.924.513.024 parámetros totales (aproximadamente 11,92 mil millones) y una ventana de contexto máxima de 262.144 tokens (256K). El repositorio contiene pesos en cuantización estática Q8_0 generados con llama.cpp, lo que permite su despliegue local en runtimes como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base está desarrollado por Aleph-Alpha y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La versión GGUF mantiene esa misma licencia y añade compatibilidad con endpoints y herramientas de inferencia local. El modelo está etiquetado como MoE (mixture of experts) y soporta conversación multi-turno con formato ChatML, además de tool calling mediante una sintaxis específica de herramientas.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local de un modelo de 11,9B parámetros con contexto muy largo (256K) y licencia permisiva, orientado a idiomas alemán e inglés. El repositorio es reciente (creado el 13 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicación de cuantización de un tercero, no del autor original del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE, según tags del repositorio) |
| Parámetros totales | 11.924.513.024 (11,92B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | Q8_0 (disponible en el repo); la model card menciona también Q6_K, Q5_K_M y Q4_K_M como métodos de conversión, pero solo Q8_0 figura como archivo publicado |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Bienenelfe-Mini-Q8_0.gguf, 12,73 GB); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Bienenelfe1ForCausalLM, un transformer causal con mezcla de expertos (MoE) según las etiquetas del repositorio. El dato de parámetros totales proviene de los safetensors del modelo base (11.924.513.024), pero no se dispone de información sobre el número de parámetros activos por token, el número de expertos ni la configuración interna de la capa MoE. La ventana de contexto es de 262.144 tokens, lo que sitúa al modelo en la categoría de contexto largo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Tampoco hay datos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de la arquitectura MoE declarada. La model card del repositorio GGUF se limita a documentar el proceso de cuantización y el formato de prompt, sin detallar el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con formato de prompt ChatML (`<|im_start|>`, `<|im_end|>`).
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` en el prompt, con salida JSON estructurada.
- Compatibilidad con servidores OpenAI-compatible (llama-server con `--jinja`) para integración en aplicaciones existentes.
- Capacidad de conversación multi-turno con contexto largo (hasta 256K tokens).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens, adecuado para atención al cliente o asistentes personales desplegados en local con Ollama o LM Studio.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, permite resumir o analizar contratos, informes o expedientes extensos en una sola pasada sin truncar el contenido.
- Automatización con tool calling: la sintaxis `<tool_call>` permite integrar el modelo en pipelines que invocan APIs externas, bases de datos o funciones del sistema, usando llama-server con `--jinja`.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo Q8_0 (12,73 GB) requiere aproximadamente 15,5 GB de VRAM/RAM, por lo que cabe en GPUs como RTX 4090 (24 GB) o en configuraciones híbridas GPU+RAM.
- Prototipado rápido de aplicaciones LLM: al estar disponible en formato GGUF y con soporte para Ollama (`ollama run hf.co/ggufvault/Bienenelfe-Mini-GGUF:Q8_0`), permite iterar sin infraestructura de servidor dedicada.
- Integración en Open WebUI o Jan: el modelo puede conectarse a interfaces de chat autoalojadas mediante endpoint OpenAI-compatible en `http://127.0.0.1:8080/v1`.
- Investigación sobre cuantización: al ser una conversión Q8_0 de un modelo MoE de 11,9B, sirve como caso de estudio para evaluar la preservación de precisión frente a BF16 en tareas de generación y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 15,5 GB (12,73 GB de pesos + 1–2 GB de headroom para KV-cache según la model card).
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para offload completo; GPUs con 16 GB pueden requerir offload parcial.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con ≥16 GB de VRAM; en GPUs de 12 GB sería necesario offload híbrido a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI (vía endpoint OpenAI-compatible); la model card menciona también vLLM en los tags, aunque no se documenta configuración específica.
- Latencia y throughput: no disponible en la información proporcionada.
- Contexto de ejecución: la model card sugiere `-c 16384` para CLI y `-c 32768` para servidor, muy por debajo del máximo de 256K, lo que implica que el contexto completo requeriría KV-cache adicional no cuantificada en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-GGUF (este) | 11,92B (MoE) | 256K | Apache 2.0 | GGUF Q8_0 | Hugging Face (ggufvault) |
| Aleph-Alpha/Bienenelfe-Mini (base) | 11,92B (MoE) | 256K | Apache 2.0 | safetensors | Hugging Face (Aleph-Alpha) |
| Alternativas de ~12B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada. La comparación más directa es con el modelo base original, que comparte arquitectura, parámetros y contexto, pero se distribuye en safetensors y requiere mayor VRAM (aproximadamente 24 GB en BF16).

## Limitaciones y advertencias

- Idiomas limitados: solo se declaran alemán e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base ni de la cuantización.
- Contexto efectivo: aunque el máximo es 256K tokens, la model card sugiere configuraciones de 16K–32K en los ejemplos de ejecución, lo que puede indicar limitaciones prácticas de memoria o degradación más allá de cierto umbral.
- Licencia: Apache 2.0 permite uso comercial, pero la cuantización es de un tercero (ggufvault) y no del autor original; conviene verificar la licencia del modelo base en su repositorio oficial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria sobre la calidad de la cuantización.
- Parámetros activos no disponibles: al ser MoE, el coste computacional real por token no puede estimarse con los datos proporcionados.
- Tool calling: la sintaxis documentada requiere `--jinja` en llama-server; sin esa opción, el soporte de herramientas puede no funcionar correctamente.
- Fecha de creación futura (2026-12-13) en los metadatos: conviene tratar las fechas con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Archivo Q8_0: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF/resolve/main/Bienenelfe-Mini-Q8_0.gguf
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
