# mradermacher/Certiflight-1.7B-GGUF

## Resumen

Certiflight-1.7B-GGUF es la version cuantizada en formato GGUF de Certiflight-1.7B, un modelo de lenguaje de 1.720.574.976 parametros (~1,7B) orientado a ingenieria y aerospacial, desarrollado originalmente por Apheironn (modelo base Apheironn/Certiflight-1.7B) y cuantizado por mradermacher. La model card lo etiqueta con las areas engineering, aerospace, grpo, distillation y reasoning, y lo entrena sobre el dataset Apheironn/certiflight-v0.

El modelo resuelve la necesidad de un LLM pequeno, especializado y ejecutable en hardware asequible para tareas de ingenieria y aerospacial con capacidades de razonamiento. Su relevancia actual reside en que combina un tamano de 1,7B parametros con tecnicas de destilacion y GRPO (Group Relative Policy Optimization), lo que lo hace desplegable en GPU de consumo y entornos con recursos limitados.

Esta ficha documenta la distribucion GGUF publicada por mradermacher el 23 de diciembre de 2026, que incluye 12 variantes de cuantizacion en un repositorio de 16,0 GB, bajo licencia Apache 2.0 y con compatibilidad declarada con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no especificada en la model card); se infiere de tags: grpo, distillation, reasoning. No disponible el detalle arquitectonico |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (en) segun la model card; el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas; repo de 16,0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de las etiquetas engineering, aerospace, grpo, distillation y reasoning. El nombre y los 1,72B de parametros apuntan a un transformer de tamano 1,7B, aunque no se proporcionan datos de capas, dimensiones, atencion, ni tipo de tokenizador.

En cuanto al entrenamiento, se indica que el modelo se entreno sobre el dataset Apheironn/certiflight-v0 y que emplea tecnicas de destilacion y GRPO (una variante de optimizacion por politica relativa de grupo, habitual en entrenamiento con refuerzo y recompensas). No se facilitan numeros de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO adicional. La cuantizacion GGUF corre a cargo de mradermacher, con cuantizaciones estaticas; la model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional: el tag conversational indica soporte de dialogos multi-turno.
- Razonamiento: etiquetado como reasoning y entrenado con GRPO, orientado a tareas de razonamiento tecnico.
- Especializacion en ingenieria y aerospacial: los tags engineering y aerospace indican un enfoque de dominio sobre el dataset certiflight-v0.
- Codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Agentes y multi-step reasoning: el tag reasoning sugiere capacidad de razonamiento, pero no se detalla soporte de agentes ni multi-step.
- Multilingue: limitado a ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante endpoints compatibles.

## Casos de uso

- Asistente tecnico de ingenieria aerospacial: el modelo puede responder consultas de dominio sobre normativa, procedimientos o especificaciones gracias a su entrenamiento sobre el dataset certiflight-v0 y su orientacion a aerospace. Su tamano de 1,7B permite despliegue economico en estaciones de trabajo tecnicas.
- Generacion de documentacion de ingenieria: puede redactar y resumir fichas, procedimientos y reportes tecnicos en ingles, integrándose en flujos de documentacion interna.
- Prototipado rapido en entornos locales: al ofrecerse en cuantizaciones Q4_K_S/Q4_K_M (1,2 GB), puede ejecutarse en portatiles y GPU de consumo para pruebas de concepto antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion de textos tecnicos: su especializacion permite extraer parametros, referencias o requisitos de documentos de ingenieria, con razonamiento encadenado para validar coherencia.
- Chatbot de soporte interno en entornos con recursos limitados: la ventana conversacional y el formato GGUF permiten servir asistencia en intranet mediante llama.cpp u Ollama sin GPU dedicada.
- Evaluacion de modelos destilados: como ejemplo de pipeline destilacion + GRPO + cuantizacion GGUF, resulta util para investigadores que comparan tecnicas de ajuste de modelos pequenos en dominios verticales.
- Inferencia enel borde (edge) para ingenieria de campo: su huella de 0,9-1,4 GB en cuantizaciones bajas permite ejecutar respuestas sobre equipos portatiles in situ, aunque la calidad cae en Q2_K/Q3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun variante GGUF): Q2_K ~0,9 GB; Q3_K_S/M ~1,0 GB; Q3_K_L e IQ4_XS ~1,1 GB; Q4_K_S/M ~1,2 GB; Q5_K_S ~1,3 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,5 GB. A esto se suma la memoria para contexto y overhead del runtime.
- GPU recomendadas: no hay recomendacion oficial; por tamano, cualquier GPU con >=2-4 GB de VRAM es suficiente. En el ambito profesional, A100/H100 resultan sobredimensionadas; son mas adecuadas RTX 4090, RTX 3060/3070/4060, o incluso iGPU con suficiente memoria compartida.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna con 4 GB o mas de VRAM para las cuantizaciones Q4-Q8; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la model card indica endpoints_compatible. vLLM y TGI no se mencionan para este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables explicitamente documentados en la informacion proporcionada. Como referencia general de la categoria (LLMs de ~1,7B, licencia permisiva, formato GGUF) se citan a continuacion, sin datos de rendimiento verificado para Certiflight:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Certiflight-1.7B-GGUF | 1,72B | no disponible | Apache 2.0 | Si (12 variantes) | Especializado en engineering/aerospace, destilacion + GRPO |
| Modelos genericos de ~1,5B-2B | ~1,5-2B | no disponible | variable | Si | Categoria similar de tamano; sin datos de comparacion en la informacion disponible |

La comparativa cuantitativa con alternativas concretas queda como no disponible al no existir benchmarks publicados para este modelo en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al estar entrenado solo en ingles y en un dominio muy especifico (aerospace/engineering), es probable un sesgo de dominio y limitaciones fuera de el. No disponible su evaluacion.
- Riesgo de alucinacion: como todo LLM de 1,7B, el riesgo de inventar datos tecnicos es relevante, especialmente en dominio normativo aerospacial, donde los errores tienen consecuencias graves. No se han publicado evaluaciones de fiabilidad.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto no esta especificada, lo que impide garantizar tareas de contexto largo.
- Restricciones de licencia: licencia Apache 2.0, permisiva para uso comercial; no obstante, la model card no especifica condiciones adicionales ni datos de atribucion del dataset certiflight-v0. Conviene verificar la licencia del dataset y del modelo base antes de un despliegue comercial.
- Caveats de produccion: las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_S/Q4_K_M o superiores. La model card advierte que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. No hay benchmarks publicados que avalen el rendimiento en produccion.
- Al tratarse de una cuantizacion, los resultados pueden diferir del modelo base Apheironn/Certiflight-1.7B en precision.
- Edad del repositorio: creado el 23 de diciembre de 2026, con muy pocas interacciones (0 likes) y sin pipeline declarado, lo que reduce la evidencia de uso en comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Certiflight-1.7B-GGUF
- Modelo base: https://huggingface.co/Apheironn/Certiflight-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Apheironn/certiflight-v0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Certiflight-1.7B-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
