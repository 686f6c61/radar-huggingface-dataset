# evolocal/inferyard-tiny-qwen3-GGUF

## Resumen
evolocal/inferyard-tiny-qwen3-GGUF es la exportación en formato GGUF del modelo base evolocal/inferyard-tiny-qwen3, un modelo especializado de 36,71 millones de parámetros con arquitectura Qwen3 desarrollado por evolocal. No es un modelo de propósito general: su función declarada es servir como objetivo de pruebas end-to-end (E2E) de inferencia multmotor dentro del proyecto InferYard, lo que explica su tamaño reducido y sus dos únicas cuantizaciones.

El modelo conserva la arquitectura Qwen3ForCausalLM (8 capas, hidden_size 512, 8 cabezas de atención y 2 de KV, vocabulario de 24576 tokens) con una ventana de contexto de 8192 tokens y rope_theta de 1000000,0. El repositorio GGUF ocupa 0,1 GB e incluye dos ficheros (Q4_K_M de 25,66 MB y Q8_0 de 39,89 MB) con checksums SHA256 verificados. Está soportado únicamente en chino e inglés según los metadatos.

Su relevancia es acotada: sirve para validar cadenas de inferencia (carga de metadatos GGUF, chat template de Qwen3, servidores compatibles con OpenAI) sin consumir recursos, y no como alternativa a modelos de chat reales. La licencia es Apache 2.0 y se publicó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (Qwen3ForCausalLM), 8 capas, hidden_size=512, head_count=8, head_count_kv=2, head_dim=64, vocab_size=24576 |
| Parametros totales | 36.709.888 (36,71 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (rope_theta=1000000,0) |
| Tipos de cuantizacion | Q4_K_M (24,48 MiB / 25,66 MB) y Q8_0 (38,04 MiB / 39,89 MB) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros, con SHA256SUMS) |

Datos adicionales de metadatos: tokenizador con pre-tokenizer qwen2 (BPE tipo gpt2) y chat_template Jinja completo de Qwen3 embebido en el GGUF. Revisión base exacta del modelo origen: 5f345220ad570d036f727c6fe832b6e45908cd36.

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only estándar de la familia Qwen3 con atención grouped-query (8 cabezas de consulta y 2 de clave/valor, head_dim 64), 8 capas y dimensión oculta de 512. El vocabulario es de 24576 tokens, coherente con un modelo miniaturizado. La ventana de contexto de 8192 tokens con rope_theta alto (1000000,0) permite extrapolación razonable de posición dentro de ese límite, aunque no hay evidencia publicada de calidad en la parte alta del rango.

No se dispone de información sobre el corpus de entrenamiento: no se indica número de tokens, composición del dataset, uso de RLHF, DPO ni ningún proceso de ajuste posterior. La model card solo documenta la exportación a GGUF y la verificación de metadatos. Tampoco se declaran innovaciones técnicas: el interés del modelo es de ingeniería de infraestructura (validación de parsers GGUF, chat template y servidores compatibles) y no algorítmico.

## Capacidades
- Generación de texto conversacional básica, con chat_template de Qwen3 completo embebido en el GGUF.
- Soporte de los dos idiomas declarados: chino e inglés.
- Compatible con la API de chat estilo OpenAI a través de llama-server, ya que la etiqueta de compatibilidad de endpoints está presente en el Hub.
- Capacidad de instrucciones multi-turno limitada: la plantilla permite roles, pero no hay evidencia de calidad conversacional publicada.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, código, visión, audio ni modo de razonamiento con etiquetas think.
- Verificación explícita de carga y metadatos en llama.cpp (builds Homebrew y PrismML) y en los checks de metadatos GGUF de InferYard.

