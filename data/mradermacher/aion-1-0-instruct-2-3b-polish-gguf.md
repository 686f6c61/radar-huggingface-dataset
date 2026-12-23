# mradermacher/Aion-1.0-Instruct-2.3B-Polish-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Polish-GGUF es la version cuantizada en formato GGUF del modelo Aion-1.0-Instruct-2.3B-Polish, desarrollado por shefowl y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 2.288.831.488 parametros (aproximadamente 2,3B) especializado en polaco mediante continued pretraining y adaptacion linguistica, con capacidad conversacional (instruct) y soporte para ingles y polaco.

El modelo parte de una base preentrenada y se ha adaptado al polaco utilizando datasets como SlayerLab/polish-dynaword-pretraining-mix, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb-edu, seguido de un ajuste supervisado (SFT) con datos sinteticos (shefowl/polish-sft-synthetic) y evaluacion de escritura en polaco (shefowl/polish-writing-eval). Su relevancia radica en ofrecer una alternativa ligera y de licencia MIT para tareas de generacion de texto en polaco que puede ejecutarse en hardware de consumo gracias a las cuantizaciones GGUF disponibles.

La ficha se centra en la version GGUF publicada por mradermacher, que incluye 12 cuantizaciones estaticas desde Q2_K (1,1 GB) hasta f16 (4,7 GB), lo que facilita el despliegue local con llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, segun metadatos de transformers) |
| Parametros totales | 2.288.831.488 (aproximadamente 2,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se distribuye mediante la libreria transformers y que la version GGUF deriva de un proceso de conversion de tipo hf a GGUF con cuantizacion de tensores (output_tensor_quantised: 1, quantize_version: 2). El modelo es un transformer de aproximadamente 2,3B de parametros, no MoE, orientado a generacion de texto conversacional.

El entrenamiento del modelo base (shefowl/Aion-1.0-Instruct-2.3B-Polish) incluye una fase de continued pretraining y adaptacion linguistica al polaco con los datasets SlayerLab/polish-dynaword-pretraining-mix, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb-edu, seguida de una fase de ajuste supervisado (SFT) con shefowl/polish-sft-synthetic y evaluacion con shefowl/polish-writing-eval. No se especifican en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en polaco e ingles (modelo de tipo instruct).
- Capacidad de continuacion de texto y respuesta a instrucciones tras el ajuste SFT.
- Soporte multilingue limitado a polaco e ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking).
- No se documenta soporte de vision, audio ni capacidades multimodales.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.

## Casos de uso

- Generacion de texto en polaco para aplicaciones locales: el modelo puede ejecutarse en equipos de consumo con cuantizaciones Q4_K_M (1,6 GB) o Q5_K_M (1,8 GB), lo que permite generar respuestas conversacionales en polaco sin depender de servicios en la nube.
- Asistentes conversacionales en polaco: al ser un modelo instruct ajustado con datos SFT en polaco, es adecuado para chatbots de proposito general en ese idioma, con la ventaja de una licencia MIT que facilita su integracion comercial.
- Prototipado rapido de aplicaciones NLP en polaco: investigadores y desarrolladores pueden desplegar el modelo con llama.cpp u Ollama para validar hipotesis sobre generacion de texto en polaco antes de escalar a modelos mayores.
- Generacion de contenido y redaccion asistida en polaco: el modelo fue evaluado con polish-writing-eval, lo que sugiere un enfoque en tareas de escritura, aunque no se publican metricas concretas.
- Traduccion y adaptacion de textos entre polaco e ingles: al soportar ambos idiomas, puede emplearse en tareas basicas de traduccion o reformulacion, siempre con revision humana dada la ausencia de benchmarks publicados.
- Educacion y experimentacion en adaptacion linguistica: el modelo sirve como caso de estudio de continued pretraining y SFT para idiomas de recursos medios como el polaco, con datasets y proceso documentados en los metadatos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (1,1 GB) y Q3_K_S (1,3 GB) permiten ejecutar el modelo en dispositivos con poca memoria, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar cache KV ni overhead):
  - Q2_K: aproximadamente 1,1 GB.
  - Q3_K_S / Q3_K_M: aproximadamente 1,3 GB.
  - Q3_K_L: aproximadamente 1,4 GB.
  - IQ4_XS / Q4_K_S: aproximadamente 1,5 GB.
  - Q4_K_M: aproximadamente 1,6 GB.
  - Q5_K_S: aproximadamente 1,7 GB.
  - Q5_K_M: aproximadamente 1,8 GB.
  - Q6_K: aproximadamente 2,0 GB.
  - Q8_0: aproximadamente 2,5 GB.
  - f16: aproximadamente 4,7 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo, cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores, asi como en GPUs de datacenter (A100, H100) con uso sobrado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando cuantizaciones Q4_K_M o superiores; las cuantizaciones Q2_K y Q3_K_S pueden caber en GPUs con 4 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui, LM Studio). El modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Polish-GGUF | 2,3B | no disponible | pl, en | MIT | GGUF |
| Modelos comparables de ~2-3B en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (tamano similar o misma tarea de adaptacion al polaco) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K, etc.) es desconocido.
- El modelo esta especializado en polaco e ingles; su rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera limitado.
- La longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- Riesgo de alucinacion inherente a modelos de 2,3B de parametros; se recomienda revision humana en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales que no se detallan en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para esos escenarios sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Polish-GGUF
- Modelo base: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Aion-1.0-Instruct-2.3B-Polish-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
