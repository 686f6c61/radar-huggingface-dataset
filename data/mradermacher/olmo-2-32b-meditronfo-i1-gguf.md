# mradermacher/OLMo-2-32B-MeditronFO-i1-GGUF

## Resumen

OLMo-2-32B-MeditronFO-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante cuantizacion con matriz de importancia (imatrix), del modelo EPFLiGHT/OLMo-2-32B-MeditronFO. Se trata de un modelo de lenguaje de 32.234.279.936 parametros (aproximadamente 32,2 mil millones) especializado en dominio medico y clinico, derivado de la familia OLMo 2 de AI2 y ajustado por EPFLiGHT sobre el dataset EPFLiGHT/fully-open-meditron. La licencia Apache 2.0 y el enfasis en "fully-open" (datos, codigo y pesos abiertos) lo convierten en una alternativa interesante para investigacion clinica reproducible y despliegue en entornos con requisitos de transparencia.

El modelo esta orientado a tareas de salud: razonamiento clinico, preguntas medicas, resumen de historiales y asistencia sanitaria en ingles. Al estar cuantizado en GGUF con distintos niveles (desde IQ1_S de 7,1 GB hasta Q6_K de 26,5 GB), permite ejecutar un modelo de 32B en hardware consumer de gama alta o en servidores con una sola GPU, algo inviable con los pesos en precision completa (aproximadamente 64 GB en bf16). El repositorio ocupa 343,8 GB porque agrupa todas las variantes de cuantizacion.

