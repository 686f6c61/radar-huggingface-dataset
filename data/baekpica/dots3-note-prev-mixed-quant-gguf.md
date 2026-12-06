# Baekpica/dots3-note-prev-Mixed-Quant-GGUF

## Resumen

dots3-note-prev es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Dots Studio, distribuido bajo licencia Apache 2.0 y orientado a generación de texto con ventanas de contexto extremadamente largas. La versión aquí documentada es una conversión independiente a GGUF realizada por el usuario Baekpica, que aplica cuantización mixta sobre los pesos originales para hacer viable su ejecución en una única estación DGX Spark de 128 GB. El artefacto conserva la arquitectura íntegra del modelo base: 46 capas de texto más un bloque MTP, 256 expertos enrutados por capa dispersa con enrutamiento sigmoide top-8, atención MLA con 13 capas de atención completa y 33 de ventana deslizante, además del indexador DSA.

El modelo resuelve el problema de desplegar un MoE de gran tamaño (280.685.923.264 parámetros totales según los safetensors del modelo base) en hardware de una sola máquina con memoria unificada, sin podar expertos ni capas. La conversión emplea cuantizaciones mixtas basadas en imatrix, con capas seleccionadas en IQ2_XXS y otras en precisiones superiores, dando como resultado un artefacto de 80,156 GiB repartido en 10 shards. No es un drop-in de llama.cpp: utiliza el formato nativo de ds4 con arquitectura `dots3note` y MLA fusionada en un tensor `attn_kv_b`.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo con contexto de origen de 524.288 tokens en un único DGX Spark GB10, con mediciones públicas de rendimiento (604,3 tok/s de prefill en frío a 8.192 tokens y 16,78 tok/s de decodificación greedy) y verificaciones de corrección reproducibles. Es una pieza relevante para investigadores que necesitan evaluar modelos de contexto largo en hardware de sobremesa profesional sin recurrir a clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dots3note (MoE transformer con MLA, DSA y ventana deslizante); 46 capas de texto + 1 bloque MTP; 13 capas de atención completa / 33 SWA |
| Parametros totales | 280.685.923.264 (modelo base, safetensors) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados por capa, más experto compartido; el número exacto de parámetros activos no se publica) |
| Longitud de contexto | 524.288 tokens (límite de origen); verificado asignando grafo de 262.144 tokens en DGX Spark |
| Tipos de cuantizacion | Mixta con imatrix: IQ2_XXS en capas seleccionadas y precisiones superiores en otras; no se detalla el mapa completo por tensor |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10 shards, 956 tensores, 80,156 GiB sin sharding) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con atención multi-cabeza latente (MLA) y atención latente dispersa (DSA). Cada capa dispersa mantiene los 256 expertos enrutados con enrutamiento sigmoide top-8 y `noaux_tc`, más un experto compartido. Las 13 capas de atención completa incorporan proyecciones del indexador DSA y una compuerta de atención por cabeza; las 33 restantes usan ventana deslizante. El bloque MTP adicional (multi-token prediction) se conserva en la conversión. La atención MLA se almacena como tensor fusionado `attn_kv_b`, lo que obliga a un runtime específico (ds4) y rompe la compatibilidad con llama.cpp, que desde el PR #27060 registra la misma cadena de arquitectura pero espera tensores `attn_k_b`/`attn_v_b` absorbidos y sus propios nombres de hiperparámetros.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La conversión aquí descrita no entrena ni ajusta: es una cuantización pura sin poda, sin fusión de expertos, sin eliminación de expertos ni de capas. La innovación técnica documentada es la campaña de optimización sobre el runtime ds4-dfm-rs (commit 84cbfe1), que en seis rondas llevó el prefill en frío de 8.192 tokens de 278,3 a 604,3 tok/s (+117 %) y la decodificación greedy de 11,66 a 16,78 tok/s (+44 %), con tiempo hasta el primer token de 0,140 a 0,113 s. Las optimizaciones incluyen llevar el camino MLA absorbido a los tensor cores, paralelizar el recorrido de atención por token entre SMs y fusionar lanzamientos del lado de la atención; los kernels de prefill redondean Q, P y activaciones a FP16, y los cambios de decodificación son bit-idénticos o reordenamientos fp32.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo, hasta 524.288 tokens en el modelo de origen.
- Razonamiento y procesamiento de documentos extensos gracias a la combinación de atención completa y ventana deslizante.
- Soporte multilingüe limitado a inglés, coreano y chino.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags), lo que permite integrarlo en clientes que hablan el protocolo `/v1/chat/completions`.
- Modo texto únicamente: los codificadores de visión y audio del modelo base se omiten explícitamente en esta conversión.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta un modo de razonamiento explícito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Análisis de documentación técnica extensa: el modelo puede ingerir manuales, especificaciones o bases de código de cientos de miles de tokens en una sola pasada gracias al contexto de origen de 524.288 tokens, adecuado para auditorías de cumplimiento o revisiones de arquitectura.
- Procesamiento de conversaciones de soporte de larga duración: con ventana deslizante en 33 de las 46 capas y atención completa en 13, mantiene coherencia en hilos multi-turno prolongados sin truncar el historial.
- Investigación sobre atención de contexto largo: al conservar el indexador DSA y las proyecciones MLA íntegras, sirve como banco de pruebas para estudiar el comportamiento de la atención dispersa a escalas de 262.144 tokens verificadas.
- Despliegue en hardware de una sola máquina: el artefacto de 80,156 GiB cabe en un DGX Spark GB10 de 128 GB con memoria unificada, lo que permite montar un servicio de inferencia local sin clúster.
- Evaluación comparativa de cuantizaciones: al ser una cuantización mixta con imatrix sobre un MoE sin poda, permite medir la degradación de calidad frente al modelo base en tareas de generación en inglés, coreano y chino.
- Integración en pipelines con API compatible con OpenAI: el servidor ds4 expone `/v1/models` y `/v1/chat/completions`, lo que facilita sustituir un endpoint remoto por inferencia local en flujos de generación de texto.
- Reproducción de benchmarks de inferencia: los scripts y mediciones publicadas (prefill, decodificación, paridad CPU/GPU, reutilización de prefijos chunk/ring) permiten replicar curvas de rendimiento en GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son mediciones de inferencia en un DGX Spark GB10 (driver 610.43.02, CUDA 13.3), con propietario de pesos VMM residente y un proceso serial por ejecución, medianas de tres:

