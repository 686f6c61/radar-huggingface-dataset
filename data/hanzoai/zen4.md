# hanzoai/zen4

## Resumen

Zen 4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso de cuarta generación, con 80.000 millones de parámetros totales y 3.000 millones activos por token, publicado por Hanzo AI, Inc. en colaboración con la Zoo Labs Foundation. Esta ficha concreta corresponde a la variante `hanzoai/zen4`, una distribución «Hanzo AI Edition» derivada mediante ajuste fino del modelo maestro canónico `zenlm/zen4`, empaquetada específicamente para Apple Silicon con la librería MLX en cuantización mixta de 4 y 8 bits.

El modelo resuelve el problema de desplegar un MoE de gran escala en hardware de consumo: al mantener solo 3.000 millones de parámetros activos por token y aplicar cuantización affine de 4 bits (con `group_size=64`), el peso total se reduce a 45,23 GB repartidos en 9 fragmentos `.safetensors`, lo que permite su ejecución en equipos con memoria unificada de Apple. Su ventana de contexto de hasta 262.144 tokens lo sitúa en la categoría de modelos de contexto largo orientados a cargas agénticas y conversacionales multi-turno.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo paquete: arquitectura híbrida MoE, licencia Apache 2.0 permisiva para uso comercial y un formato de pesos optimizado para MLX, lo que facilita la integración en flujos de trabajo locales en macOS sin depender de infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 4 Hybrid Sparse MoE Transformer |
| Parametros totales | 80B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit por defecto (`group_size=64`), 8-bit en modulos seleccionados (AFQ mixta) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 fragmentos, 45,23 GB) |
| Capas / tamano oculto | 48 capas / 2.048 de dimension oculta |
| Libreria | MLX |
| Modelo base | zenlm/zen4 (relacion: finetune) |

## Arquitectura y entrenamiento

Zen 4 emplea un transformer híbrido con mezcla dispersa de expertos (sparse MoE): de los 80.000 millones de parámetros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia sin renunciar a la capacidad representacional de un modelo de mayor escala. La pila consta de 48 capas con una dimensión oculta de 2.048, una combinación que sugiere un diseño de capas relativamente estrechas y profundas, coherente con la etiqueta `hybrid-moe` que acompaña al modelo.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La ficha del autor se limita a describir la arquitectura, el recuento de parámetros, la ventana de contexto y el esquema de cuantización MLX, por lo que cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento de contexto largo: ventana de hasta 262.144 tokens, adecuada para documentos extensos y sesiones agénticas prolongadas.
- Capacidad multilingüe declarada: inglés, chino y «multilingual» como categoría genérica.
- Ajuste fino derivado del modelo base `zenlm/zen4`, lo que implica que hereda las capacidades del maestro canónico (no detalladas en la información disponible).
- Ejecución local en Apple Silicon mediante MLX (`mlx-lm`) y a través de `hanzo-engine`.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- **Asistente conversacional local en macOS**: con `mlx-lm` o `hanzo-engine`, el modelo puede atender conversaciones multi-turno en equipos Apple Silicon con memoria unificada suficiente para los 45,23 GB de pesos cuantizados, sin conexión a la nube.
- **Procesamiento de documentos extensos**: la ventana de 262.144 tokens permite resumir, extraer información y responder preguntas sobre contratos, informes técnicos o bases de código de gran tamaño en una sola pasada.
- **Análisis de código en repositorios medianos**: la combinación de contexto largo y arquitectura MoE dispersa (3B activos) reduce el coste por token frente a un transformer denso equivalente, lo que resulta útil para revisión de código y generación de documentación.
- **Atención al cliente automatizada en inglés y chino**: el soporte multilingüe declarado permite gestionar conversaciones en ambos idiomas con historial extenso, manteniendo la coherencia a lo largo de sesiones largas.
- **Prototipado de agentes en entorno de desarrollo local**: al ejecutarse con MLX en un portátil o Mac Studio, permite iterar sobre flujos agénticos sin incurrir en costes de API durante la fase de desarrollo.
- **Despliegue en infraestructura propia con licencia permisiva**: la licencia Apache 2.0 permite integrar el modelo en productos comerciales, siempre que se respeten las obligaciones de atribución y aviso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: el peso del repositorio es de 45,23 GB en cuantización mixta 4-bit/8-bit. Para inferencia en Apple Silicon se recomienda al menos 64 GB de memoria unificada para dejar margen a la caché KV con contexto largo; con contextos muy extensos (hasta 262.144 tokens) el requisito real crece de forma significativa.
- **GPU recomendadas**: el modelo está empaquetado para MLX, por lo que está orientado a Apple Silicon (series M2/M3/M4 en configuraciones de memoria unificada alta, como Mac Studio o Mac Pro). No se documenta su uso en GPU NVIDIA.
- **Cabida en GPU de consumo**: en su formato MLX no está diseñado para tarjetas gráficas convencionales. En una GPU de consumo con menos de 48 GB de VRAM no cabría sin una cuantización más agresiva, no disponible en este repositorio.
- **Opciones de despliegue**: `mlx-lm` (inferencia local) y `hanzo-engine` (`hanzo-engine serve --model hanzoai/zen4`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles. La model card no publica métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen4 | 80B | 3B (MoE) | 262.144 | Apache 2.0 | Hugging Face (MLX, 4-bit) |
| zenlm/zen4 (base canonico) | 80B | 3B (MoE) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar esta variante con su modelo base canónico `zenlm/zen4`. No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros que permitan una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos, pero el modelo solo declara soporte de inglés, chino y «multilingüe» genérico, sin cobertura verificada de otras lenguas.
- **Riesgo de alucinación**: estándar en modelos generativos; la ventana de contexto larga no elimina este riesgo y puede amplificarlo si se introducen documentos extensos con información contradictoria.
- **Limitaciones de idioma**: no se documenta rendimiento específico en castellano. El uso en español es posible a priori, pero no está verificado por el autor.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero exige mantener los avisos de atribución y el archivo NOTICE. Conviene revisar el NOTICE para las atribuciones de terceros.
- **Formato específico**: los pesos están en MLX con cuantización mixta de 4-bit/8-bit. Su conversión a otros formatos (GGUF, safetensors sin cuantizar) no está documentada y podría no ser trivial.
- **Madurez del producto**: el repositorio registra 0 descargas y 0 «likes» en el momento de crear la ficha, y el alcance del recuento de parámetros no está verificado, según la propia información de Hugging Face. Conviene validar en producción antes de adoptarlo.
- **Sin benchmarks**: la ausencia de resultados publicados impide estimar con rigor la calidad real frente a alternativas de la misma categoría.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hanzoai/zen4
- Modelo base canónico: https://huggingface.co/zenlm/zen4
- Licencia (Apache 2.0): https://huggingface.co/zenlm/zen4/raw/main/LICENSE
- Avisos de terceros (NOTICE): https://huggingface.co/zenlm/zen4/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
