# mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF

## Resumen

SuperMuse-Glimmer-1.5-Uncensored-GGUF es la distribucion en formato GGUF del modelo SuperMuse-Glimmer-1.5-Uncensored, publicado por el usuario Jiunsong y cuantizado por mradermacher. Se trata de un modelo multimodal de aproximadamente 27.850 millones de parametros (27,85 B), derivado de la familia Muse-Glimmer y etiquetado como un modelo fusionado (merged) que combina ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). El repositorio proporciona unicamente pesos cuantizados estaticos en GGUF, junto con los ficheros mmproj necesarios para la parte multimodal.

El modelo esta pensado para inferencia local y despliegue en entornos con recursos limitados, ya que ofrece cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), lo que permite ejecutarlo en GPUs de consumo con las variantes mas comprimidas. Su nombre incluye la etiqueta "Uncensored", lo que indica que el ajuste se ha realizado reduciendo o eliminando las capas de rechazo tipicas de los modelos alineados convencionalmente.

La relevancia de esta ficha radica en que el repositorio no incluye informacion detallada sobre arquitectura interna, longitud de contexto ni resultados de benchmarks; la model card se limita a listar los ficheros cuantizados y los datasets empleados en el ajuste (GSM8K, MBPP y BigBench). Por tanto, muchos apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "muse-glimmer", multimodal, transformer presumiblemente; no confirmado) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Las etiquetas del repositorio indican que pertenece a la familia "muse-glimmer", que es multimodal y que combina tecnicas de SFT (supervised fine-tuning) y reinforcement learning, ademas de ser un modelo fusionado (merged). El pipeline declarado en el Hub es "reinforcement-learning". El tamano de pesos completos es de 27,85 B parametros.

Los datasets citados en la model card son openai/gsm8k (matematicas), google-research-datasets/mbpp (programacion en Python) y tasksource/bigbench (evaluacion general). No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se emplearon tecnicas como RLHF o DPO mas alla de la mencion generica a reinforcement learning. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes junto con texto.
- Razonamiento matematico: el ajuste incluye el dataset GSM8K, orientado a problemas aritmeticos de nivel escolar.
- Generacion de codigo: el ajuste incluye MBPP, orientado a programacion en Python.
- Evaluacion general: el ajuste incluye BigBench.
- Comportamiento "uncensored": el ajuste reduce las restricciones de rechazo, lo que afecta al estilo de respuesta ante peticiones sensibles.
- No se documenta soporte explicito de tool calling, function calling, agentes o multi-step reasoning.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (17,0 GB) o Q3_K_M (13,8 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Analisis de imagenes con descripcion textual: gracias a los ficheros mmproj (2,2 GB en Q8_0), puede procesar imagenes y generar descripciones o responder preguntas sobre ellas en pipelines locales de vision-lenguaje.
- Resolucion de problemas aritmeticos: el ajuste sobre GSM8K lo hace adecuado para tareas de razonamiento matematico de nivel escolar en entornos educativos o de prototipado.
- Generacion y asistencia de codigo Python: el ajuste sobre MBPP permite usarlo como asistente de programacion basico en editores o scripts locales.
- Experimentacion con modelos "uncensored": investigadores interesados en estudiar el efecto de reducir las capas de rechazo en modelos alineados pueden usar esta variante como objeto de analisis comparativo.
- Evaluacion comparativa de cuantizaciones: al ofrecer un rango amplio de cuantizaciones (de Q2_K a Q8_0), sirve para medir el impacto de la compresion en calidad y velocidad en un modelo de ~28 B.
- Prototipado de aplicaciones multimodales offline: en entornos sin conexion o con requisitos de privacidad, el modelo permite construir demos de vision-lenguaje sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar overhead de contexto):
  - Q2_K: ~10,8 GB.
  - Q3_K_S: ~12,6 GB; Q3_K_M: ~13,8 GB; Q3_K_L: ~14,8 GB.
  - Q4_K_S: ~16,2 GB; Q4_K_M: ~17,0 GB.
  - Q6_K: ~23,0 GB.
  - Q8_0: ~29,7 GB.
  - Ficheros mmproj adicionales: 2,2 GB (Q8_0) o 3,9 GB (f16).
- GPU recomendadas: no disponibles de forma especifica en la informacion. Por tamano, las cuantizaciones Q4 requieren GPUs con al menos 17-20 GB de VRAM (por ejemplo, RTX 4090 de 24 GB o A6000), mientras que Q8_0 requiere ~30 GB (A100 40 GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: si, en las cuantizaciones Q2_K a Q4_K_M con GPUs de 12-24 GB (RTX 3060 12 GB para Q2_K, RTX 4080/4090 para Q4). Q6_K y Q8_0 no caben en GPUs de consumo de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; la model card remite a los README de TheBloke para uso de GGUF. No se documenta soporte en vLLM ni TGI para esta distribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparativa rigurosa. Como referencia estructural, el modelo tiene ~27,85 B parametros en ingles y licencia Apache 2.0, pero no se dispone de datos de contexto, benchmarks ni arquitectura para contrastarlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo ajustado en ingles y con etiqueta "uncensored", es previsible que presente sesgos propios del corpus de entrenamiento y una menor moderacion de contenido.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta disponible, por lo que no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia en el modelo base (Jiunsong/SuperMuse-Glimmer-1.5-Uncensored), ya que el repositorio cuantizado hereda la licencia del base.
- Caveats para produccion: la model card no documenta arquitectura, contexto ni evaluaciones; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria. El nombre "Uncensored" implica que el modelo puede generar contenido sensible sin filtros, lo que requiere politicas de moderacion en aplicaciones publicas. Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Modelo base: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
