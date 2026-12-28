# Bennerdo/rieko

## Resumen

Rieko es un adaptador LoRA/QLoRA publicado por el usuario Bennerdo sobre el modelo base google/gemma-3-1b-pt, orientado al ajuste fino supervisado (SFT) para la lengua dholuo (luo), un idioma de bajos recursos hablado principalmente en Kenia. El repositorio se distribuye en formato PEFT sobre safetensors y ocupa aproximadamente 0,9 GB, e incluye referencias a los conjuntos de evaluación flores-200 y belebele en sus etiquetas.

El modelo aborda el problema de la cobertura insuficiente de las lenguas africanas de bajos recursos en los modelos generativos multilingües, proporcionando un adaptador entrenado específicamente para generación de texto y conversación en dholuo, con soporte declarado también para inglés y suajili. Su relevancia radica en que permite adaptar un modelo base de 1.000 millones de parámetros a una lengua minoritaria con un coste computacional reducido, algo útil para desarrolladores e investigadores que trabajan en preservación lingüística, educación o servicios locales en Kenia.

La ficha se basa exclusivamente en los metadatos públicos del repositorio; no se ha dispuesto de la model card completa ni de resultados de evaluación detallados, por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer google/gemma-3-1b-pt |
| Parametros totales | No disponible (modelo base de 1.000 millones de parametros; el adaptador es un subconjunto LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; las cuantizaciones del modelo base no se detallan) |
| Idiomas soportados | luo (dholuo), en (ingles), sw (suajili) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

Rieko no es un modelo entrenado desde cero, sino un adaptador de bajo rango (LoRA/QLoRA) acoplado al transformer decoder-only google/gemma-3-1b-pt. Las etiquetas del repositorio indican que el ajuste se realizó mediante SFT (supervised fine-tuning) con las librerías transformers y TRL, y que el adaptador se guarda en formato PEFT sobre safetensors. No se especifica el rango LoRA, las capas objetivo, la tasa de aprendizaje ni la composición exacta del conjunto de entrenamiento.

En cuanto a los datos, las etiquetas mencionan flores-200 y belebele, dos benchmarks multilingües habituales para evaluación de traducción y comprensión lectora en lenguas de bajos recursos, lo que sugiere que el adaptador se validó o entrenó con datos derivados de esos recursos. No se dispone de información sobre número de tokens de entrenamiento, proporción de datos por idioma ni uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion en dholuo (luo), con soporte declarado de ingles y suajili.
- Ajuste especifico para tareas de SFT conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad multilingue limitada a los tres idiomas indicados en los metadatos.
- Hereda las capacidades generales del modelo base google/gemma-3-1b-pt, aunque no se detallan en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicitado con etiquetas think.

## Casos de uso

- Atencion al ciudadano en dholuo: el adaptador permite generar respuestas conversacionales en luo para servicios publicos o sanitarios en Kenia, aprovechando que el modelo esta ajustado especificamente a esa lengua.
- Traduccion y asistencia bilingue luo-ingles: util para documentacion administrativa, formularios o materiales educativos que deban presentarse en ambos idiomas.
- Educacion y preservacion linguistica: generacion de textos, ejercicios o materiales de lectura en dholuo para escuelas locales, un caso alineado con el uso habitual de flores-200 y belebele como recursos de referencia.
- Prototipado de asistentes conversacionales en suajili y dholuo: el modelo puede integrarse en demos o prototipos de chat para evaluar la calidad del ajuste en lenguas de bajos recursos.
- Investigacion en adaptacion de lenguas de bajos recursos: el repositorio sirve como referencia reproducible de una pipeline LoRA/QLoRA + SFT sobre un modelo base pequeno de Gemma 3.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.000 millones de parametros, puede ejecutarse en hardware modesto para aplicaciones de generacion de texto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan flores-200 y belebele, pero no se proporcionan puntuaciones concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de un adaptador sobre un modelo base de 1.000 millones de parametros, la huella en memoria viene determinada por el modelo base y la precision de carga. En fp16 rondaria los 2-3 GB de pesos, y en cuantizacion de 4 bits podria situarse por debajo de 1 GB, aunque estos valores son estimaciones orientativas no confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible; por el tamano del modelo base, tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090 deberian ser suficientes para inferencia, aunque no se documenta oficialmente.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base, aunque no se confirma en los metadatos.
- Opciones de despliegue: el repositorio es PEFT, por lo que la carga requiere transformers con PEFT y el modelo base google/gemma-3-1b-pt; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar Rieko con modelos especificos ajustados a dholuo o a lenguas de bajos recursos de Kenia. Como referencia generica de la misma categoria (adaptadores LoRA sobre modelos pequenos de Gemma 3), la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rieko (Bennerdo/rieko) | Adaptador LoRA sobre base de 1.000 M | No disponible | gemma | Restringida (gated) en Hugging Face |
| google/gemma-3-1b-pt | 1.000 M | No disponible en la informacion proporcionada | gemma | Publica |
| Otros adaptadores LoRA para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): el repositorio requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia "gemma": el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use, que imponen obligaciones especificas de atribucion y uso aceptable.
- Al ser un adaptador LoRA, no es utilizable de forma autonoma: requiere cargar el modelo base google/gemma-3-1b-pt.
- Cobertura idiomatica limitada a luo, ingles y suajili; el rendimiento fuera de esos idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos de 1.000 millones de parametros, agravado en lenguas de bajos recursos por posibles carencias de datos de entrenamiento.
- No se han publicado evaluaciones cuantitativas ni datos de sesgo; no se recomienda su uso en produccion sin una validacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto y comportamiento en contextos largos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Bennerdo/rieko
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- No se encontraron en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
