# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G es una conversión a formato MLX de un modelo de la familia Nemotron-Labs Cascade, publicada por el usuario nabshah en Hugging Face. Por la nomenclatura del repositorio, se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (A3B), cuantizado a un tamaño de pesos de unos 10,5 GB para su uso en Apple Silicon mediante MLX.

La model card publicada es mínima: solo incluye la declaración de licencia openmdw-1.1, sin descripción de arquitectura, datos de entrenamiento, capacidades ni benchmarks. Esto limita considerablemente la evaluación rigurosa del modelo y obliga a marcar como "no disponible" la mayor parte de las especificaciones técnicas.

Su relevancia actual es acotada pero concreta: ofrece una variante MLX de un MoE de 30B con activación de 3B, lo que permite ejecutar un modelo de esa escala en memoria unificada de equipos Apple con 16-24 GB de RAM, un nicho donde las opciones MoE cuantizadas en MLX son escasas. La licencia openmdw-1.1 (Open Model Development Weight) permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida por la nomenclatura "30B-A3B"); detalles no disponibles |
| Parametros totales | 30B (inferido del nombre del repositorio) |
| Parametros activos | 3B (inferido del sufijo "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX, pesos de ~10,5 GB (nivel de bits exacto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX (safetensors en formato MLX) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La nomenclatura del repositorio ("Cascade-3-30B-A3B") sugiere un transformer con capas de mezcla de expertos (MoE) de 30B parámetros totales y 3B activos por token, pero no se dispone de detalles sobre número de capas, número de expertos, mecanismo de enrutamiento, atención (completa, lineal o híbrida) ni tamaño de la ventana de contexto.

Tampoco hay información sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO, RLVR) ni innovaciones técnicas. El repositorio es una conversión de pesos a MLX realizada por un tercero (nabshah), no la publicación original del modelo, por lo que los detalles de entrenamiento deberían consultarse en el repositorio de origen de Nemotron-Labs Cascade, que no aparece enlazado en la información disponible.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de esta familia, aunque no documentada en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento (etiquetas think): no disponible.
- Visión o audio: no disponible; el repositorio no indica modalidad multimodal.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de ~10,5 GB permiten cargar el modelo en Macs con memoria unificada de 16 GB o superior, útil para prototipado offline sin GPU dedicada.
- Experimentación con arquitecturas MoE: al activar solo ~3B parámetros por token, el modelo sirve para estudiar el comportamiento de MoE de 30B en hardware de consumo y comparar latencia frente a modelos densos de tamaño similar.
- Desarrollo de aplicaciones de escritorio en macOS: integrable mediante la librería MLX o mlx-lm en apps nativas que requieran generación de texto local con baja dependencia de la nube.
- Evaluación comparativa de cuantizaciones: el peso de 10,5 GB para un modelo de 30B equivale a ~2,8 bits por parámetro, por lo que es un caso de estudio útil para medir la degradación de calidad frente a cuantizaciones de 4 y 8 bits.
- Pruebas de fine-tuning ligero en local: con LoRA sobre MLX, un MoE de 3B activos es viable en equipos de consumo para adaptación a dominios concretos.
- Servicio de generación de texto en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es adecuado para prototipos donde los datos no pueden salir del dispositivo, siempre que se valide antes la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~10,5 GB solo de pesos; con overhead de KV cache y runtime, se recomienda un mínimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 con 16 GB o más de memoria unificada). En GPU NVIDIA no es el formato nativo; requeriría conversión a otro formato.
- Cabe en GPU de consumo: sí, en Macs con 16 GB o más; en GPUs NVIDIA de consumo solo tras reconvertir los pesos (no incluido en el repositorio).
- Opciones de despliegue: MLX / mlx-lm en macOS; para otros entornos sería necesaria una conversión a GGUF (llama.cpp) o safetensors estándar (vLLM, TGI), no disponible en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G | 30B totales / 3B activos (inferido) | no disponible | openmdw-1.1 | MLX | Hugging Face (0 descargas) |
| Qwen3-30B-A3B | 30B totales / 3B activos | 32K-128K (segun variante) | Apache 2.0 | safetensors, GGUF, MLX | Ampliamente disponible |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |
| DeepSeek-V2-Lite | 16B totales / 2,4B activos | 32K | MIT (pesos) | safetensors, GGUF | Ampliamente disponible |

La comparativa es aproximada: al no haber datos de benchmarks ni de contexto para el modelo de Nemotron-Labs Cascade, solo se puede comparar por escala y formato. Su ventaja diferencial es el formato MLX ya preparado; su desventaja, la ausencia de documentación y de métricas publicadas.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre entrenamiento, datos, sesgos ni evaluación, lo que impide valorar su fiabilidad en producción.
- Repositorio de terceros: publicado por nabshah, no por el equipo de Nemotron-Labs; conviene verificar la integridad de los pesos frente al modelo original.
- Cuantización agresiva: ~10,5 GB para 30B parámetros implica ~2,8 bits por parámetro, con riesgo de degradación de calidad frente al modelo en precisión completa.
- Sin datos de contexto: se desconoce la ventana máxima soportada, lo que limita el diseño de aplicaciones con prompts largos.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluación de seguridad, debe tratarse como modelo experimental.
- Licencia openmdw-1.1: permite uso comercial, pero conviene revisar sus condiciones de atribución y redistribución antes de integrarlo en productos.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria que sirva como señal de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G
- Licencia OpenMDW-1.1: https://openmodel.dev/license (referencia general de la licencia; no enlazada en la model card)
- Documentación de MLX: https://ml-explore.github.io/mlx/ (referencia del runtime; no enlazada en la model card)
- Repositorio original de Nemotron-Labs Cascade: no disponible en la información proporcionada.
