# ForgeWorks/ForgePlex-M2-9M

## Resumen

ForgePlex-M2-9M es un modelo de lenguaje decoder-only de aproximadamente 9,95 millones de parámetros desarrollado por ForgeWorks, entrenado sobre 30.000 millones de tokens. Se trata del segundo intento de la compañía por construir un modelo por debajo de los 10 millones de parámetros, tras un M1 que el propio autor describe como un punto de partida prometedor. El modelo se publica bajo licencia Apache-2.0 y está pensado exclusivamente para inglés.

La arquitectura combina atención con GQA (8 cabezas de consulta y 2 de clave/valor, con head_dim de 32), RoPE de estilo NeoX con theta=5.000, RMSNorm, SwiGLU con dimensión intermedia de 707 y un vocabulario BPE personalizado de 4.096 tokens. Incorpora dos innovaciones destacables: puertas de salida de atención al estilo Qwen3.5 y puertas de refresco de estilo TX4 de Axiomic Labs en las capas 5 y 10 con kernel 9. El modelo tiene 11 capas, 256 dimensiones ocultas y una ventana de contexto de 1.024 tokens.

Su relevancia es fundamentalmente experimental: demuestra qué rendimiento se puede extraer de un presupuesto de parámetros extremadamente reducido con un entrenamiento masivo en tokens (ratio de aproximadamente 3.000 tokens por parámetro). No está pensado para competición con modelos de escala media o grande, sino como banco de pruebas de técnicas arquitectónicas y de eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA + NeoX RoPE + RMSNorm + SwiGLU + attention output gates + refresh gates) |
| Parametros totales | 9.949.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code por código personalizado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas y 256 dimensiones ocultas. La atención usa GQA con 8 cabezas de consulta y 2 de clave/valor (head_dim=32), más una puerta de salida de atención inspirada en Qwen3.5. La codificación posicional es RoPE de estilo NeoX con theta=5.000 y disposición par/impar. La normalización es RMSNorm con eps=1e-6 y la feed-forward es SwiGLU con dimensión intermedia de 707. No hay sesgos y el embedding está atado a la capa de salida (weight tying). El vocabulario es un BPE personalizado de 4.096 tokens.

La innovación más singular son las puertas de refresco de estilo TX4 de Axiomic Labs aplicadas en las capas 5 y 10 con kernel 9, que según el autor aportan una vía de actualización de representaciones intermedia. XSA está desactivado. Los pesos conservan el layout de claves de entrenamiento, sin remapeo a formato Llama, lo que obliga a cargar el modelo con `trust_remote_code=True`.

El entrenamiento usó 30.000 millones de tokens con la siguiente composición: 50% Finephrase, 30% DCLM-Baseline, 10% un dataset propietario de Axiomic Labs (anunciado como próxima publicación) y 10% Finemath. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto máximo de 1.024 tokens.
- Razonamiento básico y respuesta a preguntas de cultura general a nivel de modelo de menos de 10M de parámetros.
- Aritmética elemental, evaluada mediante ArithMark-3 (34,60%).
- Comprensión lectora y sentido común limitados (HellaSwag 28,02%, PIQA 57,18%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Generación determinista mediante decodificación greedy (`do_sample=False`) en el ejemplo oficial.

## Casos de uso

- Investigación en eficiencia de parámetros: sirve como referencia reproducible para estudiar qué técnicas (GQA, puertas de atención, refresh gates) aportan ganancia real en regímenes de menos de 10M de parámetros, comparando contra el M1 del mismo autor.
- Prototipado rápido de pipelines de generación de texto: al ocupar unos pocos megabytes en float32, se puede cargar y ejecutar en cualquier máquina, incluida CPU, para validar código de inferencia antes de escalar a modelos mayores.
- Educación y docencia: permite inspeccionar un transformer completo de 11 capas en un portátil, con pesos pequeños y arquitectura documentada, ideal para explicar atención, RoPE o SwiGLU con código ejecutable.
- Generación de texto de relleno o completado de plantillas muy cortas en inglés, donde la coherencia más allá de una o dos frases no es crítica y el coste computacional es el factor dominante.
- Benchmarking de infraestructura: útil para medir latencia y throughput de frameworks (transformers, posiblemente llama.cpp tras conversión) con un modelo mínimo que aísla el coste del runtime del coste del modelo.
- Pruebas de integración en CI/CD: al ser un repo de tamaño casi nulo y con licencia permisiva, se puede incluir en tests automatizados que verifiquen la carga de modelos con `trust_remote_code` y código personalizado.
- Experimentación con tokenizadores BPE pequeños: su vocabulario de 4.096 tokens permite estudiar el impacto del tamaño de vocabulario en modelos de presupuesto muy ajustado.

## Benchmarks y rendimiento

| Benchmark | ForgePlex-M2-9M |
|---|---|
| Intelligence Index | 9,14 |
| HellaSwag | 28,02% |
| ARC (combined) | 30,00% |
| PIQA | 57,18% |
| ArithMark-3 | 34,60% |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks, ni tablas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (9,95M parámetros × 4 bytes ≈ 40 MB de pesos, más activaciones y caché KV para 1.024 tokens). Cabe holgadamente en cualquier GPU, incluida una iGPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU sin problema. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en todas, incluidas GTX 1050, RTX 3050 o incluso GPUs integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método oficial). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible; la conversión a GGUF requeriría trabajo adicional por el código personalizado.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño, se espera decodificación en el orden de miles de tokens por segundo en GPU moderna y cientos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| ForgePlex-M2-9M | 9,95M | 1.024 | Apache-2.0 | en | GQA, RoPE NeoX, refresh gates |
| ForgePlex-M1 (mismo autor) | no disponible | no disponible | no disponible | en | Predecesor; sin datos públicos en esta información |
| Modelos tipo TinyStories / SLM <20M | ~1-20M | variable | variable | en | Categoría comparable de modelos ultra pequeños; sin datos concretos en esta información |

No se dispone en la información proporcionada de comparativas numéricas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Escala muy reducida: con menos de 10M de parámetros, la coherencia se limita a frases cortas; no es apto para generación long-form ni razonamiento complejo.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no soporta castellano ni otros idiomas de forma fiable.
- Riesgo elevado de alucinación y de errores factuales, propio de modelos entrenados sin fases de alineación documentadas.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenar sobre DCLM-Baseline y datasets propietarios, es probable que herede sesgos de esas fuentes.
- Requiere `trust_remote_code=True` por código personalizado, lo que implica ejecutar código del autor; conviene auditar `modeling_*.py` antes de usarlo en producción.
- Los pesos conservan el layout de claves de entrenamiento (sin remapeo Llama), lo que puede complicar la interoperabilidad con herramientas estándar.
- Licencia Apache-2.0 permite uso comercial, pero el rendimiento real hace desaconsejable su uso en producción para tareas de calidad.
- El dataset propietario de Axiomic Labs (10%) aún no se ha publicado, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ForgeWorks/ForgePlex-M2-9M
- Axiomic Labs (framework TrainWork): https://huggingface.co/AxiomicLabs
- Repositorio de código de inferencia: `usage.py` incluido en el repo del modelo (no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
