# johanneli/fiorillo-v0.1

## Resumen

Fiorillo-v0.1 es un ajuste fino (fine-tune) del modelo base Laya (convaiinnovations/laya), desarrollado por el usuario johanneli y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo orientado al dominio medico, con etiquetas que indican decisiones tipadas (typed-decisions), probabilidades calibradas y evaluacion sobre PubMedQA y reingreso hospitalario (hospital-readmission). El repositorio tiene un tamano de 0,8 GB y contiene 421.293.830 parametros segun los metadatos del Hub.

El modelo se distribuye con acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La libreria asociada es `laya`, lo que sugiere que el modelo base emplea una arquitectura o framework propio de ConvAI Innovations, no necesariamente un transformer clasico. No se dispone de informacion publica sobre la longitud de contexto, el proceso de entrenamiento ni los resultados de benchmarks.

La relevancia de este modelo radica en su enfoque hacia la toma de decisiones medicas con salida probabilistica calibrada, un area donde la incertidumbre bien modelada es critica. Sin embargo, la ausencia de documentacion tecnica detallada y de resultados publicados limita seriamente su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (libreria `laya`, modelo base convaiinnovations/laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. La libreria declarada es `laya` y el modelo base es `convaiinnovations/laya`, un ajuste fino del mismo. El numero de parametros (aproximadamente 421 millones) situa al modelo en la gama de modelos pequenos, adecuados para inferencia en hardware modesto, pero no se especifica si se trata de un transformer denso, un modelo hibrido o una arquitectura propietaria.

Respecto al entrenamiento, las etiquetas indican el uso del dataset `qiaojin/PubMedQA` y tareas de reingreso hospitalario, ademas de "typed-decisions" y "calibrated-probabilities", lo que sugiere un ajuste orientado a clasificacion y decision con salidas probabilisticas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Procesamiento de lenguaje natural en ingles orientado al dominio medico.
- Clasificacion y decision con probabilidades calibradas (etiqueta calibrated-probabilities).
- Decisiones tipadas (typed-decisions), presumiblemente con esquemas de salida estructurados.
- Evaluacion sobre PubMedQA, lo que sugiere capacidad de responder preguntas sobre literatura biomedica.
- Prediccion de reingreso hospitalario (hospital-readmission) como tarea especifica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Preguntas sobre literatura biomedica: el modelo puede emplearse para responder consultas basadas en PubMedQA, ayudando a investigadores a extraer conclusiones de articulos cientificos con una estimacion de confianza en la respuesta.
- Apoyo a la decision clinica con incertidumbre: gracias a las probabilidades calibradas, puede integrarse en sistemas que requieran umbrales de confianza antes de sugerir una accion, como derivar un caso a revision humana.
- Prediccion de reingreso hospitalario: el modelo puede puntuar el riesgo de reingreso de un paciente a partir de datos clinicos estructurados, apoyando la planificacion de altas y seguimiento.
- Triage de documentacion clinica: clasificacion de notas y registros medicos en categorias tipadas, facilitando la organizacion de historiales.
- Investigacion academica en NLP medico: como modelo pequeno (421 M de parametros) es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Prototipado de asistentes medicos: su tamano reducido permite desplegarlo en una sola GPU consumer para pruebas de concepto, aunque con las cautelas propias del dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 421 millones de parametros, en FP16 requiere aproximadamente 0,85 GB solo para pesos, y en torno a 1,5-2 GB contando cache y overhead. En cuantizacion de 8 bits o 4 bits el requisito baja a menos de 1 GB, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para FP16; una RTX 3060, RTX 4060 o superior funcionaria sin problemas. Para lotes grandes, A100 o H100 no serian necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La libreria `laya` sugiere el uso de un runtime propio del autor del modelo base; seria necesario consultar la documentacion de convaiinnovations/laya.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fiorillo-v0.1 | 421 M | no disponible | Apache 2.0 | Gated en Hugging Face |
| BioGPT (microsoft) | 347 M | 1024 tokens | MIT | Publico |
| PubMedBERT | 110 M | 512 tokens | MIT | Publico |

La comparativa se limita a modelos pequenos de dominio biomedico con parametros publicos; no se dispone de datos de rendimiento de Fiorillo-v0.1 para establecer una comparacion cuantitativa. BioGPT y PubMedBERT son alternativas establecidas y abiertas, mientras que Fiorillo-v0.1 requiere aceptar condiciones de acceso y carece de documentacion publica de resultados.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede retrasar o impedir su uso en pipelines automatizados.
- Documentacion escasa: no se detallan arquitectura, contexto, datos de entrenamiento ni procesos de alineacion, lo que dificulta la reproducibilidad.
- Solo ingles: no se declara soporte de otros idiomas, incluido el castellano.
- Dominio medico: cualquier uso clinico requiere validacion externa, supervision profesional y cumplimiento normativo (por ejemplo, MDR en la UE); el modelo no debe usarse como diagnostico autonomo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en dominio medico las consecuencias pueden ser graves.
- Sesgos: no se documenta ningun analisis de sesgos demograficos o clinicos.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de garantias del autor deben tenerse en cuenta.
- Sin benchmarks publicados: no es posible verificar las afirmaciones de calibracion o rendimiento en PubMedQA.
- Fecha de creacion futura en los metadatos (2026), lo que puede indicar datos inconsistentes en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johanneli/fiorillo-v0.1
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- DOI: https://doi.org/10.57967/hf/10639
