# darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF

## Resumen

NemoChonk Nano 95B-A7B Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA. La versión aquí documentada es una cuantización GGUF publicada por el usuario darrellbest bajo el formato "Magma", que redistribuye los pesos del modelo original sin pérdida adicional de precisión: los expertos enrutados se mantienen en MXFP4, mientras que los pesos densos y el experto compartido permanecen en BF16. El modelo cuenta con 98.492.739.727 parámetros totales, de los cuales 7.000 millones están activos por token (de ahí la nomenclatura A7B), y una ventana de contexto de 1.048.576 tokens.

La arquitectura combina capas recurrentes híbridas de producto delta con compuerta (GDP) y atención dispersa (DSA con indexador top-2048), lo que permite manejar contextos de un millón de tokens con un coste computacional reducido. Incluye además una cabeza MTP (Multi-Token Prediction) para decodificación especulativa, lo que acelera la generación en entornos de inferencia local. Este modelo es relevante porque representa una alternativa open-weight de gran escala con licencia permisiva (MIT modificada) que puede ejecutarse en hardware de consumo gracias a su naturaleza MoE y a las cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas recurrentes GDP y atención dispersa DSA |
| Parametros totales | 98.492.739.727 |
| Parametros activos | 7.000 millones (10 expertos activos por defecto de 512 enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (pesos densos y experto compartido), F32 (normas, router y parámetros de estado) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada con cláusula de ingresos) |
| Formato de pesos | GGUF (archivo único de 59.897.383.744 bytes / 55,8 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas que alterna capas recurrentes con compuerta de producto delta (GDP) y capas de atención dispersa (DSA) con un indexador top-2048. La componente MoE consta de 512 expertos enrutados, de los cuales se activan 10 por defecto (con opción de configurar 20 mediante `--override-kv nemochonk.expert_used_count=int:20`), más un experto compartido. Esta configuración reduce el coste de inferencia a los parámetros activos (7B) mientras mantiene la capacidad representacional de un modelo de ~98B.

El entrenamiento fue realizado conjuntamente por Mistral AI y NVIDIA, aunque no se han publicado en la información disponible detalles sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cabeza MTP (Multi-Token Prediction) incluida como `blk.40` permite decodificación especulativa, una innovación que acelera la generación token a token. La cuantización GGUF redistribuida conserva la precisión original del release (MXFP4 para expertos, BF16 para densos) sin recuantizar, lo que evita degradación adicional.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no disponibles en la información).
- Razonamiento multi-paso con modo de "esfuerzo de razonamiento" configurable (valores aceptados: low, high, max).
- Capacidad de decodificación especulativa mediante la cabeza MTP incluida.
- Soporte de tool calling y function calling a través del formato de chat Jinja (`--jinja`).
- Atención sobre contextos extremadamente largos (hasta 1.048.576 tokens) gracias a la combinación de capas GDP y DSA.
- Modo MoE configurable: 10 expertos activos por defecto o 20 expertos para mayor calidad a costa de velocidad.
- No incluye torre de visión (modelo solo de texto).

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta un millón de tokens, lo que permite mantener historiales extensos de interacciones sin truncamiento y con coherencia a largo plazo.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión automática de código, generación de tests o documentación técnica, aprovechando su modo de razonamiento configurable para tareas complejas.
- **Análisis de documentos extensos**: con 1M de tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre libros completos, bases de código o expedientes legales sin necesidad de chunking.
- **Agentes autónomos multi-paso**: la combinación de tool calling, razonamiento con esfuerzo configurable y contexto largo lo hace apto para agentes que ejecutan secuencias de acciones con memoria persistente.
- **Asistente de investigación técnica**: puede procesar papers, documentación y notas de proyecto en una sola ventana y generar síntesis o comparativas con razonamiento explícito.
- **Despliegue local en estaciones de trabajo**: gracias a la cuantización MXFP4/BF16 y a su naturaleza MoE (7B activos), puede ejecutarse en equipos con 64-128 GB de memoria unificada o VRAM, como demuestra la medición en Apple M5 Max.
- **Generación aumentada por recuperación (RAG) de alta precisión**: el contexto de 1M tokens permite incluir grandes volúmenes de documentos recuperados sin perder información relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son de velocidad en Apple M5 Max (128 GB) con llama.cpp Metal a 10 expertos: pp512 1.145 tok/s y tg128 43,9 tok/s.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo GGUF ocupa 55,8 GiB, por lo que se necesita al menos ~60 GB de memoria (VRAM o memoria unificada) para cargar el modelo completo con la cuantización MXFP4/BF16.
- **GPU recomendadas**: NVIDIA H100 (80 GB), A100 (80 GB) o GPUs con 64 GB o más de VRAM. En consumer, tarjetas como RTX 4090 (24 GB) no pueden cargar el modelo completo, pero podrían ejecutar variantes más agresivamente cuantizadas no disponibles en esta información.
- **Cabe en consumer GPU**: no en GPUs de consumo estándar con 24 GB; sí en sistemas con memoria unificada grande como Apple M5 Max (128 GB), donde se han medido 43,9 tok/s en generación.
- **Opciones de despliegue**: llama.cpp (con soporte NemoChonk, PRs #35028 y #35052), llama-server, Magma (`magma-llm`), y la versión MLX para Apple Silicon (darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX).
- **Latencia y throughput**: en Apple M5 Max con llama.cpp Metal a 10 expertos: pp512 1.145 tok/s, tg128 43,9 tok/s. No hay datos para otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del cual esta ficha es una cuantización GGUF redistribuida. No se han encontrado en la información disponible otros modelos de la misma categoría (MoE ~95B con 7B activos y contexto de 1M) para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas; como todo modelo generativo, existe riesgo de generar información incorrecta, especialmente en contextos muy largos.
- **Limitaciones de contexto o idioma**: aunque el contexto es de 1.048.576 tokens, el rendimiento efectivo en ventanas extremas no está documentado. Los idiomas soportados no están especificados; el modelo card está en inglés y no se confirma multilingüismo.
- **Restricciones de licencia**: la licencia Mistral 5 Ecosystem Open-Weight License es una MIT modificada. Si el usuario o un afiliado opera un negocio de Model-as-a-Service o supera 1.000 millones de USD de ingresos combinados en 12 meses consecutivos, necesita una licencia comercial separada de Mistral AI. Las pruebas internas temporales, evaluación y benchmarking están exentas.
- **Caveats para producción**: el modelo no incluye la torre de visión (solo texto). La cuantización GGUF requiere versiones específicas de llama.cpp con soporte NemoChonk (PRs de diciembre de 2026). El modo de 20 expertos aumenta la calidad pero reduce la velocidad. La cabeza MTP para decodificación especulativa debe configurarse explícitamente (`--spec-type draft-mtp --spec-draft-n-max 1`).

## Enlaces

- [Hugging Face: darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF](https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Versión MLX: darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX](https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-MLX)
- [Licencia: LICENSE.md](https://huggingface.co/darrellbest/NemoChonk-Nano-95B-A7B-Preview-Magma-GGUF/blob/main/LICENSE.md)
