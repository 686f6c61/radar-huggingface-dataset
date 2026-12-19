# BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold

## Resumen

Qwen3.8-Flash-Next-INT4-Mixed-TensorFold es una conversión de formato del checkpoint cuantizado Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound, publicada por el usuario BobClawblaw. No se trata de un modelo nuevo ni de una recuantización: los valores int4 provienen del trabajo AutoRound de Minachist y se reempaquetan, bit a bit, en el layout que consume el motor de inferencia TensorFold sobre pares de NVIDIA DGX Spark. La arquitectura subyacente es un transformer MoE multimodal (texto, imagen y vídeo) con atención DeltaNet, expertos enrutados, torre de visión de 27 bloques y cabeza MTP para decodificación especulativa.

El interés de esta ficha radica en que documenta un caso real de distribución de pesos en un layout propietario de motor: el repositorio ocupa 182,5 GB (unos 119 GB en 95 archivos, según la model card) y requiere un parche específico de TensorFold, ya que la versión estándar 0.6.6 no lee esta carpeta. La ventana de contexto declarada es de 262.144 tokens en ambos rangos, con un perfil de 1M mediante YaRN x4.

La relevancia actual es doble: por un lado, muestra cómo se sirve un MoE multimodal de gran tamaño en hardware de escritorio de gama alta (DGX Spark) mediante cuantización mixta int4/int8 y una tabla n-gram comprimida a e4m3; por otro, advierte de los riesgos de adoptar checkpoints con layouts no estándar y licencias comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención DeltaNet, torre de visión de 27 bloques y cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y la model card no lo declara) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil de 1M con YaRN x4) |
| Tipos de cuantizacion | Expertos enrutados int4 simétrico (grupos de 128, escalas fp16 convertidas a bf16); lineales int6/int8 en bytes int8 con escalas fp32; embeddings int8 en bf16; tabla n-gram PLE en e4m3; expertos MTP en 4-bit afín (grupos de 64) |
| Idiomas soportados | Inglés y multilingüe (sin lista cerrada de idiomas) |
| Licencia | qwen-community (Qwen Community License del modelo fuente) |
| Formato de pesos | safetensors con layout TensorFold (`quant_method = "affine-experts"`, formato `affine-experts-v2`) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO): esa información no está disponible en la documentación proporcionada. Lo que sí se detalla es la arquitectura de inferencia y el proceso de conversión de formato. El modelo combina atención DeltaNet con capas de atención convencional, expertos enrutados (MoE) y proyecciones PLE (n-gram). Incluye una torre de visión de 27 bloques en bf16 sin modificar, que procesa imagen y vídeo, y una cabeza MTP (multi-token prediction) que actúa como borrador para decodificación especulativa.