| Metrica | Antes (dfm 1126217) | Despues (ds4-dfm-rs 84cbfe1) |
|---|---|---|
| Prefill en frio 8.192 tokens | 278,3 tok/s | 604,3 tok/s |
| Decodificacion greedy posterior | 11,66 tok/s | 16,78 tok/s |
| Tiempo hasta primer token | 0,140 s | 0,113 s |
| Prefill 1.600 tokens (un chunk) | 267,53 tok/s | no disponible |
| Decodificacion de un token tras 1.600 | 12,314 tok/s | no disponible |

Verificaciones de corrección reportadas: paridad de forward CPU/GPU, reutilización de prefijos chunk/ring, prueba de determinismo DSA con 2.600 tokens y asignación del grafo de 262.144 tokens. En logits frontera a 8.192 tokens, mismo argmax, top-10 9/10 y KL de 2,2e-3; la continuación greedy de 64 tokens coincide hasta el token 30 y después resuelve un empate cercano de forma distinta entre rondas. Estas cifras corresponden a contexto corto, solo texto y carril serial, no a una medición a 524.288 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: 80,156 GiB para el artefacto completo sin sharding; el conjunto de 10 shards ocupa 86.072.935.456 bytes. El servidor de pesos reserva 24 GB adicionales en modo VMM (`--reserve-gb 24`).
- GPU recomendada: una DGX Spark GB10 (128 GB de memoria unificada) es el hardware de referencia verificado. No se documenta funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma que quepa en ninguna GPU de consumo; el tamaño del artefacto supera la VRAM de una RTX 4090 (24 GB) y no hay informes de ejecución en ellas.
- Opciones de despliegue: exclusivamente el runtime nativo ds4 (`ds4_weight_server` + `ds4-server` del repositorio Baekpica/ds4-dfm-rs). No carga en llama.cpp; para ese ecosistema debe usarse una conversión nativa del conversor, como bartowski/dots-studio_dots3-note-prev-GGUF con b10569 o superior.
- Latencia y throughput: 604,3 tok/s de prefill en frío a 8.192 tokens, 16,78 tok/s de decodificación greedy y 0,113 s hasta el primer token en DGX Spark GB10 con las optimizaciones de septiembre de 2026.
- Configuración de servicio: el ejemplo de la model card usa `-c 4096`, `--no-spec` y `--mem-floor-gb 8`; el grafo de 262.144 tokens se asigna correctamente, pero no hay medición de throughput a esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Baekpica/dots3-note-prev-Mixed-Quant-GGUF | 280,7 B totales (MoE, top-8 de 256) | 524.288 tokens (origen) | GGUF nativo ds4, 80,156 GiB | Apache 2.0 | Solo runtime ds4; texto; verificado en DGX Spark |
| bartowski/dots-studio_dots3-note-prev-GGUF | mismos pesos base | 524.288 tokens (origen) | GGUF para llama.cpp (b10569+) | Apache 2.0 | Conversión nativa del conversor; compatible con llama.cpp |
| dots-studio/dots3-note-prev (modelo base) | 280,7 B totales | 524.288 tokens | safetensors | Apache 2.0 | Incluye codificadores de visión y audio; requiere hardware multi-GPU o memoria unificada amplia |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con modelos de la misma categoría; la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Solo texto: los codificadores de visión y audio del modelo base se omiten, por lo que no admite entradas multimodales.
- Idiomas limitados a inglés, coreano y chino; no se documenta soporte de español ni de otras lenguas.
- No es un drop-in de llama.cpp: el formato nativo ds4 con MLA fusionada y nombres de hiperparámetros propios impide su carga en llama.cpp pese a que este registre la misma cadena de arquitectura.
- Las mediciones publicadas son de contexto corto (1.600 y 8.192 tokens), solo texto y carril serial; no hay resultados de throughput a 524.288 tokens ni a 262.144 tokens.
- La decodificación greedy de 64 tokens diverge del modelo base a partir del token 30 por un empate cercano; esto indica que la cuantización mixta puede alterar resoluciones de baja confianza.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que es una conversión independiente y no una release oficial de Dots Studio; la responsabilidad de validación en producción recae en el integrador.
- Requiere hardware específico (DGX Spark GB10) y el runtime ds4; no hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp con este artefacto concreto.
- El repositorio tiene 94 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/dots3-note-prev-Mixed-Quant-GGUF
- Modelo base: https://huggingface.co/dots-studio/dots3-note-prev
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Commit de referencia de la campaña de optimización: https://github.com/Baekpica/ds4-dfm-rs/commit/84cbfe1
- Documento de optimización: https://github.com/Baekpica/ds4-dfm-rs/blob/84cbfe1/docs/dots3-optimization-2026-09-06.md
- Conversión GGUF compatible con llama.cpp: https://huggingface.co/bartowski/dots-studio_dots3-note-prev-GGUF
- PR de llama.cpp que registra la arquitectura: https://github.com/ggml-org/llama.cpp/pull/27060
