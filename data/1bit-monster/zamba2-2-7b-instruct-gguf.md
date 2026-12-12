# 1bit-MONSTER/Zamba2-2.7B-instruct-GGUF

## Resumen

Zamba2-2.7B-instruct-GGUF es una conversión a formato GGUF del modelo Zamba2-2.7B-instruct desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. El modelo original emplea una arquitectura híbrida que combina capas Mamba-2 con bloques transformer compartidos, lo que le permite mantener una ventana de contexto larga con un coste computacional de atención reducido en comparación con un transformer denso equivalente. Esta conversión concreta distribuye un único archivo en cuantización Q8_0.

La relevancia de esta ficha radica en que el repositorio no es una conversión estándar de llama.cpp: depende de un fork específico del motor (1bit engine) que incorpora el soporte del bloque Zamba2, un escaneo Mamba-2 para Vulkan adaptado al tamaño de estado de este modelo y una corrección del conversor que resolvía una puntuación de token errónea. Además, la propia model card documenta una limitación operativa importante en la versión rc1 del motor sobre GPU HRX, lo que condiciona su despliegue en producción.

El modelo base está pensado para uso conversacional (instruct) y se distribuye bajo licencia Apache 2.0. El recuento real de parámetros en safetensors es de 3.828.481.440, superior al "2.7B" del nombre comercial, un detalle relevante a la hora de estimar requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-2 con bloques transformer compartidos (Zamba2) |
| Parametros totales | 3.828.481.440 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q8_0 (único archivo publicado); la model card menciona Q6_K como punto óptimo de la familia, pero no se publica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo `Zamba2-2.7B-instruct-Q8_0.gguf`, 2728 MiB) |

## Arquitectura y entrenamiento

El modelo base Zamba2-2.7B-instruct de Zyphra emplea una arquitectura híbrida en la que las capas Mamba-2 (modelos de espacio de estados) se intercalan con bloques transformer cuyos parámetros se comparten entre distintas profundidades. Este diseño busca reducir el coste de la atención cuadrática manteniendo la capacidad de modelado de un transformer, y es la razón por la que el modelo requiere soporte específico en el runtime: llama.cpp incorpora el bloque Zamba2 a través de la integración ggml-org/llama.cpp#21412, que el fork de 1bit-MONSTER recoge.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de Zyphra y no se recogen aquí. En cuanto a la conversión, el proceso documentado es `convert_hf_to_gguf.py` con `--outtype f16` seguido de `llama-quantize` para generar el brazo Q8_0. Un detalle técnico relevante es que el conversor de Zamba2 escribe el tensor adaptador `ffn_gate_up_adapter`, que debe mantenerse en f16 (`--tensor-type ffn_gate_up_adapter=f16`) con cuantizadores antiguos; de lo contrario se degrada la fidelidad. La validación reportada incluye una comparación de divergencia KL frente a una referencia BF16 propia (5.732 MiB) sobre 16 ventanas de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generación de texto conversacional: el modelo es una variante instruct, orientada a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones: formato conversacional heredado del modelo base.
- Procesamiento de contexto largo: la arquitectura híbrida Mamba-2/transformer está diseñada para secuencias extensas con coste de atención reducido (longitud exacta no disponible).
- Ejecución en CPU y GPU mediante llama.cpp y el fork de 1bit engine.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles, aunque no se detalla el protocolo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; no se mencionan en la model card.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse en infraestructura propia con llama.cpp o el motor de 1bit, gestionando diálogos multi-turno sin dependencia de APIs externas, gracias a su licencia Apache 2.0 y a un tamaño que cabe en memoria de una sola máquina.
- Procesamiento de documentos largos en local: la arquitectura híbrida Mamba-2/transformer reduce el coste de atención en secuencias extensas, lo que lo hace adecuado para resumir o extraer información de textos largos en entornos con recursos limitados (la longitud de contexto concreta debe confirmarse en la model card del modelo base).
- Prototipado rápido de aplicaciones de IA generativa: al ser un GGUF de 2,7 GB, se puede cargar en estaciones de trabajo convencionales para validar ideas antes de escalar a modelos mayores.
- Investigación sobre arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de capas Mamba-2 frente a transformers en tareas de generación, comparando la divergencia KL y la fidelidad de cuantización documentada.
- Generación de texto en pipelines por lotes: con un rendimiento medido de 45,2 tok/s en decodificación (Vulkan, Radeon 8060S, Q8_0) y 1541 tok/s de prefill en pp256, es viable para tareas de generación por lotes de volumen moderado en hardware de consumo.
- Chatbot embebido en aplicaciones de escritorio o edge: el tamaño del archivo (2728 MiB) permite integrarlo en aplicaciones locales con GPU integrada o de gama media, siempre que se use un runtime con soporte Zamba2.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización y de velocidad medidas con herramientas de llama.cpp:

