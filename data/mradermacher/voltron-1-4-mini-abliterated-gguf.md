# mradermacher/voltron-1.4-mini-abliterated-GGUF

## Resumen

Voltron-1.4-mini-abliterated-GGUF es la version cuantizada en formato GGUF del modelo Voltron-1.4-mini-abliterated, un modelo de lenguaje de aproximadamente 1.990.945.600 parametros (cerca de 2.000 millones) desarrollado originalmente por strangehuman y etiquetado con la familia lfm3 de Liquid AI. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar versiones GGUF estaticas de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia de modelos conversacionales de Liquid AI (tags lfm3, liquid) y ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que elimina o reduce la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a un espectro mas amplio de peticiones sin las negativas tipicas. Esta orientado a generacion de texto, codigo y razonamiento, con soporte declarado unicamente para ingles.

Su relevancia practica radica en que ofrece un modelo de ~2.000 millones de parametros en cuantizaciones desde 0,9 GB (Q2_K) hasta 4,1 GB (f16), lo que permite ejecutarlo en GPU de consumo, portatiles y equipos con poca VRAM. La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como lfm3 / Liquid; arquitectura concreta no especificada) |
| Parametros totales | 1.990.945.600 (~2,0 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos y tags lo asocian a la familia lfm3 de Liquid AI y a la etiqueta "liquid", lo que sugiere una arquitectura derivada de los modelos Liquid Foundation Models, pero no se especifica si se trata de un transformer clasico, una arquitectura hibrida con componentes SSM o una variante MoE. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El unico proceso diferencial documentado es la "abliteration" aplicada por strangehuman sobre el modelo original: una modificacion de los pesos que reduce la direccion de rechazo del alineamiento. La cuantizacion posterior por parte de mradermacher es estatica (sin imatrix ni weighted quants, segun indica el propio autor), generada con la version 2 del pipeline de cuantizacion y conversion desde formato Hugging Face a GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (tag "conversational").
- Generacion de codigo (tag "code").
- Razonamiento (tag "reasoning").
- Comportamiento "abliterated": responde a peticiones que el modelo alineado rechazaria, al haberse eliminado la direccion de rechazo.
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: con cuantizaciones Q4_K_M de 1,3 GB, el modelo cabe en cualquier GPU de 4 GB o superior y puede integrarse en editores o scripts de autocompletado sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: su naturaleza conversacional y su tamano (~2 B) permiten desplegar un chatbot ligero en portatiles o mini-PC con llama.cpp u Ollama.
- Investigacion sobre alineamiento y seguridad: la variante abliterated es util para estudiar como cambia el comportamiento del modelo al eliminar la direccion de rechazo, comparando respuestas frente al modelo base alineado.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion (de Q2_K a f16), lo que permite medir el impacto de la compresion en perplejidad y calidad de generacion sobre un mismo modelo.
- Razonamiento ligero en entornos con recursos limitados: para tareas de clasificacion, resumen o respuesta a preguntas simples donde no se justifica un modelo de mayor tamano.
- Despliegue en dispositivos perifericos o edge: la cuantizacion Q2_K (0,9 GB) permite ejecucion en CPU o en GPUs integradas, util para demos offline o entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar KV cache): ~0,9 GB en Q2_K, ~1,3 GB en Q4_K_M, ~1,7 GB en Q6_K, ~2,2 GB en Q8_0 y ~4,1 GB en f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4 y superiores con holgura; las cuantizaciones Q2/Q3 caben incluso en GPUs integradas o en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas; el modelo completo en f16 ocupa ~4,1 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voltron-1.4-mini-abliterated-GGUF | ~2,0 B | No disponible | lfm1.0 | GGUF | Variante abliterated, solo ingles |
| Modelo base strangehuman/voltron-1.4-mini-abliterated | ~2,0 B | No disponible | lfm1.0 | safetensors/transformers | Version sin cuantizar del mismo modelo |
| Alternativas de ~2 B (p. ej. Gemma 2 2B, Qwen2.5 1.5B) | 1,5-2,0 B | No disponible en esta ficha | Varía | GGUF/safetensors | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El proceso de abliteration elimina la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es recomendable para aplicaciones de cara al publico sin filtros adicionales.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas que requieran ventanas largas.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para uso real.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar objetivamente su rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- Riesgo de alucinacion inherente a modelos de ~2 B de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/voltron-1.4-mini-abliterated-GGUF
- Modelo base: https://huggingface.co/strangehuman/voltron-1.4-mini-abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#voltron-1.4-mini-abliterated-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
