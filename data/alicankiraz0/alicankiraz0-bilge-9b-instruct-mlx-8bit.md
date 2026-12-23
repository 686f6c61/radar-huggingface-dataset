# AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit

## Resumen

AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit es una cuantizacion en 8 bits para MLX del modelo AlicanKiraz0-Bilge-9B-Instruct-BF16, un ajuste fino sobre Bilge-9B-base de TUBITAK BILGEM orientado al seguimiento de instrucciones en turco. El autor, AlicanKiraz0, adapto el modelo base para instrucciones en turco y genero una version cuantizada con grupos de 64 elementos a 8 bits para ejecucion en Apple Silicon. El modelo se distribuye con la licencia Bilge Community 1.0 y esta etiquetado con la arquitectura qwen3.

La relevancia de esta ficha radica en que es una de las pocas variantes publicadas de Bilge-9B en formato MLX 8-bit, lo que permite ejecutar un modelo de ~9.000 millones de parametros en equipos Apple con memoria unificada. El modelo incluye una evaluacion propia en cuatro benchmarks en turco (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR) con una media macro del 69,13 % para la version Instruct, frente al 59,29 % del modelo base.

Es importante senalar que el modelo y sus pruebas son independientes y no cuentan con el aval oficial de TUBITAK ni de BILGEM. El repositorio ocupa 9,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer, segun etiqueta del repositorio) |
| Parametros totales | 9B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con grupos de 64; tambien disponible BF16 y GGUF Q8_0 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de Bilge-9B-base de TUBITAK BILGEM, etiquetado como arquitectura qwen3, y que AlicanKiraz0 lo adapto para seguimiento de instrucciones en turco. Los pesos combinados se cuantizaron para MLX en grupos de 64 elementos a 8 bits. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta variante es la cuantizacion MLX 8-bit con grupos de 64, que reduce el peso del modelo para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base procede de TUBITAK BILGEM y existe un informe tecnico referenciado en Zenodo, aunque los detalles de arquitectura interna (atencion, capas, etc.) no se especifican en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat que anade las marcas de inicio y fin de mensaje.
- Seguimiento de instrucciones en turco, evaluado en benchmarks de razonamiento, matematicas y sentido comun.
- Razonamiento y resolucion de problemas matematicos basicos (evaluado en GSM8K-TR).
- Capacidad de respuesta a preguntas de opcion multiple (ARC-Challenge-TR, HellaSwag-TR, PIQA-TR).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: solo turco segun la etiqueta de idioma del repositorio.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco gracias a su plantilla de chat y su ajuste para seguimiento de instrucciones, adecuado para entornos de soporte donde el idioma principal sea el turco.
- Asistente de resolucion de problemas matematicos en turco: con un 56,71 % en GSM8K-TR, puede emplearse como apoyo en tareas educativas de aritmetica y problemas verbales sencillos, siempre con verificacion humana.
- Generacion de respuestas a preguntas de opcion multiple: su rendimiento en ARC-Challenge-TR (72,01 %) y HellaSwag-TR (76,00 %) lo hace util para sistemas de evaluacion o tutoria en turco.
- Ejecucion local en Apple Silicon: al estar cuantizado en MLX 8-bit, permite desplegar un modelo de 9B en Macs con memoria unificada sin depender de la nube, ideal para prototipos y entornos con requisitos de privacidad.
- Investigacion y evaluacion de modelos en turco: sirve como referencia para comparar el efecto del ajuste fino y la cuantizacion frente al modelo base Bilge-9B en tareas en turco.
- Clasificacion y respuesta a preguntas de sentido comun: su puntuacion en PIQA-TR (71,82 %) permite usarlo en tareas de comprension de sentido comun en turco dentro de pipelines de procesamiento de lenguaje natural.
- Integracion en aplicaciones de escritorio para macOS: mediante mlx-lm se puede integrar en herramientas locales de generacion de texto en turco con latencia baja en hardware Apple.

## Benchmarks y rendimiento

| Test | Preguntas | AlicanKiraz0-Bilge-9B-Instruct (MLX 8-bit) | Base |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 72,01 % | 54,35 % |
| GSM8K-TR | 1.319 | 56,71 % | 51,48 % |
| HellaSwag-TR | 1.554 | 76,00 % | 58,40 % |
| PIQA-TR | 1.838 | 71,82 % | 72,91 % |
| Media macro | 5.883 | 69,13 % | 59,29 % |

Metodologia: cada pregunta se formulo como mensaje de usuario independiente y sin ejemplos. En opcion multiple se evaluo la etiqueta de la opcion; en GSM8K-TR, el numero de la ultima linea de la solucion corta. Se contaron como incorrectas 45 respuestas que no cumplian el formato. Los cuatro tests tienen el mismo peso. Los puntajes del modelo base se tomaron de la model card de Bilge-9B-base de TUBITAK BILGEM, y no se ha verificado que los metodos de medicion sean identicos, por lo que la diferencia no demuestra por si sola el efecto del entrenamiento.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 9,6 GB; al ser MLX 8-bit, se espera un uso de memoria en torno a esa cifra mas la sobrecarga de ejecucion (estimacion no confirmada en la informacion disponible).
- GPU recomendadas: Apple Silicon (Mac con memoria unificada) es el entorno objetivo segun la libreria mlx-lm; no se documentan GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no se especifica; el formato MLX esta orientado a Apple Silicon, no a GPU NVIDIA de consumo.
- Opciones de despliegue: mlx-lm (version 0.32.2) con mlx 0.33.0; existe tambien una variante GGUF Q8_0 para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit | 9B (no verificado) | no disponible | bilge-community-1.0 | MLX 8-bit | Hugging Face |
| AlicanKiraz0-Bilge-9B-Instruct-BF16 | 9B (no verificado) | no disponible | bilge-community-1.0 | BF16 | Hugging Face |
| AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0 | 9B (no verificado) | no disponible | bilge-community-1.0 | GGUF Q8_0 | Hugging Face |
| Bilge-9B-base (TUBITAK BILGEM) | 9B (no verificado) | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y al modelo base, ya que no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; la model card advierte de que las respuestas pueden ser erroneas o sesgadas.
- Riesgo de alucinacion: la model card recomienda supervision humana y verificacion independiente en decisiones criticas.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para turco; la longitud de contexto no se especifica.
- Restricciones de licencia: licencia Bilge Community 1.0 (other); deben respetarse las reglas de uso aceptable y los derechos de terceros. Existen documentos de aviso, marca y advertencia en el repositorio.
- Caveat importante: el modelo y las pruebas son independientes y no cuentan con el aval oficial de TUBITAK ni de BILGEM; las salidas no reflejan la opinion de dichas instituciones.
- La comparacion con el modelo base no es concluyente porque no se verifico que los metodos de medicion fueran identicos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se debe introducir informacion personal, sensible o confidencial sin autorizacion.

## Enlaces

- Hugging Face: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit
- Modelo BF16: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Modelo GGUF Q8_0: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit/blob/main/LICENSE
- Aviso: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit/blob/main/NOTICE
- Marca y advertencia: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit/blob/main/TRADEMARK.md
- Informe tecnico: https://doi.org/10.5281/zenodo.25545823
- SHA-256: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit/blob/main/SHA256SUMS
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
