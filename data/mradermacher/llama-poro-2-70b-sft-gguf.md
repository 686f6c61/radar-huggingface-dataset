# mradermacher/Llama-Poro-2-70B-SFT-GGUF

## Resumen

Llama-Poro-2-70B-SFT-GGUF es la version cuantizada en formato GGUF del modelo LumiOpen/Llama-Poro-2-70B-SFT, un modelo de lenguaje de 70.553.706.496 parametros desarrollado por LumiOpen (proyecto finlandes de modelos abiertos) y publicado originalmente en septiembre de 2025. Esta variante concreta ha sido generada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y su proposito es facilitar la ejecucion del modelo en hardware de consumo y en entornos de inferencia local mediante llama.cpp y herramientas compatibles.

El modelo se basa en la arquitectura Llama 3.3 (asi lo indica la licencia llama3.3 y el tag base_model), con un enfoque claro en fines y ingles (fi, en), lo que lo convierte en una opcion relevante para aplicaciones en lengua finesa, un nicho con relativamente pocos modelos de gran tamano disponibles. Ha sido ajustado con instrucciones (SFT) sobre el dataset LumiOpen/poro2-instruction-collection, lo que lo orienta a tareas conversacionales y de seguimiento de instrucciones.

La relevancia actual de esta ficha radica en que ofrece una via practica de desplegar un modelo de 70B en formato GGUF con multiples niveles de cuantizacion (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB), permitiendo a desarrolladores e investigadores evaluar el modelo sin necesidad de infraestructura de GPU de datacenter. El repo acumula 120 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion aun temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.3 (segun licencia y modelo base) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | fines (fi), ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (transformers library declarada, pero pesos en GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la referencia al modelo base LumiOpen/Llama-Poro-2-70B-SFT y a la licencia llama3.3, lo que apunta a una arquitectura transformer decoder-only de la familia Llama 3.3 con 70.553.706.496 parametros. No se especifican en la informacion proporcionada el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la longitud de contexto nativa.

En cuanto al entrenamiento, la model card indica que el modelo base fue ajustado con instrucciones (SFT) sobre el dataset LumiOpen/poro2-instruction-collection, orientado a fines e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores. Esta variante GGUF es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) del modelo base, sin reentrenamiento adicional; el autor indica ademas que existen cuantizaciones con imatrix en un repositorio separado (Llama-Poro-2-70B-SFT-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en fines e ingles, con ajuste especifico para seguir instrucciones (SFT sobre poro2-instruction-collection).
- Razonamiento y respuesta a instrucciones multi-turno en el ambito conversacional (tag "conversational").
- Capacidades multilingues limitadas a fines e ingles segun los metadatos del modelo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en plataformas de inferencia que aceptan GGUF.

## Casos de uso

- Atencion al cliente en fines: el modelo puede gestionar conversaciones multi-turno en lengua finesa gracias a su ajuste SFT sobre instrucciones; es adecuado para entornos nordicos donde escasean modelos grandes nativos en finlandes.
- Asistentes conversacionales bilingues fi/en: util para productos que atienden a usuarios fineses e internacionales con un unico modelo, evitando mantener dos despliegues separados.
- Generacion de contenido y redaccion asistida en finlandes: el modelo puede redactar, resumir y reescribir textos en fines, un caso de uso poco cubierto por modelos mainstream.
- Procesamiento de documentacion tecnica y legal en fines: con cuantizaciones Q4_K_M o superiores (42,6 GB) se puede desplegar en servidores con 2x RTX 4090 o una A100 80GB para tareas de extraccion y resumen.
- Investigacion linguistica y evaluacion de modelos nordicos: investigadores pueden comparar el rendimiento de un 70B ajustado en fines frente a modelos multilingues genericos usando las distintas cuantizaciones GGUF.
- Despliegue local en estaciones de trabajo: mediante llama.cpp u Ollama con cuantizaciones Q2_K (26,5 GB) o Q3_K_S (31,0 GB) se puede ejecutar en workstations con 32-48 GB de RAM/VRAM, aunque con perdida de calidad.
- Fine-tuning ligero o evaluacion de pipelines: al estar en GGUF, sirve para probar pipelines de inferencia (prompting, plantillas de chat) antes de invertir en el modelo completo en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 26,5 GB; Q3_K_S 31,0 GB; Q3_K_M 34,4 GB; Q3_K_L 37,2 GB; IQ4_XS 38,4 GB; Q4_K_S 40,4 GB; Q4_K_M 42,6 GB; Q5_K_S 48,8 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB; Q8_0 75,1 GB.
- GPU recomendadas: para Q4_K_M (42,6 GB) se necesita al menos una A100 80GB o dos RTX 4090 (24 GB cada una) con reparto de capas; para Q6_K y Q8_0 se recomienda A100 80GB o H100.
- Cabe en GPU de consumo: Q2_K (26,5 GB) y Q3_K_S (31,0 GB) pueden ejecutarse en una RTX 4090 24GB solo con offload parcial a RAM del sistema; en estaciones con 32-64 GB de RAM y GPU de 24 GB es viable con llama.cpp usando capas en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada. No se documenta soporte nativo en vLLM o TGI para este formato concreto en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-Poro-2-70B-SFT-GGUF (este) | 70,55B | no disponible | fi, en | llama3.3 | GGUF |
| Llama 3.3 70B Instruct | ~70B | no disponible | multilingue | llama3.3 | safetensors, GGUF |
| Poro 2 34B (LumiOpen) | ~34B | no disponible | fi, en | no disponible | safetensors, GGUF |

La comparativa se limita a lo que la informacion permite afirmar: este modelo comparte familia y licencia con Llama 3.3 70B, pero se diferencia por su ajuste especifico en fines. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Idiomas limitados a fines e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de 70B ajustados con SFT, sin datos publicados sobre mitigaciones (RLHF/DPO no documentados).
- Las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q6_K/Q8_0 para maxima calidad.
- Licencia llama3.3: implica restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de produccion; no es una licencia permisiva tipo Apache 2.0.
- No se documentan capacidades de tool calling ni agentes, por lo que no es adecuado para pipelines agenticos sin validacion previa.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos largos sin verificacion empirica.
- Adopcion muy baja (120 descargas, 0 likes) y actualizacion reciente; no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-Poro-2-70B-SFT-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Llama-Poro-2-70B-SFT
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama-Poro-2-70B-SFT-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-Poro-2-70B-SFT-GGUF
- Dataset de instrucciones: https://huggingface.co/datasets/LumiOpen/poro2-instruction-collection
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
