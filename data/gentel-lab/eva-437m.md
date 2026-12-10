# GENTEL-Lab/EVA-437M

## Resumen

EVA-437M es un modelo fundacional generativo de tipo denso, con arquitectura transformer decoder-only, desarrollado por GENTEL-Lab para el diseno y la generacion de secuencias de ARN. Con 470.279.712 parametros reales (etiquetado como 437M en la model card) y una ventana de contexto de 8.192 tokens, se entrena sobre OpenRNA-v1-114M, un corpus de 114 millones de secuencias de ARN de longitud completa. El modelo soporta simultaneamente objetivos de modelado de lenguaje causal (CLM) y generalizado (GLM), lo que le permite tanto la generacion autoregresiva como la reconstruccion de fragmentos enmascarados.

El modelo es relevante porque traslada el paradigma de los grandes modelos de lenguaje al dominio de la biologia computacional: en lugar de generar texto, genera y evalua secuencias de ARN con plausibilidad biologica, lo que habilita tareas de diseno de secuencias, prediccion de funcion y optimizacion de candidatos terapeuticos. Su publicacion en *Nature Machine Intelligence* (2026) y la disponibilidad de pesos en safetensors con licencia Apache-2.0 lo convierten en una referencia reproducible para investigacion en ARN.

La ficha se basa exclusivamente en la informacion proporcionada por la model card y los metadatos de Hugging Face; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 470.279.712 (etiquetado 437M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (etiqueta de idioma; el dominio real es secuencias de ARN) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, convertido sin perdida desde el archivo fijado `EVA_437M`) |

## Arquitectura y entrenamiento

EVA-437M es un transformer decoder-only denso de 437M parametros (470,3M reales en safetensors) con una ventana de contexto de 8.192 tokens. La innovacion principal es el entrenamiento conjunto con dos objetivos: modelado de lenguaje causal (CLM), que predice el siguiente token de la secuencia de ARN, y modelado de lenguaje generalizado (GLM), que reconstruye fragmentos enmascarados. Esta combinacion permite al modelo servir tanto para generacion autoregresiva de secuencias nuevas como para tareas de relleno y evaluacion de secuencias parciales.

El corpus de entrenamiento es OpenRNA-v1-114M, compuesto por 114 millones de secuencias de ARN de longitud completa. La model card no detalla el numero total de tokens procesados, la composicion por tipo de ARN (mensajero, no codificante, ribosomal, etc.) ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como atencion lineal o decodificacion especulativa. Los pesos publicados en safetensors se convirtieron sin perdida desde el archivo fijado para reproduccion del paper.

## Capacidades

- Generacion de secuencias de ARN mediante decodificacion autoregresiva (objetivo CLM).
- Reconstruccion y evaluacion de secuencias parciales o enmascaradas (objetivo GLM).
- Modelado de lenguaje sobre alfabeto de nucleotidos, con contexto de hasta 8.192 tokens.
- Diseno de secuencias: generacion de candidatos con plausibilidad biologica segun la distribucion aprendida del corpus OpenRNA-v1-114M.
- Herramientas de CLI para inferencia y evolucion de secuencias: `eva-predict`, `eva-generate` y `eva-evolve`.
- Integracion como servidor web sin codigo en Tamarind Bio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica al dominio; la etiqueta de idioma es `en` y el modelo opera sobre secuencias de ARN.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Diseno de ARN mensajero terapeutico: el modelo genera variantes de secuencia condicionadas por contexto y permite filtrar candidatos por plausibilidad biologica antes de la sintesis en laboratorio, reduciendo el espacio de busqueda experimental.
- Optimizacion de secuencias codificantes: usando `eva-evolve`, se pueden proponer mutaciones que mantengan la distribucion aprendida del corpus, util para mejorar la expresion o la estabilidad de un transgen.
- Prediccion y evaluacion de secuencias: `eva-predict` asigna verosimilitud a secuencias de ARN, lo que sirve como filtro en pipelines de cribado para descartar disenos improbables.
- Relleno de regiones enmascaradas (objetivo GLM): util para completar fragmentos desconocidos o para tareas de imputacion en anotaciones parciales de ARN.
- Investigacion en genomica funcional: el contexto de 8.192 tokens permite modelar transcritos completos y capturar dependencias de largo alcance entre regiones de una misma secuencia.
- Reproduccion de resultados cientificos: el archivo fijado y los pesos en safetensors permiten reproducir los experimentos del paper de *Nature Machine Intelligence* en entornos de investigacion.
- Prototipado rapido sin infraestructura: el servidor web de Tamarind Bio y el notebook de Colab permiten ejecutar el modelo sin configurar GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,9 GB solo para pesos (470M parametros x 4 bytes), mas memoria para activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,95 GB para pesos, mas overhead de inferencia.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5 GB para pesos; en 4 bits, aproximadamente 0,25 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por capacidad de memoria; para el corpus completo y entrenamiento se requeririan A100 o H100.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 8 GB.
- Opciones de despliegue: el autor proporciona `ModelLoader` en el repositorio de GitHub, CLI (`eva-predict`, `eva-generate`, `eva-evolve`), Docker y servidor web en Tamarind Bio. No se menciona soporte explicito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos fundacionales de ARN) ni sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre OpenRNA-v1-114M, el modelo hereda la distribucion y los sesgos de ese corpus (posible sobrerrepresentacion de ciertos tipos de ARN).
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias de ARN sintacticamente plausibles pero biologicamente invalidas o no funcionales; requiere validacion experimental.
- Limitaciones de contexto: ventana maxima de 8.192 tokens; secuencias mas largas deben truncarse o fragmentarse.
- Limitaciones de idioma: el modelo no procesa lenguaje natural; la etiqueta `en` es incidental y el dominio real es el alfabeto de nucleotidos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la seguridad biologica de las secuencias generadas; el uso en aplicaciones terapeuticas requiere validacion regulatoria independiente.
- Caveats para produccion: repo con 0 descargas y 0 likes en el momento de la consulta; no se documentan cuantizaciones oficiales ni soporte para frameworks de servido de alto rendimiento; el modelo esta pensado para investigacion, no como servicio de produccion listo para usar.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA-437M
- Paper (*Nature Machine Intelligence*, DOI: 10.1038/s42256-026-01321-w): https://www.nature.com/articles/s42256-026-01321-w
- Dataset OpenRNA-v1-114M: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- GitHub: https://github.com/GENTEL-lab/EVA
- Servidor web sin codigo (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Web oficial: https://evabio.net/
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Archivo fijado de reproduccion del paper: https://huggingface.co/GENTEL-Lab/EVA
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
