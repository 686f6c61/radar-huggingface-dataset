# FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para edge desarrollado por ModelBest (OpenBMB). Emplea una arquitectura MoE dispersa con 15.002.556.640 parametros totales y 2,5B parametros activos por token, lo que le permite ofrecer capacidades de razonamiento y de agente con un coste de inferencia propio de un modelo mucho mas pequeno. Esta pensado para desplegarse en smartphones, PCs y dispositivos ARM, no solo en centros de datos.

La ficha que nos ocupa, FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS, es una adaptacion cross-chip realizada por la comunidad Zhongzhi FlagOS sobre la pila unificada multi-chip FlagOS. El paquete incluye variantes BF16 para ocho plataformas de aceleradores (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar) y variantes W4A8 para las plataformas CPU de Mac (M5) y CIX P1, con el objetivo de cubrir el roadmap cloud-to-edge de la serie MiniCPM5.

El modelo es relevante porque combina un indice de inteligencia AA-Index de 11 (primero entre modelos de menos de 20B parametros segun ModelBest) con resultados notables en matematicas competitivas: 123/126 en la final del CMO 2026 con generacion-verificacion-refinamiento y 32 puntos en autoevaluacion del IMO 2026 (por encima del corte de oro de 29). Su licencia Apache 2.0 y su soporte de tool calling lo hacen atractivo para pipelines de agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (tag `minicpm5_moe`, `custom_code`) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (variantes por plataforma); W4A8 (Mac M5 y CIX P1) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, ~30 GB de repo) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos (MoE) dispersa: 15B parametros totales de los que solo se activan 2,5B por token, lo que reduce el coste computacional manteniendo la capacidad de un modelo denso de mayor tamano. El repositorio declara el tag `minicpm5_moe` y requiere `custom_code`, por lo que la implementacion no es la de un transformer estandar de Hugging Face y necesita cargarse con el codigo especifico del autor. Los pesos se distribuyen en seis ficheros safetensors en bfloat16.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta una innovacion de inferencia: el enfoque de test-time scaling "generate-verify-refine" (generar, verificar, refinar), que es el que permite al modelo alcanzar 123/126 en el CMO 2026 y 32 puntos en el IMO 2026. La adaptacion FlagOS anade soporte para 10 plataformas de aceleradores mediante una pila unificada multi-chip, con imagenes Docker que integran vLLM 0.32.0 y SGLang 0.5.12 sobre el backend FlagGEMS.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento orientado a problemas matematicos y cientificos.
- Razonamiento matematico de nivel competitivo (resultados reportados en CMO 2026 e IMO 2026).
- Capacidades de agente: ejecucion de tareas multi-paso como desarrollo de codigo y analisis de documentos mediante inferencia local.
- Tool calling / function calling, con integracion declarada en frameworks de agentes como Codex y Claude Code.
- Soporte multilingue limitado a chino e ingles.
- Despliegue cloud-to-edge: mismas capacidades en centro de datos (BF16) y en dispositivos ARM/CPU (W4A8).
- Etiquetas think para modos de razonamiento extendido (segun la model card del autor).

## Casos de uso

- Agente de codigo local en portatil: el modelo puede integrarse en frameworks tipo Claude Code o Codex y ejecutar tareas de desarrollo multi-paso sin salir del dispositivo, gracias a sus 2,5B parametros activos y a las variantes W4A8 para Mac M5 y CIX P1.
- Asistente de analisis de documentos en PC: con tool calling puede encadenar lectura de ficheros, extraccion de datos y redaccion de resumenes en local, evitando enviar documentos sensibles a la nube.
- Razonamiento matematico asistido: util para tutoria o verificacion de problemas de olimpiada, aprovechando el modo generate-verify-refine para validar cada paso antes de dar la respuesta.
- Despliegue en centro de datos sobre aceleradores no NVIDIA: las variantes BF16 para Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads e Iluvatar permiten ejecutar el modelo sobre infraestructura existente sin reescribir el stack.
- Atencion al cliente bilingue chino-ingles: conversaciones multi-turno con contexto gestionado por el servidor vLLM/SGLang incluido en la imagen FlagOS, adecuado para mercados con ambos idiomas.
- Automatizacion de tareas de agente en edge para IoT industrial: al caber en plataformas ARM como CIX P1, puede ejecutar flujos de decision locales con baja dependencia de red.
- Evaluacion comparativa de rendimiento cross-chip: la imagen Docker con vLLM 0.32.0 y benchmark reproducible (Math_500, GPQA_Diamond) sirve para validar aceleradores antes de comprarlos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion sobre la imagen entregada, con vLLM 0.32.0 en H100 como referencia NVIDIA-origin):

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | 96,40 | 97,00 |
| GPQA_Diamond | 86,9 | 83,84 |

Otros datos reportados por ModelBest (no incluidos en la tabla anterior): AA-Index de 11 (primero entre modelos de menos de 20B parametros), 123/126 en la final del CMO 2026 y 32 puntos en autoevaluacion del IMO 2026 (corte de oro: 29).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 30 GB solo para pesos (15B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda 1 GPU de 40-80 GB.
- VRAM estimada en W4A8: aproximadamente 8-10 GB para pesos, apto para plataformas CPU/ARM y GPUs de consumo con suficiente memoria.
- GPUs recomendadas: H100 (referencia de la model card), A100 80 GB, y aceleradores equivalentes de T-Head, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads e Iluvatar.
- Consumer GPU: en BF16 no cabe en GPUs de 24 GB; en W4A8 es viable en GPUs de 12-16 GB y en Mac con chip M5.
- Opciones de despliegue: imagen Docker oficial de FlagOS con vLLM 0.32.0 y SGLang 0.5.12 (backend FlagGEMS); el repositorio no documenta soporte oficial de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la configuracion de referencia usa tensor parallel size 1 y 32 GiB de shared memory.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15B | 2,5B | no disponible | Apache 2.0 | MoE edge-agent, AA-Index 11 |
| MiniCPM4 (serie anterior) | no disponible | no disponible | no disponible | Apache 2.0 | Generacion previa de la familia; sin datos en esta informacion |
| Qwen3-30B-A3B | 30B | 3B | no disponible | Apache 2.0 | MoE comparable en filosofia edge; sin datos de benchmark en esta informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; los modelos citados se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de agente con tool calling donde una llamada incorrecta puede propagarse.
- Los benchmarks publicados provienen del propio autor (ModelBest) o de la tabla de evaluacion de FlagOS; no hay verificacion independiente en la informacion disponible.
- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo.
- Requiere `custom_code` para cargar el modelo; no es compatible con pipelines estandar de transformers sin el codigo del autor.
- La imagen Docker de referencia esta pensada para hardware T-Head (810E, /dev/alixpu); para otras plataformas hay que adaptar los argumentos de dispositivo y los drivers.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de las imagenes Docker y de los frameworks de agente (Codex, Claude Code) con los que se integra.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS
- ModelScope (referencia en la model card): https://modelscope.cn/models/FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS
- FlagRelease (organizacion): https://huggingface.co/FlagRelease
- ModelBest / OpenBMB: https://huggingface.co/openbmb
- FlagOS: https://flagos.io
