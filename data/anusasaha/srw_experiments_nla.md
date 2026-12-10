# anusasaha/SRW_experiments_NLA

## Resumen

`anusasaha/SRW_experiments_NLA` es un repositorio de experimentos de investigación publicado en Hugging Face, no un modelo generativo listo para uso en producción. Contiene el código, los datos y los resultados de 45 experimentos de interpretabilidad (Natural Language Autoencoders, NLA) ejecutados sobre dos modelos base: Qwen2.5-7B y Gemma-3-12B. El repositorio incluye pipelines completos de forward passes, generación, reconstrucción, scoring, tablas y gráficos.

El objetivo del proyecto es estudiar cómo representan internamente estos modelos la información multilingüe, empleando SAEs (sparse autoencoders) de Gemma Scope 2, transcoders y técnicas de atribución de circuitos mediante `circuit-tracer`. El repositorio ocupa 21,1 GB e incluye pesos de tres checkpoints de 7B y tres de 12B, además de los SAEs y transcoders asociados.

Por su naturaleza, no se trata de un modelo para desplegar en aplicaciones, sino de un artefacto de investigación reproducible. No dispone de pipeline declarado, licencia especificada ni idiomas documentados en los metadatos de Hugging Face, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de experimentos sobre Qwen2.5-7B y Gemma-3-12B) |
| Parametros totales | No disponible como modelo propio; los modelos subyacentes son de 7B y 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; los experimentos cubren múltiples idiomas (10 idiomas de foco y 7 idiomas en los grafos de atribución) |
| Licencia | No disponible |
| Formato de pesos | safetensors (SAEs y transcoders de Gemma Scope 2); JSONL para datos de experimentos |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. Ejecuta experimentos sobre dos modelos transformer: Qwen2.5-7B y Gemma-3-12B-IT. El pipeline reproduce un esquema de autoencoder en lenguaje natural: se toma la activación como salida de una capa del decodificador, un "verbalizer" genera explicaciones en lenguaje natural de esa activación en lotes grandes, y un "reconstructor" regenera la activación a partir de la explicación, que luego se puntúa.

Los experimentos emplean SAEs JumpReLU de `google/gemma-scope-2-12b-it` (carpeta `resid_post_all`, todas las capas, ancho 16k, L0 pequeño, hook `model.layers.{layer}.output`) y transcoders por capa para grafos de atribución mediante `circuit-tracer` (configuración `mwhanna/gemma-scope-2-12b-it/transcoder_all/width_16k_l0_small`, 48 capas). Se incluyen también experimentos de probes, LDA, LEACE, tuned-lens y análisis de fragmentación multilingüe. El entrenamiento de los modelos base no se documenta en la información disponible.

## Capacidades

- Reproducción end-to-end de 45 experimentos de interpretabilidad sobre dos modelos.
- Generación de explicaciones en lenguaje natural de activaciones internas (verbalizer).
- Reconstrucción de activaciones a partir de explicaciones y scoring automático.
- Análisis con SAEs de Gemma Scope 2 (JumpReLU, ancho 16k) en todas las capas.
- Grafos de atribución de circuitos con `circuit-tracer` y transcoders por capa.
- Experimentos de probes lineales, LDA y eliminación de conceptos con LEACE.
- Entrenamiento de tuned-lens para análisis por capas.
- Análisis multilingüe con 10 idiomas de foco y 7 idiomas en los grafos de atribución.
- Ejecución paralela de ambos modelos en una A100 de 80 GB con reparto de memoria configurable.
- Reanudación de ejecuciones con marcadores de estado y registro de errores.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el repositorio permite reproducir experimentos de codificación de activaciones en lenguaje natural sobre Qwen2.5-7B y Gemma-3-12B, con pipelines listos para ejecutar y resultados comparables entre modelos.
- Estudio de representaciones multilingües: los experimentos de fragmentación y los barridos sobre 10 idiomas permiten analizar si las representaciones internas son compartidas entre lenguas o específicas de cada una.
- Análisis de circuitos con SAEs y transcoders: los grafos de atribución de E34 permiten identificar qué features contribuyen a una predicción concreta en Gemma-3-12B-IT.
- Validación de metodologías NLA: investigadores que desarrollen autoencoders en lenguaje natural pueden usar este repositorio como referencia reproducible con métricas de reconstrucción y scoring.
- Docencia y formación: el conjunto de 45 experimentos con scripts de ejecución, reanudación y comparación cruzada sirve como material práctico para cursos de interpretabilidad.
- Reproducción de resultados: la estructura de datos en JSONL, los marcadores de estado y los scripts de comparación permiten verificar resultados de forma incremental sin reejecutar todo el pipeline.
- Benchmarking de herramientas de interpretabilidad: permite evaluar el comportamiento de `circuit-tracer`, Gemma Scope 2 y tuned-lens en un entorno controlado con dos modelos de distinto tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: una A100 de 80 GB permite ejecutar ambos modelos en paralelo (un proceso por modelo), con reparto de memoria por defecto de 0,40 para Qwen y 0,57 para Gemma.
- El experimento E34 (grafos de atribución) requiere ejecutarse solo en la GPU, ya que el modelo más 48 transcoders ocupan la mayor parte de la tarjeta.
- Disco: aproximadamente 160 GB para pesos de modelos (tres checkpoints de 7B y tres de 12B, más SAEs y transcoders de Gemma Scope 2) y unos 40 GB para salidas.
- No se documenta si cabe en GPU de consumo; por el tamaño de los checkpoints y los transcoders, es previsible que no quepa en tarjetas de 24 GB para el pipeline completo.
- Despliegue: el repositorio usa un entorno Python con `transformers` fijado en 4.57.1 y `circuit-tracer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Los tamaños de lote son configurables mediante variables de entorno (`BATCH_BASE`, `BATCH_AV`, `BATCH_AR`, `BATCH_GRAD`, `BATCH_PATCH`) y se reducen automáticamente a la mitad ante errores de memoria.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo comparable a otros modelos de la misma categoría, sino un conjunto de experimentos de interpretabilidad sobre Qwen2.5-7B y Gemma-3-12B.

## Limitaciones y advertencias

- No es un modelo para uso en producción: es un repositorio de experimentos de investigación sin pipeline declarado ni licencia especificada.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial de los pesos, SAEs, transcoders ni datos incluidos.
- El acceso a Gemma 3 requiere aceptar su licencia en Hugging Face (`huggingface-cli login`).
- El repositorio depende de versiones concretas de librerías (`transformers` 4.57.1) y de recursos externos (Gemma Scope 2, transcoders de `mwhanna`), lo que puede romper la reproducibilidad si esos recursos cambian.
- Si no se encuentran los SAEs, algunos experimentos (E10, partes de E18 y E41, y la parte de features de entrada de E34) se omiten con un registro, reduciendo la cobertura del análisis.
- Los resultados dependen de los tamaños de muestra configurables; muestras pequeñas (por ejemplo, 100 tokens por idioma en los barridos) pueden no ser representativas.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas específicas del proyecto.
- El uso de los modelos base subyacentes está sujeto a sus propias licencias y condiciones, no documentadas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anusasaha/SRW_experiments_NLA
- SAEs de Gemma Scope 2: https://huggingface.co/google/gemma-scope-2-12b-it
- Transcoder para circuit-tracer: https://huggingface.co/mwhanna/gemma-scope-2-12b-it
- Modelo base Qwen2.5-7B: no disponible en la información proporcionada
- Modelo base Gemma-3-12B-IT: no disponible en la información proporcionada
