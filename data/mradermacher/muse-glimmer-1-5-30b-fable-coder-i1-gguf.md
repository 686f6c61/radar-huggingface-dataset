# mradermacher/Muse-Glimmer-1.5-30B-Fable-Coder-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-Coder (i1-GGUF) es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder. Se trata de un modelo orientado a codigo, agentes de programacion, ingenieria de software, tool calling y razonamiento, afinado presumiblemente sobre el dataset nvidia/Open-SWE-Traces. El repositorio incluye cuantizaciones ponderadas con imatrix (tipo i1), disenadas para preservar calidad en formatos de baja precision.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,9B), lo que lo situa en la gama de modelos de ~30B aptos para despliegue local en GPUs de gama alta o configuraciones multi-GPU. Su licencia Apache 2.0 y su formato GGUF lo hacen directamente consumible por llama.cpp, Ollama y otros runtimes compatibles. La model card menciona que el modelo base es de vision (mmproj), aunque los archivos mmproj se distribuyen en el repositorio de cuantizaciones estaticas, no en este.

El modelo esta etiquetado solo para ingles ("en") y tiene 0 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre longitud de contexto, arquitectura interna ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (cuantizaciones i1 con imatrix; algunos archivos disponibles listados abajo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y safetensors/transformers en el modelo base) |

Archivos cuantizados disponibles en este repositorio (segun la model card):

| Link | Tipo | Tamano (GB) | Notas |
|---|---|---|---|
| imatrix | imatrix | 0,1 | archivo imatrix para generar cuantizaciones propias |
| GGUF | i1-Q2_K | 10,8 | IQ3_XXS probablemente mejor |
| GGUF | i1-IQ3_XXS | 11,2 | calidad inferior |
| GGUF | i1-IQ3_M | 12,9 | -- |
| GGUF | i1-Q4_K_S | 16,2 | tamano/velocidad/calidad optimo |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible el detalle de la arquitectura interna del modelo (tipo de transformer, si usa atencion lineal, decodificacion especulativa u otras innovaciones). Los metadatos indican que el modelo base es un modelo de vision (la model card senala que los archivos mmproj, si existen, estan en el repositorio de cuantizaciones estaticas), pero no se especifica el codificador visual ni la configuracion del backbone de lenguaje.

En cuanto al entrenamiento, la unica informacion disponible es que el modelo se asocia al dataset nvidia/Open-SWE-Traces. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Las etiquetas sugieren un enfoque de afinado para tareas de codigo, agentes, uso de herramientas y razonamiento.

## Capacidades

- Generacion de codigo y asistencia a la programacion (etiqueta "code", "python").
- Comportamiento como agente de programacion ("coding-agent", "agent").
- Tool calling y function calling ("tool-use", "function-calling").
- Razonamiento de multiples pasos ("reasoning").
- Tareas de ingenieria de software ("software-engineering").
- Conversacion multi-turno ("conversational").
- Capacidad de vision segun la model card del cuantizador (los archivos mmproj se distribuyen en el repositorio estatico, no en este).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente de autocompletado y generacion de codigo local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de gama alta usando cuantizaciones Q4_K_S (~16,2 GB), lo que permite generar codigo Python y otros lenguajes sin enviar datos a la nube.
- Agente de ingenieria de software en pipelines de CI/CD: las etiquetas "coding-agent" y "software-engineering" indican aptitud para tareas como revisar parches, proponer correcciones o ejecutar flujos multi-paso con herramientas.
- Integracion en asistentes con function calling: el soporte de tool-use permite conectar el modelo a APIs externas, bases de datos o terminales para automatizar tareas de desarrollo.
- Razonamiento sobre repositorios: el modelo esta asociado a trazas de SWE (nvidia/Open-SWE-Traces), lo que lo hace adecuado para localizar la causa de un fallo y proponer un cambio de codigo.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y GGUF, se puede ejecutar en infraestructura propia, útil para equipos que no pueden usar servicios gestionados de terceros.
- Prototipado rapido con cuantizaciones pequenas: las variantes IQ2/IQ3 (10,8-12,9 GB) permiten probar el modelo en GPUs de 16-24 GB de VRAM, aunque con menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (según la cuantizacion): ~10,8-12,9 GB para Q2_K/IQ3 (cuantizaciones bajas), ~16,2 GB para Q4_K_S. Para Q5/Q6 el consumo crece proporcionalmente (no se listan tamanos en la model card).
- GPUs recomendadas: para Q4_K_S (~16,2 GB) se requiere al menos 24 GB de VRAM (RTX 3090/4090, A5000) o descarga parcial a CPU; para IQ3_M (~12,9 GB) caben en GPUs de 16 GB. Para maximizar calidad seria necesario Q5/Q6 con 32 GB o mas (A100 40/80 GB, H100, multi-GPU).
- Caben en GPUs de consumo: si, las cuantizaciones IQ2/IQ3 en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4080 16GB) y Q4_K_S en RTX 4090/3090 24 GB con posible offload de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con Transformers y vLLM si se dispone del formato completo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmark ni de contexto para comparar frente a alternativas concretas de la misma categoria; no disponible. Como referencia estructural, la comparativa se realizaria frente a modelos de codigo de ~30B en cuantizacion GGUF (por ejemplo, familias de codigo de 27-34B), pero no se aportan numeros en la informacion disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles ("en"); no se garantiza calidad en otros idiomas, incluido el castellano.
- No hay informacion sobre la longitud de contexto; no debe asumirse una ventana amplia en tareas que dependan de contexto largo.
- Los sesgos y el riesgo de alucinacion no estan documentados en la informacion disponible; como todo modelo de codigo, debe verificarse el codigo generado antes de fusionarlo.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de tercera parte; conviene verificar la misma licencia en el modelo base.
- Las cuantizaciones de baja precision (IQ2/IQ3) pueden degradar el rendimiento en razonamiento y tool calling; para tareas de agente se recomienda Q4_K_S o superior.
- El repositorio no incluye los archivos mmproj; si se requiere vision, deben obtenerse del repositorio de cuantizaciones estaticas.
- No hay datos de evaluacion independiente; el estado actual (0 descargas, 0 likes) sugiere un modelo recien publicado, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Fable-Coder-i1-GGUF
- Modelo base: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Fable-Coder-GGUF
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
