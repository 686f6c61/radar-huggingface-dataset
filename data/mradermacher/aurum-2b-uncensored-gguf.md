# mradermacher/Aurum-2B-Uncensored-GGUF

## Resumen

Aurum-2B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo 2Beyes/Aurum-2B-v1-Uncensored, un modelo de lenguaje de aproximadamente 1.942 millones de parametros (cerca de 2B) derivado de la familia Qwen 3.5 y sometido a un proceso de "abliteration" para eliminar las capas de rechazo o censura tipicas de los modelos alineados. La cuantizacion ha sido realizada por mradermacher, autor habitual de conversiones GGUF en el ecosistema Hugging Face, que publica un amplio abanico de niveles de compresion desde Q2_K hasta f16.

El modelo mantiene las capacidades declaradas de su base: soporte de tool calling, vision y naturaleza conversacional, todo ello bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa ligera (apta para GPU de consumo) y sin restricciones de contenido para desarrolladores que necesitan ejecutar inferencia local en entornos con recursos limitados o que investigan el comportamiento de modelos sin alineacion de seguridad.

Al tratarse de una mera conversion de pesos, la ficha describe tanto las caracteristicas heredadas del modelo base como las particularidades propias de la distribucion GGUF (multiples cuantizaciones, ficheros mmproj para vision, etc.). Los datos tecnicos disponibles son limitados; cuando un dato no aparece en la informacion proporcionada se indica explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags del modelo base); detalles internos no disponibles |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para vision |
| Idiomas soportados | ingles (tag `language: en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors/transformers) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la etiqueta `qwen3.5` y la libreria `transformers`, lo que sugiere que el modelo base sigue el diseno transformer decoder-only de la familia Qwen 3.5. El modelo base ha sido modificado mediante una tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) para producir la variante "Uncensored". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO tras la ablacion.

La contribucion de esta publicacion concreta es la cuantizacion: mradermacher genera versiones GGUF estaticas (quantize_version 2) con distintos niveles de precision, incluyendo ficheros `mmproj` separados que actuan como suplemento multimodal para la parte de vision. Se ofrece tambien una variante con cuantizacion ponderada/imatrix en un repositorio hermano (`Aurum-2B-Uncensored-i1-GGUF`), que suele ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling (segun los tags del modelo).
- Capacidades de vision (soporte multimodal mediante los ficheros mmproj).
- Modo "uncensored"/abliterated: ausencia de mecanismos de rechazo aprendidos durante el alineamiento.
- Razonamiento multi-turno y uso en pipelines de agentes: no confirmado explicitamente en la informacion disponible, aunque el soporte de tool calling sugiere compatibilidad con flujos agenticos basicos.
- Capacidades multilingues: solo ingles declarado; otros idiomas no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: gracias a las cuantizaciones Q4_K_M (~1,4 GB) o Q5_K_M (~1,6 GB), el modelo puede ejecutarse en tarjetas con 4-8 GB de VRAM usando llama.cpp u Ollama, lo que lo hace adecuado para prototipado rapido en portatiles o estaciones de trabajo modestas.
- Asistentes conversacionales sin filtros de contenido: para investigacion sobre comportamiento de modelos sin alineacion de seguridad, o para aplicaciones donde las politicas de rechazo del modelo base resultan demasiado restrictivas (con las advertencias legales y eticas correspondientes).
- Pipelines de tool calling en entornos embebidos: su tamano reducido y el soporte declarado de function calling permiten integrarlo en agentes ligeros que invocan APIs o ejecutan acciones sobre sistemas locales.
- Procesamiento de imagenes con descripcion textual: los ficheros mmproj habilitan tareas de vision-lenguaje basicas (captioning, VQA sencillo) en el mismo entorno local, sin necesidad de un segundo modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 niveles de cuantizacion, lo que permite a investigadores medir el impacto de la compresion en perplejidad y calidad de salida sobre un mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local via GGUF, los datos no salen de la maquina, algo relevante para aplicaciones con informacion sensible.
- Fine-tuning ligero o LoRA posterior: el modelo base en transformers (2Beyes/Aurum-2B-v1-Uncensored) puede adaptarse y luego cuantizarse de nuevo siguiendo el mismo flujo de mradermacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K / Q3_K_S: ~1,1 GB
  - Q4_K_S / Q4_K_M: ~1,3-1,4 GB (recomendadas por el autor como "fast, recommended")
  - Q5_K_M: ~1,6 GB
  - Q6_K: ~1,7 GB
  - Q8_0: ~2,2 GB
  - f16: ~4,0 GB
  - mmproj (vision): 0,5 GB (Q8_0) o 0,8 GB (f16), adicionales si se usa la parte multimodal
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4-Q8 con holgura. Para f16 se recomienda al menos 8 GB. En entornos de servidor, A100/H100 son innecesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints en formato compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, el autor etiqueta Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aurum-2B-Uncensored-GGUF (este) | ~2B | no disponible | Apache 2.0 | GGUF (multiples quants) | Abliterated, tool calling, vision |
| Qwen 2.5 1.5B / 3B (GGUF, mradermacher) | 1,5B / 3B | 32K (segun version) | Apache 2.0 | GGUF | Base alineada, sin abliteration |
| Llama 3.2 1B / 3B Instruct (GGUF) | 1B / 3B | 128K | Llama 3.2 Community License | GGUF | Vision en variantes 11B/90B, no en 1B/3B |
| Gemma 2 2B (GGUF) | 2,6B | 8K | Gemma Terms of Use | GGUF | Alineado, sin tool calling nativo |

Nota: los datos de contexto y rendimiento de los modelos comparados son aproximados y pueden variar segun la version concreta; no se dispone de benchmarks del modelo Aurum para comparar numericamente.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no aplica filtros de seguridad aprendidos, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones orientadas al publico sin una capa adicional de moderacion.
- Riesgo de alucinacion: como todo modelo de ~2B, la probabilidad de generar informacion falsa es alta, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto: no se ha publicado la longitud de contexto soportada; no asumir ventanas largas sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador. La abliteration no exime de cumplir la legislacion aplicable (p. ej. AI Act en la UE).
- Cuantizaciones agresivas (Q2_K, Q3_K_S): el propio autor advierte de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Modelo base de origen comunitario (2Beyes): no se dispone de informacion sobre el proceso de entrenamiento original ni sobre la calidad de los datos; conviene validar el comportamiento antes de usarlo en produccion.
- Fecha de creacion del repositorio (2026-11-23) y actualizacion (2026-12-18): metadatos del Hub; verificar que la version descargada corresponde a la esperada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aurum-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/2Beyes/Aurum-2B-v1-Uncensored
- Variante imatrix/weighted: https://huggingface.co/mradermacher/Aurum-2B-Uncensored-i1-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Aurum-2B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
