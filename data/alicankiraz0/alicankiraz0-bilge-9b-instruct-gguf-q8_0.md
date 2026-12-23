# AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0

## Resumen

AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0 es una cuantizacion en formato GGUF Q8_0 del modelo AlicanKiraz0-Bilge-9B-Instruct-BF16, un ajuste de instrucciones en turco derivado del modelo base Bilge-9B-base de TUBITAK BILGEM. El modelo original fue adaptado por AlicanKiraz0 para seguimiento de instrucciones en turco y posteriormente cuantizado a Q8_0 en un unico archivo GGUF con plantilla de chat, orientado a inferencia local con llama.cpp.

El modelo cuenta con 9.031.693.312 parametros (aproximadamente 9B) y esta etiquetado con arquitectura qwen3 en los tags del repositorio. Su relevancia actual radica en que ofrece una alternativa compacta de 9B parametros especializada en turco, con cuantizacion Q8_0 que reduce el peso del repositorio a 9,6 GB y permite despliegue en una unica GPU de consumo o en CPU con llama.cpp, manteniendo una calidad cercana al BF16 original.

Es importante senalar que este modelo y sus pruebas son independientes y no cuentan con la aprobacion oficial de TUBITAK ni de BILGEM, segun indica la propia model card. La licencia es la Bilge Community License 1.0, una licencia "other" con terminos de uso aceptable propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa -c 4096 |
| Tipos de cuantizacion | Q8_0 (este repositorio); BF16 y MLX 8-bit disponibles en repositorios hermanos |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | GGUF (unico archivo) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como qwen3 en los metadatos del repositorio, lo que sugiere una familia transformer tipo Qwen3, aunque la model card no detalla numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion especifica como atencion lineal o decodificacion especulativa. El modelo deriva de Bilge-9B-base de TUBITAK BILGEM, que fue adaptado por AlicanKiraz0 para seguimiento de instrucciones en turco y cuantizado a Q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card unicamente indica que el modelo fue adaptado para instrucciones en turco y que las pruebas presentadas son independientes. El proceso de cuantizacion a Q8_0 se realizo sobre los pesos combinados del modelo BF16, empaquetados con la plantilla de chat en un unico GGUF.

## Capacidades

- Generacion de texto conversacional en turco, con soporte de plantilla de chat.
- Seguimiento de instrucciones en turco, segun el ajuste declarado por el autor.
- Razonamiento y resolucion de problemas matematicos basicos (evaluado en GSM8K-TR).
- Razonamiento de sentido comun y comprension de lenguaje (evaluado en ARC-Challenge-TR, HellaSwag-TR y PIQA-TR).
- Capacidad multilingue limitada al turco segun los metadatos (language: tr).
- Compatible con endpoints de la API OpenAI a traves de llama-server (endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat incluida en el GGUF, desplegado con llama-server en un endpoint compatible con la API de OpenAI. Es adecuado por su ajuste especifico al turco y su tamano de 9B que cabe en una GPU de consumo.
- Generacion de respuestas en asistentes conversacionales locales: al estar en formato GGUF Q8_0 y soportar llama.cpp, puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada, sirviendo como asistente personal en turco con baja latencia.
- Resolucion de problemas matematicos escolares en turco: el modelo obtiene un 57,92% en GSM8K-TR, lo que lo hace util para tutoria automatizada de aritmetica de nivel basico en entornos educativos turcos.
- Clasificacion y respuesta a preguntas de sentido comun en turco: con un 77,67% en HellaSwag-TR y un 72,27% en ARC-Challenge-TR, puede emplearse en sistemas de preguntas y respuestas sobre conocimiento general en turco.
- Prototipado rapido de aplicaciones NLP en turco: el archivo GGUF unico con plantilla de chat permite integrar el modelo en prototipos con llama.cpp sin necesidad de infraestructura de servidores GPU, ideal para equipos que validan ideas antes de escalar.
- Evaluacion comparativa de cuantizacion Q8_0 frente a BF16: al existir repositorios hermanos en BF16 y MLX 8-bit, este modelo sirve para medir la perdida de calidad de la cuantizacion Q8_0 en tareas de instruccion en turco.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse localmente con llama-server en 127.0.0.1, permite procesar texto en turco sin enviar datos a servicios externos, util en sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card presenta resultados en cinco pruebas en turco, comparando el modelo Instruct con el modelo Base de BILGEM:

| Test | Preguntas | Instruct | Base |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 72,27% | 54,35% |
| GSM8K-TR | 1.319 | 57,92% | 51,48% |
| HellaSwag-TR | 1.554 | 77,67% | 58,40% |
| PIQA-TR | 1.838 | 70,51% | 72,91% |
| Makro ortalama | 5.883 | 69,59% | 59,29% |

El ajuste de instrucciones mejora la media macro en 10,30 puntos porcentuales respecto al base, con mejoras destacadas en HellaSwag-TR (+19,27 puntos) y ARC-Challenge-TR (+17,92 puntos), aunque empeora ligeramente en PIQA-TR (-2,40 puntos). Los resultados corresponden a la version cuantizada Q8_0 segun el titulo de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,6 GB en Q8_0, por lo que se necesitan aproximadamente 10-12 GB de VRAM o memoria unificada para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) o superiores; A100 y H100 sobran para esta carga.
- GPU de consumo: cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en Apple Silicon con al menos 16 GB de memoria unificada mediante MLX o llama.cpp.
- Opciones de despliegue: llama.cpp (requiere una version que soporte el pretokenizador "bilge", segun la model card), llama-server para exponer una API compatible con OpenAI; no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0 | 9,03B | no disponible | bilge-community-1.0 | GGUF Q8_0 | Ajuste en turco, macro 69,59% en benchmarks TR |
| AlicanKiraz0-Bilge-9B-Instruct-BF16 | 9,03B | no disponible | bilge-community-1.0 | BF16 | Version sin cuantizar del mismo modelo |
| AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit | 9,03B | no disponible | bilge-community-1.0 | MLX 8-bit | Version para Apple Silicon |
| Bilge-9B-base (TUBITAK BILGEM) | 9B | no disponible | no disponible | no disponible | Modelo base; macro 59,29% en benchmarks TR |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado principalmente en turco, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: la model card advierte explicitamente de que las respuestas pueden ser erroneas o sesgadas y recomienda supervision humana y verificacion independiente en decisiones criticas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de turco (language: tr); la longitud de contexto no se especifica, y el ejemplo de despliegue limita el contexto a 4096 tokens.
- Restricciones de licencia: la licencia bilge-community-1.0 incluye reglas de uso aceptable; es necesario revisar el archivo LICENSE antes de cualquier uso comercial. El modelo no cuenta con aprobacion oficial de TUBITAK ni BILGEM.
- Caveats para produccion: las pruebas son independientes y no auditadas por el autor del modelo base; el despliegue con llama.cpp requiere una version que soporte el pretokenizador "bilge"; no se documenta soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- Privacidad: la model card recomienda no introducir datos personales, sensibles o confidenciales sin autorizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0
- Modelo BF16: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Modelo MLX 8-bit: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0/blob/main/NOTICE
- Marca y denominacion (TRADEMARK): https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0/blob/main/TRADEMARK.md
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25545823
- Sumas SHA-256: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0/blob/main/SHA256SUMS
- Bilge (sitio oficial de licencia): https://bilge.gov.tr/license
- Repositorio llama.cpp con soporte de pretokenizador bilge: https://github.com/ggml-org/llama.cpp/tree/868803eb50d0c014f8c68a6ab94a877e90920416
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
