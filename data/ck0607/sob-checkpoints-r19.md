# CK0607/sob-checkpoints-r19

## Resumen

`CK0607/sob-checkpoints-r19` es un repositorio de checkpoints experimentales derivados de Qwen3.5, publicado por el usuario CK0607 en Hugging Face. No se trata de un modelo único, sino de un contenedor de siete exportaciones independientes en formato safetensors, cada una en su propia carpeta, que deben seleccionarse como ruta de modelo tras la descarga. El repositorio ocupa 125,4 GB, lo que indica checkpoints de gran tamaño, presumiblemente en precisión completa o bf16.

La model card describe explícitamente estos pesos como "research checkpoints" y advierte de que no se ha evaluado su rendimiento ni su idoneidad para uso en producción. Los nombres de las carpetas sugieren variantes de entrenamiento con configuraciones distintas (modo "think", "compact", "indent2", "overfit", pasos 200/300 y versiones "merged"), pero no se documenta la metodología, los datos de entrenamiento ni los hiperparámetros.

Su relevancia es limitada fuera de un contexto de investigación: no hay licencia declarada, no se especifican idiomas ni pipeline, y el autor no publica benchmarks. Es útil únicamente como material de estudio para quien quiera inspeccionar variantes de ajuste sobre una base Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5 (transformer); detalles no disponibles |
| Parametros totales | No disponible (los nombres de carpeta sugieren ~8,95B, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un `model.safetensors` por carpeta) |

## Arquitectura y entrenamiento

La model card indica que los checkpoints derivan de Qwen3.5, pero no aporta detalles sobre la arquitectura interna (número de capas, cabezas de atención, uso de MoE o atención lineal). Los nombres de las carpetas apuntan a variantes de ajuste con configuraciones diferenciadas: `S4-R19-8p95b-off-compact-step200-merged`, `S4-R19-8p95b-off-indent2-step300-merged`, `S4-R19-8p95b-off-indent2`, `S4-R19-8p95b-overfit-e5`, `S4-R19-8p95b-overfit`, `S4-R19-8p95b-think-compact-step300-merged` y `S4-R19-8p95b-think-compact`. El sufijo "8p95b" sugiere un tamaño de aproximadamente 8,95 mil millones de parámetros, y "think" apunta a variantes con modo de razonamiento (etiquetas think), aunque nada de esto está confirmado en la documentación.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o supervisión fina. Tampoco se describe ninguna innovación técnica concreta. El repositorio incluye un archivo `SHA256SUMS` con los digests de cada `model.safetensors` para verificación de integridad.

## Capacidades

- Generación de texto y razonamiento: presumiblemente heredadas de Qwen3.5, aunque no verificadas en esta publicación.
- Modo de razonamiento: algunas variantes ("think") podrían emplear etiquetas think, sin documentación que lo confirme.
- Código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación de ajuste fino: comparar las siete variantes (compact, indent2, overfit, think) para estudiar cómo distintas configuraciones de entrenamiento afectan al comportamiento del modelo base Qwen3.5.
- Reproducibilidad experimental: el archivo `SHA256SUMS` permite verificar la integridad de cada checkpoint al replicar experimentos.
- Análisis de sobreajuste: las variantes `overfit` y `overfit-e5` pueden servir para estudiar fenómenos de sobreajuste en ajustes de modelos de ~9B.
- Evaluación de modos de razonamiento: las variantes `think-compact` permiten comparar respuestas con y sin modo de razonamiento frente a las variantes `off`.
- Estudio de checkpoints intermedios: las variantes `step200` y `step300` permiten analizar la evolución del modelo durante el entrenamiento.
- Docencia y formación: como ejemplo práctico de estructura de repositorio con múltiples exportaciones y verificación por hash en Hugging Face.

Ninguno de estos casos debe entenderse como uso en producción, dado que el autor no ha evaluado los checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con un tamaño de repo de 125,4 GB repartido en siete checkpoints, cada uno ocuparía aproximadamente entre 15 y 20 GB en precisión completa o bf16, lo que exigiría GPUs con al menos 24 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: no disponible. Por el tamaño estimado, serían necesarias GPUs como A100 40/80 GB, H100 o, en el límite, RTX 4090 (24 GB) con cuantización.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 solo con cuantización a 8 o 4 bits.
- Opciones de despliegue: no documentadas. Al ser safetensors, serían aplicables vLLM, TGI o llama.cpp tras conversión a GGUF, pero no hay instrucciones del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CK0607/sob-checkpoints-r19 | ~8,95B (según nombre, sin confirmar) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3.5 base (familia) | Variable según variante | No disponible en esta ficha | Según Qwen | Hugging Face |
| Qwen3 8B | ~8B | 32K-128K según variante | Apache 2.0 (según variante) | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa: el modelo no declara licencia, idiomas ni benchmarks, y no hay información verificable sobre su rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los propios autores advierten de que son checkpoints de investigación sin evaluación de rendimiento ni idoneidad para producción.
- No se declara licencia, lo que impide determinar si su uso comercial está permitido.
- No se especifican idiomas soportados ni longitud de contexto.
- No hay benchmarks publicados, por lo que no se puede estimar calidad ni fiabilidad.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por la comunidad.
- El tamaño de 125,4 GB y la presencia de múltiples variantes dificultan el despliegue y aumentan el riesgo de seleccionar un checkpoint inadecuado.
- Riesgo de alucinación y sesgos: no evaluados; al derivar de Qwen3.5, heredaría los sesgos del modelo base, pero no hay documentación al respecto.
- Las variantes etiquetadas como `overfit` podrían presentar degradación en generalización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CK0607/sob-checkpoints-r19
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
