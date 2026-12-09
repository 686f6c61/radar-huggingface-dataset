# bowang0911/V4-Nano-36B-A4B

## Resumen

V4-Nano-36B-A4B es un modelo de arquitectura publicado por el usuario bowang0911 en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo sin entrenar (random initialization): no contiene pesos preentrenados ni ha pasado por fases de ajuste fino, RLHF o DPO. Su propósito es servir como esqueleto de referencia para experimentar con una arquitectura MoE de tipo DeepSeek V4 a escala de 36B parámetros totales y aproximadamente 3B activos por token.

La arquitectura combina 36 capas transformer con atención grouped-query intercalada local/global y un bloque MoE con 80 expertos enrutados por capa, selección top-2 y un experto compartido. La ventana de contexto configurada es de 131.072 tokens (128K), con RoPE de base 1.000.000 y ventana de atención local de 4.096 tokens. El modelo está pensado como objetivo de diseño y entrenamiento, no como capacidad demostrada: la model card advierte explícitamente de que fijar el límite de contexto no implica que el modelo sepa recuperar información en documentos largos.

Su relevancia actual es la de un artefacto de investigación arquitectónica: permite validar configuraciones, kernels de atención y presupuestos de memoria de caché KV antes de invertir en un entrenamiento real. No es utilizable en producción tal como se distribuye, ya que sus salidas serán ruido aleatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE estilo DeepSeek V4, atención GQA local/global intercalada |
| Parametros totales | 36.051.250.176 |
| Parametros activos | 2.926.734.336 por token |
| Longitud de contexto | 131.072 tokens (objetivo de diseño y entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican pesos entrenados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con código custom (`trust_remote_code`), inicialización aleatoria |

Detalles adicionales de configuración: 36 capas, hidden size 3.072, vocabulario de 129.280 tokens, 24 cabezas de query y 6 de KV, dimensión de cabeza 128, 30 capas de atención local (ventana 4.096 tokens) y 6 globales (capas 6, 12, 18, 24, 30 y 36), 80 expertos enrutados por capa con tamaño intermedio 1.280, 1 experto compartido por capa, embeddings de entrada y salida no atados (untied).

## Arquitectura y entrenamiento

El bloque sigue un esquema pre-norm residual estándar: `h = x + GQA(RMSNorm(x))` seguido de `y = h + MoE(RMSNorm(h))`, con dos módulos RMSNorm de pesos independientes y una RMSNorm final antes de la proyección de vocabulario. No hay núcleo recurrente ni compartición de pesos entre capas. El patrón de atención es `(local × 5, global) × 6`, de modo que las capas locales atienden solo a los 4.096 tokens más recientes y las globales atienden a todos los tokens precedentes, ofreciendo un camino directo a posiciones lejanas dentro de la secuencia de 128K. GQA comparte cada cabeza KV entre cuatro cabezas de query en ambos tipos de capa.

El MoE conserva la implementación de DeepSeek V4: puntuaciones de enrutamiento `sqrtsoftplus` normalizadas, selección top-2, escala de salida enrutada de 1,5, límite de preactivación SwiGLU de 10 y un experto compartido aditivo sin compuerta multiplicadora. Las 36 capas usan enrutamiento aprendido; se han eliminado el Hash-MoE de las tres primeras capas y sus tablas de enrutamiento por token. No hay datos de entrenamiento: el modelo no ha sido preentrenado ni ajustado, y la model card indica que la estabilidad del entrenamiento no se ha medido. La pérdida auxiliar de balanceo heredada (coeficiente 0,001, con `output_router_logits=True`) está disponible para entrenamiento, pero el buffer `e_score_correction_bias` arranca a cero y ningún optimizador lo actualiza, por lo que no reproduce la receta completa de DeepSeek.

## Capacidades

- Generación de texto: no disponible en la práctica; al no tener pesos entrenados, la salida es aleatoria.
- Razonamiento, código, matemáticas, visión o audio: no disponibles; no se declara ninguna de estas capacidades.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; el vocabulario de 129.280 tokens es el de la arquitectura original.
- Capacidad especial de diseño: ventana de 128K con atención local/global y caché KV persistente reducida (unos 2,601 GiB en BF16 para batch 1, frente a 13,500 GiB si las 36 capas fueran globales).
- Compatibilidad de entrenamiento: soporte de padding-free packing reseteando `position_ids` en cada frontera de documento, RMSNorm en FP32 y caché desactivada durante entrenamiento.

## Casos de uso

- Validación de arquitectura MoE: usar el modelo como banco de pruebas para comprobar que una configuración de 36B totales y 3B activos compila, se instancia y se ejecuta en el hardware objetivo antes de lanzar un preentrenamiento costoso.
- Estimación de memoria de caché KV: medir el consumo real de la caché persistente a 128K con ventana local de 4.096 y compararlo con el cálculo teórico de 2,601 GiB para dimensionar clústeres de inferencia.
- Desarrollo de kernels de atención: verificar que un backend tipo FlashAttention recibe correctamente la ventana por capa y que las máscaras densas de eager/SDPA no se usan en prefill de 128K, donde el coste cuadrático de las seis capas globales es prohibitivo.
- Pruebas de pipelines de entrenamiento: ejercitar el flujo de `use_cache=False` con `output_router_logits=True`, la pérdida auxiliar de balanceo y el packing sin máscara, detectando incompatibilidades de backend antes de escalar.
- Investigación sobre enrutamiento MoE: experimentar con la selección top-2, la escala 1,5 y el experto compartido sin compuerta para estudiar el colapso de expertos y el balanceo en modelos de este tamaño.
- Docencia y reproducción de arquitecturas: material de referencia para explicar atención intercalada local/global, GQA y MoE con código custom en transformers, sin depender de pesos con licencias restrictivas.
- Benchmarking de latencia de prefill: comparar el coste `O(30 × longitud × ventana + 6 × longitud²)` con implementaciones alternativas de atención dispersa o comprimida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la calidad y la latencia no se han medido, y que la validación realizada en CPU no establece compatibilidad con kernels CUDA, throughput a 128K ni viabilidad de entrenamiento a tamaño completo.

## Requisitos de hardware

- VRAM para inferencia: no disponible con precisión, ya que no existen pesos entrenados ni cuantizaciones publicadas. Como referencia teórica, 36.051 millones de parámetros en BF16 ocuparían aproximadamente 67 GiB solo en pesos, sin contar activaciones ni caché KV.
- Caché KV a 128K: unos 2,601 GiB en BF16 para batch 1 con la configuración local/global; excluye pesos, activaciones, overhead del allocator y temporales de prefill.
- GPU recomendadas: no disponibles. Por el volumen de pesos en BF16, un despliegue real requeriría varias A100/H100 de 80 GB o cuantización agresiva; no se confirma ninguna configuración validada.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16. No se han publicado pesos GGUF ni cuantizaciones que permitan evaluar alternativas.
- Opciones de despliegue: transformers con `trust_remote_code=True`; para contexto largo se recomienda un backend que implemente la ventana local de forma eficiente, como una build compatible de FlashAttention. Eager/SDPA construyen máscaras locales densas y no deben asumirse eficientes en memoria para prefill de 128K.
- Latencia y throughput: no disponibles. La generación asistida está deshabilitada porque las cachés deslizantes no pueden revertirse una vez descartados tokens antiguos, y la compilación fullgraph también está deshabilitada a la espera de validación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| V4-Nano-36B-A4B | 36,05B / 2,93B | 131.072 | Apache 2.0 | Sin entrenar, solo arquitectura |
| DeepSeek-V3 | 671B / 37B | 128K | Licencia propia de DeepSeek | Pesos entrenados y benchmarks públicos |
| Qwen3-30B-A3B | 30,5B / 3,3B | 128K (extensible) | Apache 2.0 | Pesos entrenados y benchmarks públicos |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | Pesos entrenados y benchmarks públicos |

La comparación es estructural, no de rendimiento: los tres alternativas cuentan con pesos entrenados y evaluaciones publicadas, mientras que V4-Nano-36B-A4B no ofrece resultados de calidad ni de latencia. En parámetros activos, el modelo se sitúa en la liga de Qwen3-30B-A3B, pero con mayor número de capas (36 frente a 48 en Qwen3) y expertos más pequeños (tamaño intermedio 1.280 frente a configuraciones mayores).

## Limitaciones y advertencias

- Modelo sin entrenar: los pesos son de inicialización aleatoria; cualquier salida es ruido y no debe interpretarse como generación de lenguaje.
- 128K es un objetivo de diseño, no una capacidad demostrada: la relación local/global, la ventana y la base RoPE necesitan entrenamiento y evaluación de recuperación en contexto largo.
- Coste cuadrático en prefill: las seis capas globales mantienen atención cuadrática, por lo que el modelo no conserva la eficiencia de atención comprimida a un millón de tokens de V4.
- Compatibilidad de kernels no validada: la validación en CPU no garantiza funcionamiento en CUDA ni throughput a 128K.
- Riesgo de alucinación y sesgos: no evaluables al no existir entrenamiento; no hay datos sobre sesgos conocidos.
- Idiomas: no se declara ningún idioma soportado; el vocabulario proviene de la arquitectura original y no se ha adaptado.
- Restricciones de licencia: Apache 2.0 permite uso comercial del código y la configuración, pero el usuario debe asumir el coste y los riesgos de un entrenamiento propio; no se ofrece ninguna garantía sobre los resultados.
- Caveats de producción: generación asistida deshabilitada por las cachés deslizantes, compilación fullgraph deshabilitada, máscaras 2D explícitas pueden romper la detección de fronteras de documento en los backends fijados, y el buffer de corrección de enrutamiento no se actualiza automáticamente.
- No es una reproducción de la receta de entrenamiento de DeepSeek: el modelo solo replica la arquitectura y parte de la lógica de enrutamiento.

## Enlaces

- Hugging Face: https://huggingface.co/bowang0911/V4-Nano-36B-A4B
- Repositorio de DeepSeek V4 (referencia arquitectónica): no disponible en la información proporcionada
- Paper de DeepSeek V4: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
