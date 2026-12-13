# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-8bit es una cuantizacion en 8 bits (MLX, `group_size=64`) del modelo experimental KTS-Bilge-9B-Reasoning, desarrollado por el autor independiente AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base. Esta variante esta empaquetada especificamente para su ejecucion en Apple Silicon mediante la libreria MLX, con un peso aproximado de 9,5 GB en memoria, lo que la hace viable en Mac con 16 GB o mas de memoria unificada. El modelo esta pensado para generacion de texto conversacional y razonamiento en turco e ingles.

El modelo se presenta como una version comunitaria independiente y no oficial: la propia model card aclara que no es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM y que no cuenta con aprobacion ni certificacion de dichas instituciones. La arquitectura subyacente se etiqueta como `qwen3`, lo que sugiere una familia transformer densa derivada de Qwen3, aunque el numero exacto de parametros totales no se verifica en la informacion disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de los pesos).

Su relevancia actual radica en dos factores: por un lado, ofrece un modelo de razonamiento en turco con modos de pensamiento configurables (`reasoning_effort` en `low`, `medium`, `high` y desactivacion total) y ajuste fino sobre un conjunto amplio de datasets turcos de instrucciones, CoT y DPO; por otro, la cuantizacion MLX 8-bit permite desplegarlo localmente en hardware de consumo de Apple, algo poco habitual en modelos de razonamiento de esta escala orientados al turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (segun tag `qwen3`); detalles exactos no disponibles |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (`group_size=64`); existen variantes MLX-4bit, GGUF y BF16 del mismo modelo base |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (licencia personalizada, etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que apunta a un transformer denso con atencion estandar y posible atencion con sesgo de consulta (QK-norm) propia de la familia Qwen3. No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

En cuanto al entrenamiento, el modelo parte de BILGEM-AI/Bilge-9B-base y ha sido ajustado por AlperKTS sobre una mezcla amplia de datasets turcos que incluyen SFT conversacional (Marul-SFT-TR, turkish-chat-max-25k, turkish-chat-sft-v3, Turkce-Atlas-Instruct, Turkish-SFT-Dataset-v1.0), datos de cadena de pensamiento (Turkish-CoT-Instruct-Dataset, ThinkingData-200K-Turkish), preguntas de examen universitario, el corpus de comprension lectora TQuAD2, y varios conjuntos de preferencias DPO (LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, distilabel-intel-orca-dpo-pairs-tr, Turkish-STEM-DPO-Dataset, orca_dpo_pairs-tr). No se indica el numero total de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento con modos de pensamiento configurables: `low` (recomendado para consultas generales), `medium` (matematicas y codigo), `high` (experimental, problemas complejos) y desactivacion total (`enable_thinking=False`).
- Razonamiento matematico y resolucion de problemas de varios pasos (el ejemplo de la model card es un problema de proporcionalidad con trabajadores y dias).
- Razonamiento algorítmico y de codigo, segun el modo `medium` recomendado para matematicas y algoritmia.
- Capacidades de instruccion y seguimiento de restricciones, reforzadas por datasets DPO de constraint following.
- Comprension lectora y respuesta a preguntas sobre textos en turco (entrenado con TQuAD2).
- Conocimiento de tipo academico y de examenes de acceso a la universidad en Turquia (dataset de preguntas de examen universitario).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia educativa en turco: el modelo puede resolver problemas de matematicas y ciencia paso a paso usando `reasoning_effort="medium"`, aprovechando su entrenamiento sobre preguntas de examen universitario y datasets STEM en turco.
- Tutoria conversacional y preparacion de examenes: con el modo `low` puede mantener dialogos multi-turno explicando conceptos, adecuado para estudiantes turcoparlantes que necesitan respuestas razonadas y no solo directas.
- Prototipado local en Mac: gracias a la cuantizacion MLX 8-bit (unos 9,5 GB), un desarrollador puede ejecutar el modelo en un Mac con 16 GB de memoria unificada para experimentar con razonamiento en turco sin depender de la nube.
- Generacion de codigo asistida en turco: el modo `medium` permite usar el modelo para explicar algoritmos, generar fragmentos de codigo y razonar sobre errores en entornos de desarrollo locales.
- Investigacion sobre razonamiento multilingue: la exposicion de `reasoning_effort` y la desactivacion de pensamiento permiten comparar el comportamiento del modelo con y sin cadena de pensamiento, util para estudiar el efecto del CoT en turco.
- Analisis de textos y comprension lectora: el entrenamiento con TQuAD2 lo hace adecuado para tareas de question answering sobre documentos en turco, como resumen de articulos o extraccion de respuestas.
- Chat de soporte tecnico en turco: puede gestionar conversaciones de ayuda con contexto conversacional, aunque su licencia experimental desaconseja usarlo en produccion critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 9,5 GB para la variante MLX 8-bit con `group_size=64`, segun la model card.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con 16 GB o mas de memoria unificada; la model card recomienda explicitamente 16 GB+.
- No esta pensado para GPU NVIDIA ni CPU en este formato; para esos entornos el autor remite a las variantes GGUF (NVIDIA/CPU) y BF16.
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx_lm.server` (servidor compatible con la API de OpenAI), la libreria Python `mlx_lm` y LM Studio en Mac con runtime MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para menor consumo de memoria existe la variante MLX-4bit del mismo modelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoria (modelos de razonamiento de ~9B orientados al turco). Como referencia estructural, la familia Qwen3 dispone de variantes densas de escala similar, pero no se dispone de datos verificados para establecer una comparacion cuantitativa en esta ficha.

## Limitaciones y advertencias

- Modelo experimental y version comunitaria no oficial: la model card declara explicitamente que no es una publicacion de TUBITAK ni de TUBITAK BILGEM y que no cuenta con aprobacion ni certificacion.
- La licencia `bilge-community-1.0` es personalizada; deben revisarse los archivos LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- La model card desaconseja su uso para decisiones criticas (medicas, legales o financieras).
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El modo `high` se marca como experimental, por lo que su fiabilidad y estabilidad no estan garantizadas.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados, aunque la mezcla de datasets turcos puede introducir sesgos culturales y linguisticos propios de esas fuentes.
- La longitud de contexto no esta especificada, lo que impide planificar tareas con documentos largos.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano real del modelo a partir del tamano de los pesos (9,6 GB) ni de la memoria estimada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Modelo base (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante MLX-4bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
