# mradermacher/Agent-Venus-35BA3B-i1-GGUF

## Resumen

Agent-Venus-35BA3B-i1-GGUF es la distribucion en formato GGUF del modelo Agent-Venus-35BA3B, un modelo de tipo Mixture-of-Experts (MoE) orientado a agentes, razonamiento, uso de herramientas (tool calling / function calling), control de interfaces graficas (computer-use / GUI) y seguridad. El modelo original lo publica Arun63, mientras que esta version cuantizada la genera mradermacher mediante cuantizacion con matriz de importancia (imatrix / i1). Segun los metadatos del Hub, el checkpoint contiene 56.376.690.560 parametros totales, con un nombre que sugiere aproximadamente 35B parametros activos y 3B de ellos en el bloque de vision o en el experto asociado (la nomenclatura "35BA3B" no se detalla en la informacion disponible).

Su relevancia actual radica en que combina capacidades de agente multimodal (texto, vision y GUI) con pesos abiertos bajo licencia Apache 2.0, lo que permite desplegarlo en local con llama.cpp, Ollama o servidores compatibles con la API de OpenAI. El repositorio ofrece un amplio abanico de cuantizaciones, desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), lo que facilita adaptar el consumo de memoria a hardware de consumo, estaciones de trabajo o servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal con soporte de vision |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura "35BA3B" sugiere ~35B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; tambien cuantizaciones estaticas en repositorio separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision en el repositorio estatico) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts multimodal, tal como indican las etiquetas del repositorio (`moe`, `multimodal`, `vision model`). Incluye un modulo de proyeccion visual (mmproj) que permite procesar imagenes junto con texto, y esta disenado especificamente para tareas de agente: razonamiento multi-paso, uso de herramientas, function calling, control de GUI y evaluacion de seguridad.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La cuantizacion i1 ha sido generada por mradermacher con matriz de importancia (imatrix) propia, lo que suele mejorar la calidad de cuantizaciones de baja precision respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Uso de herramientas y function calling (tool-use).
- Capacidades de agente: planificacion y ejecucion de tareas encadenadas.
- Computer-use y control de interfaces graficas (GUI).
- Capacidades multimodales: procesamiento de imagenes (modelo de vision, ficheros mmproj).
- Evaluacion y comportamiento orientado a seguridad (etiqueta `safety`).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints de la API de OpenAI (`endpoints_compatible`).
- Etiquetas think: la model card no menciona explicitamente un modo de razonamiento con etiquetas think, por lo que no se confirma su disponibilidad.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones sobre la GUI, lo que permite construir agentes de computer-use para RPA en entornos controlados.
- Asistentes de codigo con tool calling: integrado en un pipeline que exponga herramientas (ejecucion de comandos, lectura de ficheros, busqueda), el modelo puede resolver tareas de desarrollo multi-paso.
- Atencion al cliente multimodal: al aceptar imagenes y texto, puede gestionar conversaciones donde el usuario adjunta capturas de error o documentos, con la ventaja de ejecutarse en local bajo licencia Apache 2.0.
- Agentes de analisis de documentos con imagenes: extraccion de informacion de capturas, graficos o formularios combinando vision y razonamiento textual.
- Evaluacion de seguridad y red-teaming: la orientacion `safety` del modelo lo hace util como componente en pipelines de moderacion o generacion de casos de prueba para auditoria de sistemas de IA.
- Despliegue en entornos sin conexion: gracias a las cuantizaciones GGUF (desde 20,1 GB en IQ1_S), es viable ejecutarlo en estaciones de trabajo aisladas donde no se permite enviar datos a APIs externas.
- Prototipado rapido de agentes con API compatible con OpenAI: la etiqueta `endpoints_compatible` permite sustituir un endpoint remoto por una instancia local sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj):
  - IQ1_S / IQ1_M: ~20-21 GB
  - IQ2_M: ~24,4 GB
  - IQ3_M / Q3_K_M: ~28-30 GB
  - Q4_K_M: ~36,7 GB (recomendado por el autor de la cuantizacion)
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
- GPU recomendadas: A100 40/80 GB, H100, L40S o configuraciones multi-GPU para cuantizaciones altas (Q5/Q6). Para cuantizaciones Q4_K_M o inferiores, una RTX 4090 (24 GB) no es suficiente por si sola; seria necesario repartir capas entre GPU y CPU (offload) o usar dos GPU.
- Cabe en GPU de consumo: solo parcialmente. Con una RTX 4090 de 24 GB se puede ejecutar IQ2_M o IQ3_XXS con offload parcial a RAM del sistema; las cuantizaciones IQ1_S/IQ1_M caben teoricamente en 24 GB pero con calidad muy degradada. En GPUs de 16 GB o menos no es viable ni siquiera con las cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores basados en llama.cpp compatibles con la API de OpenAI. vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (esta ficha) | 56,4B totales (MoE, ~35B activos segun nombre) | no disponible | Apache 2.0 | GGUF (i1/imatrix y estatico) | Multimodal, agent, GUI, tool-use, en/zh |
| Arun63/Agent-Venus-35BA3B | 56,4B totales | no disponible | Apache 2.0 | safetensors (transformers) | Modelo base sin cuantizar del que deriva esta version |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente en la busqueda para construir una comparativa cuantitativa con modelos concretos de la misma categoria; los datos de rendimiento y contexto de las alternativas no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible; al estar entrenado principalmente en ingles y chino, es esperable un sesgo linguistico y cultural hacia esos idiomas.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de agente con acciones sobre sistemas reales.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el soporte de espanol no esta garantizado. La longitud de contexto no esta publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones del modelo base Arun63/Agent-Venus-35BA3B por si anaden terminos adicionales.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo de vision requiere los ficheros mmproj del repositorio estatico, que no estan en este repositorio i1. El uso de computer-use sobre sistemas reales exige sandboxing y supervision humana.
- El repositorio ocupa 687,6 GB en total por incluir todas las cuantizaciones; no es necesario descargarlo completo.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Agent-Venus-35BA3B-i1-GGUF
- Modelo base: https://huggingface.co/Arun63/Agent-Venus-35BA3B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Agent-Venus-35BA3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Agent-Venus-35BA3B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
