# mradermacher/thorjev-1.7b-GGUF

## Resumen

thorjev-1.7b es un modelo de lenguaje de 1.707.657.216 parametros (aproximadamente 1,7 mil millones) desarrollado por francescothor1 y publicado en Hugging Face bajo licencia Apache 2.0. Esta ficha concreta, mradermacher/thorjev-1.7b-GGUF, es una recuantizacion en formato GGUF del modelo original, preparada por mradermacher para su uso con llama.cpp y herramientas compatibles. El modelo esta disenado para tareas de clasificacion y toma de decisiones tipadas (typed-decisions), segun las etiquetas de la model card, y se distribuye como adaptador LoRA fusionado sobre una base de transformers.

La relevancia de esta publicacion es practica: ofrece el modelo original en una bateria de cuantizaciones estaticas (desde Q2_K hasta f16) que permiten ejecutarlo en hardware de consumo, algo imposible con los pesos completos en precision nativa. El modelo solo declara soporte para ingles, lo que limita su alcance en entornos hispanohablantes sin ajuste adicional.

No se dispone de informacion publica sobre la arquitectura interna, el contexto maximo ni el proceso de entrenamiento en la documentacion proporcionada; la model card del repositorio GGUF es fundamentalmente una guia de cuantizaciones y remite al modelo base para los detalles tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transformers; probablemente transformer decoder-only) |
| Parametros totales | 1.707.657.216 (1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. Por el numero de parametros (1,7 B), el tag de transformers y el uso declarado de LoRA, se trata presumiblemente de un transformer decoder-only de tamano pequeno, afinado mediante LoRA sobre una base no especificada y posteriormente fusionado. El tag "typed-decisions" y "classification" sugiere que el ajuste esta orientado a tareas de decision estructurada mas que a generacion abierta pura.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como atencion lineal o decodificacion especulativa. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) y no aporta detalles sobre el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Clasificacion y toma de decisiones tipadas, segun los tags "classification" y "typed-decisions".
- Uso como adaptador LoRA sobre el modelo base francescothor1/thorjev-1.7b.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de textos cortos en ingles: el modelo puede emplearse para etiquetar documentos, tickets o mensajes en categorias predefinidas, aprovechando su ajuste orientado a decisions tipadas y su tamano reducido para inferencia de baja latencia.
- Enrutamiento de decisiones en pipelines: dado su tag "typed-decisions", encaja en la seleccion de una accion entre un conjunto cerrado (por ejemplo, elegir la rama de un flujo automatizado) con salida estructurada y verificable.
- Prototipado rapido en local: con las cuantizaciones Q4_K_M (1,2 GB) o Q5_K_M (1,4 GB) puede ejecutarse en un portatil o en una GPU de consumo para validar ideas antes de escalar a modelos mayores.
- Filtrado y moderacion preliminar: clasificar contenido en ingles como valido o invalido antes de pasarlo a un modelo mayor, reduciendo coste computacional en el pipeline.
- Asistente conversacional ligero para entornos con recursos limitados: el tag "conversational" permite mantener dialogos simples en ingles sobre CPU o GPU de gama baja, con tiempos de respuesta bajos.
- Evaluacion de tecnicas de cuantizacion: al ofrecer 12 variantes GGUF del mismo modelo, sirve para comparar calidad y rendimiento entre tipos de cuantizacion (por ejemplo, IQ4_XS frente a Q4_K_S) en un caso real de clasificacion.
- Despliegue en edge o dispositivos embebidos: con Q2_K o Q3_K_S (0,9 GB) el modelo cabe en memorias muy ajustadas, util para inferencia offline en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~0,9 GB; Q3_K_S ~0,9 GB; Q4_K_S ~1,1 GB; Q4_K_M ~1,2 GB; Q5_K_M ~1,4 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,5 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; una RTX 3060, RTX 4060 o superior ejecuta con holgura las cuantizaciones Q4_K_M y Q5_K_M. En A100 o H100 el modelo queda sobredimensionado y solo tiene sentido en despliegues masivos por GPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera latencia de pocos milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| thorjev-1.7b (este) | 1,7 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en clasificacion/typed-decisions, solo ingles |
| Qwen2.5-1.5B | 1,5 B | 32 K (segun version) | Apache 2.0 | GGUF, safetensors | Multilingue, proposito general |
| SmolLM2-1.7B | 1,7 B | 8 K (segun version) | Apache 2.0 | GGUF, safetensors | Proposito general, licencia permisiva |
| TinyLlama-1.1B | 1,1 B | 2 K | Apache 2.0 | GGUF, safetensors | Proposito general, ingles |

La comparativa es orientativa: no hay datos de rendimiento publicados para thorjev-1.7b que permitan una comparacion cuantitativa con estas alternativas. Su ventaja diferencial es la especializacion declarada en clasificacion y decisiones tipadas; su desventaja, el soporte exclusivo de ingles y la ausencia de documentacion tecnica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos en ingles, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de clasificacion conviene validar la salida contra un esquema cerrado.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto no esta publicada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base francescothor1/thorjev-1.7b, ya que la ficha GGUF no la detalla de forma independiente.
- Caveats para produccion: el repositorio GGUF no incluye informacion sobre el dataset de entrenamiento ni evaluaciones; no se recomienda su uso en produccion critica sin una evaluacion propia. Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad.
- El modelo es un recuantizado por un tercero (mradermacher) y no el original; para maxima fidelidad, usar el modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/thorjev-1.7b-GGUF
- Modelo base: https://huggingface.co/francescothor1/thorjev-1.7b
- Pagina de descargas del autor: https://hf.tst.eu/model#thorjev-1.7b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
