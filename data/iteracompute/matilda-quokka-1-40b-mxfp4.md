# IteraCompute/Matilda-Quokka-1-40B-MXFP4

## Resumen

Matilda-Quokka-1-40B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo base Maincode/Matilda-Quokka-1-40B, publicada por IteraCompute. El modelo original es un transformer híbrido denso de 40B parámetros y 96 capas que combina 72 capas de Gated DeltaNet (atención recurrente con estado) con 24 capas de atención completa, con `hidden_size=5120`, `intermediate_size=17408` y un vocabulario de 248K tokens. Esta variante MXFP4 reduce el checkpoint de 72,88 GiB en BF16 a 22,96 GiB (-68,5%), lo que permite desplegarlo en una única GPU de 32 GB como la RTX 5090.

La cuantización emplea `compressed-tensors` con bloques de 32 pesos y escalas E8M0 seleccionadas mediante búsqueda MSE entre tres candidatos por bloque, alcanzando un SQNR medio de 18,958 dB (mínimo 18,25 dB). Los módulos sensibles —las puertas de estado de las 72 capas Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los embeddings y `lm_head` de 248K, y todas las layer norms— se mantienen íntegramente en BF16 nativo. El formato MXFP4 es compatible con NVIDIA Blackwell, Marlin W4A16 en Ampere/Hopper y AMD ROCm, lo que lo convierte en una opción versátil para despliegue en hardware heterogéneo.