| Metrica | Valor |
|---|---|
| Tamano del archivo Q8_0 | 2728 MiB |
| KLD media frente a BF16 (16 × 512 tokens, wikitext-2, CPU) | 0,001242 |
| Coincidencia top-1 | 98,24 % |
| Prefill pp256 (Vulkan, Radeon 8060S) | 1541 tok/s |
| Prefill pp512 (HRX, Ryzen AI Max+ 395) | 363,24 tok/s |
| Prefill pp4096 (HRX) | 25,79 tok/s |
| Decodificacion tg64 (Vulkan) | 45,2 tok/s |
| Decodificacion tg128 (HRX) | 32,87 tok/s |
| Temperatura de control (Tctl) | 66 C |

Como referencia, la model card indica que el punto óptimo de la familia sería Q6_K (2119 MiB, KLD 0,00724, top-1 95,71 % a 32 ventanas), pero ese archivo no se publica en este repositorio.

## Requisitos de hardware

- VRAM estimada: unos 2728 MiB para el archivo Q8_0; con overhead del runtime, se recomienda al menos 4 GB de memoria de GPU o unificada para cargar el modelo completo en dispositivo.
- GPU recomendadas: el autor valida sobre Radeon 8060S (Strix Halo, Ryzen AI Max+ 395) vía Vulkan y sobre GPU HRX. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, por tamaño; cabe en GPUs con 4-8 GB de VRAM o en sistemas con memoria unificada. La model card advierte que en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error de cómputo por un nodo de copia de estado no soportado, engine#3491); `llama-bench` sí funciona. Existe un fix para esa clase de nodo en el motor posterior a rc1, pero no se ha revalidado para Zamba2.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`) y fork de llama.cpp de 1bit-MONSTER con soporte Zamba2. No se confirma compatibilidad con vLLM, TGI, Ollama ni llama.cpp upstream sin el parche correspondiente.
- Latencia y throughput: prefill de 1541 tok/s (pp256) y decodificación de 45,2 tok/s (tg64) en Vulkan sobre Radeon 8060S; 363,24 tok/s (pp512) y 32,87 tok/s (tg128) en HRX. El prefill a 4096 tokens cae a 25,79 tok/s en HRX, lo que indica degradación con contextos largos en esa ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zamba2-2.7B-instruct (este GGUF) | 3,83 B | no disponible | Apache 2.0 | GGUF Q8_0 | Requiere fork de llama.cpp con soporte Zamba2 |
| Zamba2-2.7B-instruct (original Zyphra) | 3,83 B | no disponible | Apache 2.0 | safetensors | Pesos de referencia en BF16 |
| Alternativas transformer densas de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se han proporcionado datos de benchmarks comparativos con modelos de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La GPU HRX en 1bit OS v2026.49-rc1 no puede servir esta arquitectura: toda petición devuelve error de cómputo por un nodo de copia de estado no soportado (engine#3491). El fix existe en el motor posterior a rc1, pero no se ha revalidado para Zamba2.
- El repositorio publica un único archivo (Q8_0); no hay escalera de cuantizaciones para elegir un compromiso tamaño/fidelidad, y el Q6_K que el autor considera óptimo no está disponible.
- El conversor requiere mantener `ffn_gate_up_adapter` en f16; un cuantizador mal configurado degrada la fidelidad sin aviso evidente.
- La versión del conversor anterior al fix de puntuación de tokens asignaba -1000 a todos los tokens; debe usarse el conversor deduplicado del fork.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- La longitud de contexto real del modelo no se especifica en la información disponible; conviene consultar la model card de Zyphra antes de diseñar aplicaciones con contextos largos.
- El rendimiento medido corresponde a hardware concreto (Radeon 8060S, Ryzen AI Max+ 395); no debe extrapolarse a otras GPU sin medición propia.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos de Zyphra para el modelo original.
- El repositorio tiene un uso muy bajo (297 descargas, 0 likes) y la model card se describe a sí misma como borrador para un issue del motor, lo que indica madurez limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-2.7B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-2.7B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Issue de error en GPU HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request del fix de nodo: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Integración de Zamba2 en llama.cpp: ggml-org/llama.cpp#21412
- Notas de Zyphra en el motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
