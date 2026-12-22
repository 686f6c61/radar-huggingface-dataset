# mradermacher/EuroLLM-9B-MeditronFO-i1-GGUF

## Resumen

EuroLLM-9B-MeditronFO-i1-GGUF es la version cuantizada en formato GGUF del modelo EuroLLM-9B-MeditronFO, un LLM de 9.152.319.488 parametros (~9,15 B) especializado en dominio medico y clinico, desarrollado por el grupo EPFLiGHT a partir de EuroLLM-9B y ajustado con el dataset EPFLiGHT/fully-open-meditron. La cuantizacion la ha realizado mradermacher con el metodo de cuantizacion ponderada por imatrix (i1, version 2 de su pipeline), lo que reduce el peso del modelo desde los ~18 GB en fp16 hasta 2,4 GB en IQ1_S y 7,6 GB en Q6_K.

El interes practico de esta ficha es que permite ejecutar un modelo medico de ~9 B en hardware de consumo (GPU de 8-12 GB o incluso CPU con llama.cpp) sin perder la naturaleza "fully open" del modelo base: licencia Apache 2.0, datos de entrenamiento publicos y trazabilidad completa del proceso. El idioma declarado es exclusivamente ingles, y el modelo esta orientado a conversaciones y tareas clinicas, no a uso generalista.

Es relevante ahora porque el ecosistema medico open source sufre de modelos cerrados o con licencias restrictivas; esta variante GGUF ofrece una ruta de despliegue local y auditable para prototipos clinicos, investigacion academica y sistemas de soporte a la decision que no pueden enviar datos de pacientes a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base EuroLLM-9B); detalles especificos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 9.152.319.488 (~9,15 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; existe tambien un fichero imatrix para generar cuantizaciones propias |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiples ficheros, uno por cuantizacion); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo subyacente es EuroLLM-9B-MeditronFO, un ajuste de dominio medico de EuroLLM-9B realizado por EPFLiGHT con el dataset EPFLiGHT/fully-open-meditron. La informacion proporcionada no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion, uso de GQA, etc.) ni el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Lo que si consta es que el dataset de ajuste es "fully open" (totalmente abierto) y que el modelo resultante esta etiquetado como `medical`, `clinical`, `healthcare`, `meditron` y `medical-llm`, lo que indica una especializacion en lenguaje clinico y biomedico.

La contribucion tecnica de esta ficha concreta no es el modelo base, sino la cuantizacion. mradermacher aplica cuantizacion ponderada por imatrix (fichero `EuroLLM-9B-MeditronFO.imatrix.gguf`, 0,1 GB) con su pipeline `quantize_version: 2` y `output_tensor_quantised: 1`. El uso de imatrix, calculada a partir de datos de calibracion, permite que las cuantizaciones de baja precision (IQ2, IQ3, IQ4) conserven mejor la perplejidad que las cuantizaciones estaticas equivalentes; el propio autor indica que las variantes IQ suelen ser preferibles a las no-IQ de tamano similar. No se documenta en la informacion disponible ninguna innovacion adicional (decodificacion especulativa, atencion lineal, etc.) en el modelo base.

## Capacidades

- Generacion de texto en ingles con especializacion en vocabulario y razonamiento clinico y biomedico.
- Conversacion multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Procesamiento de lenguaje medico: terminologia clinica, descripcion de sintomas, resumen de informes, preguntas de salud.
- Razonamiento sobre texto clinico dentro del dominio de entrenamiento (Meditron).
- Capacidad de ejecucion local en CPU y GPU gracias al formato GGUF y al rango de cuantizaciones (desde 2,4 GB hasta 7,6 GB).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling / function calling, agentes, modo thinking, vision, audio ni capacidades multimodales en la informacion proporcionada.
- Multilingue: no; el modelo declara exclusivamente ingles.

## Casos de uso

