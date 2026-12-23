# IteraCompute/IteraCoder-2B-v3-GGUF

## Resumen

IteraCoder-2B-v3-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-2B-v3 de IteraCompute, un modelo de generacion de texto orientado a programacion y uso de herramientas (tool use) con 1.942.653.248 parametros. Deriva de la base Qwen/Qwen3.5-2B y se distribuye bajo licencia Apache 2.0, con soporte para despliegue local mediante llama.cpp, Ollama y LM Studio.

El modelo se presenta como una alternativa compacta para tareas de generacion de codigo y llamada a funciones en entornos con recursos limitados. Segun la model card del autor, alcanza un 58,33 % de Pass@1 (22,22 puntos porcentuales por encima de la base) y un 91,7 % en evaluacion de tool use, con una mejora de velocidad de 1,33x respecto a la version base. Esta version GGUF incluye tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) para adaptarse a distintos presupuestos de memoria.

Su relevancia actual radica en que permite ejecutar un modelo especializado en codigo y agentes en GPU de consumo e incluso en portatiles, manteniendo un rendimiento declarado competitivo frente a modelos de mayor tamano en tareas de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B; formato GGUF) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1261,7 MiB), Q6_K (1531,9 MiB), Q8_0 (1980,5 MiB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-2B ni del ajuste realizado por IteraCompute. El pipeline de entrenamiento se describe de forma generica en el ecosistema del autor como una combinacion de tres etapas: rsLoRA + SFT, seguido de ORPO y de Online GRPO-RLVR (aprendizaje por refuerzo con verificacion). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre la fase de alineacion para este modelo concreto.

Como innovaciones tecnicas destacables, la model card menciona la reduccion de etiquetas think (en modelos hermanos de la familia se reportan reducciones de entre el 72 % y el 73,5 %), lo que sugiere un modo de razonamiento mas conciso. No se aportan datos especificos sobre decodificacion especulativa, atencion lineal u otras optimizaciones para esta version 2B-v3.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en tareas de programacion.
- Soporte de tool calling / function calling, con un 91,7 % declarado en evaluacion de tool use.
- Capacidades de razonamiento y resolucion de problemas de matematicas (la familia reporta mejoras en tareas de Math, aunque no se dan cifras concretas para esta version 2B-v3).
- Uso en flujos de agentes y razonamiento multi-paso, segun los tags del repositorio (coding, tool-use).
- Capacidades conversacionales (tag conversational).
- Modo de razonamiento con etiquetas think, con reduccion del volumen de razonamiento respecto a versiones anteriores.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).

## Casos de uso

- Asistente de codigo en el editor: el modelo puede generar funciones y fragmentos de codigo en Python y otros lenguajes a partir de una descripcion, integrándose en extensiones de IDE mediante llama.cpp u Ollama, con una huella de memoria de entre 1,2 y 2 GB segun cuantizacion.
- Autocompletado y generacion de tests unitarios en pipelines de CI: al soportar tool calling, puede invocarse desde scripts de automatizacion para generar pruebas o parches sencillos, ejecutandose en runners con GPU modesta o incluso en CPU.
- Agentes locales de automatizacion: su soporte de function calling y razonamiento multi-paso permite construir agentes que llamen a APIs o herramientas locales en un portatil, sin depender de servicios en la nube.
- Chatbot de soporte tecnico para desarrolladores: con capacidades conversacionales y de codigo, puede responder preguntas sobre APIs y depuracion en conversaciones multi-turno, aunque limitado al ingles y a un contexto no especificado.
- Prototipado rapido en entornos sin GPU: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en CPU con llama.cpp u Ollama, adecuado para demos y pruebas de concepto en maquinas de 4-8 GB de RAM.
- Generacion de codigo en dispositivos edge: con 1,26 GB en Q4_K_M, es viable en mini-PC, Raspberry Pi de gama alta o portatiles antiguos para tareas de generacion de scripts y automatizacion ligera.
- Evaluacion de tool use en investigacion: su tamano reducido y su rendimiento declarado en tool use lo hacen util como linea base para experimentos de agentes y llamada a funciones en entornos academicos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los declarados en la model card del autor:

| Metrica | IteraCoder-2B-v3 | Base (Qwen3.5-2B) | Diferencia |
|---|---|---|---|
| Pass@1 | 58,33 % | no disponible | +22,22 pp |
| Tool-Use | 91,7 % | no disponible | no disponible |
| Velocidad | 1,33x | 1,0x (referencia) | +33 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, SWE-bench, etc.) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M, 2-2,5 GB con Q6_K y 2,5-3 GB con Q8_0, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, GTX 1660, RTX 4060, etc.); tambien funciona en A100, H100 y RTX 4090, aunque el modelo es demasiado pequeno para aprovecharlas plenamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; en Q4_K_M puede ejecutarse incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles de forma absoluta; el autor declara una mejora de 1,33x respecto al modelo base, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v3-GGUF | ~2B | no disponible | 58,33 % | Apache 2.0 | GGUF en Hugging Face |
| IteraCoder-2B-v2 | ~2B | no disponible | 47,2 % | no disponible | Hugging Face (1,23 GiB GGUF) |
| IteraCoder-4B-v2 | ~4B | no disponible | 69,4 % | no disponible | Hugging Face (2,62 GiB GGUF) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia IteraCoder y a la base Qwen3.5-2B, ya que no se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada. IteraCoder-2B-v3 supera a IteraCoder-2B-v2 en 11,13 puntos porcentuales de Pass@1 segun los datos declarados, y se situa por debajo de IteraCoder-4B-v2 (69,4 %), que ocupa un escalon superior de tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado principalmente en ingles y en codigo, puede presentar sesgos propios de los datasets de programacion (lenguajes y estilos dominantes).
- Riesgo de alucinacion: como todo modelo de ~2B parametros, es propenso a generar APIs, funciones o librerias inexistentes; se recomienda validacion humana o ejecucion de tests en produccion.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles (en); la longitud de contexto no esta especificada, lo que impide garantizar el manejo de conversaciones o ficheros extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base Qwen3.5-2B, no disponible en la informacion proporcionada.
- Caveats para produccion: los benchmarks son declarados por el autor y no verificados de forma independiente; no hay informacion sobre cuantizacion Q2/Q3 ni sobre degradacion de calidad por cuantizacion; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El modelo esta orientado a codigo y tool use; para tareas generales de conocimiento o razonamiento complejo su rendimiento no esta documentado y probablemente sea limitado por su tamano.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-2B-v3-GGUF
- Modelo base IteraCoder-2B-v3: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio IteraBot Releases: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Toolkit de entrenamiento IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion familia IteraCoder Adaptive: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