El modelo está orientado a generación de texto, razonamiento y conversación multilingüe (inglés, chino y otros), con licencia Apache-2.0 y soporte nativo en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 96 capas (72 Gated DeltaNet + 24 Full-Attention), `QuokkaForCausalLM` |
| Parametros totales | 40B (modelo denso, sin parámetros activos separados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, bloques de 32 pesos, escalas E8M0 con búsqueda MSE de 3 candidatos); módulos sensibles en BF16 nativo |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (6 shards, 1.877 tensores), compatible con `compressed-tensors` y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 96 capas que alterna 72 capas de Gated DeltaNet —un mecanismo de atención lineal recurrente con estado comprimido— con 24 capas de atención completa. Esta combinación busca reducir el coste computacional y de memoria de la atención clásica manteniendo capacidad de modelado de largo alcance. La dimensión oculta es 5120, la dimensión intermedia 17408 y el vocabulario de 248K tokens con embeddings y `lm_head` no atados (`untied`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización MXFP4 se realizó mediante cuantización en streaming desde el commit fijado `86b1d4e3462822e60f077c1454d501cd24adfb15`, con preflight estructural (`scripts/validate_artifact.py`), sumas SHA256 exactas y un fichero `quantization-run.json`. Cada uno de los 600 módulos lineales 2D se cuantizó con búsqueda de escala E8M0 entre `{E_base - 1, E_base, E_base + 1}` por micro-bloque de 32 pesos, con un RMSE aproximado del 11,27%. Las puertas de estado recurrentes de Gated DeltaNet se preservaron en BF16 para mantener la estabilidad del estado recurrente a lo largo de las 96 capas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y otros idiomas.
- Razonamiento (etiquetas think) y razonamiento multi-paso, según los tags del modelo.
- Generación de código y matemáticas (capacidad inferida del modelo base; no se especifican benchmarks).
- Atención híbrida con estado recurrente (Gated DeltaNet) para secuencias largas con menor coste de memoria que atención completa.
- Compatibilidad con vLLM y `compressed-tensors` para despliegue en producción.
- Soporte de cuantización W4A16 con kernels Marlin (NVIDIA) y ROCm (AMD).
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- **Despliegue en una sola GPU de consumo:** el checkpoint de 22,96 GiB cabe en una RTX 5090 de 32 GB, lo que permite servir el modelo de 40B en un único acelerador sin infraestructura multi-GPU.
- **Inferencia en clústeres heterogéneos NVIDIA/AMD:** el formato MXFP4 con kernels Marlin y ROCm permite ejecutar el mismo checkpoint en GPUs Ampere, Hopper, Blackwell y AMD, simplificando la gestión de flotas mixtas.
- **Asistentes conversacionales multilingües:** el soporte de inglés, chino y multilingüe junto con el pipeline de text-generation y conversación lo hace adecuado para chatbots de atención al cliente en entornos bilingües.
- **Razonamiento y resolución de problemas:** los tags de reasoning y las etiquetas think indican uso en tareas de razonamiento multi-paso, como análisis de documentos o resolución de problemas técnicos.
- **Generación de código en pipelines de desarrollo:** integrable vía vLLM en servicios de autocompletado o revisión de código, aprovechando el vocabulario de 248K y el contexto del modelo base.
- **Investigación sobre cuantización MXFP4:** el artefacto incluye `quantization-run.json`, SHA256SUMS y scripts de validación, útil como referencia reproducible para estudiar el impacto de MXFP4 en modelos híbridos con estado recurrente.
- **Evaluación de fidelidad de cuantización:** el SQNR medio de 18,958 dB y el mínimo de 18,25 dB permiten comparar esta build con la hermana NVFP4 (20,461 dB) en estudios de compromiso entre fidelidad y compatibilidad de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento numérico son de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 22,96 GiB (24,66 GB) |
| Reduccion vs BF16 | -68,5% (desde 72,88 GiB) |
| SQNR medio (lineales) | 18,958 dB |
| SQNR minimo | 18,25 dB |
| RMSE aproximado | 11,27% |
| Proyecciones cuantizadas | 600 (18,05 GiB) |
| Modulos BF16 preservados | 4,91 GiB |

## Requisitos de hardware

- **VRAM estimada:** 22,96 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, el modelo está diseñado para caber en una GPU de 32 GB (RTX 5090).
- **GPU recomendadas:** 1× RTX 5090 (32 GB, Blackwell) como objetivo principal; también compatible con GPUs Ampere/Hopper mediante Marlin W4A16 y con AMD ROCm.
- **GPU de consumo:** sí, cabe en una RTX 5090 de 32 GB; no se indica compatibilidad con GPUs de 24 GB.
- **Opciones de despliegue:** vLLM (librería declarada), `compressed-tensors`, kernels Marlin y ROCm. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.
- **Referencia BF16:** el modelo base requiere 1–2× 80 GB A100/H100 o 2× 48 GB, lo que subraya la ventaja de la build MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B | No disponible | 72,88 GiB | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/Matilda-Quokka-1-40B-MXFP4 | 40B | No disponible | 22,96 GiB | 18,958 dB SQNR | Apache-2.0 | Hugging Face |
| IteraCompute/Matilda-Quokka-1-40B-NVFP4 | 40B | No disponible | 24,02 GiB | 20,461 dB SQNR | Apache-2.0 | Hugging Face |

La build MXFP4 prioriza compatibilidad entre Blackwell, Ampere/Hopper (Marlin) y AMD ROCm, mientras que la NVFP4 ofrece mayor fidelidad de pesos (20,461 dB frente a 18,958 dB) a costa de un checkpoint ligeramente mayor y dependencia de NVIDIA Blackwell. No se dispone de comparativas con modelos de otros autores.

## Limitaciones y advertencias

- **Riesgo de alucinación:** no se han publicado evaluaciones de benchmarks ni de tasas de alucinación; el comportamiento en producción debe validarse.
- **Contexto no especificado:** la longitud de contexto no está documentada, lo que impide garantizar ventanas largas sin pruebas propias.
- **Idiomas:** el soporte declarado se centra en inglés y chino; el rendimiento en español no está verificado.
- **Fidelidad de cuantización:** el SQNR de 18,958 dB implica pérdida de precisión respecto al BF16; tareas sensibles a precisión numérica (matemáticas complejas, código crítico) deberían evaluarse empíricamente.
- **Dependencias de hardware:** el formato MXFP4 requiere kernels específicos (Marlin, ROCm, Blackwell); no funciona en GPUs sin soporte de W4A16.
- **Modelo denso de 40B:** aunque comprimido, el coste computacional por token sigue siendo el de un modelo denso de 40B, con throughput inferior al de modelos MoE de tamaño equivalente.
- **Licencia Apache-2.0:** permite uso comercial, pero conviene revisar las condiciones del modelo base Maincode/Matilda-Quokka-1-40B.
- **Recuento de parámetros sin verificar:** la ficha de Hugging Face indica que el recuento de parámetros no está verificado; el tamaño de 40B proviene de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-MXFP4
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
