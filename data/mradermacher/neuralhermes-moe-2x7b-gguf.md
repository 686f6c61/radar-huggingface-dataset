# mradermacher/NeuralHermes-MoE-2x7B-GGUF

## Resumen

NeuralHermes-MoE-2x7B-GGUF es la version cuantizada en formato GGUF del modelo NeuralHermes-MoE-2x7B, un merge de tipo Mixture of Experts (MoE) con dos expertos de 7B cada uno, desarrollado originalmente por el usuario ibndias y cuantizado por mradermacher. El modelo combina aproximadamente 12.879 millones de parametros totales y esta disenado para generacion de texto en ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 4,9 GB hasta Q8_0 de 13,8 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o interfaces compatibles. Al estar bajo licencia Apache 2.0, es apto para uso comercial sin restricciones significativas.

Se trata de un modelo de nicho con poca traccion en el Hub (404 descargas y 1 like en la fecha de consulta), orientado a desarrolladores que necesitan un MoE ligero ejecutable localmente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), merge de dos expertos de 7B |
| Parametros totales | 12.879.138.816 (~12,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo es un merge de tipo Mixture of Experts con dos expertos de 7B parametros cada uno, lo que da un total de aproximadamente 12,9B parametros. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el mecanismo de enrutamiento entre expertos ni cuantos parametros se activan por token.

La cuantizacion GGUF ha sido realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado (NeuralHermes-MoE-2x7B-i1-GGUF), que segun la documentacion suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano similar. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y conversacion multi-turno (capacidad inferida por el nombre "NeuralHermes", no confirmada en la model card).
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Generacion de texto local en ingles: el modelo puede ejecutarse en equipos de consumo gracias a las cuantizaciones GGUF de 4,9 a 13,8 GB, siendo util para prototipado y experimentacion sin dependencia de la nube.
- Chat conversacional en ingles: su naturaleza de merge orientado a instrucciones (por el nombre "Hermes") lo hace adecuado para asistentes conversacionales basicos en ingles, aunque no hay benchmarks que confirmen su calidad.
- Experimentacion con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de ~12,9B parametros con dos expertos en entornos con recursos limitados.
- Despliegue en entornos con GPU de gama media: la cuantizacion Q4_K_M (7,9 GB) permite inferencia en GPUs con 8-12 GB de VRAM mediante llama.cpp.
- Integracion en pipelines de generacion de texto por lotes: al ser un modelo pequeno y con licencia Apache 2.0, puede usarse para tareas de generacion masiva en ingles sin coste de licencia.
- Base para fine-tuning o merges adicionales: al estar bajo Apache 2.0 y en formato transformers (modelo base), puede servir como punto de partida para experimentos de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB, Q4_K_M ~7,9 GB, Q8_0 ~13,8 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM usando cuantizaciones Q2_K a Q4_K_M; Q8_0 requiere ~14 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralHermes-MoE-2x7B-GGUF | ~12,9B (MoE 2x7B) | no disponible | Apache 2.0 | GGUF | Merge MoE en ingles, poca traccion |
| Mistral-7B-Instruct | ~7,2B | 32K | Apache 2.0 | GGUF/safetensors | Denso, ampliamente adoptado |
| Mixtral-8x7B-Instruct | ~46,7B (MoE) | 32K | Apache 2.0 | GGUF/safetensors | MoE mas grande y con benchmarks publicos |

No se dispone de datos de rendimiento del modelo para una comparativa cuantitativa; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que se desconoce su calidad real frente a alternativas.
- Riesgo de alucinacion no evaluado; al ser un merge sin documentacion de entrenamiento, el comportamiento en dominios especificos es incierto.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar casos de uso con contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (ibndias/NeuralHermes-MoE-2x7B) deberia verificarse por si tuviera restricciones adicionales no reflejadas en los metadatos.
- El repositorio ocupa 104,3 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Modelo de nicho con muy pocas descargas y likes; no hay garantia de mantenimiento ni soporte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NeuralHermes-MoE-2x7B-GGUF
- Modelo base: https://huggingface.co/ibndias/NeuralHermes-MoE-2x7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/NeuralHermes-MoE-2x7B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NeuralHermes-MoE-2x7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
