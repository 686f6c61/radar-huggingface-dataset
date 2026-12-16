# mavis-ai/Gemma4-E4B-Q6T

## Resumen

Gemma4-E4B-Q6T es una derivada cuantizada del modelo multimodal Gemma 4 E4B (google/gemma-4-E4B-it) publicada por mavis-ai. No es un fine-tune: se trata de una conversión sin datos de calibración (data-free) del checkpoint BF16 oficial, en la que las proyecciones MLP se almacenan como tensores con codificación trellis de 6 bits y el resto de pesos (atención, embeddings, torres de visión y audio) en affine de 8 bits. El resultado ocupa 7,86 GB (7,3 GiB) y va acompañado de un drafter MTP de decodificación especulativa de 0,09 GB.

El modelo base es un transformer denso multimodal de 42 capas con embeddings de entrada por capa: 35 capas de atención de ventana deslizante (512 tokens) y 7 de atención completa, con las últimas 18 reutilizando las K/V de capas anteriores. La dimensión oculta es 2560, el tamaño intermedio del MLP 10240 y el vocabulario 262144, con una longitud de contexto de 131072 tokens. Acepta texto, imagen y vídeo (y audio en el modelo base).

Su relevancia es acotada pero clara: es un empaquetado específico para Apple Silicon pensado para ejecutarse en R.E.V.I.S. v1.3.4 o superior, cuyo motor de inferencia Q.E.L.V.A.R.I. incluye los kernels de decodificación trellis necesarios. No funciona con mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con embeddings de entrada por capa (42 capas: 35 sliding-window de 512 tokens + 7 full attention; 18 capas reutilizan K/V) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits, codebook MCG estilo EXL3, receta v3-gss100, rotacion Hadamard de 128 puntos); atencion, embeddings y proyecciones por capa en affine 8 bits con group size 64; normas y layer_scalar en BF16; torres de vision y audio en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (model-core + 6 ficheros model-trellis), mas drafter MTP Draft-Q8 en drafts/ |
| Tamano de pesos | 7,86 GB (7,3 GiB) + 0,09 GB del drafter |
| Dimension oculta / MLP intermedio | 2560 / 10240 |
| Vocabulario | 262144 |
| Libreria / runtime | Trellis; requiere Q.E.L.V.A.R.I. (R.E.V.I.S. v1.3.4+) |
| Entradas | Texto, imagen, video (audio en el modelo base, no aceptado por Q.E.L.V.A.R.I.) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con una innovación estructural: embeddings de entrada por capa, además del embedding de tokens habitual. De las 42 capas, 35 usan atención de ventana deslizante de 512 tokens y 7 usan atención completa; las últimas 18 reutilizan las claves y valores calculados en capas anteriores, lo que reduce el coste de atención y el tamaño efectivo del KV cache. La dimensión oculta es 2560, el MLP tiene tamaño intermedio 10240 y el vocabulario alcanza 262144 tokens. El modelo es multimodal: incorpora torres de visión y audio con sus embedders y proyecciones.

Esta ficha no ha aplicado ningún entrenamiento: es una cuantización data-free sin conjunto de calibración, sin Hessian rounding, sin importance matrix y sin quantization-aware training. Las 126 proyecciones MLP (gate, up y down de las 42 capas) se codifican en trellis K6 minimizando el MSE de los pesos rotados mediante una rotación Hadamard de 128 puntos y vectores de signo por canal (suh, svh). La regla R1 del recetario almacena en affine 8 bits cualquier tensor MLP cuyo error relativo de MSE supere 1,5 veces la mediana de su clase, pero ningún tensor de este paquete quedó acogido a esa regla. El paquete incluye además un drafter MTP (Draft-Q8, 8-bit affine, group size 64) para decodificación especulativa, y el KV cache se gestiona en 8 bits en tiempo de ejecución.

## Capacidades