La conversión a layout TensorFold se hizo una sola vez desde la revisión `f6f90ddc39e9d212aa5b96f43999183deb4ce192` del checkpoint de Minachist, sin recuantizar. Los expertos enrutados conservan las palabras empaquetadas int4 originales y sus escalas se reexpresan como dos escalas bf16 de grupo 64 con sesgo -8 x escala (layout afín de MLX); los lineales int6 e int8 se almacenan como enteros int8 con escalas fp32; la tabla n-gram de 102 GB en bf16 se comprime a e4m3 con una única escala de tabla, quedando en 51 GB. La verificación reportada incluye coincidencia bit a bit del desempaquetado frente a `compressed-tensors` 0.19.0, diferencia de 1,7e-3 de rms relativo en la dequantización de expertos por el redondeo fp16 a bf16 de las escalas, y coincidencia de 3e-7 relativo del kernel int8 frente a una referencia fp32 dequantizada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens (perfil de 1M con YaRN x4).
- Entrada multimodal de imagen y vídeo mediante torre de visión de 27 bloques en bf16; en el par DGX Spark, el rango 0 ejecuta la torre y el rango 1 recibe las características de cada petición.
- Modo thinking (etiquetas think) heredado del checkpoint fuente.
- Tool calling y function calling, con soporte de esquemas JSON según la suite de evaluación del recipe.
- Decodificación especulativa mediante cabeza MTP y borradores por copia.
- Capacidades multilingües declaradas (inglés y multilingüe, sin lista cerrada).
- Servicio con hasta dieciséis streams concurrentes en la configuración de referencia.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o vídeos cortos como entrada, aprovechando la ventana de 262.144 tokens para mantener el historial completo de la sesión sin truncar.
- Análisis de vídeo en flujos de inspección: la torre de visión procesa fotogramas y el modelo responde preguntas sobre ellos; es adecuado para revisiones de calidad o moderación de contenido donde se necesita describir y razonar sobre secuencias.
- Agentes con tool calling: el soporte de function calling y esquemas JSON permite integrarlo en agentes que consultan APIs internas, ejecutan búsquedas o encadenan varios pasos de razonamiento con verificación intermedia.
- Asistentes de código en pipelines de CI/CD: el modelo puede revisar diffs, generar parches y llamar a herramientas de build o test mediante tool calling, con la ventana larga cubriendo repositorios completos de tamaño medio.
- Procesamiento de documentos largos con imágenes: informes con gráficos, contratos escaneados o manuales técnicos pueden alimentarse como texto más imagen y resolverse en una sola pasada gracias al contexto extendido.
- Servicio de inferencia en clúster pequeño: el layout TensorFold está pensado para pares de DGX Spark con TP=2, lo que permite desplegar un MoE multimodal de este tamaño en hardware de escritorio de gama alta en lugar de en nodos de centro de datos.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia reproducible para medir calidad y velocidad frente a otras cuantizaciones del mismo modelo, con suite propia (MMLU, GSM8K, MGSM, HumanEval, IFEval, tool calls, JSON, contexto largo hasta 64k y visión).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la suite del recipe (`evidence/` y README del repositorio `BobClawblaw/qwen38-flashnext-int4mixed-2x-dgx-sparks`), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- Tamaño en disco: 182,5 GB de repositorio; unos 119 GB en 95 archivos según la model card (cuerpo y expertos ~71 GiB, tabla n-gram e4m3 51 GiB, torre de visión 0,84 GiB).
- VRAM/RAM: la tabla n-gram de 51 GiB queda fijada en memoria de host por el motor; el resto de pesos se reparte entre los dos nodos en TP=2. No se publica un desglose de VRAM por GPU en la información disponible.
- GPU recomendadas: pares de NVIDIA DGX Spark, que es la configuración de referencia del recipe. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de que quepa en una GPU de consumo; el tamaño total y el requisito de dos nodos DGX Spark apuntan a que no es viable en una sola RTX 4090.
- Opciones de despliegue: TensorFold con el parche del recipe (la versión estándar 0.6.6 no lee esta carpeta), lanzado con `python3 -m spark up` y `converted_repo`/`converted_revision` en `recipe.toml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card remite a las mediciones del recipe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-INT4-Mixed-TensorFold (este) | no disponible | 262.144 (1M con YaRN x4) | safetensors, layout TensorFold | qwen-community | Hugging Face, 42 descargas |
| Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound | no disponible | no disponible | safetensors, compressed-tensors | qwen-community | Hugging Face (modelo base) |
| Qwen3.8-Flash-Next (original, sin cuantizar) | no disponible | no disponible en la información | no disponible | Qwen Community License | no disponible en la información |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El layout TensorFold es propietario del motor: TensorFold 0.6.6 estándar no lee esta carpeta y hace falta el parche del recipe; sin él, el checkpoint es inutilizable.
- El recuento de parámetros del repositorio no está verificado y la model card no declara el tamaño del modelo; no debe inferirse VRAM a partir de él.
- La cuantización mixta introduce pérdida: las escalas de los expertos se redondean de fp16 a bf16 (1,7e-3 de rms relativo) y la tabla n-gram pasa de bf16 a e4m3 con solo 3 bits de mantisa por valor, lo que puede degradar el recall de entidades raras.
- Los expertos de la capa MTP se cuantizan a 4-bit afín con mínimos y máximos; solo se usan para borrador, pero pueden afectar a la tasa de aceptación de la decodificación especulativa.
- La licencia es la Qwen Community License, no una licencia open source estándar; conviene revisar sus términos para uso comercial antes de producción.
- El autor declara no estar afiliado a Alibaba, Qwen, Intel ni Minachist; el soporte y las garantías son limitados.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de idiomas distintos del inglés; el soporte multilingüe está declarado pero no cuantificado.
- El repositorio tiene 42 descargas y 0 likes, sin evidencia de adopción en producción.
- La conversión se verificó en una capa muestreada y con pruebas del conversor, pero no hay una evaluación de extremo a extremo de calidad frente al checkpoint original publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold
- Modelo base: https://huggingface.co/Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound
- Repositorio del recipe: https://github.com/BobClawblaw/qwen38-flashnext-int4mixed-2x-dgx-sparks
- Mirror del recipe: https://recipes.c21r.com/recipe/qwen38-flashnext-int4mixed-2x-dgx-sparks/
- Portal de recipes: https://recipes.c21r.com/
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Tarjeta social: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold/resolve/main/social-card.png
