# hoilai-ltd/Adhara2-0.3B

## Resumen

Adhara2-0.3B es el primer checkpoint de pesos abiertos de Adhara2, una arquitectura neuronal desarrollada por HoiLai (hoilai-ltd) que se presenta como un "cerebro neuronal auto-creciente" entrenado al 100 % desde cero, sin pesos preentrenados de terceros ni frameworks LLM externos. El modelo combina un backbone transformer híbrido de 20 capas con mecanismos de memoria rápida residente en VRAM (Titans fast weights), crecimiento estructural sin olvido (neurogénesis de capas, ensanchamiento de FFN y micro-expertos enrutados) y ciclos de consolidación ("sleep") protegidos por sondas de regresión.

Con 363,37 M de parámetros vivos (342,40 M de pesos lentos y 20,97 M de pesos rápidos Titans), un tokenizador ByteBPE de 32.768 entradas y una ventana de contexto que llega a 128K tokens en BF16 con solo 0,68 GB de KV-cache, el modelo está pensado para escenarios donde la memoria persistente y la adaptación en línea importan más que el rendimiento bruto en benchmarks. Su relevancia actual radica en que propone una alternativa a la práctica habitual de simular memoria mediante prompts gigantes o bases RAG externas: aquí los pesos rápidos se actualizan durante la conversación y la capacidad puede crecer en caliente.

La licencia Apache-2.0 cubre tanto el código fuente como los pesos, y el repositorio incluye el código PyTorch completo junto con los pesos exportados en BF16 (`soul.pt`, `config.json`, `tokenizer.json`, `meta.json`). Los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 20 capas (15 Local-4K Sliding Window + 5 Global YaRN GQA, `rope_theta = 500000`) con estado latente continuo de 16D y pesos rápidos Titans |
| Parametros totales | 363,37 M (342,40 M pesos lentos + 20,97 M pesos rápidos Titans residentes en VRAM) |
| Parametros activos | No es MoE; los micro-expertos enrutados son opcionales y se añaden en tiempo de ejecución |
| Longitud de contexto | Hasta 128K tokens en BF16 (0,68 GB de KV-cache); 1M requiere 5,06 GB y 2M requiere 10,06 GB |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; el modelo puede ejecutarse en FP32 en CPU) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `soul.pt` (BF16, `format_version: 4`), `config.json`, `tokenizer.json`, `meta.json`; librería PyTorch |

Otras especificaciones relevantes: `d_model = 1024`, `ffn_hidden = 2880` (SwiGLU), 16 cabezas de consulta y 4 de clave/valor (GQA 4:1, `head_dim = 64`), tokenizador ByteBPE UTF-8 de 32.768 entradas sin token `<UNK>` y 8 tokens estructurales. El preset es `mid` (`neural/config.py`). El tamaño del repositorio es de 0,8 GB.

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 20 capas que alterna atención local con ventana deslizante de 4K y atención global con YaRN en proporción 3:1, usando GQA 4:1 y un `rope_theta` de 500000 para extender el contexto. Sobre ese backbone se añade un estado latente continuo de 16 dimensiones sin etiquetar, modulado mediante AdaLN, y un enrutamiento de logits a nivel de modelo único entre pensamiento interno (etiquetas MEM) y salida directa (etiquetas AI).

Los mecanismos diferenciales son tres. Primero, los Titans fast weights: cada bloque empareja priors lentos de solo lectura `(W1_init, W2_init)` con pesos rápidos por usuario `(live_W1, live_W2)` y momento de sorpresa `(live_S1, live_S2)`, actualizados en línea con clamping de región de confianza y aislamiento por fronteras de documento `<BOS>`, con coste O(1) de VRAM. Segundo, el crecimiento estructural sin olvido: `grow_micro_experts()` añade módulos `SwiGLUMicroExpert` de bajo rango con proyecciones de salida inicializadas a cero (salida bit-idéntica en el momento de creación) y enrutamiento Top-2 por coseno sobre los embeddings de frase de la última capa; `train_experts_only=True` congela el backbone lento y los expertos previos. También existen `grow_backbone_layers()`, `widen_ffn()`, `grow_memory_banks()` y `prune_memory_banks()` para expansión de capacidad que preserva la función. Tercero, el Evidence Ledger y el "guarded sleep": un registro JSON atómico por usuario (contrato exacto, búsqueda semántica auto-embebida, abstención ante ambigüedad, snapshots `as_of`) y un guardián de consolidación que valida 64 sondas bilingües en las rutas lenta y en vivo antes de confirmar actualizaciones, con rollback atómico si la deriva supera 0,05 nats.

