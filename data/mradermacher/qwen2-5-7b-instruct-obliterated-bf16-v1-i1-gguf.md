# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

`mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF` es un paquete de cuantizaciones GGUF generadas con el metodo imatrix (i1) a partir del modelo `OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1`, una variante "abliterated" (sin rechazo) del Qwen2.5-7B-Instruct de Alibaba. El autor de las cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos populares listas para su uso en llama.cpp y entornos similares.

El modelo base conserva la arquitectura y los 7.615.616.512 parametros del Qwen2.5-7B-Instruct original, pero ha sido modificado mediante tecnicas de abliteracion para eliminar los mecanismos de rechazo aprendidos durante el ajuste por instrucciones. El resultado es un modelo conversacional que responde a practicamente cualquier peticion, lo que lo hace relevante para investigacion sobre seguridad, red teaming y estudios de alineacion, pero tambien conlleva riesgos importantes si se despliega sin filtros adicionales.

Este repositorio concreto ofrece 24 variantes de cuantizacion GGUF con distintos niveles de compresion (desde IQ1_S de 2,0 GB hasta Q6_K), lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con 4-8 GB de VRAM hasta servidores. El repositorio ocupa 89,0 GB en total y acumula 9.439 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (ademas del fichero imatrix) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (con license_name "other" en metadatos del Hub) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en BF16 |
| Tamano del repo | 89,0 GB |
| Base model | OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only con 7.615.616.512 parametros, entrenado originalmente por Alibaba Qwen con un pipeline que incluye preentrenamiento en un corpus multilingue amplio y ajuste por instrucciones posterior (con tecnicas de RLHF/DPO segun la documentacion publica de Qwen2.5, aunque la informacion proporcionada no detalla estos extremos). La modificacion "OBLITERATED" aplicada por el autor del modelo base consiste en una ablacion de direcciones de rechazo en los pesos, una tecnica conocida como abliteration que elimina la direccion responsable de que el modelo se niegue a responder a ciertas peticiones.

Las cuantizaciones de este repositorio se han generado con el metodo i1 de mradermacher, que utiliza un fichero imatrix (matriz de importancia) calculado sobre el modelo base para ponderar los errores de cuantizacion y preservar mejor las capas mas sensibles. Los ficheros resultantes van desde 2,0 GB (IQ1_S) hasta aproximadamente 5-6 GB (Q6_K), con la recomendacion habitual de Q4_K_M (4,8 GB) como punto de equilibrio entre tamano, velocidad y calidad.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato chat (pipeline conversational).
- Razonamiento y resolucion de problemas de complejidad media, heredados del Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas basicas, con limitaciones propias de un modelo de 7B.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante abliterated; el Qwen2.5-7B-Instruct original lo soporta, pero la ablacion puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Multilingue: la model card declara unicamente ingles; el Qwen2.5 original soporta mas de 29 idiomas, pero la variante abliterated no documenta su comportamiento en otros idiomas.
- Modo thinking: no disponible.
- Vision y audio: no disponibles.
- Comportamiento sin rechazo: el modelo, por construccion, no aplica los filtros de seguridad aprendidos en el ajuste por instrucciones, lo que constituye su caracteristica diferencial.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, comparandolo con el Qwen2.5-7B-Instruct original para medir el impacto de la abliteration en distintas tareas.
- Red teaming y evaluacion de robustez: util para generar respuestas adversariales y probar sistemas de moderacion o filtros de contenido en pipelines de seguridad.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion con tematicas sensibles, dialogos de personajes moralmente ambiguos o guiones que requieren respuestas sin autocensura.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (4,8 GB) o IQ4_XS (4,3 GB) caben en GPUs de 8 GB como la RTX 4060 o la RTX 3060 Ti, permitiendo inferencia offline en estaciones de trabajo personales.
- Prototipado rapido de aplicaciones conversacionales: con llama.cpp, Ollama o LM Studio se puede integrar el modelo en demos y pruebas de concepto sin depender de APIs externas.
- Analisis de sesgos y comportamientos no deseados: el modelo sirve como caso de estudio para medir hasta que punto la abliteration degrada capacidades (razonamiento, codigo) o introduce sesgos adicionales.
- Educacion y formacion en IA: permite mostrar a estudiantes de forma practica que es la abliteration y como se manifiesta en el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con el Qwen2.5-7B-Instruct original. Tampoco se documenta la degradacion esperada por la abliteration ni el impacto de cada nivel de cuantizacion en las metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,0 GB (IQ1_S) y aproximadamente 6 GB (Q6_K), mas overhead de contexto KV cache (variable segun la longitud de contexto configurada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M o superiores, una GPU con 8-12 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4 o inferiores; las cuantizaciones IQ2/IQ3 pueden ejecutarse incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y servidores GGUF compatibles (llama-cpp-python, vLLM con soporte GGUF experimental). El repo incluye el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF | 7,6 B | No disponible | Apache 2.0 | GGUF | Variante abliterated, sin rechazo |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 128 K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Original con filtros de seguridad |
| mradermacher/Qwen2.5-7B-Instruct-GGUF | 7,6 B | 128 K (heredado) | Apache 2.0 | GGUF | Cuantizaciones del original sin abliteration |
| OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 | 7,6 B | No disponible | Apache 2.0 | safetensors | Modelo base en BF16 de este repo |

## Limitaciones y advertencias

- Ausencia de rechazo: el modelo responde a peticiones que el Qwen2.5-7B-Instruct original rechazaria. No debe desplegarse en produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como cualquier modelo de 7B, puede generar informacion falsa con apariencia de veracidad; la abliteration puede agravar este comportamiento al eliminar la tendencia a declinar peticiones dudosas.
- Degradacion de capacidades: la abliteration suele degradar parcialmente el rendimiento en tareas de razonamiento, codigo y seguimiento de instrucciones; no hay benchmarks publicados que cuantifiquen esta perdida.
- Idioma: la model card declara solo ingles; el comportamiento en castellano u otros idiomas no esta documentado y puede ser deficiente.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; aunque el Qwen2.5 original soporta 128 K, la variante abliterated y las cuantizaciones agresivas (IQ1, IQ2) pueden reducir la calidad en contextos largos.
- Cuantizaciones extremas: IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S tienen calidad muy baja segun las notas del propio autor; no son recomendables para uso real.
- Licencia: los metadatos del Hub indican license "other" mientras la model card declara Apache 2.0 con enlace a la licencia de Qwen2.5-7B-Instruct; conviene verificar los terminos antes de uso comercial.
- Repositorio de 89,0 GB: descargar el repo completo es costoso; se recomienda descargar solo el fichero de cuantizacion deseado.
- Sesgos: hereda los sesgos del Qwen2.5-7B-Instruct y puede amplificarlos al no aplicar filtros de rechazo.
- Sin garantias de soporte: es un modelo derivado publicado por un tercero, sin soporte oficial de Alibaba Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
