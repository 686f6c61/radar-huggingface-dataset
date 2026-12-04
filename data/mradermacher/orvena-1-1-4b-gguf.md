# mradermacher/Orvena-1.1-4B-GGUF

## Resumen

Orvena-1.1-4B es un modelo de lenguaje de 4.326 millones de parametros desarrollado por Orvena y publicado bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF estatica realizada por mradermacher a partir del modelo base original. El modelo esta disenado especificamente para tool use, function calling y flujos de agentes, con un enfasis declarado en despliegue on-device, incluyendo iPhone, y en el protocolo MCP (Model Context Protocol).

La relevancia de este modelo radica en su combinacion de tamano contenido (4B), licencia permisiva y soporte explicito de 30 idiomas, lo que lo situa en la categoria de modelos pequenos orientados a agentes que pueden ejecutarse en hardware de consumo o incluso en dispositivos moviles. La cuantizacion de mradermacher ofrece un abanico amplio de formatos (desde Q2_K hasta f16) que permite ajustar el equilibrio entre calidad y huella de memoria.

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento ni los datos de benchmarks en la informacion proporcionada. La model card del cuantizador es puramente tecnica (listado de ficheros y notas sobre cuantizacion) y no incluye detalles sobre el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 (suplemento multimodal) |
| Idiomas soportados | 30 idiomas: bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada. El tag `transformers` y la presencia de un fichero `mmproj` (proyeccion multimodal) en la cuantizacion sugieren una arquitectura transformer con capacidad de vision, pero no se confirma el tipo exacto ni la configuracion de capas y atencion.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card del cuantizador no incluye esta informacion y la model card del modelo base no forma parte de los datos proporcionados.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool use y function calling: el modelo esta etiquetado explicitamente para estas tareas.
- Soporte de agentes y razonamiento multi-paso (tag `agent`).
- Soporte de MCP (Model Context Protocol), segun los tags del modelo.
- Capacidad multimodal: la presencia de ficheros `mmproj` en la cuantizacion indica soporte de entrada de imagenes (vision).
- Multilingue: 30 idiomas europeos y asiaticos, incluyendo espanol, ingles, aleman, frances, japones, coreano, hindi y vietnamita.
- Orientado a despliegue on-device, con mencion explicita a iPhone.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Agentes locales en dispositivos moviles: con cuantizaciones Q4_K_S (2,7 GB) o Q4_K_M (2,9 GB), el modelo puede ejecutarse en un iPhone o en un portatil sin GPU dedicada para tareas de asistente personal con llamadas a herramientas.
- Automatizacion de flujos con function calling: integracion en pipelines donde el modelo decide que funcion invocar (APIs REST, consultas a bases de datos, envio de correos) gracias a su entrenamiento especifico en tool use.
- Asistente de atencion al cliente multilingue: cobertura de 30 idiomas permite atender usuarios en su lengua sin modelos separados, con cuantizacion Q5_K_M (3,3 GB) para mayor calidad.
- Orquestacion de agentes con MCP: el modelo puede actuar como planificador en arquitecturas de agentes que usan el Model Context Protocol para conectar con servidores de herramientas externos.
- Procesamiento de documentos con imagenes: el suplemento mmproj permite pasar capturas o escaneos al modelo para tareas de extraccion o descripcion, en un unico modelo de 4B.
- Prototipado rapido en entornos con recursos limitados: la cuantizacion Q2_K (2,1 GB) permite probar el modelo en maquinas con poca RAM antes de escalar a cuantizaciones mayores.
- Despliegue en edge computing: servidores ARM de baja potencia o dispositivos IoT con 4-8 GB de RAM pueden ejecutar las cuantizaciones Q3 o Q4 para tareas de clasificacion y extraccion de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~2,1 GB
  - Q3_K_S: ~2,2 GB
  - Q4_K_S: ~2,7 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Suplemento multimodal adicional: +0,5 GB (mmproj Q8_0) o +0,8 GB (mmproj f16)
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4-Q8. Las cuantizaciones Q2-Q4 caben en GPUs integradas o en RAM de sistema.
- Cabe en GPU consumer: si, en todas las cuantizaciones hasta Q8_0. La f16 requiere ~9 GB, al limite de una RTX 4060 Ti de 16 GB o una RTX 4070.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base (arquitectura, contexto) que permitan una comparativa rigurosa con alternativas. Se indica "no disponible" para los campos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Orvena-1.1-4B (este) | 4,33B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base; se recomienda evaluar en el dominio de uso antes de produccion.
- Riesgo de alucinacion inherente a modelos de 4B: la capacidad de razonamiento y la fidelidad factica son limitadas en comparacion con modelos de mayor tamano.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar conversaciones o documentos largos.
- Aunque se listan 30 idiomas, no se especifica el nivel de competencia por idioma; el rendimiento en idiomas distintos del ingles puede ser desigual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Orvena/Orvena-1.1-4B) debe verificarse por si impone restricciones adicionales no reflejadas en la cuantizacion.
- La cuantizacion Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El modelo esta optimizado para tool use, pero no se documentan tasas de exito en function calling; conviene validar el formato de las llamadas a herramientas.
- La fecha de creacion del repositorio (2026-11-28) es posterior a la fecha actual de referencia habitual; verificar la vigencia y procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Orvena-1.1-4B-GGUF
- Modelo base: https://huggingface.co/Orvena/Orvena-1.1-4B
- Licencia del modelo base: https://huggingface.co/Orvena/Orvena-1.1-4B/blob/main/LICENSE
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Orvena-1.1-4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Orvena-1.1-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
