# mradermacher/Nova-2.0-PTBR-GGUF

## Resumen

Nova-2.0-PTBR-GGUF es la version cuantizada en formato GGUF del modelo Nova-2.0-PTBR, un modelo de lenguaje conversacional afinado para portugues de Brasil con enfasis en cultura y jerga brasilenas. Lo publica mradermacher, conocido por producir cuantizaciones GGUF sistematicas de modelos open source, a partir del modelo base Pedro21613/Nova-2.0-PTBR, que a su vez deriva de la familia Qwen2.5 (segun las etiquetas de la model card).

El modelo tiene aproximadamente 3.085 millones de parametros (3,09 B), un tamano que lo situa en la gama de modelos pequenos desplegables en GPU de consumo. Su interes practico reside en ofrecer un asistente conversacional en pt-BR con 12 variantes de cuantizacion (desde Q2_K de 1,4 GB hasta f16 de 6,3 GB), lo que permite ejecutarlo desde portatiles modestos hasta servidores con GPU dedicada.

Al estar bajo licencia Apache 2.0 y en formato GGUF, es directamente compatible con llama.cpp, Ollama y otros motores de inferencia locales, lo que lo hace relevante para desarrolladores que necesitan un chatbot en portugues de Brasil sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5 (familia indicada en tags) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pt (portugues, enfocado en pt-BR) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base estan en safetensors) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura ni el proceso de entrenamiento del modelo base Pedro21613/Nova-2.0-PTBR. Las etiquetas indican que pertenece a la familia Qwen2.5 y que el modelo es un "merged" (fusion de pesos), lo que sugiere un proceso de merge de modelos o adaptadores sobre una base Qwen2.5. El modelo esta orientado a conversacion en portugues de Brasil, con enfasis declarado en cultura y jerga brasilenas mediante las etiquetas brazilian-culture y brazilian-slang.

Esta ficha corresponde a la cuantizacion realizada por mradermacher. Segun los metadatos del proceso de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf), se trata de cuantizaciones estaticas generadas a partir de los pesos en formato Hugging Face del modelo base; el autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles por el momento.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil.
- Enfoque en registro coloquial brasileno, incluyendo jerga y referencias culturales.
- Soporte de chat multi-turno (etiquetas chat y conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Chatbot de atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones coloquiales con usuarios brasilenos usando un tono adaptado a la jerga local, con una huella de memoria de entre 1,4 y 3,4 GB segun cuantizacion.
- Asistente virtual local para aplicaciones moviles o de escritorio: con cuantizaciones Q4_K_S (1,9 GB) o Q4_K_M (2,0 GB) puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Moderacion y clasificacion de contenido en pt-BR: un modelo conversacional de 3 B permite clasificar y responder a mensajes de usuario en plataformas comunitarias brasileiras sin enviar datos a la nube.
- Prototipado rapido de agentes conversacionales en portugues: util en entornos de desarrollo donde se necesita un modelo ligero para validar flujos de dialogo antes de escalar a modelos mayores.
- Generacion de respuestas en foros y comunidades online: el enfasis en jerga y cultura brasilena lo hace adecuado para asistentes comunitarios que respondan en un registro informal autentico.
- Educacion y practica de portugues brasileiro: como modelo local con licencia permisiva, puede desplegarse en entornos educativos para ejercicios de conversacion sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (2,0 GB de pesos mas overhead de contexto); alrededor de 1,8-2,2 GB con Q2_K; unos 4 GB con Q8_0; entre 7 y 8 GB con f16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4-Q6; A100, H100 o RTX 4090 no son necesarias para un modelo de 3 B, aunque permiten mayor contexto y throughput.
- Cabe en GPU de consumo: si, en practicamente toda GPU moderna con 4 GB o mas; las cuantizaciones Q2-Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nova-2.0-PTBR-GGUF | 3,09 B | no disponible | apache-2.0 | GGUF | Especializado en pt-BR y cultura brasilena |
| Nova-2.0-PTBR (base) | 3,09 B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar; requiere transformers |
| Qwen2.5-3B | 3,09 B (referencia de familia) | no disponible en esta ficha | apache-2.0 | safetensors/GGUF | Familia base; multilingue general, sin enfoque especifico en pt-BR |

No se dispone en la informacion proporcionada de benchmarks ni de datos de contexto para establecer comparativas de rendimiento con modelos alternativos.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 3 B, presenta mayor riesgo de generar informacion falsa que modelos de mayor tamano; no se han publicado evaluaciones al respecto.
- Sesgos: un modelo afinado con enfasis en jerga y cultura brasilenas puede reflejar sesgos del corpus subyacente; no se documentan analisis de sesgo.
- Idioma: soporta unicamente portugues (pt), segun los metadatos; no hay evidencia de capacidades multilingues fuera del portugues.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar la calidad; el propio autor recomienda Q4_K_S o Q4_K_M para un equilibrio calidad/velocidad.
- Cuantizaciones ponderadas: no hay versiones imatrix o ponderadas disponibles por el momento, segun indica el autor.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Pedro21613/Nova-2.0-PTBR y de la familia Qwen2.5 subyacente antes de desplegar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nova-2.0-PTBR-GGUF
- Modelo base: https://huggingface.co/Pedro21613/Nova-2.0-PTBR
- Lista de descargas del repositorio: https://hf.tst.eu/model#Nova-2.0-PTBR-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
