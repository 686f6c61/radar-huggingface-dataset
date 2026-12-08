# mradermacher/phi-4-R1-medical2-GGUF

## Resumen

phi-4-R1-medical2-GGUF es una coleccion de cuantizaciones GGUF del modelo c00cjz00/phi-4-R1-medical2, un ajuste fino del modelo Phi-4 de Microsoft orientado al dominio medico y entrenado con tecnicas de razonamiento al estilo R1. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF para la comunidad, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo subyacente parte de la arquitectura Phi-4 de Microsoft, un transformer denso de aproximadamente 14.700 millones de parametros, y ha sido ajustado con SFT (segun las etiquetas del repositorio, con herramientas de Unsloth y TRL) sobre datos medicos. El resultado es un modelo conversacional especializado en terminologia y razonamiento clinico, con licencia Apache 2.0 tanto en el modelo base como en las cuantizaciones.

La relevancia de esta ficha radica en que permite desplegar un modelo de 14B especializado en medicina en GPUs de consumo (desde 8 GB de VRAM con cuantizaciones Q4), algo que no es posible con modelos medicos de mayor tamano. No obstante, se trata de un modelo de la comunidad, con muy poca traccion (43 descargas y 0 likes en el momento de la consulta), sin benchmarks publicados y con soporte unicamente en ingles, por lo que debe evaluarse con cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Phi-4 de Microsoft) |
| Parametros totales | 14.659.507.200 (14,66 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base c00cjz00/phi-4-R1-medical2 es un ajuste fino de Phi-4, un transformer denso de 14,66 mil millones de parametros desarrollado por Microsoft Research. Segun las etiquetas del repositorio, el ajuste se realizo mediante SFT (supervised fine-tuning) con las librerias Unsloth y TRL, y el nombre "R1" sugiere que el entrenamiento incorpora datos de razonamiento con formato de cadena de pensamiento al estilo DeepSeek-R1, aunque la model card no detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

No se dispone de informacion sobre el volumen de datos medicos utilizados, la procedencia de los mismos, si hubo fases de RLHF o DPO posteriores al SFT, ni sobre innovaciones tecnicas especificas del ajuste (por ejemplo, decodificacion especulativa o atencion lineal). El trabajo de mradermacher se limita a la cuantizacion estatica en GGUF: no hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, segun indica el propio autor en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dominio medico segun el ajuste del modelo base.
- Razonamiento multi-paso orientado a problemas clinicos, presumiblemente con etiquetas think heredadas del entrenamiento tipo R1 (no confirmado en la informacion disponible).
- Respuesta a preguntas de conocimiento medico, explicacion de conceptos y terminologia clinica.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de formacion medica: el modelo puede generar explicaciones de conceptos clinicos y casos practicos en ingles para estudiantes de medicina, aprovechando su ajuste sobre datos medicos y su capacidad de razonamiento paso a paso.
- Soporte a la documentacion clinica: resumir y estructurar notas medicas en ingles, con revision humana obligatoria dado el riesgo de alucinacion en dominio sanitario.
- Prototipado de chatbots de triaje informativo: desplegado en local con llama.cpp u Ollama sobre una GPU de consumo, permite experimentar con flujos de preguntas-respuestas medicas sin enviar datos a la nube.
- Investigacion en NLP medico: servir como modelo de referencia de 14B cuantizado para comparar tecnicas de ajuste fino en dominio sanitario frente a Phi-4 base.
- Generacion de preguntas de examen tipo test: el modelo puede producir items de evaluacion sobre farmacologia, anatomia o patologia en ingles, utiles para plataformas de e-learning.
- Traduccion asistida de literatura medica: aunque el modelo declara solo ingles, puede emplearse como generador de parafrasis y simplificacion de textos tecnicos en ese idioma antes de una traduccion humana.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y Apache 2.0, puede ejecutarse completamente offline en estaciones de trabajo con GPU consumer, lo que facilita el cumplimiento de politicas de datos en entornos sanitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 5,7 GB con Q2_K; 8,5-9,0 GB con Q4_K_S/Q4_K_M; 10,3-10,5 GB con Q5_K_S/Q5_K_M; 12,1 GB con Q6_K; 15,7 GB con Q8_0.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4/Q5; RTX 4090 24 GB o A100/H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M; en GPUs de 8 GB solo con Q2_K o Q3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (segun etiquetas), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| phi-4-R1-medical2 (este) | 14,66 B | no disponible | Apache 2.0 | GGUF en HF, 43 descargas | Ajuste medico comunitario, solo ingles |
| Phi-4 (Microsoft) | 14,7 B | 16K (segun documentacion publica de Microsoft) | MIT | Safetensors y multiples GGUF | Modelo generalista base, sin especializacion medica |
| Meditron-7B | 7 B | 4K-8K (segun variante) | Llama 2 (uso comercial restringido) | Safetensors, GGUF comunitarios | Especializado en medicina, menor tamano |
| BioMistral-7B | 7 B | 4K-8K (segun variante) | Apache 2.0 | Safetensors, GGUF comunitarios | Especializado en biomedicina, menor tamano |

La comparativa con Phi-4 base y con modelos medicos de 7B es orientativa: no hay benchmarks publicados de este ajuste que permitan afirmar que supera a sus alternativas en tareas clinicas.

## Limitaciones y advertencias

- Modelo de la comunidad con muy poca validacion: 43 descargas y 0 likes en el momento de la consulta, sin benchmarks ni evaluacion clinica publicada.
- Riesgo elevado de alucinacion en dominio medico: no debe usarse como fuente de decision clinica sin supervision de profesionales sanitarios.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de evaluacion medica hace desaconsejable su uso en produccion sanitaria sin auditoria previa.
- No hay cuantizaciones imatrix ni ponderadas disponibles, lo que limita la calidad en tamanos pequenos (Q2_K, Q3_K_S).
- El nombre "R1" sugiere razonamiento con etiquetas think, pero la model card no documenta el formato exacto de prompting; es necesario validar el template antes de integrarlo.
- Los datos de entrenamiento del ajuste medico no estan documentados, lo que impide evaluar sesgos, contaminacion o procedencia licita de los datos.
- El repositorio ocupa 100,7 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/phi-4-R1-medical2-GGUF
- Modelo base: https://huggingface.co/c00cjz00/phi-4-R1-medical2
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#phi-4-R1-medical2-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora del cuantizador: https://www.nethype.de/
