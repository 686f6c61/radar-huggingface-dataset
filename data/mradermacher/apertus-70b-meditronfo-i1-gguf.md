# mradermacher/Apertus-70B-MeditronFO-i1-GGUF

## Resumen

Apertus-70B-MeditronFO-i1-GGUF es la version cuantizada en formato GGUF del modelo EPFLiGHT/Apertus-70B-MeditronFO, un modelo de lenguaje de 70.599.864.384 parametros (~70,6 mil millones) especializado en dominio medico y clinico. La cuantizacion ha sido realizada por mradermacher mediante el metodo i1 (imatrix) sobre el modelo base, que a su vez deriva de la familia Apertus y ha sido adaptado con el dataset EPFLiGHT/fully-open-meditron.

El modelo esta disenado para tareas de salud y medicina: razonamiento clinico, preguntas medicas, resumen de documentacion sanitaria y asistencia en contextos de atencion medica. Su relevancia radica en que combina un modelo base de gran escala con un ajuste especifico en datos medicos de acceso abierto ("fully-open"), lo que permite desplegarlo en entornos con GPU de consumo mediante cuantizacion GGUF, algo impracticable con los pesos completos en precision original.

La licencia Apache-2.0 y el enfasis en datos abiertos lo posicionan como una alternativa auditable para investigacion clinica y desarrollo de aplicaciones sanitarias, aunque su uso en produccion medica real exige validacion adicional y supervision profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun la libreria transformers) |
| Parametros totales | 70.599.864.384 (~70,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que el modelo original se distribuye bajo la libreria transformers y que esta version ha sido convertida a GGUF con tipo de conversion "hf" y cuantizacion de tensores de salida (output_tensor_quantised: 1), lo que confirma que se parte de pesos en formato Hugging Face y se transforman con herramientas de llama.cpp.

El modelo base EPFLiGHT/Apertus-70B-MeditronFO ha sido ajustado sobre el dataset EPFLiGHT/fully-open-meditron, un corpus medico de acceso abierto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o instruction tuning. Las cuantizaciones i1 utilizan ficheros imatrix (importance matrix) para ponderar la cuantizacion por capas, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto en dominio medico y clinico: respuestas a preguntas medicas, explicacion de conceptos fisiopatologicos y terminologia sanitaria.
- Razonamiento clinico y soporte a la decision: analisis de casos descritos en texto, resumen de historiales y documentacion medica.
- Conversacion multi-turno: el repositorio incluye la etiqueta "conversational", lo que indica soporte para dialogos.
- Procesamiento de documentacion sanitaria en ingles: resumenes, extraccion de informacion y reescritura de informes.
- Capacidades generales heredadas del modelo base Apertus de 70B: generacion de texto, razonamiento y tareas de conocimiento general, aunque el ajuste medico es el foco principal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Multilingue: limitado al ingles segun los metadatos (language: en).

## Casos de uso

- Asistencia en triaje y orientacion clinica textual: el modelo puede procesar descripciones de sintomas en ingles y generar hipotesis diferenciales o recomendaciones de derivacion, aprovechando su ajuste sobre datos medicos abiertos. Debe usarse como apoyo, nunca como sustituto del juicio clinico.
- Resumen de historiales y notas clinicas: integrado en un pipeline que reciba texto de informes y devuelva resumenes estructurados, reduciendo el tiempo de revision documental en entornos de investigacion o formacion.
- Educacion medica y generacion de material formativo: generacion de explicaciones de patologias, preguntas tipo test y casos practicos para estudiantes, con la ventaja de una licencia Apache-2.0 que permite redistribucion.
- Busqueda aumentada en literatura medica (RAG): el modelo actua como generador final en un sistema RAG sobre articulos y guias clinicas, sintetizando respuestas citables a partir de fragmentos recuperados.
- Analisis de literatura y extraccion de entidades: procesamiento de articulos en ingles para extraer relaciones entre enfermedades, tratamientos y biomarcadores en proyectos de investigacion.
- Chatbot de informacion sanitaria para pacientes: despliegue en un asistente que responda preguntas frecuentes sobre condiciones y tratamientos, con avisos de responsabilidad y derivacion a profesionales.
- Evaluacion comparativa de modelos medicos: uso como referencia en benchmarks internos de dominio clinico gracias a su condicion de modelo "fully-open" y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y tamano de fichero):
  - i1-IQ1_S (15,6 GB): ~16-18 GB de VRAM, calidad muy degradada, solo para pruebas.
  - i1-IQ2_M (24,4 GB): ~26-28 GB de VRAM.
  - i1-Q3_K_M (35,7 GB): ~38-40 GB de VRAM.
  - i1-Q4_K_M (43,9 GB): ~46-48 GB de VRAM, opcion recomendada por el autor de la cuantizacion ("fast, recommended").
  - i1-Q5_K_M (50,7 GB): ~53-55 GB de VRAM.
  - i1-Q6_K (58,0 GB): ~60-62 GB de VRAM, calidad cercana a Q6_K estatico.
