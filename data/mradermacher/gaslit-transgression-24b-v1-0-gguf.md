# mradermacher/Gaslit-Transgression-24B-v1.0-GGUF

## Resumen

Gaslit-Transgression-24B-v1.0-GGUF es la version cuantizada en formato GGUF del modelo Gaslit-Transgression-24B-v1.0, publicado por ReadyArt y convertida por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 23.570 millones de parametros orientado a generacion conversacional, con etiquetas explicitas de contenido para adultos, roleplay y comportamiento "unaligned" o no alineado con las restricciones habituales de seguridad de los asistentes comerciales. El modelo base esta publicado bajo licencia Apache 2.0 y trabaja principalmente en ingles.

La relevancia de esta ficha radica en que mradermacher ofrece hasta once cuantizaciones GGUF distintas, desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB), lo que permite ejecutar un modelo de tamano 24B en hardware de consumo. La informacion disponible no incluye detalles sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base; los metadatos del Hub solo confirman el numero de parametros y la libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transformers; no se detalla transformer, MoE ni hibrida) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien i-matriz (imatrix) en el repositorio i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (static quants); el modelo base en formato transformers |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura del modelo base Gaslit-Transgression-24B-v1.0: no se especifica si es un transformer denso, un modelo de mezcla de expertos o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado.

Lo unico documentado es el proceso de cuantizacion realizado por mradermacher: cuantizaciones estaticas de tipo genericamente `k` (Q2_K a Q8_0) y cuantizaciones ponderadas por matriz de importancia (imatrix/i1) en un repositorio separado, lo que permite reducir el impacto de la cuantizacion sobre la perplejidad. La model card tambien remite a graficas comparativas de calidad de cuantizaciones de terceros (ikawrakow y Artefact2).

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en interacciones multi-turno y roleplay.
- Etiquetado explicito como contenido NSFW y ERP (erotic roleplay), con comportamiento descrito como "unaligned" y "dangerous" por el autor.
- Capacidad de mantener personajes y contextos narrativos, segun las etiquetas del repositorio.
- No hay informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas o codigo.
- No se documenta soporte multimodal (vision, audio) ni "thinking mode".
- Multilinguismo limitado: los metadatos indican unicamente ingles.

## Casos de uso

- Escritura creativa y narrativa interactiva para adultos: el modelo esta etiquetado especificamente como roleplay y ERP, por lo que su uso principal documentado es la generacion de ficcion y dialogos con personajes en contextos no aptos para todo publico.
- Simulacion de conversaciones de rol en plataformas personales: puede ejecutarse localmente mediante llama.cpp u Ollama en un equipo con GPU de consumo, gracias a las cuantizaciones de 9 a 14 GB.
- Investigacion sobre modelos no alineados: resulta util para estudiar el comportamiento de modelos sin restricciones de seguridad o evaluar riesgos de modelos "dangerous" en entornos controlados.
- Pruebas de robustez y red-teaming: sirve como referencia para comparar respuestas de modelos alineados frente a no alineados en tareas sensibles.
- Generacion de texto en ingles para entornos sin conexion a internet: la disponibilidad de GGUF permite inferencia local sin depender de APIs, util en escenarios de privacidad estricta.
- Evaluacion de cuantizaciones: el repositorio ofrece once variantes que permiten comparar el impacto de la cuantizacion en la calidad de generacion de un modelo de 24B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Aproximadamente 9 GB para Q2_K, 13,6-14,4 GB para Q4_K_S/Q4_K_M (recomendadas por el autor como "fast, recommended"), 19,4 GB para Q6_K y 25,2 GB para Q8_0, mas el margen para la clave-valor cache segun la longitud de contexto.
- GPU recomendadas: no disponibles de forma especifica. Por tamano de cuantizacion, una GPU de 16 GB puede ejecutar Q4_K_M con margen reducido; una de 24 GB (por ejemplo, RTX 4090 o RTX 3090) ejecuta comodamente Q5_K_M y Q6_K; una A100 o H100 de 80 GB puede ejecutar Q8_0 sin problemas.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o inferiores en tarjetas de 16 GB o mas; las variantes Q2_K y Q3_K entran en 12 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el modelo base en transformers es compatible con entornos Hugging Face. No se menciona soporte de vLLM ni TGI para la version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria (roleplay/no aligned de ~24B), por lo que no procede una comparativa cuantitativa.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta marcado como NSFW, explicit y not-for-all-audiences; no es adecuado para aplicaciones comerciales orientadas al publico general ni para menores.
- Comportamiento "unaligned" y "dangerous": el autor advierte explicitamente de que el modelo no aplica las restricciones estandar de seguridad, lo que implica riesgo de generar contenido ilegal, danino o sesgado sin filtros. El despliegue en produccion requiere caceria de salidas y politicas de moderacion propias.
- Sesgos conocidos: no documentados; al no haber informacion sobre el dataset ni tecnicas de alineamiento, los sesgos pueden ser mas pronunciados que en modelos alineados.
- Riesgo de alucinacion: no documentado, pero aplicable a cualquier modelo de lenguaje; sin datos de evaluacion no puede cuantificarse.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: no disponible; no debe asumirse una ventana larga sin verificacion empírica.
- Licencia: Apache 2.0, lo que permite uso comercial a nivel de licencia, pero el contenido generado y las implicaciones de seguridad del modelo no alineado recaen en el usuario. La model card en si no impone restricciones adicionales, aunque la etiqueta "dangerous" sugiere cautela.
- El repo ocupa 161,4 GB por la acumulacion de todas las cuantizaciones; las descargas deben hacerse de forma selectiva por archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gaslit-Transgression-24B-v1.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Gaslit-Transgression-24B-v1.0
- Cuantizaciones i-matriz: https://huggingface.co/mradermacher/Gaslit-Transgression-24B-v1.0-i1-GGUF
- Listado de archivos y descargas: https://hf.tst.eu/model#Gaslit-Transgression-24B-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
