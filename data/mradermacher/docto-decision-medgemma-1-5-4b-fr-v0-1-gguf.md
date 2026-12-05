# mradermacher/docto-decision-medgemma-1.5-4b-fr-v0.1-GGUF

## Resumen

Docto-decision-medgemma-1.5-4b-fr-v0.1-GGUF es la version cuantizada en formato GGUF del modelo bofenghuang/docto-decision-medgemma-1.5-4b-fr-v0.1, un modelo especializado en el ambito medico y en frances desarrollado por el autor bofenghuang a partir de MedGemma 1.5 4B de Google. La cuantizacion la ha realizado mradermacher y ofrece un abanico de niveles de compresion (de Q2_K a f16) junto con dos ficheros mmproj para el soporte multimodal, lo que permite desplegar el modelo en hardware modesto mediante llama.cpp u Ollama.

El modelo esta disenado como un "decision model" de tipo system-one: recibe el contexto de un caso clinico y produce una decision calibrada (con probabilidad asociada), en lugar de una respuesta generativa libre. Se ha afinado mediante LoRA sobre el dataset bofenghuang/docto-decision-data-fr-v0.1, lo que lo orienta a tareas de triaje y clasificacion clinica en frances.

Su relevancia actual radica en que combina un modelo base medico ya entrenado (MedGemma 1.5) con un ajuste especifico para decisiones calibradas, empaquetado en GGUF para inferencia local. Con 3.880.263.168 parametros totales y un repositorio de 37,3 GB que alberga todas las variantes de cuantizacion, es una opcion practica para prototipos de apoyo a la decision clinica en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de MedGemma 1.5 4B de Google), con adaptador LoRA fusionado; soporte multimodal mediante mmproj |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | frances (fr) |
| Licencia | health-ai-developer-foundations (terminos de Google Health AI Developer Foundations; licencia "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MedGemma 1.5 4B, un transformer multimodal de Google orientado a aplicaciones sanitarias, sobre el que se ha aplicado un ajuste fino mediante LoRA para la tarea de decision clinica. El resultado se ha fusionado y posteriormente cuantizado a GGUF por mradermacher. La presencia de ficheros mmproj confirma que el modelo conserva la capacidad de procesar entradas multimodales (imagenes) heredada del modelo base.

El entrenamiento especifico se ha realizado sobre el dataset bofenghuang/docto-decision-data-fr-v0.1, orientado a generar decisiones calibradas en frances. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no detalla estos aspectos, y la del modelo base no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de decisiones clinicas calibradas: el modelo esta afinado para emitir una decision acompanada de una medida de calibracion, propio de los modelos "system-one".
- Procesamiento multimodal: los ficheros mmproj permiten el uso de entradas de imagen junto con texto.
- Conversacion multi-turno: la etiqueta "conversational" indica soporte de dialogos.
- Ambito medico en frances: entrenado y evaluado (segun la model card) para el dominio sanitario en lengua francesa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al frances segun la metadata del modelo.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje clinico automatizado: el modelo recibe la descripcion de un caso en frances y devuelve una decision calibrada con su nivel de confianza, util para priorizar pacientes en urgencias o consultas telefonicas.
- Apoyo a la decision diagnostica: integrado en una herramienta de historia clinica electronica, sugiere una categoria diagnostica o una derivacion a partir de sintomas y antecedentes descritos en texto.
- Clasificacion de informes medicos: procesa informes en frances y asigna una decision (por ejemplo, derivar a especialista, solicitar prueba adicional o alta) con probabilidad asociada.
- Analisis de imagenes medicas asistido: gracias a los ficheros mmproj, puede combinarse con imagenes (radiografias, dermatologia) para emitir una decision preliminar calibrada.
- Prototipado local en entornos sanitarios: al estar en GGUF, se puede ejecutar en un portatil con GPU consumer para demos y validacion interna sin enviar datos de pacientes a la nube.
- Investigacion en calibracion de modelos medicos: sirve como referencia para estudiar como se comportan las decisiones calibradas de un modelo pequeno en frances frente a modelos generativos mayores.
- Chatbot de orientacion sanitaria en frances: con su naturaleza conversacional, puede gestionar dialogos de primera acogida y decidir cuando escalar a un profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M, 4,2 GB con Q8_0 y 7,9 GB con f16 (sin contar el mmproj, que anade 0,7-1,0 GB si se usa la parte multimodal).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4-Q8; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 6 GB o mas; las versiones Q2-Q3 caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| docto-decision-medgemma-1.5-4b-fr-v0.1-GGUF | 3,88 B | no disponible | fr | health-ai-developer-foundations | GGUF |
| MedGemma 1.5 4B (modelo base) | ~4 B | no disponible | multilingue (segun version) | health-ai-developer-foundations | safetensors |
| Modelos medicos genericos en frances de ~4B | no disponible | no disponible | fr | variable | safetensors / GGUF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico comparable directo documentado es su modelo base MedGemma 1.5 4B, del que hereda arquitectura, licencia y capacidades multimodales.

## Limitaciones y advertencias

- Ambito restringido al frances: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Licencia health-ai-developer-foundations: es una licencia "other" con terminos especificos de Google para IA sanitaria; es imprescindible revisar el enlace de licencia antes de cualquier uso comercial o clinico.
- Riesgo de alucinacion: como todo modelo generativo, puede producir decisiones o justificaciones incorrectas; la calibracion no elimina este riesgo.
- Uso clinico: no es un dispositivo medico certificado; cualquier aplicacion real debe pasar por validacion clinica y cumplimiento regulatorio (MDR, RGPD).
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el dataset de ajuste y el modelo base pueden arrastrar sesgos demograficos.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de historiales clinicos largos.
- Cuantizaciones agresivas: Q2_K y Q3_K_M pueden degradar la calidad de las decisiones calibradas; se recomienda Q4_K_M o superior para uso serio.
- Modelo cuantizado por un tercero: mradermacher no es el autor original; conviene contrastar el comportamiento con el modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/docto-decision-medgemma-1.5-4b-fr-v0.1-GGUF
- Modelo base: https://huggingface.co/bofenghuang/docto-decision-medgemma-1.5-4b-fr-v0.1
- Dataset de ajuste: https://huggingface.co/datasets/bofenghuang/docto-decision-data-fr-v0.1
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#docto-decision-medgemma-1.5-4b-fr-v0.1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