- Asistente clinico local para investigacion: desplegar el modelo en una estacion de trabajo con una RTX 4090 usando la cuantizacion i1-Q5_K_M (6,6 GB) para explorar respuestas a preguntas medicas sin enviar datos a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad en entornos academicos.
- Soporte a la documentacion clinica: generar borradores de resumenes de historiales o notas de evolucion en ingles, con revision humana obligatoria, aprovechando la especializacion del ajuste Meditron en lenguaje biomedico.
- Prototipos de triaje conversacional: construir un chatbot de primer contacto que formule preguntas de anamnesis en ingles y derive a un profesional; la etiqueta `conversational` y el ajuste clinico lo hacen adecuado para pruebas de concepto, no para produccion sin validacion.
- Evaluacion comparativa de cuantizaciones en dominio medico: usar el fichero imatrix y las distintas variantes (IQ2 a Q6_K) para medir el impacto de la cuantizacion en tareas clinicas concretas, un experimento util para investigadores que quieran publicar curvas de degradacion.
- Educacion y formacion medica: servir como motor de un tutor que explique conceptos de fisiologia o farmacologia en ingles, ejecutandose en un portatil con GPU de 8 GB usando i1-Q4_K_M (5,7 GB).
- Pipeline de extraccion de informacion clinica en entornos air-gapped: integrar el modelo via llama.cpp o Ollama en un servidor sin acceso a internet para clasificar o resumir texto medico, aprovechando la licencia Apache 2.0 para uso comercial interno.
- Base para fine-tuning posterior: partir de la version GGUF para inferencia y del modelo base EPFLiGHT/EuroLLM-9B-MeditronFO para ajustes adicionales con LoRA en tareas clinicas especificas, dado que la licencia Apache 2.0 no impone restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas (MMLU, MedQA, HumanEval, GSM8K u otras) ni comparaciones con modelos similares. Tampoco se proporcionan datos de perplejidad para las distintas cuantizaciones, mas alla de la referencia generica del autor a que las variantes IQ suelen superar a las no-IQ de tamano equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~2,4 GB (i1-IQ1_S) hasta ~7,6 GB (i1-Q6_K). Con overhead de KV cache y runtime, anadir entre 1 y 2 GB segun longitud de contexto.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_S (5,4 GB, "optimal size/speed/quality") e i1-Q4_K_M (5,7 GB, "fast, recommended"). Para maxima calidad, i1-Q6_K (7,6 GB, "practically like static Q6_K").
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB con cualquiera de las cuantizaciones Q4-Q6. En GPUs de 8 GB (RTX 3060 Ti, RTX 4060) usar i1-Q4_K_S o i1-IQ4_XS (5,1-5,4 GB) dejando margen para el contexto.
- GPUs de datacenter: A100 40/80 GB, H100 80 GB y L40S 48 GB ejecutan el modelo sin problema, aunque el modelo es pequeno para aprovechar su capacidad; son utiles para servir muchas instancias concurrentes.
- CPU: las cuantizaciones IQ2-IQ3 (2,8-4,4 GB) permiten inferencia en CPU con llama.cpp, con throughput bajo pero funcional para uso interactivo no critico.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), llama-cpp-python, y servidores compatibles con la API de OpenAI que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EuroLLM-9B-MeditronFO-i1-GGUF (este) | ~9,15 B | No disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Ajuste medico fully open, solo ingles, cuantizacion imatrix |
| EPFLiGHT/EuroLLM-9B-MeditronFO (base) | ~9,15 B | No disponible | Apache 2.0 | Safetensors (transformers) | Modelo original sin cuantizar; requiere ~18 GB en fp16 |
| mradermacher/EuroLLM-9B-MeditronFO-GGUF (static) | ~9,15 B | No disponible | Apache 2.0 | GGUF estatico | Mismo modelo con cuantizaciones estaticas, sin imatrix; el autor recomienda las i1 |
| Otros LLM medicos open source (p. ej. variantes Meditron) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada para comparar parametros, contexto ni rendimiento |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos verificados de modelos competidores en dominio medico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un ajuste sobre datos Meditron en ingles, es esperable sesgo hacia practicas clinicas y terminologia anglosajonas, pero no hay evidencia publicada en la ficha.
- Riesgo de alucinacion: alto en un modelo de 9 B especializado en dominio medico; cualquier salida debe ser revisada por un profesional sanitario. No debe usarse como herramienta de diagnostico ni de decision terapeutica sin validacion clinica.
- Limitaciones de idioma: solo ingles. No hay soporte declarado de castellano ni de otras lenguas, lo que limita su uso directo en Espana sin traduccion previa o fine-tuning.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias. El modelo base y el dataset son "fully open", pero conviene verificar las condiciones del dataset EPFLiGHT/fully-open-meditron para usos derivados.
- Caveats de cuantizacion: las variantes IQ1 e IQ2 (2,4-3,4 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate". Para produccion, usar Q4_K_M o superior.
- Caveats de produccion: no se documenta soporte de tool calling, agentes ni modo thinking; no apto para pipelines que requieran esas capacidades sin verificacion previa.
- El repositorio ocupa 106,3 GB porque incluye todas las cuantizaciones; descargar solo el fichero GGUF deseado, no el repo completo.
- Fecha de creacion y actualizacion en el Hub: 21 de diciembre de 2026; el modelo es reciente y carece de validacion independiente publicada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/EuroLLM-9B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/EuroLLM-9B-MeditronFO
- Dataset de ajuste: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/EuroLLM-9B-MeditronFO-GGUF
- Pagina de overview del autor para este modelo: https://hf.tst.eu/model#EuroLLM-9B-MeditronFO-i1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