La relevancia actual radica en la combinacion de tres factores: un modelo de 32B con licencia permisiva, entrenamiento completamente abierto y un amplio abanico de cuantizaciones con imatrix que facilitan el despliegue local en el ambito sanitario, donde la soberania del dato y la auditabilidad del modelo son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2, base de EPFLiGHT/OLMo-2-32B-MeditronFO); detalles finos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 32.234.279.936 (aproximadamente 32,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base esta en formato Hugging Face/transformers (safetensors) |

## Arquitectura y entrenamiento

El modelo base es EPFLiGHT/OLMo-2-32B-MeditronFO, un ajuste de dominio medico de la familia OLMo 2 de AI2 (Allen Institute for AI). OLMo 2 es una familia de transformers decoder-only disenada para ser completamente abierta: pesos, codigo de entrenamiento, datos y recetas publicados. El sufijo "MeditronFO" indica que el ajuste se realizo sobre el dataset EPFLiGHT/fully-open-meditron, orientado a contenido clinico y medico en abierto.

La model card de esta ficha (la del repositorio cuantizado) no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se ha realizado con imatrix (matriz de importancia calculada a partir de un corpus de calibracion), lo que permite que las variantes IQ y K-quant preserven mejor la calidad que una cuantizacion uniforme a igual tamano. El autor indica que las variantes i1-Q4_K_M y i1-Q4_K_S son las recomendadas en relacion calidad/tamano/velocidad, y que las variantes IQ suelen superar a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto en ingles con enfasis en dominio medico y clinico.
- Razonamiento clinico y respuesta a preguntas medicas (el tag "medical-llm" y el dataset de ajuste lo orientan a este uso).
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints y con la libreria transformers para el modelo base; las variantes GGUF son compatibles con llama.cpp y derivados.
- No se documentan capacidades de vision, audio, tool calling, agentes o modo de razonamiento extendido en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Asistencia a profesionales sanitarios en consulta: el modelo puede responder preguntas sobre guias clinicas, interacciones farmacologicas y diagnosticos diferenciales en ingles, sirviendo como apoyo documental para personal medico que necesita respuestas rapidas y auditables.
- Investigacion clinica reproducible: al ser un modelo completamente abierto (datos, codigo y pesos), permite replicar experimentos y auditar el ajuste en estudios academicos sobre IA en salud.
- Resumen de literatura medica: con una ventana de contexto suficiente (no confirmada en la informacion disponible), puede resumir articulos o notas clinicas; conviene validar la longitud de contexto antes de usarlo en documentos largos.
- Generacion de material formativo para estudiantes de medicina: redaccion de casos clinicos, preguntas tipo test y explicaciones de fisiopatologia en ingles.
- Despliegue local en entornos sanitarios con requisitos de privacidad: las variantes Q4_K_M (19,6 GB) o Q5_K_M (23,0 GB) caben en una GPU de 24 GB (RTX 4090, A5000) o en un servidor con dos GPUs consumer, permitiendo procesar datos clinicos sin salir de la infraestructura del hospital.
- Evaluacion comparativa de modelos medicos: su licencia Apache 2.0 y su caracter abierto lo hacen adecuado como baseline en benchmarks de dominio clinico frente a modelos propietarios.
- Prototipado de chatbots de triaje informativo: combinado con una capa de reglas y validacion humana, puede gestionar preguntas frecuentes de pacientes en ingles, siempre con las advertencias medicas oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y KV cache): aproximadamente 8-10 GB para i1-IQ2_XXS/IQ2_XS, 12-14 GB para cuantizaciones Q2/Q3, 18-21 GB para Q4_K_S/Q4_K_M, 23-26 GB para Q5_K_S/Q5_K_M y 27-30 GB para Q6_K. El overhead de KV cache depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M; A6000 (48 GB) o A100 40/80 GB para Q6_K con contexto amplio; configuraciones multi-GPU consumer para las variantes de mayor tamano.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; las variantes IQ2/IQ3 caben incluso en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM (vLLM requiere conversion o soporte GGUF experimental). El modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, el autor etiqueta Q4_K_M como "fast, recommended" y Q4_0 como "fast, low quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OLMo-2-32B-MeditronFO-i1-GGUF (este) | 32,2B | No disponible | Apache 2.0 | GGUF (multiples cuants) | Ajuste medico, completamente abierto |
| EPFLiGHT/OLMo-2-32B-MeditronFO (base) | 32,2B | No disponible | Apache 2.0 | Safetensors | Pesos sin cuantizar, requiere ~64 GB en bf16 |
| mradermacher/OLMo-2-32B-MeditronFO-GGUF | 32,2B | No disponible | Apache 2.0 | GGUF (cuants estaticos) | Mismo modelo con cuantizacion estatica en lugar de imatrix |
| Modelos medicos de 32B comparables (p. ej. variantes de Meditron o Llama ajustadas a dominio clinico) | ~30-34B | No disponible | Variable | Variable | No se dispone de datos concretos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos medicos de ~32B) no puede completarse con datos verificados: la informacion proporcionada solo cubre este repositorio y su modelo base. Como referencia estructural, la ventaja diferencial de esta ficha frente a cuantizaciones estaticas del mismo modelo es el uso de imatrix, que segun el autor suele mejorar la calidad a igual tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado principalmente con datos en ingles, es probable que presente sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion: como cualquier LLM de 32B, puede generar afirmaciones clinicas incorrectas con apariencia de verosimilitud; en dominio medico esto es critico y exige validacion humana y avisos legales claros.
- Limitaciones de contexto o idioma: solo se declara ingles; no hay datos sobre longitud de contexto maxima, lo que limita su uso en historiales clinicos extensos sin verificar previamente la ventana real.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero no exime del cumplimiento de normativas sanitarias (MDR, RGPD, HIPAA) ni de las responsabilidades de uso clinico.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q2) degradan notablemente la calidad y no son recomendables para tareas clinicas; el autor recomienda Q4_K_M o superiores. El repositorio ocupa 343,8 GB, por lo que conviene descargar solo la variante necesaria. No hay benchmarks publicados que respalden el rendimiento clinico del modelo.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/OLMo-2-32B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/OLMo-2-32B-MeditronFO
- Dataset de ajuste: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/OLMo-2-32B-MeditronFO-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#OLMo-2-32B-MeditronFO-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
