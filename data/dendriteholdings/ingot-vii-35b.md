# dendriteholdings/Ingot-VII-35B

## Resumen

Ingot-VII-35B es un modelo de lenguaje en formato GGUF derivado de Qwen/Qwen4-35B-A3B, publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que se mantiene más cercana a él. El modelo no es un entrenamiento nuevo: los pesos son exactamente los subidos por el minero (hotkey `5CrsMxWHm1YWpiaCDtkHqYFhjHm62RLAoVjtpTV9DwGivds7`, uid 125), procedentes de la submission `17d0fb2e-b444-4544-983c-87dbaf3362c9`.

Su relevancia es doble. Por un lado, sirve como referencia de cuantización de bajo coste de un modelo MoE de la familia Qwen4, con una métrica objetiva de fidelidad respecto al profesor BF16: KL(profesor ‖ modelo) de 0,16412 por token de respuesta, frente al 0,28038 del modelo que batió en la misma evaluación. Por otro, documenta un ecosistema de ejecución específico: el archivo requiere el fork de Dendrite de llama.cpp (basado en PrismML) en el commit `40e2018`, no llama.cpp estándar.

El repositorio ocupa 20,0 GB y los metadatos del Hub declaran 55.518.065.792 parámetros en los pesos completos. La model card no detalla la arquitectura interna ni la longitud de contexto, y la licencia y los idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B; el sufijo A3B indica arquitectura MoE, sin detalle en la model card) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion exacto no disponible; el repo ocupa 20,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-VII-35B.gguf`) |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Libreria | llama.cpp (fork de Dendrite, commit `40e2018`) |
| Vision | no incluida; requiere el mmproj de Ingot-genesis-35B-Q2 (no probado con estos pesos) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna más allá de lo que se deduce del modelo base: Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. La model card no describe capas, número de expertos, función de activación ni mecanismos de atención.

El proceso de obtención no es un entrenamiento clásico sino una cuantización competitiva: un profesor fijo en BF16 se cuantiza en el subnet Ingot de Bittensor, y los validadores puntúan cada submission midiendo la divergencia KL(profesor ‖ modelo) de las distribuciones de siguiente token sobre los tokens de respuesta, ponderando los dominios según su peso en las muestras. El modelo ganador obtuvo 0,16412 frente a 0,28038 del modelo anterior. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO, porque el modelo hereda el conocimiento del profesor Qwen4-35B-A3B sin reentrenamiento.

La innovación técnica destacable es de despliegue: el GGUF usa el layout y el tokenizador de `dendriteholdings/Ingot-genesis-35B-Q2` y necesita el fork de Dendrite de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`, con las opciones `-ngl 99 -fa on --jinja --spec-type ngram-mod` (atención flash y decodificación especulativa por n-gramas).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento, código y matemáticas heredados del modelo base Qwen4-35B-A3B, sin evaluación publicada en esta ficha.
- Soporte de plantilla de chat mediante `--jinja` en llama-server, lo que habilita el formato de mensajes del tokenizador de genesis.
- Decodificación especulativa n-gram (`--spec-type ngram-mod`) para acelerar la inferencia.
- Capacidad multimodal condicional: acepta entrada de imagen solo si se añade el mmproj de Ingot-genesis-35B-Q2; la calidad de imagen no está probada y el subnet puntúa únicamente el modelo de texto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y uso en agentes: no confirmados en la model card; dependen de las capacidades del modelo base y de la plantilla Jinja.

## Casos de uso

- Evaluación de cuantizaciones: usar Ingot-VII-35B como referencia pública de un GGUF ganador en Ingot y comparar su KL de 0,16412 frente a otras cuantizaciones del mismo profesor Qwen4-35B-A3B.
- Despliegue de bajo coste en servidor propio: al ser un MoE cuantizado de 20 GB, cabe en una GPU de 24 GB con capas descargadas a CPU o en dos GPU consumer, y se sirve con llama-server del fork de Dendrite usando `-ngl 99 -fa on --jinja --spec-type ngram-mod`.
- Chat conversacional local: el tag `conversational` y la plantilla Jinja permiten montar un asistente de texto en estación de trabajo con una sola GPU, sin depender de APIs externas.
- Investigación sobre subnets de Bittensor: reproducir el pipeline de validación de Ingot cargando este GGUF en el commit exacto `40e2018` y midiendo la divergencia KL frente al profesor BF16.
- Base para experimentos de decodificación especulativa: el soporte ngram-mod integrado permite medir ganancias de throughput en generación larga con el mismo binario.
- Prototipado multimodal condicional: añadiendo `Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` se puede probar entrada de imagen en llama-server, asumiendo que la calidad no está garantizada porque el proyector se creó para genesis.
- Integración en pipelines de texto con API compatible con endpoints: el tag `endpoints_compatible` facilita exponer el modelo tras una interfaz HTTP de llama-server para tareas de resumen, extracción o generación de borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la métrica de fidelidad del subnet:

| Metrica | Ingot-VII-35B | Modelo anterior (king batido) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,16412 | 0,28038 |

No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 20,0 GB, por lo que la inferencia completa requiere aproximadamente 20-22 GB de VRAM si se cargan todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para carga completa; en consumer, RTX 3090/4090 (24 GB) es el mínimo práctico para `-ngl 99`.
- Cabe en consumer GPU: sí, en RTX 3090, RTX 4090 y RTX 5090 con 24 GB o más; con 16 GB o menos habrá que descargar capas a CPU y aceptar menor throughput.
- Opciones de despliegue: exclusivamente llama.cpp del fork de Dendrite en el commit `40e2018` (compilado con `-DGGML_CUDA=ON`); llama.cpp estándar no ejecuta este archivo. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La decodificación especulativa ngram-mod está activada por defecto en el comando recomendado, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-VII-35B | 55,5B totales (MoE, ~3B activos según nombre) | no disponible | no disponible | GGUF (20 GB) | Requiere fork de llama.cpp; KL 0,16412 frente al profesor |
| Qwen/Qwen4-35B-A3B | 35B (MoE) | no disponible | no disponible | safetensors (BF16) | Modelo base y profesor; mayor huella de memoria |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | GGUF Q2 | Mismo layout y tokenizador; aporta el mmproj de visión |
| Modelo king anterior en Ingot | no disponible | no disponible | no disponible | GGUF | KL 0,28038, peor fidelidad que Ingot-VII-35B |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar al autor y al modelo base Qwen4-35B-A3B antes de producción.
- Compatibilidad restringida: no funciona con llama.cpp estándar; exige el fork de Dendrite en el commit `40e2018`, lo que complica el mantenimiento y la actualización.
- Fidelidad imperfecta al profesor: el KL de 0,16412 implica divergencia en las distribuciones de siguiente token; en tareas sensibles puede degradar respecto al BF16.
- Visión no validada: el mmproj procede de Ingot-genesis-35B-Q2 y no se ha probado con estos pesos; el subnet solo puntúa texto.
- Idiomas y contexto sin documentar: no se puede planificar ventanas largas ni cobertura multilingüe sin medirlas.
- Riesgo de alucinación y sesgos: no evaluados en la model card; son los heredados del modelo base y de la cuantización.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: ecosistema de soporte mínimo y sin validación comunitaria.
- El archivo es un espejo byte a byte de la subida del minero; cualquier incidencia de calidad debe reportarse al autor original, no a dendriteholdings.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VII-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Layout y tokenizador de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de ejecución: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