- Generación de texto conversacional con plantilla de chat (chat_template.jinja incluida) y pipeline image-text-to-text.
- Comprensión de imágenes y vídeo mediante las torres multimodales, que se conservan en BF16.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Gemma 4 E4B (no se detallan métricas en la información disponible).
- Decodificación especulativa mediante el drafter MTP incluido, orientada a reducir latencia en Apple Silicon.
- Contexto largo de hasta 131072 tokens, con atención híbrida ventana deslizante / completa.
- Soporte multilingüe: no disponible (los idiomas no están listados en la información proporcionada).
- Tool calling y uso agéntico: no disponible como capacidad documentada en esta ficha; el modelo está orientado a R.E.V.I.S., un sistema multi-agente local, pero no se especifican detalles de function calling.
- Audio: el modelo base acepta audio, pero Q.E.L.V.A.R.I. no lo admite.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar texto e imágenes en un flujo conversacional completamente local dentro de R.E.V.I.S., aprovechando el formato trellis y el motor Q.E.L.V.A.R.I. para ejecutar en Apple Silicon sin depender de la nube.
- Análisis de documentos con imágenes: con 131072 tokens de contexto y torre de visión en BF16, es adecuado para extraer información de capturas, diagramas o páginas escaneadas en conversaciones de varias vueltas.
- Comprensión de vídeo de corta duración: la entrada de vídeo del modelo base permite resumir o responder preguntas sobre clips, siempre que el pipeline de R.E.V.I.S. exponga esa modalidad.
- Sistemas multi-agente locales: el empaquetado está diseñado para el Cognitive OS R.E.V.I.S., de modo que puede actuar como modelo de razonamiento y visión dentro de flujos con varios agentes en una máquina Mac.
- Prototipado de inferencia especulativa: el drafter MTP incluido permite medir el impacto de la decodificación especulativa sobre latencia y throughput en Apple Silicon, comparando con y sin drafter.
- Evaluación de cuantización trellis: el paquete incluye manifiestos (q4t_manifest.json, quantization_policy.json, dense_affine_manifest.json) y sumas SHA-256 que lo hacen útil como caso de estudio reproducible de cuantización data-free K6 + affine 8 bits.
- Chat conversacional con contexto largo: para conversaciones multi-turno que acumulen mucho historial, el contexto de 131072 tokens y el KV cache en 8 bits reducen el coste de memoria frente a una caché en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 7,86 GB (7,3 GiB) más 0,09 GB del drafter; a ello hay que sumar el KV cache en 8 bits, cuyo tamaño depende de la longitud de contexto. No se ha publicado una estimación oficial de memoria total en inferencia.
- GPU recomendadas: el paquete está dirigido explícitamente a Apple Silicon; no se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para los pesos más el KV cache; no se especifica el mínimo de memoria del sistema.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior con el motor Q.E.L.V.A.R.I. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; el drafter MTP está pensado para acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Runtime |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E4B-Q6T | No disponible (derivado de Gemma 4 E4B) | 131072 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-E4B-it | No disponible en esta ficha | 131072 | Texto, imagen, vídeo, audio | Gemma 4 (enlace en la model card) | Ecosistema estándar (transformers, etc.) |
| Otras cuantizaciones de Gemma 4 E4B (p. ej. MLX o GGUF) | No disponible | 131072 | Texto, imagen, vídeo | Segun el publicador | mlx-lm, llama.cpp, etc. |

La diferencia principal frente al modelo base y frente a cuantizaciones convencionales no está en capacidades, sino en el formato: Q6T usa trellis K6 para el MLP y exige kernels específicos, lo que limita su portabilidad a cambio de un tamaño reducido y de la integración con el drafter MTP.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona con mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.4 o superior.
- Cuantización data-free: sin calibración, Hessian rounding ni QAT, por lo que la degradación de calidad frente al BF16 no está cuantificada en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse del tamaño de los pesos.
- La revisión upstream del checkpoint MLX del que se convirtió no está registrada en el repositorio.
- Los flags de los manifiestos (runtime_forward_verified, inference_test_run) describen el paso de conversión y la verificación de bytes, no una pasada forward de Q.E.L.V.A.R.I.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe concreta.
- El audio no está soportado por Q.E.L.V.A.R.I., aunque el modelo base lo acepte.
- Riesgo de alucinación y sesgos: no hay información específica publicada para esta derivada; se heredan los del modelo base.
- Licencia: Apache 2.0, pero con enlace a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial del modelo base antes de desplegar.
- El autor declara no tener derechos sobre el modelo subyacente; todos los derechos permanecen en sus autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E4B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en los tags: arxiv:2607.02770