El entrenamiento es 100 % desde inicialización aleatoria, sin pesos preentrenados de terceros ni frameworks LLM externos, y con pruebas estáticas de firewall AST que prohíben `transformers`, `huggingface_hub`, `tiktoken`, `jieba`, `vllm`, `ollama`, `sqlite3` y respuestas hardcodeadas dentro de `neural/`. La consolidación usa replay y SimPO sin referencias. No se han publicado en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto en chino e inglés con tokenizador byte-level sin `<UNK>`.
- Memoria persistente en línea: actualización de pesos rápidos Titans durante la conversación, con aislamiento por documento y por usuario.
- Crecimiento de capacidad en caliente: adición de capas, ensanchamiento de FFN y creación de micro-expertos enrutados sin reentrenamiento completo.
- Enrutamiento autónomo entre modo de pensamiento interno (etiquetas MEM) y respuesta directa (etiquetas AI).
- Detección implícita de insatisfacción del usuario y consolidación mediante ciclos de sleep con replay y SimPO.
- Evidence Ledger por usuario con contrato exacto, búsqueda semántica híbrida, abstención ante ambigüedad y snapshots temporales (`as_of`).
- Control de admisión de escrituras con puntuación de confianza por usuario y protección anti-envenenamiento.
- Contexto extensible hasta 128K tokens en BF16 con KV-cache reducido.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional con memoria persistente: los pesos rápidos Titans permiten retener información de interacciones previas sin recurrir a prompts gigantes ni a bases RAG externas, con aislamiento por usuario y por documento.
- Atención al cliente multi-turno: el Evidence Ledger y la abstención ante ambigüedad permiten responder solo cuando hay evidencia suficiente, y el control de admisión de escrituras evita que entradas maliciosas contaminen la memoria.
- Despliegue en entornos con VRAM limitada: con ~1,1–1,4 GB en BF16 o ejecución directa en CPU en FP32, el modelo cabe en GPUs de consumo y en servidores sin acelerador dedicado.
- Personalización incremental por usuario: los ciclos de sleep con `train_experts_only=True` especializan micro-expertos nuevos congelando el backbone, útil para adaptar el modelo a dominios concretos sin reentrenar.
- Procesamiento de documentos largos: la ventana de 128K tokens con 0,68 GB de KV-cache permite resumir o consultar documentos extensos en una sola pasada.
- Investigación en aprendizaje continuo: el código completo en PyTorch, con pruebas de regresión de 64 sondas y rollback atómico, sirve como banco de pruebas reproducible para estudiar olvido catastrófico y crecimiento estructural.
- Prototipado de agentes con estado: el enrutamiento entre pensamiento interno y salida directa, junto con el estado latente de 16D, permite experimentar con razonamiento interno antes de responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1–1,4 GB en BF16 con pesos exportados; el KV-cache añade 0,68 GB a 128K tokens, 5,06 GB a 1M y 10,06 GB a 2M.
- Ejecución en CPU: viable en FP32 mediante upcast al cargar, según la model card.
- GPU recomendadas: no se especifican modelos concretos; por huella de memoria, el modelo cabe en GPUs de consumo con al menos 2 GB de VRAM en BF16.
- Opciones de despliegue: el repositorio incluye un template Docker Space en `deploy/hf_space/`; la model card no documenta integración con vLLM, llama.cpp, Ollama ni TGI (de hecho, el firewall AST prohíbe vLLM y Ollama dentro de `neural/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo se sitúa en la categoría de transformers pequeños (~0,3–0,4 B de parámetros) con contexto largo, pero no se han publicado métricas que permitan compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el entrenamiento desde cero con datos no especificados implica riesgo de sesgos no evaluados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el mecanismo de abstención del Evidence Ledger mitiga parcialmente este riesgo solo en el flujo de memoria.
- Limitaciones de idioma: solo chino e inglés declarados; el rendimiento en castellano no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y avisos.
- Madurez del proyecto: es el primer checkpoint de pesos abiertos de la arquitectura, con 76 descargas y 0 likes en el momento de la consulta; no hay benchmarks públicos que validen el rendimiento.
- Dependencia del código propio: el modelo requiere el codebase `neural/` incluido en el repositorio; no es compatible con runners estándar de Hugging Face sin adaptación.
- Los pesos rápidos Titans se resetean a los priors entrenados en la exportación BF16, por lo que la memoria en línea parte vacía en cada carga.
- El crecimiento estructural en caliente modifica el modelo en ejecución; en producción conviene gestionar versionado y rollback de los estados consolidados.

## Enlaces

- Hugging Face: https://huggingface.co/hoilai-ltd/Adhara2-0.3B
- Organización HoiLai: https://huggingface.co/hoilai-ltd
- Código fuente en GitHub: https://github.com/umr-xiaomai/Adhara2
- Rama de visión world-state: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Rama de visión world-state (preview): https://huggingface.co/hoilai-ltd/Adhara2-WSV-Horizon-27B-Preview
