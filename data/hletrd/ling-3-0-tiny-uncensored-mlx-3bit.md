# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen
Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin las capas de rechazo habituales) del modelo Ling-3.0-tiny, con arquitectura híbrida bailing_hybrid y mezcla de expertos (MoE), orientada a generación de texto conversacional. El modelo está empaquetado específicamente para su uso con la librería `mlx-lm` en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una versión extremadamente comprimida (4.06 GB, 3 bits con group_size=64) de un modelo MoE, pensada para entornos con memoria limitada. La cuantización aplica 3 bits a los expertos enrutados y 8 bits a la atención, expertos compartidos, capa 0, embeddings y `lm_head`. El modelo base hereda la licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (bailing_hybrid) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (group_size=64, afín) para expertos enrutados; 8 bits (group_size=64) para atención, expertos compartidos, capa 0, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida denominada `bailing_hybrid` con mezcla de expertos (MoE), según las etiquetas de la model card. No se dispone de información sobre el número de parámetros totales, activos, tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "abliterated" indica que se han eliminado o neutralizado los mecanismos de rechazo del modelo original, lo que afecta a su comportamiento conversacional.

La cuantización se realizó con `mlx-lm` en precisión de 3 bits para los expertos enrutados y 8 bits para el resto de componentes críticos, con un tamaño de grupo de 64. El autor reporta métricas de degradación frente al modelo BF16 abliterated en WikiText-2, Chat y Held-out, con un KL medio de 0.144959 y una tasa de acierto de 6/7 en la prueba de respuesta.

## Capacidades
- Generación de texto conversacional en inglés (idiomas no especificados).
- Razonamiento y respuesta a preguntas (evaluado en el conjunto "Ans" con 6/7).
- Capacidad de mezcla de expertos (MoE) para eficiencia computacional.
- Modo "uncensored"/abliterated: sin filtros de rechazo, lo que permite respuestas sin restricciones temáticas.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso
- **Generación de texto en dispositivos Apple Silicon**: el modelo está optimizado para `mlx-lm`, por lo que puede ejecutarse localmente en Macs con memoria unificada, aprovechando la cuantización de 3 bits para reducir el consumo de memoria a 4.06 GB.
- **Prototipado de chatbots sin censura**: al ser una variante abliterated, es adecuado para experimentos de investigación sobre comportamiento conversacional sin restricciones, siempre que se cumplan las consideraciones éticas y legales.
- **Evaluación de cuantizaciones**: el autor proporciona métricas KL frente al modelo BF16, lo que permite usar este modelo como referencia para estudiar el impacto de la cuantización de 3 bits en calidad de generación.
- **Despliegue en entornos con memoria limitada**: con 4.06 GB de tamaño, cabe en equipos con 8 GB de RAM unificada, siendo una opción para pruebas de concepto en hardware de consumo.
- **Investigación en arquitecturas MoE híbridas**: el modelo permite explorar el comportamiento de la arquitectura `bailing_hybrid` en tareas de generación de texto.
- **Generación de código y matemáticas**: aunque no hay benchmarks específicos, el modelo base Ling-3.0-tiny está orientado a generación de texto general, por lo que puede usarse para tareas de programación y razonamiento matemático, con la cautela de la degradación por cuantización.

## Benchmarks y rendimiento
El autor publica métricas de KL (divergencia de Kullback-Leibler) y precisión top-1 frente al modelo BF16 abliterated en tres conjuntos: WikiText-2 (80x512), Chat (37x512) y Held-out (40x512). La tabla siguiente compara las distintas cuantizaciones MLX del mismo modelo base:

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8.40 GB | 0.011413 (95.60%) | 0.005645 (96.87%) | 0.008291 (95.41%) | 0.008450 | 6/7 |
| MLX 6-bit | 6.67 GB | 0.016500 (94.57%) | 0.008454 (96.27%) | 0.011021 (94.92%) | 0.011992 | 6/7 |
| MLX 4-bit | 4.93 GB | 0.072991 (88.75%) | 0.032449 (92.34%) | 0.047182 (89.97%) | 0.050874 | 6/7 |
| **MLX 3-bit** | 4.06 GB | 0.199801 (81.86%) | 0.097943 (87.61%) | 0.137134 (83.28%) | 0.144959 | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM/RAM estimada**: 4.06 GB para los pesos en 3 bits; se recomienda al menos 8 GB de memoria unificada en Apple Silicon para margen de contexto y overhead.
- **GPU recomendadas**: Apple Silicon (M1, M2, M3, M4) con memoria unificada; no está diseñado para GPUs NVIDIA/AMD, ya que usa el formato MLX.
- **¿Cabe en consumer GPU?**: sí, en equipos Apple con 8 GB o más de memoria unificada; no aplica a GPUs de consumo convencionales por la dependencia de MLX.
- **Opciones de despliegue**: `mlx-lm` (comando `mlx_lm.generate`), integración en scripts Python con la librería MLX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-3bit | no disponible (MoE) | no disponible | KL medio 0.145 vs BF16 | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible (MoE) | no disponible | KL medio 0.051 vs BF16 | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible (MoE) | no disponible | KL medio 0.008 vs BF16 | MIT | Hugging Face (MLX) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE híbridos abliterated en MLX).

## Limitaciones y advertencias
- **Sesgos conocidos**: al ser una variante "abliterated", el modelo puede generar contenido sesgado, ofensivo o inapropiado sin los filtros de seguridad del modelo original; se recomienda supervisión en producción.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas de alucinación; la cuantización de 3 bits incrementa la degradación (KL medio 0.145), lo que puede aumentar errores factuales.
- **Limitaciones de contexto e idioma**: no se especifican la longitud de contexto ni los idiomas soportados; la model card está en inglés, por lo que el soporte multilingüe es incierto.
- **Restricciones de licencia**: licencia MIT, permite uso comercial con atribución; sin embargo, el contenido generado por un modelo abliterated puede tener implicaciones legales y éticas.
- **Caveats para producción**: la cuantización de 3 bits está por debajo de 4.5 bpw y está destinada a entornos con memoria limitada; para aplicaciones críticas se recomienda usar las versiones de 6 u 8 bits. El modelo solo funciona con `mlx-lm` en Apple Silicon, lo que limita su portabilidad.

## Enlaces
- [Hugging Face: hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit)
- [Modelo base: hletrd/Ling-3.0-tiny-Uncensored](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored)
- [MLX 8-bit](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit)
- [MLX 6-bit](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit)
- [MLX 4-bit](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit)
- [BENCHMARKS.md](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md)
- [LICENSE](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/NOTICE)
