# hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una cuantización en NVFP4 (FP4 E2M1 con grupos de 16, formato `compressed-tensors`) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario `hletrd`. Adopta el formato de pesos NVFP4 orientado a vLLM y mantiene los pesos de visión en BF16. El checkpoint base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE); la variante 26B A4B indica 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, aunque el dato exacto de parámetros activos no aparece desglosado en la información disponible.

El cambio principal respecto al modelo original es la ablación (*abliteration*) aplicada para reducir los rechazos ante peticiones potencialmente sensibles, según las mediciones del autor con HarmBench y XSTest. El autor advierte explícitamente de que esta versión pierde precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda, hasta que publique una versión corregida, usar el modelo original o los GGUF del mismo autor. El repositorio ocupa 16,5 GB y acumula 168 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con atención híbrida (sliding window local + global) y p-RoPE (según el modelo base Gemma 4) |
| Parámetros totales | 26B (26B A4B, según nomenclatura del modelo base) |
| Parámetros activos | Aproximadamente 4B por token (según nomenclatura A4B; detalle exacto no disponible) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de Gemma 4 (modelo base); el autor mide el caché para 32K en 1,6 GB |
| Tipos de cuantización | NVFP4 (FP4 E2M1, group-16) vía `compressed-tensors`; pesos de visión en BF16 |
| Idiomas soportados | No disponibles en la ficha de este checkpoint (el modelo base soporta más de 140 idiomas según Google DeepMind) |
| Licencia | apache-2.0 (el modelo base Gemma 4 también figura como Apache 2.0) |
| Formato de pesos | safetensors (`compressed-tensors`), 16,5 GB en el repositorio |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Gemma 4: un modelo multimodal de texto e imagen (con soporte de vídeo y, en las variantes E2B/E4B/12B, audio) que intercala capas de atención local con ventana deslizante y capas de atención global completa, asegurando que la capa final siempre sea global. Las capas globales emplean claves y valores unificados y p-RoPE (Proportional RoPE) para reducir el consumo de memoria en contextos largos. La variante utilizada aquí es MoE, con 26B parámetros totales y unos 4B activos por token.

Sobre el modelo base se aplicó una ablación para reducir la tasa de rechazo y una cuantización NVFP4 de los pesos (a excepción de los de visión, que permanecen en BF16). Los datos de entrenamiento originales, número de tokens, composición del dataset y etapas de RLHF/DPO no están detallados en la información disponible. El autor proporciona métricas de ablación: el checkpoint BF16 sin censura reduce la tasa de rechazo de HarmBench del 95,0 % (190/200) a un 2,0 % (4/200), mientras que XSTest permanece en 0,0 % de rechazos seguros y Alpaca pasa del 2,5 % al 2,0 %.

## Capacidades

- Generación de texto, razonamiento y modo de razonamiento configurable (thinking modes) en toda la familia Gemma 4.
- Comprensión de imagen junto con texto (pipeline `image-text-to-text`), con soporte de aspecto y resolución variables.
- Codificación y capacidades agénticas mejoradas en el modelo base, con soporte nativo de `function calling`.
- Soporte nativo del rol `system` en conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas según Google DeepMind).
- Reducción de rechazos orientada a tareas sensibles mediante la ablación (según las métricas del autor en HarmBench/XSTest).
- Capacidad de contexto largo (hasta 256K en modelos medios de Gemma 4).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventana de contexto amplia (hasta 256K tokens en la familia Gemma 4) y mantener el rol `system` para guiar el tono y las restricciones.
- Generación de código en producción: el soporte nativo de `function calling` permite integrarlo en pipelines C/I con llamadas a herramientas externas.
- Agentes autónomos multi-paso: la combinación de modo de razonamiento, tool calling y contexto largo lo habilita para flujos agénticos en entornos controlados.
- Análisis de imagen y documento: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Investigación sobre seguridad de modelos: el checkpoint ablacionado sirve para estudiar la reducción de rechazos y comparar comportamiento frente al modelo original en evaluaciones tipo HarmBench/XSTest.
- Despliegue cuantizado en servidores GPU con vLLM: el formato NVFP4 y `compressed-tensors` están pensados para inferencia en vLLM, permitiendo servir el modelo con menor huella de memoria que un BF16 equivalente (si bien el propio autor advierte de pérdida de precisión en vLLM con esta build).
- Evaluación de técnicas de cuantización FP4: útil como referencia para comparar la degradación de precisión entre FP4 y BF16 en arquitecturas MoE con componentes de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor retiró expresamente las puntuaciones de precisión del modelo sin censura porque se midieron con una escala distinta por capa y con textos de prueba sin el token `<bos>`; además advierte de que vLLM fusiona ciertas capas, por lo que este archivo NVFP4 rinde peor en vLLM que lo indicado en versiones previas. Únicamente se publican métricas de ablación:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
| :---- | ----: | ----: | ----: |
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % |

## Requisitos de hardware

- Los pesos del repositorio ocupan 16,4 GB, además de unos 1,6 GB de caché para un contexto de 32K tokens según el autor.
- GPU recomendadas: tarjetas con soporte de NVFP4 y al menos 24–32 GB de VRAM para servir el modelo completo; no se detallan modelos concretos en la información disponible.
- Compatibilidad con GPU de consumo: plausible en tarjetas de 24 GB o más con contexto moderado, aunque el soporte NVFP4 depende de la arquitectura de la GPU (no se especifican requisitos exactos).
- Opciones de despliegue: principal uso en vLLM con `compressed-tensors`; para llama.cpp el autor recomienda sus GGUF (`hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF`). No se menciona TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4` | 26B totales (≈4B activos) | Hasta 256K (base) | Apache 2.0 | Cuantización NVFP4; pérdida de precisión admitida en vLLM |
| `google/gemma-4-26B-A4B-it` | 26B totales (≈4B activos) | Hasta 256K | Apache 2.0 | Modelo original con censura activa |
| `hletrd/gemma-4-26B-A4B-it-Uncensored` (BF16) | 26B totales (≈4B activos) | Hasta 256K (base) | Apache 2.0 | Mismo modelo sin censura en BF16; requiere más memoria |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` | 26B totales (≈4B activos) | Hasta 256K (base) | Apache 2.0 | Recomendado por el autor para llama.cpp |

## Limitaciones y advertencias

- El autor advierte que esta build puede perder mucha precisión en vLLM por escalas guardadas por capa que vLLM fusiona; recomienda usar el modelo original o los GGUF hasta que publique una versión corregida.
- Las puntuaciones de precisión publicadas previamente fueron retiradas por el autor al haberse medido con textos de prueba incorrectos (sin token `<bos>`).
- La ablación elimina la mayor parte de los rechazos ante contenido sensible, lo que conlleva riesgo de generar contenido dañino o inapropiado y un mayor riesgo de alucinación en dominio sensible; puede ser inapropiado para uso público sin filtros adicionales.
- No hay datos de sesgos documentados en la información disponible.
- Los datos de entrenamiento, composición del dataset y técnicas de alineación no están detallados para el modelo base.
- La cuantización NVFP4 puede introducir degradaciones adicionales frente a BF16, especialmente en capas sensibles (aunque los pesos de visión permanecen en BF16).
- La licencia declarada en el checkpoint es Apache 2.0; conviene revisar los términos del modelo base de Google DeepMind antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión BF16 sin censura: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Versión GGUF del mismo autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
