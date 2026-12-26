# mradermacher/Themis-3B-FP32-i1-GGUF

## Resumen

Themis-3B-FP32-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base TitleOS/Themis-3B-FP32. Se trata de un modelo de 3.402.836.480 parametros (~3,4 mil millones) orientado a tareas auxiliares dentro de un flujo de tipo agente, segun las etiquetas declaradas por el autor del modelo: hermes-agent, hermes, auxiliary, title-summarization y command-approval. Es decir, el modelo no esta pensado como un asistente conversacional generalista de proposito general, sino como un componente de apoyo para subtareas concretas: resumir titulos de conversaciones y aprobar o denegar comandos en un entorno de agente.

El paquete es relevante por tres motivos. Primero, permite ejecutar un modelo de 3,4B parametros en hardware de consumo gracias a las cuantizaciones desde 0,9 GB (IQ1_S) hasta 2,9 GB (Q6_K). Segundo, los ficheros son cuantizaciones i1 (imatrix) de mradermacher, generadas con un fichero imatrix propio para mejorar la calidad respecto a cuantizaciones estaticas equivalentes. Tercero, el repositorio incluye una matriz amplia de tipos de cuantizacion (Q2 a Q6, IQ1 a IQ4, Q4_0, Q4_1) para elegir el equilibrio tamano/calidad.

Las etiquetas indican ingles como unico idioma declarado. La licencia es "other", sin detalle adicional en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; no se detalla si es transformer denso, MoE u otra variante) |
| Parametros totales | 3.402.836.480 (~3,4B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | other (sin detalle adicional disponible) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base TitleOS/Themis-3B-FP32. Los metadatos declaran el identificador de libreria transformers y un total de 3.402.836.480 parametros, pero no se especifica si se trata de un transformer denso, un mixture of experts o una arquitectura hibrida, ni se informa del numero de capas, dimension de atencion o ventana de contexto nativa.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas de la model card (hermes-agent, hermes, auxiliary, title-summarization, command-approval) sugieren un ajuste orientado a tareas auxiliares de agente, pero no se aporta detalle metodologico. La cuantizacion es obra de mradermacher mediante un proceso i1 (imatrix) con fichero imatrix propio incluido en el repositorio, marcado en los comentarios de la card como quantize_version 2 y output_tensor_quantised 1.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tareas auxiliares.
- Resumen y generacion de titulos de conversacion (tag title-summarization).
- Aprobacion o evaluacion de comandos dentro de un flujo de agente (tag command-approval).
- Integracion en pipelines de agentes Hermes como componente auxiliar.
- Ejecucion local con llama.cpp y otros runtimes compatibles con GGUF.
- Soporte de cuantizacion agresiva hasta IQ1_S (~0,9 GB) para entornos muy limitados.
- Capacidades de tool calling, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de titulos de conversacion en un asistente: el modelo se usaria como componente auxiliar que recibe el historial de una conversacion y devuelve un titulo corto, una tarea coherente con su etiqueta title-summarization y para la que un modelo de 3,4B cuantizado es suficiente.
- Aprobacion de comandos en un agente: en un orquestador Hermes, el modelo evaluaria comandos propuestos por el agente principal para decidir si se ejecutan, actuando como filtro de seguridad ligero y de baja latencia.
- Despliegue en portatiles o equipos sin GPU dedicada: con las cuantizaciones Q4_K_M (~2,2 GB) o Q5_K_M (~2,5 GB) el modelo cabe en memoria RAM de sistema y puede ejecutarse en CPU con llama.cpp.
- Entornos con memoria muy restringida: las cuantizaciones IQ1_S (~0,9 GB) e IQ2 (~1,1-1,3 GB) permiten ejecutar el modelo en dispositivos edge o contenedores con poca RAM, a costa de calidad.
- Prototipado rapido de agentes: al ser un modelo pequeno y de licencia permisiva en apariencia, se puede usar en pruebas de integracion de agentes antes de escalar a modelos mayores.
- Clasificacion y enrutado de subtareas: por su etiqueta auxiliary, el modelo puede emplearse para decidir que subtarea aplicar a una consulta (resumen, aprobacion, etc.) dentro de un pipeline mayor.
- Evaluacion offline en CI: al ser GGUF y ligero, puede empaquetarse en imagenes de test para validar promptings y flujos de agente sin depender de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - IQ1_S ~0,9 GB; IQ1_M ~1,0 GB; IQ2_XXS ~1,1 GB; IQ2_XS ~1,2 GB; IQ2_S/IQ2_M ~1,3 GB.
  - Q2_K_S ~1,4 GB; Q2_K/IQ3_XXS ~1,5 GB; IQ3_XS ~1,6 GB; Q3_K_S/IQ3_S/IQ3_M ~1,7 GB; Q3_K_M ~1,8 GB; Q3_K_L/IQ4_XS ~2,0 GB.
  - IQ4_NL/Q4_0/Q4_K_S ~2,1 GB; Q4_K_M ~2,2 GB; Q4_1 ~2,3 GB; Q5_K_S/Q5_K_M ~2,5 GB; Q6_K ~2,9 GB.
- GPU recomendadas: no disponible. Por tamano, cabe en cualquier GPU consumidora con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070), y en GPUs de datacenter (A100, H100) sin problema, aunque estan sobredimensionadas para este modelo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU dedicada actual con al menos 4 GB de VRAM; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y en general cualquier runtime compatible con GGUF. La model card tambien menciona transformers para el modelo base FP32.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoria.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el comportamiento en castellano no esta garantizado.
- Licencia: "other" sin texto adicional en la informacion disponible; antes de usar en produccion comercial hay que revisar los terminos del modelo base TitleOS/Themis-3B-FP32.
- Modelo auxiliar: las etiquetas indican uso como componente auxiliar (titulos, aprobacion de comandos); no esta pensado para tareas generalistas de razonamiento o generacion compleja.
- Alucinacion: riesgo existente como en cualquier LLM de 3,4B; no se han publicado evaluaciones de fiabilidad.
- Cuantizaciones muy agresivas (IQ1, IQ2, Q2_K_S): la propia model card las marca como "for the desperate", "very low quality" o "lower quality"; no son recomendables para produccion.
- Ventana de contexto y arquitectura interna no documentadas: hay que consultar el modelo base para confirmar limites de contexto.
- No se han publicado benchmarks ni evaluaciones de seguridad; falta informacion para tareas sensibles.

## Enlaces

- https://huggingface.co/mradermacher/Themis-3B-FP32-i1-GGUF
- https://huggingface.co/TitleOS/Themis-3B-FP32
- https://hf.tst.eu/model#Themis-3B-FP32-i1-GGUF
- https://huggingface.co/mradermacher/Themis-3B-FP32-GGUF
- https://huggingface.co/mradermacher/model_requests
- https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- https://www.nethype.de/huggingface_embed/quantpplgraph.png