- GPU recomendadas: para Q4_K_M o superiores, una A100 80 GB o H100 80 GB permite cargar el modelo completo en VRAM con margen para contexto. En configuraciones multi-GPU, dos RTX 4090 (24 GB cada una) pueden ejecutar cuantizaciones IQ3/IQ4 parcialmente descargadas a CPU.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) salvo con cuantizaciones IQ2 (19-24 GB) y contexto muy reducido, con calidad comprometida. En 2x RTX 4090 es viable con Q3_K_M o IQ4_XS usando offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base EPFLiGHT/Apertus-70B-MeditronFO en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el repositorio ocupa 762,1 GB en total por incluir todas las cuantizaciones; solo es necesario descargar el fichero de la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-70B-MeditronFO-i1-GGUF (este) | ~70,6B | no disponible | Medico, ingles | Apache-2.0 | GGUF en HF |
| EPFLiGHT/Apertus-70B-MeditronFO (base) | ~70,6B | no disponible | Medico, ingles | Apache-2.0 | Safetensors en HF |
| Apertus-70B-MeditronFO-GGUF (cuantizacion estatica de mradermacher) | ~70,6B | no disponible | Medico, ingles | Apache-2.0 | GGUF en HF |
| Meditron-70B (referencia de la familia Meditron) | ~70B | no disponible en esta ficha | Medico | no disponible en esta ficha | no disponible en esta ficha |

La comparativa con modelos externos de la misma categoria (por ejemplo, Llama-3.1-70B o Qwen2.5-72B en variantes medicas) no puede elaborarse con datos verificados en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente con datos en ingles y de dominio medico, es previsible un sesgo hacia poblaciones y practicas clinicas anglosajonas.
- Riesgo de alucinacion: alto en dominio clinico, como en cualquier LLM; las cuantizaciones agresivas (IQ1, IQ2, Q2_K) incrementan la degradacion de calidad y el riesgo de respuestas incoherentes.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles ("en"); no se garantiza un buen rendimiento en castellano. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; sin embargo, el uso en aplicaciones medicas reales esta sujeto a normativas sanitarias (por ejemplo, MDR en la UE o FDA en EE. UU.) que exigen validacion clinica independiente.
- Caveat para produccion: las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) estan marcadas por el propio autor como "for the desperate", "mostly desperate" o "very low quality"; no deben usarse en entornos donde la precision importe. Para produccion se recomienda i1-Q4_K_M o superior.
- El modelo no debe utilizarse como sustituto de diagnostico o tratamiento profesional; cualquier despliegue debe incluir avisos y supervision humana.
- No hay informacion sobre soporte de tool calling, agentes o modos de razonamiento, por lo que no deben asumirse estas capacidades sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Apertus-70B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-70B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Apertus-70B-MeditronFO-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Apertus-70B-MeditronFO-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
