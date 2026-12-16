# mavis-ai/Qwen3.8-27B-Q4T

## Resumen

mavis-ai/Qwen3.8-27B-Q4T es una cuantización derivada del modelo multimodal Qwen3.8-27B de Alibaba, preparada por mavis-ai para su sistema R.E.V.I.S., un entorno de agentes de IA local orientado a Apple Silicon. Se trata de una conversión sin entrenamiento (data-free) que reduce el checkpoint original de BF16 a un formato propietario denominado Q4T, con pesos de 18,13 GB, pensada para ejecutarse en Mac mediante el motor de inferencia Q.E.L.V.A.R.I.

El modelo base es un transformer denso multimodal de 27.000 millones de parámetros con 64 capas (48 de tipo Gated DeltaNet y 16 de atención completa), tamaño oculto de 5120, dimensión intermedia de MLP de 17408, vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada, e incorpora decodificación especulativa mediante dos drafters empaquetados (DFlash 2 y MTP).

Su relevancia radica en que demuestra una ruta de cuantización muy agresiva (MLP a 4 bits con codificación trellis y proyecciones a 6 bits) sobre un modelo multimodal de gran contexto, aunque con una contrapartida importante: los pesos no son compatibles con mlx-lm, mlx-vlm, transformers ni vLLM, y solo funcionan en R.E.V.I.S. v1.3.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas (48 Gated DeltaNet + 16 atención completa), hidden size 5120, MLP intermedio 17408 |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP 4 bits trellis-coded (K4, codebook EXL3-style MCG, receta v3-gss110) + proyecciones 6 bits affine (grupo 64) + embeddings/LM head 8 bits affine (grupo 64); vision tower y tensores Gated DeltaNet específicos en BF16; KV cache 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (model-core + 8 shards trellis) y drafters safetensors; librería `trellis` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas que combina 48 capas de Gated DeltaNet (una variante de atención lineal con estado recurrente) con 16 capas de atención completa, lo que permite sostener un contexto de 262.144 tokens con un coste computacional menor que un transformer de atención completa pura. El vocabulario es de 248.320 tokens, el hidden size de 5120 y la dimensión intermedia de MLP de 17408. La torre de visión se mantiene en BF16 en esta cuantización.

La cuantización Q4T es una receta fija y data-free: no se usó conjunto de calibración, ni redondeo por Hessian, ni matriz de importancia, ni entrenamiento con cuantización. Las 192 matrices de MLP (gate, up, down de las 64 capas) se codifican con trellis de 4 bits por peso, rotación Hadamard de 128 puntos y vectores de signo por canal. Las proyecciones de atención y de Gated DeltaNet se cuantizan a 6 bits affine con grupo 64 mediante `mx.quantize`. La regla R1 eleva a 8 bits cualquier tensor cuya tasa de error trellis supere 1,5 veces la mediana de su clase. El modelo incluye dos drafters para decodificación especulativa: DFlash 2 (2,35 GB) y MTP con ProposalHead (0,50 + 0,56 GB), que suman 3,41 GB adicionales.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Entrada multimodal: texto, imágenes y vídeo (pipeline `image-text-to-text`).
- Decodificación especulativa integrada con DFlash 2 y MTP, orientada a reducir latencia en generación autoregresiva.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad de trabajo agéntico y multi-agente dentro de R.E.V.I.S.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Etiquetas think (modo de razonamiento): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con privacidad total: el modelo está diseñado para ejecutarse íntegramente en Apple Silicon dentro de R.E.V.I.S., sin enviar datos a la nube, gracias a sus 18,13 GB de pesos cuantizados y a la decodificación especulativa incluida.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, contratos o bases de código completas en una sola pasada sin troceado agresivo.
- Comprensión de imágenes y vídeo en flujo local: el pipeline image-text-to-text con torre de visión en BF16 permite describir, resumir o extraer información de capturas, diagramas y clips de vídeo.
- Orquestación de agentes multi-paso: el modelo está pensado como núcleo cognitivo de un sistema multi-agente local, gestionando planificación, uso de herramientas y memoria entre agentes.
- Generación de código asistida en entorno de escritorio: con contexto largo y decodificación especulativa, puede mantener el contexto de un repositorio mediano durante sesiones de programación.
- Investigación sobre cuantización extrema: el repo documenta de forma exhaustiva la receta Q4T (manifiestos, linaje de splits, hashes SHA-256), lo que lo convierte en material de estudio reproducible para técnicas de cuantización data-free.
- Despliegue en portátiles con memoria unificada: los 16,9 GiB de pesos más los drafters caben en equipos Apple Silicon de gama alta, habilitando inferencia multimodal local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,13 GB (16,9 GiB) de pesos del modelo principal más 3,41 GB de drafters; el KV cache en 8 bits añade consumo variable según la longitud de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar pesos y KV cache (equipos de gama alta de la familia M). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: solo se documenta soporte en Apple Silicon; no hay información sobre GPUs NVIDIA consumer.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.0 o superior mediante el motor Q.E.L.V.A.R.I., que aporta los kernels de decodificación trellis. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y MTP está orientada a mejorar la velocidad de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.8-27B-Q4T | 27.000 M (denso) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.0+ |
| Qwen/Qwen3.8-27B (base) | 27.000 M (denso) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Ecosistema estándar (transformers, vLLM, etc.) |
| mlx-community/Qwen3.8-27B-bf16 | 27.000 M (denso) | 262.144 | Texto, imagen, vídeo | Apache 2.0 | Apple Silicon vía MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de ejecución: los tensores trellis (`.trellis`, `.suh`, `.svh`) requieren los kernels de Q.E.L.V.A.R.I.; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, lo que limita severamente su portabilidad.
- Dependencia de un único runtime: solo es ejecutable en R.E.V.I.S. v1.3.0 o superior, un entorno propietario de mavis-ai; no hay garantía de soporte futuro.
- Cuantización data-free: sin calibración ni QAT, el error de cuantización puede ser mayor que en métodos calibrados, especialmente en tareas sensibles a precisión numérica.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- Idiomas soportados no documentados: la model card no detalla cobertura lingüística, por lo que no se puede asumir calidad uniforme fuera del inglés.
- Verificación limitada: los manifiestos del conversor describen la verificación de bytes almacenados frente a la especificación, no una pasada forward completa en Q.E.L.V.A.R.I.; la validación funcional depende del runtime.
- Licencia Apache 2.0: permite uso comercial, pero mavis-ai declara no tener propiedad sobre el modelo base y los derechos permanecen en los autores originales; conviene revisar la licencia del checkpoint Qwen subyacente.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen3.8-27B-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Conversión BF16 de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-bf16
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2602.06036
