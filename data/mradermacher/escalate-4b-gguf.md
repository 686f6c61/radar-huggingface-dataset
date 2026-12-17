# mradermacher/Escalate-4B-GGUF

## Resumen

Escalate-4B-GGUF es la version cuantizada en formato GGUF del modelo Escalate-4B, desarrollado por AceVikings y distribuida por mradermacher. Se trata de un modelo conversacional de aproximadamente 4.022 millones de parametros (4B) orientado a tareas de calibracion, prediccion selectiva y enrutamiento (routing), segun las etiquetas de la model card (white-circle-halo-competition, halo, calibration, selective-prediction, routing). El modelo base esta disponible en el repositorio AceVikings/Escalate-4B y fue entrenado o ajustado con el dataset AceVikings/escalate-data.

La relevancia de esta ficha radica en que ofrece una version cuantizada lista para inferencia local en hardware de consumo, con 12 variantes de cuantizacion que van desde 1.8 GB (Q2_K) hasta 8.2 GB (f16). Esto permite desplegar un modelo de 4B parametros en GPUs consumer y en entornos con memoria limitada, algo especialmente util para experimentacion en investigacion sobre calibracion y prediccion selectiva. La licencia Apache 2.0 facilita su uso comercial y modificacion.

La informacion disponible sobre el modelo base es limitada: no se detallan la arquitectura interna, la longitud de contexto ni los datos de entrenamiento mas alla del dataset mencionado. Esta ficha refleja unicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4B parametros, segun metadatos del Hub) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card: language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base AceVikings/Escalate-4B. Los metadatos del Hub indican que es un modelo de 4.022.468.096 parametros con libreria transformers, lo que sugiere una arquitectura transformer estandar, pero no se confirma si emplea atencion lineal, mezcla de expertos u otras innovaciones. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo se asocia al dataset AceVikings/escalate-data y a las etiquetas white-circle-halo-competition, halo, calibration, selective-prediction y routing, lo que sugiere que su entrenamiento o ajuste estuvo orientado a tareas de calibracion de confianza, prediccion selectiva (decidir cuando responder y cuando abstenerse) y enrutamiento entre modelos o expertos. No se dispone de informacion adicional sobre estos procesos.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational y language: en).
- Capacidades de calibracion y prediccion selectiva, segun las etiquetas del modelo: el modelo estaria disenado para estimar su propia confianza y decidir cuando responder o abstenerse.
- Enrutamiento (routing): posible uso para derivar consultas a otros modelos o componentes, segun las etiquetas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Prediccion selectiva en pipelines de clasificacion o QA: el modelo puede utilizarse para decidir cuando una respuesta es fiable y cuando debe escalarse a un modelo mayor o a un humano, aprovechando su orientacion a calibracion y selective-prediction. Es adecuado porque su tamano de 4B permite ejecutarlo en local con baja latencia.
- Enrutamiento de consultas entre modelos: en una arquitectura de cascada (modelo pequeno -> modelo grande), Escalate-4B puede actuar como router que decide si la consulta requiere un modelo mas capaz, gracias a la etiqueta routing y a su coste computacional reducido.
- Experimentacion en investigacion sobre calibracion: investigadores que estudian tecnicas de calibracion de confianza pueden desplegar las cuantizaciones Q4_K_M o Q8_0 en una RTX 4090 para reproducir experimentos sin depender de infraestructura cloud.
- Chat conversacional en ingles en entornos con recursos limitados: con cuantizaciones de 1.8-2.6 GB (Q2_K a Q4_K_M) el modelo cabe en GPUs consumer de 4-8 GB de VRAM, permitiendo un asistente conversacional local.
- Prototipado rapido de aplicaciones de IA en portatiles: la version Q4_K_S (2.5 GB) o Q4_K_M (2.6 GB) permite ejecutar el modelo con llama.cpp u Ollama en un portatil con GPU integrada o discreta de gama media.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en tareas de calibracion y routing, util para decidir el compromiso calidad/tamano en produccion.
- Generacion de texto en ingles para tareas de bajo riesgo: resumenes, reescritura o respuestas conversacionales donde la licencia Apache 2.0 permite uso comercial sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la version GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calibracion o routing, y no se dispone de datos del modelo base AceVikings/Escalate-4B en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, con overhead de contexto): Q2_K ~2.0-2.5 GB; Q3_K_S ~2.2-2.7 GB; Q3_K_M ~2.4-2.9 GB; Q3_K_L ~2.5-3.0 GB; IQ4_XS ~2.6-3.1 GB; Q4_K_S ~2.7-3.2 GB; Q4_K_M ~2.8-3.3 GB; Q5_K_S ~3.1-3.6 GB; Q5_K_M ~3.2-3.7 GB; Q6_K ~3.6-4.1 GB; Q8_0 ~4.6-5.1 GB; f16 ~8.4-9.0 GB. Los rangos son estimaciones a partir del tamano de fichero indicado en la model card, anadiendo overhead de contexto y buffers.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q2_K-Q4_K_M (por ejemplo, GTX 1650 4GB, RTX 3050 6GB, RTX 4060 8GB). Para Q8_0 se recomienda 6-8 GB (RTX 3060 12GB, RTX 4070). Para f16 se recomienda 10-12 GB (RTX 3080 10GB, RTX 4070 Ti). En entornos de servidor, A100, H100 o L40S son sobredimensionadas para un modelo de 4B, pero permiten alto throughput con batching.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas de VRAM usando cuantizaciones Q2_K a Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (si se convierte a safetensors). El modelo base en transformers puede servirse con vLLM o TGI en formato original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B en Q4_K_M, en una RTX 4090 se suelen alcanzar decenas de tokens por segundo, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de benchmarks que permitan una comparativa rigurosa. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar de la familia Llama/Qwen, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Escalate-4B-GGUF (este) | ~4B | no disponible | Apache 2.0 | Si (12 cuantizaciones) | Orientado a calibracion, selective-prediction y routing; solo ingles |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | Si (amplia comunidad) | Multilingue, benchmarks publicados |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | Si (amplia comunidad) | Multilingue, benchmarks publicados |
| Phi-3.5-mini | 3.8B | 128K | MIT | Si (amplia comunidad) | Multilingue, benchmarks publicados |

La comparativa de rendimiento real no esta disponible; la ventaja diferencial de Escalate-4B es su enfoque declarado en calibracion y routing, y su licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada. Al estar entrenado solo en ingles, es probable que presente sesgos propios de datos en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; en un modelo de 4B el riesgo es relevante y debe mitigarse con verificacion externa, especialmente en tareas de calibracion donde la confianza estimada puede estar mal calibrada.
- Limitaciones de contexto o idioma: la model card indica exclusivamente ingles (language: en); no se garantiza soporte de otros idiomas. La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; no hay restricciones adicionales conocidas. La licencia de los pesos del modelo base debe verificarse en AceVikings/Escalate-4B.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad y, en particular, la calibracion de confianza, que es el proposito declarado del modelo; para tareas de selective-prediction se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix no estan disponibles segun la model card. No hay informacion sobre el tokenizador, plantilla de chat ni formato de prompt, por lo que debe consultarse el modelo base antes de integrarlo.
- El repositorio ocupa 36.4 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Escalate-4B-GGUF
- Modelo base: https://huggingface.co/AceVikings/Escalate-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AceVikings/escalate-data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Escalate-4B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
