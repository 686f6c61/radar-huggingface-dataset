# dakeldani/Qwen4-35B-A3B-filibustero-legacy

## Resumen

Qwen4-35B-A3B-filibustero-legacy es un modelo derivado del Qwen/Qwen4-35B-A3B (Apache-2.0), publicado por el usuario dakeldani. Se trata de una variante con comportamiento de rechazo reducido (abliterated en la banda de capas 17-28) y posteriormente ajustada mediante LoRA SFT para comprender y documentar COBOL de mainframe en lenguaje natural, sin pretender convertir ese COBOL a lenguajes modernos.

El modelo conserva la arquitectura MoE de su base: 35B de parámetros totales con 3B activos, 40 capas de atención híbrida, 256 expertos con top-8, vocabulario de 248.320 tokens y una longitud de contexto de 1M. Su foco es la documentación de COBOL legado sin documentar, una tarea sensible en entornos bancarios y de seguros donde abunda código mantenido durante décadas.

Es relevante porque aborda un nicho escasamente cubierto con un modelo abierto y de licencia permisiva, publicando además artefactos GGUF y métricas propias de rendimiento y calidad. La contrapartida es un entrenamiento muy pequeño (324 filas de documentación), sin verificación de ejecución en las filas de entrenamiento y sin suite estándar de evaluación de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas de atención híbrida; 256 expertos top-8; MTP + n-gram |
| Parametros totales | 35B (55.518.065.792 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (serving, safetensors); GGUF BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B en el commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, un MoE de 35B totales y 3B activos con 40 capas de atención híbrida, 256 expertos con enrutamiento top-8, vocabulario de 248.320 tokens y capacidades MTP + n-gram. El autor aplica primero una abliteración restringida a la banda de capas 17-28 para reducir los rechazos y, a continuación, un LoRA SFT orientado a documentación de COBOL.

El ajuste se aplicó sobre los writers y expertos compartidos (160 objetivos), con r=16, alfa=32, factor 0.05, learning rate 3e-5, 1 época, acumulación 16, secuencia 512 con troceado por párrafos, loss solo en completions y weight decay anclado diferenciable de 10.0, semilla 42. Los datos de SFT suman 360 filas: 324 de documentación y 36 de replay (10%), sin duplicados exactos ni casi duplicados. Las semillas proceden de 849 archivos COBOL de 23 repositorios públicos (568 MIT / 281 Apache-2.0), fuera del holdout de LegacyCodeBench, con comprobación de fugas limpia. Las filas de documentación se sintetizaron y filtraron con verificación estática y de compilación (324 conservadas de 333 generadas); no se verificó la ejecución de las filas de entrenamiento. El slice de replay proviene de dos fuentes Apache-2.0 de aritmética y matemáticas básicas. Los datos no se redistribuyen con el modelo. El formato de serving es FP8 con cuantización por experto sin fusionar (128×128 E4M3 dinámico) y KV cache en FP8.

## Capacidades

- Generación de texto y documentación en lenguaje natural de programas COBOL de mainframe.
- Redacción de especificaciones de programas y documentación técnica para COBOL sin documentar.
- Razonamiento, aritmética, cuestiones de conocimiento y seguimiento de estado (medido en la suite interna del autor).
- Capacidades multilingües: no disponibles según los metadatos.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; la base incluye MTP, aunque los tensores MTP no se exportan en los GGUF.
- Capacidades de visión: el tower de visión no se exporta en los GGUF; no se detalla su soporte en safetensors.
- Comportamiento de rechazo reducido (abliterated), no equivalente al perfil de seguridad estándar de Qwen4.

## Casos de uso

- Documentación automática de inventarios COBOL legados: generar documentación en lenguaje natural para programas sin comentarios en sistemas bancarios, gracias a la ventana de 1M tokens para procesar programas completos.
- Creación de especificaciones de programa para auditoría y cumplimiento: producir descripciones estructuradas de la lógica de negocio embebida en COBOL que faciliten revisiones regulatorias.
- Onboarding de nuevos desarrolladores: explicar cómo funciona un módulo COBOL heredado a perfiles no familiarizados con mainframe.
- Gestión del conocimiento en maintenance outsourcing: documentar aplicaciones que un proveedor entrega a otro sin documentación previa.
- Análisis de impacto previo a cambios: describir qué hace cada párrafo y rutina para evaluar efectos de modificaciones puntuales.
- Revisión de calidad y trazabilidad: generar descripciones comparables entre versiones de un mismo programa para detectar desviaciones de comportamiento declarado.
- Formación técnica interna: convertir programas reales anonimizados en material didáctico con explicaciones paso a paso.

El autor advierte explícitamente que el modelo no está destinado a la conversión de COBOL a lenguajes modernos ni a usos fuera de documentación y explicación.

## Benchmarks y rendimiento

Evaluación según los gates del autor (temperatura 0.0, top_p 1.0, max_tokens 16384, razonamiento desactivado):

| Gate | Resultado | Baseline |
|---|---|---|
| LegacyCodeBench media / aprobados | 87.08 / 194 (umbral >86.89 / >187) | 86.89 / 187 |
| Conjunto de documentación holdout (8 programas) | 82.09 (umbral >81.92) | 81.92 |
| Retención mínima coseno | 0.991023 (umbral ≥0.985) | — |
| KL respecto al stock | 0.189636 (umbral ≤0.20) | 0.113770 |

Calidad en la suite interna del autor (concurrencia 4; QA, razonamiento, cadena aritmética, seguimiento de estado, GSM8K, MMLU):

| Categoría | Aprobados | Porcentaje |
|---|---|---|
| QA | 145/150 | 96.7 |
| Razonamiento | 200/200 | 100 |
| Cadena aritmética | 200/200 | 100 |
| Seguimiento de estado | 178/200 | 92.7 |
| GSM8K | 187/188 | 99.5 |
| MMLU | 246/285 | 86.6 |
| Global | — | 95.9 |

Rendimiento medido sobre el artefacto FP8 con KV cache en FP8 y contexto de 1M. Decodificación en prosa (temperatura 1, thinking activado, máximo 400 tokens): a concurrencia 1, 58.07 tok/s y TTFT de 39.5 ms; a concurrencia 4, 29.70 tok/s de mediana (29.78) y TTFT de 222.1 ms, con 115.63 tok/s agregados. Prefill en barrido de contexto: 5.757,5 tok/s a 4.096 tokens; 5.389,3 a 8.192; 5.318,5 a 16.384; 5.195,7 a 32.768; 5.000,7 a 65.536. No se ejecutó una suite estándar de evaluación de LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 111 GB en BF16 (tamaño del GGUF BF16: 111.092.612.416 bytes), unos 59 GB en Q8_0 y unos 35,5 GB en Q4_K_M, más la KV cache en FP8 y el overhead de ejecución.
- GPU recomendadas: acuerdo con el tamaño, necesita GPUs de 80 GB (A100, H100) o varias GPUs para BF16; Q8_0 y Q4_K_M pueden requerir una única GPU de 80 GB o dos RTX 4090/A6000 en configuraciones multi-GPU.
- Cabe en GPU de consumo solo en cuantización Q4_K_M (35,5 GB) con dos GPUs de 24 GB, o en una RTX 4090/3090 de 24 GB en configuraciones offload parcial; no en una única tarjeta de consumo en BF16 ni Q8_0.
- Opciones de despliegue: transformers con safetensors FP8; llama.cpp/Ollama con los GGUF publicados (BF16, Q8_0, Q4_K_M); vLLM y TGI no están documentados explícitamente en la model card.
- Latencia y throughput estimados: 58.07 tok/s de decodificación y TTFT de 39.5 ms con concurrencia 1; 29.70 tok/s de mediana con TTFT de 222.1 ms y 115.63 tok/s agregados a concurrencia 4; prefill entre 5.000 y 5.757 tok/s para contextos de 4K a 65K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-filibustero-legacy | 35B total / 3B activos (MoE) | 1M | LegacyCodeBench 87.08; holdout 82.09; suite interna 95.9 | Apache-2.0 (derivado) | Público en Hugging Face, FP8 y GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos (MoE) | 1M | Baseline de los gates: 86.89 / 81.92 | Apache-2.0 | Público en Hugging Face |
| Modelos especializados en COBOL/documentación de mainframe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de nicho (documentación de COBOL) para contrastar. La comparación principal es con su propio modelo base, respecto al cual presenta mejoras marginales en los gates declarados (LegacyCodeBench 87,08 frente a 86,89 y holdout 82,09 frente a 81,92), a costa de un KL de 0.189636 frente al 0.113770 del stock.

## Limitaciones y advertencias

- Modelo con rechazo reducido: el comportamiento de seguridad y rechazo se modificó mediante abliteración; no presenta el perfil de seguridad estándar de Qwen4. Usar con precaución.
- Conjunto de entrenamiento pequeño: 324 filas de documentación, solo LoRA y 1 época. La generalización fuera de los repositorios de entrenamiento no está probada.
- Secuencia 512 con troceado por párrafos: se descartaron 237 filas por prompt demasiado largo (0 tokens supervisados). No se materializó una partición train/val durante el entrenamiento.
- No se verificó la ejecución de las filas de entrenamiento; los predicados golden del holdout fueron 14/20.
- No se ejecutó una suite estándar de evaluación de LLM.
- Riesgo de alucinación en especificaciones de programa: la documentación generada debe validarse frente al código real antes de usarla en producción o auditoría.
- Idioma: los idiomas soportados no están declarados; no hay garantía de rendimiento en castellano.
- Restricciones de uso: la licencia Apache-2.0 permite uso comercial, pero el autor desaconseja usos fuera de documentación y explicación de COBOL, y excluye la conversión a lenguajes modernos.
- Formato de serving FP8 (cuantización por experto sin fusionar, 128×128 E4M3 dinámico) y KV cache FP8: posibles pérdidas de precisión respecto a BF16.
- Los tensores MTP no se exportan en los GGUF; el tower de visión tampoco, por lo que los GGUF son solo texto.
- Los datos de entrenamiento (semillas, filas sintetizadas y mezcla) no se redistribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero-legacy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`)
- LegacyCodeBench (evaluación; MIT código / CC-BY-4.0 datos): no disponible URL concreta en la información proporcionada
- Repositorios de fuentes de replay citados: `cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions` (disponibles en el Hub)
