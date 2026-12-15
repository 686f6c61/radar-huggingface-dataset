# mradermacher/Cipher-9B-GGUF

## Resumen

Cipher-9B-GGUF es la version cuantizada en formato GGUF del modelo Cipher-9B, desarrollado originalmente por Izumx y convertido a GGUF por mradermacher. Se trata de un modelo de 9.000 millones de parametros orientado a tareas agenticas, ciberseguridad y uso de herramientas (tool use), con un enfoque explicitamente "uncensored" y entrenado mediante QLoRA sobre una base de la familia Qwen 3.5. El modelo esta disenado para conversacion en ingles y ruso, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que ofrece una version lista para ejecucion local en formatos GGUF con multiples niveles de cuantizacion (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB), lo que facilita su despliegue en hardware consumer y en entornos de inferencia como llama.cpp u Ollama. El repositorio acumula 3.653 descargas, lo que indica un interes moderado de la comunidad por modelos especializados en seguridad y agentes.

No obstante, la informacion disponible es limitada: la model card del repositorio cuantizado no detalla arquitectura interna, datos de entrenamiento, benchmarks ni requisitos de hardware mas alla de los tamanos de los ficheros GGUF. Esta ficha refleja unicamente los datos verificables proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags; detalles no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es Izumx/Cipher-9B, del que se indica que pertenece a la familia Qwen 3.5 y que fue entrenado mediante QLoRA (fine-tuning eficiente con cuantizacion de bajo rango). Los tags del repositorio apuntan a un enfoque en capacidades agenticas, ciberseguridad, uso de herramientas y un comportamiento "uncensored" (sin filtros de contenido). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento agentico y ejecucion de tareas multi-paso (tag "agentic").
- Uso de herramientas y function calling (tag "tool-use").
- Aplicaciones de ciberseguridad (tag "cybersecurity").
- Comportamiento "uncensored": el autor indica ausencia de filtros de contenido, orientado a casos de uso que requieren respuestas sin restricciones editoriales.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Asistentes de ciberseguridad: el modelo esta etiquetado especificamente para tareas de seguridad, por lo que puede emplearse en analisis de vulnerabilidades, generacion de reglas de deteccion o asistencia en respuesta a incidentes, siempre con supervision humana dada la ausencia de filtros.
- Agentes automatizados con uso de herramientas: el soporte de tool calling y el enfoque agentico permiten integrarlo en pipelines que requieran invocar APIs, ejecutar comandos o encadenar acciones multi-paso.
- Automatizacion de flujos de trabajo en entornos controlados: su caracter "uncensored" lo hace adecuado para pruebas internas de red teaming o generacion de contenido tecnico sin restricciones editoriales, en entornos aislados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs consumer de gama alta (por ejemplo, RTX 4090) o incluso en CPU con llama.cpp para prototipado.
- Conversacion bilingue ingles-ruso: util para soporte tecnico o generacion de documentacion en ambos idiomas.
- Evaluacion de modelos sin censura: investigadores que estudian el comportamiento de modelos sin filtros pueden usar esta version cuantizada como referencia reproducible en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de fichero GGUF): Q2_K 4,0 GB; Q3_K_S 4,4 GB; Q3_K_M 4,8 GB; Q3_K_L 5,1 GB; IQ4_XS 5,4 GB; Q4_K_S 5,5 GB; Q4_K_M 5,8 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB. A estos tamanos hay que sumar el overhead de contexto KV cache, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones Q4-Q5 (5,5-6,6 GB) caben en GPUs consumer de 8-12 GB de VRAM; Q8_0 (9,6 GB) requiere al menos 12 GB; f16 (18 GB) requiere 24 GB o mas.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; para Q6/Q8 se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (el repositorio indica endpoints_compatible). No se menciona soporte especifico de vLLM o TGI para esta version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos de ~9B parametros de la familia Qwen 3.5 con fine-tuning QLoRA, pero no se aportan metricas que permitan una comparacion cuantitativa con alternativas como Qwen 2.5 7B/14B u otros modelos de 9B. No disponible.

## Limitaciones y advertencias

- El modelo se etiqueta como "uncensored": no incorpora filtros de contenido, lo que implica riesgos de generar respuestas inapropiadas o peligrosas si se despliega sin moderacion adicional.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como modelo de 9B, es esperable un riesgo notable en tareas factuales.
- Cobertura linguistica limitada a ingles y ruso; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar experimentalmente el limite real.
- Licencia Apache 2.0: permite uso comercial, pero el caracter "uncensored" y el enfoque en ciberseguridad pueden implicar obligaciones de cumplimiento normativo y responsabilidad legal en produccion.
- El recuento de parametros de 9B no esta verificado; el tamano del repo (81,9 GB) incluye todas las cuantizaciones y no debe usarse para inferir el tamano del modelo.
- No hay cuantizaciones imatrix/weighted disponibles, lo que puede reducir la calidad respecto a alternativas con calibracion ponderada en cuantizaciones bajas (Q2-Q3).
- Ausencia de benchmarks publicados: no es posible validar su rendimiento frente a alternativas antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Cipher-9B-GGUF
- Modelo base: https://huggingface.co/Izumx/Cipher-9B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Cipher-9B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