## Casos de uso
- Pruebas end-to-end de motores de inferencia: el modelo permite validar pipelines completos (descarga, parseo GGUF, carga del chat template y generación) en segundos y con menos de 100 MB de disco, por lo que es adecuado como fixture en CI.
- Integración continúa de herramientas de inferencia: al ser un GGUF de 25 a 40 MB, se puede versionar en artefactos de test y ejecutar en runners sin GPU para comprobar compatibilidad de versiones de llama.cpp o de un servidor compatible con OpenAI.
- Validación de chat templates de Qwen3: el plantilla Jinja embebida permite comprobar que un cliente o framework renderiza correctamente los turnos de system/user/assistant.
- Monitorización de regresiones en cuantización: disponer de Q4_K_M y Q8_0 del mismo modelo base permite comparar comportamiento (perplejidad, coherencia de forma) al cambiar el método de cuantización en un pipeline.
- Demostraciones y documentación de servidores de inferencia: el comando llama-server documentado en la model card sirve como ejemplo reproducible en la web de un proyecto (InferYard) sin coste de hardware.
- Smoke test de endpoints compatibles OpenAI: útil para verificar autenticación, streaming y formato de respuesta en despliegues propios antes de mover tráfico a modelos grandes. No es apto como asistente de producción real: 36,71 M de parámetros no sostienen calidad fiable en tareas abiertas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye MMLU, HumanEval, GSM8K ni ninguna métrica de calidad, perplejidad o velocidad. Tampoco hay comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada: menos de 1 GB en cualquier configuración. Q4_K_M ocupa 25,66 MB en disco y Q8_0 39,89 MB; con KV cache para 8192 tokens (2 cabezas KV, head_dim 64, 8 capas) el consumo es de unos pocos cientos de megabytes como máximo.
- GPU: funciona en prácticamente cualquier GPU, incluida GTX 1060, RTX 3060, RTX 4090, A100 o H100; no requiere GPU de datacenter.
- Cabe con holgura en GPUs consumer y en CPU: el cuello de botella real es el lanzamiento del servidor, no la memoria.
- Despliegue: verificado en llama.cpp con llama-server (builds Homebrew y PrismML) con los flags documentados (-c 4096 -ngl 99 -np 1 --no-context-shift --alias inferyard-tiny-qwen3). Compatible con Ollama y con cualquier runtime GGUF; no se ha documentado vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponibles. No se ha publicado ninguna medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| evolocal/inferyard-tiny-qwen3-GGUF | 36,71 M | 8192 | GGUF (Q4_K_M, Q8_0) | Apache 2.0 | Fixture de pruebas E2E de inferencia |
| Modelos de chat Qwen de tamano real (familia Qwen3) | no disponible en la informacion proporcionada | no disponible | safetensors y GGUF | Apache 2.0 en varias variantes | Chat, razonamiento y código en producción |
| Modelos minúsculos de propósito general (p. ej. <100 M, tipo clase SmolLM) | no disponible en la informacion proporcionada | no disponible | GGUF / safetensors | Apache 2.0 en varias variantes | Prototipado y pruebas locales |

La comparación cuantitativa con alternativas no está disponible: los metadatos no aportan datos de otros modelos y no hay benchmarks publicados para este. El único dato firme es que el modelo es un objetivo de test, no un competidor de chat.

## Limitaciones y advertencias
- Especialización estricta: el modelo está etiquetado como specialist model para E2E testing; su calidad conversacional no está demostrada y no debería usarse en aplicaciones de usuario real.
- Sesgos conocidos: no se ha publicado información sobre datos de entrenamiento, sesgos, toxicidad ni procesos de alineación.
- Riesgo de alucinación: previsiblemente alto dado el tamaño (36,71 M) y la ausencia de documentación sobre ajuste; sin datos empíricos disponibles.
- Idiomas: solo chino e inglés según los metadatos; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: 8192 tokens declarados, pero sin evidencia de calidad en contextos largos; el comando de ejemplo usa -c 4096 y --no-context-shift.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva del checkpoint evolocal/inferyard-tiny-qwen3 en la revisión 5f345220ad570d036f727c6fe832b6e45908cd36; conviene revisar la licencia de esa revisión base antes de redistribuir.
- Advertencia para producción: no usarlo detrás de tráfico real ni como base de agentes; es un artefacto de validación. El repo tiene 0 descargas y 0 likes, sin señales de uso comunitario.
- Los checksums SHA256 deben verificarse si se integra en pipelines reproducibles; aparecen en la model card y en SHA256SUMS.

## Enlaces
- Repositorio GGUF: https://huggingface.co/evolocal/inferyard-tiny-qwen3-GGUF
- Modelo base: https://huggingface.co/evolocal/inferyard-tiny-qwen3
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
