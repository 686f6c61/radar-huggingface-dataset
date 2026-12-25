# mradermacher/Super-Carangas-0.8B-GGUF

## Resumen

Super-Carangas-0.8B-GGUF es la version cuantizada en formato GGUF del modelo Super-Carangas-0.8B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 752 millones de parametros, disenado para entornos de edge y movil, con soporte para portugues (pt-br) e ingles. El modelo base surge de una tecnica de model soup (fusion de pesos) y destilacion, orientada a obtener un modelo compacto con capacidades conversacionales.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta f16), lo que permite ejecutarlo en hardware muy limitado, desde dispositivos moviles hasta GPUs de consumo, con tamanos de archivo que van de 0,5 GB a 1,6 GB. Esto lo hace adecuado para despliegues locales sin dependencia de la nube y para aplicaciones en tiempo real en dispositivos con recursos restringidos.

La licencia Apache-2.0 facilita tanto el uso comercial como la modificacion y redistribucion, lo que reduce las barreras para su adopcion en produccion. No obstante, la informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que la evaluacion debe apoyarse en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, no confirmado) |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base. Los tags indican que se trata de un "model-soup" (fusion de pesos de varios modelos) combinado con destilacion, orientado a edge y movil, pero no se especifica el tipo de transformer, el numero de capas, las dimensiones de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La unica informacion verificable es el origen: el modelo base es Carangueijo-Labs/Super-Carangas-0.8B, y esta publicacion corresponde exclusivamente a la conversion y cuantizacion a GGUF realizada por mradermacher mediante su pipeline estandar (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en portugues (pt-br) e ingles.
- Razonamiento basico y respuesta a instrucciones, segun el tag "conversational".
- Capacidad multilingue limitada a los dos idiomas declarados (pt, en).
- Orientado a despliegue en edge y movil por su tamano reducido.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de multi-step reasoning ni de codigo o matematicas de forma especifica.

## Casos de uso

- Asistente conversacional local en dispositivos moviles: con cuantizaciones Q4_K_S o Q4_K_M de ~0,6 GB, el modelo puede ejecutarse en smartphones o tablets mediante llama.cpp, ofreciendo respuestas en portugues sin conexion a la nube.
- Chatbot de atencion al cliente en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno basicas en pt-br; su licencia Apache-2.0 permite integrarlo en productos comerciales sin restricciones de redistribucion.
- Prototipado rapido de aplicaciones de IA generativa: al ocupar menos de 1 GB en Q8_0, permite a desarrolladores probar pipelines conversacionales en portatiles sin GPU dedicada usando Ollama o llama.cpp.
- Generacion de texto en entornos con recursos restringidos (Raspberry Pi, mini-PC): la cuantizacion Q2_K o Q3_K_S (~0,5 GB) permite inferencia en CPU con memoria limitada, adecuada para tareas de generacion de texto breve.
- Filtrado y clasificacion de texto en portugues: puede emplearse como modelo de apoyo para tareas de etiquetado o resumen sencillo en pipelines de procesamiento de lenguaje natural en pt-br.
- Educacion y demos offline: su tamano y licencia permiten distribuirlo en entornos educativos o demos sin conectividad, mostrando el funcionamiento de un LLM local en portugues.
- Integracion en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse localmente, evita el envio de datos a servidores externos, util en contextos donde la confidencialidad es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,5 GB (Q2_K, Q3_K_S) y ~1,6 GB (f16), segun la cuantizacion elegida. En Q4_K_M, ~0,6 GB de pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones mas ligeras; no se requieren A100 ni H100. Una RTX 4090 o similar esta sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, etc.) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La libreria declarada es transformers, pero el formato GGUF esta orientado a llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (~0,75B), se espera inferencia en tiempo real en CPU moderna, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Super-Carangas-0.8B-GGUF | ~0,75B | no disponible | Apache-2.0 | GGUF | Portugues (pt-br) e ingles, orientado a edge |
| Alternativas de ~1B en GGUF | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos especificos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos similares (por ejemplo, Qwen2.5-0.5B, Llama-3.2-1B o Gemma-2-2B). La comparativa requeriria datos de benchmarks y contexto que no se han publicado para este modelo.

## Limitaciones y advertencias

- Ausencia de datos de arquitectura, entrenamiento y benchmarks: no es posible evaluar formalmente su calidad frente a alternativas; se recomienda validacion empirica antes de usar en produccion.
- Riesgo de alucinacion: como todo LLM de ~0,75B, la probabilidad de generar informacion incorrecta es elevada, especialmente en tareas de conocimiento factual.
- Cobertura idiomatica limitada: solo portugues (pt-br) e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede planificar su uso en tareas que requieran ventanas largas (documentos extensos, conversaciones largas).
- Capacidades avanzadas no documentadas: no hay evidencia de tool calling, agentes, vision ni modo de razonamiento; no asumir su disponibilidad.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrio rapido/calidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base (Carangueijo-Labs/Super-Carangas-0.8B) por si existieran terminos adicionales no reflejados en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: senal de que el modelo puede carecer de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Super-Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Super-Carangas-0.8B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa nethype GmbH: https://www.nethype.de/
