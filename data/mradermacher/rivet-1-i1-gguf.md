# mradermacher/rivet-1-i1-GGUF

## Resumen

Rivet-1 es un modelo de lenguaje multimodal desarrollado por el usuario philbert440 y distribuido en formato GGUF por mradermacher. Se presenta como un modelo orientado a tareas de memoria de agente (agent-memory) y trabajador de memoria (memory-worker), con etiquetas que apuntan a un uso como componente de sistemas de agentes con índice de decisiones (decision-index). El modelo base cuenta con 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones) y se distribuye bajo licencia Apache 2.0.

Esta ficha corresponde especificamente al repositorio de cuantizaciones GGUF generadas por mradermacher, que incluye un conjunto amplio de variantes con cuantizacion ponderada por imatrix, desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB). El repositorio tambien incluye el fichero imatrix empleado para generar las cuantizaciones y remite a un repositorio estatico separado para las cuantizaciones no ponderadas y los ficheros mmproj de vision.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~56B en hardware de consumo mediante cuantizaciones agresivas, aunque con las contrapartidas de calidad que ello implica. La informacion publica disponible sobre arquitectura, entrenamiento, contexto y benchmarks es muy limitada: la model card del repositorio de cuantizacion no incluye estos datos, por lo que buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas sugieren variante MoE tipo qwen4-moe, sin confirmar) |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (ponderadas con imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); safetensors en el modelo base |
| Tamano del repositorio | 697,8 GB |
| Modelo base | philbert440/rivet-1 |
| Cuantizador | mradermacher (imatrix / weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card del repositorio de cuantizacion. Las etiquetas del modelo incluyen referencias a "qwen4-moe", "halo", "white-circle", "multimodal", "agent-memory", "memory-worker" y "decision-index", lo que sugiere un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales y un diseno orientado a tareas de memoria y toma de decisiones en agentes. Sin embargo, estos terminos no vienen acompanados de especificaciones tecnicas verificables en la informacion proporcionada, por lo que deben tratarse como indicios y no como datos confirmados.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card del repositorio de cuantizacion se limita a describir el proceso de cuantizacion: cuantizaciones ponderadas mediante fichero imatrix, generadas con la herramienta de mradermacher, y remite al repositorio estatico para las variantes no ponderadas y los ficheros mmproj de vision. No se documentan innovaciones arquitectonicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Capacidades multimodales: la model card indica explicitamente que es un modelo de vision ("This is a vision model"), con ficheros mmproj disponibles en el repositorio estatico.
- Orientacion a memoria de agente ("agent-memory", "memory-worker"): el modelo esta etiquetado para tareas de gestion de memoria en sistemas de agentes.
- Indice de decisiones ("decision-index"): etiqueta que sugiere soporte para mecanismos de decision en pipelines de agentes.
- Compatibilidad con endpoints ("endpoints_compatible"): el repositorio esta preparado para su uso mediante endpoints compatibles.
- Capacidades multilingues: la model card solo declara ingles ("en"); no hay evidencia de soporte multilingue amplio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de ~56B en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 (entre 22,8 GB y 31,5 GB), es posible ejecutar el modelo en GPUs con 24-32 GB de VRAM o en configuraciones con offload a CPU, algo inviable con los pesos en safetensors completos.
- Sistemas de agentes con memoria persistente: las etiquetas "agent-memory" y "memory-worker" apuntan a un uso como componente encargado de almacenar, resumir y recuperar informacion de contexto en agentes multi-turno; el modelo se integraria como trabajador de memoria dentro de un pipeline de agente mas amplio.
- Indice de decisiones en flujos automatizados: la etiqueta "decision-index" sugiere su uso para clasificar o priorizar decisiones dentro de un sistema de agentes, por ejemplo para enrutar tareas o seleccionar acciones.
- Procesamiento de documentos con componente visual: al ser un modelo de vision, puede emplearse para tareas que combinen texto e imagen (descripcion de capturas, extraccion de informacion de documentos escaneados), usando los ficheros mmproj del repositorio estatico.
- Experimentacion e investigacion con cuantizaciones: el repositorio incluye el fichero imatrix y 23 variantes de cuantizacion, lo que permite estudiar el impacto de la cuantizacion en la calidad para un modelo de este tamano, comparando IQ frente a K-quants.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y el unico idioma declarado (en) lo hacen adecuado para prototipos de chat en ingles desplegados con llama.cpp u Ollama en estaciones de trabajo.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar las distintas variantes (Q4_K_M, IQ4_XS, Q5_K_M, Q6_K) para medir la degradacion de perplejidad y calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones con otros modelos. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S / IQ1_M: ~20,8-21,6 GB de pesos; requiere al menos ~24 GB de VRAM para caber con contexto reducido.
  - IQ2_XXS a IQ2_M: ~22,8-25,0 GB.
  - IQ3_XXS a Q3_K_L: ~26,9-31,5 GB.
  - IQ4_XS a Q4_K_M: ~32,0-37,0 GB.
  - Q5_K_S / Q5_K_M: ~41,1-41,9 GB.
  - Q6_K: ~52,0 GB.
- GPU recomendadas:
  - Q4_K_M o inferiores: RTX 4090 (24 GB) con contexto limitado o cuantizaciones IQ2/IQ3; RTX 3090 (24 GB) en las mismas condiciones.
  - Q5_K_M y superiores: A100 40 GB, A100 80 GB, H100 80 GB.
  - Cuantizaciones IQ1/IQ2: posibles en GPUs de 24 GB con margen para contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ2/IQ3 y contexto moderado; en GPUs de 16 GB no cabe sin offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, koboldcpp). El repositorio se declara "endpoints_compatible". Para vision es necesario descargar los ficheros mmproj del repositorio estatico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion rigurosa. Como referencia estructural, el modelo base (philbert440/rivet-1) es la unica alternativa documentada, y el repositorio estatico de mradermacher (rivet-1-GGUF) ofrece cuantizaciones no ponderadas del mismo modelo.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: la model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks; cualquier evaluacion en produccion requiere validacion empirica propia.
- Modelo unicamente en ingles segun la model card; no se debe asumir soporte de castellano u otros idiomas.
- Las cuantizaciones IQ1 e IQ2 (20,8-25,0 GB) estan marcadas por el propio autor como de calidad baja o "para desesperados"; el uso en produccion deberia limitarse a Q4_K_M o superiores.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados, no es posible estimar la tasa de errores facticos.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni procesos de alineamiento, por lo que no se pueden evaluar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado conviene verificar la licencia y condiciones del modelo base philbert440/rivet-1 antes de desplegarlo.
- El repositorio de cuantizacion pesa 697,8 GB en total; descargar todas las variantes es impractical y se recomienda seleccionar una unica cuantizacion.
- Para usar las capacidades de vision es imprescindible descargar los ficheros mmproj desde el repositorio estatico, no incluidos en este repositorio.
- El modelo base tiene ~56,4B de parametros: incluso en Q4_K_M (37 GB) requiere hardware de gama alta o offload a CPU, con la consiguiente penalizacion de latencia.

## Enlaces

- Repositorio de cuantizaciones (este modelo): https://huggingface.co/mradermacher/rivet-1-i1-GGUF
- Modelo base: https://huggingface.co/philbert440/rivet-1
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/rivet-1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#rivet-1-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
