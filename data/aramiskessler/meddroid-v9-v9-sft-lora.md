# aramiskessler/meddroid-v9-v9-sft-lora

## Resumen

meddroid-v9-v9-sft-lora es un adaptador LoRA (PEFT) publicado por el usuario aramiskessler sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo medico MedGemma-4B-IT de Google. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) utilizando las librerias Unsloth y TRL, y esta pensado para especializar el comportamiento del modelo base en tareas del dominio medico mediante instrucciones.

El repositorio tiene un tamano de 0,1 GB, lo que corresponde a los pesos del adaptador LoRA y no al modelo completo. El pipeline declarado es text-generation y la libreria es peft. El modelo base MedGemma es un modelo multimodal de 4.000 millones de parametros derivado de la familia Gemma 3, orientado a comprension de imagenes medicas y texto clinico.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion sin descargas ni likes, con una model card sin completar (todos los campos aparecen como "More Information Needed") y sin datos publicados de evaluacion, datos de entrenamiento o hiperparametros. Cualquier uso en produccion requiere validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3 / MedGemma 4B) |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | el modelo base se distribuye en bnb-4bit; el adaptador es compatible con PEFT |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MedGemma-4B-IT, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado por Google para tareas medicas (respuesta a preguntas clinicas, razonamiento sobre texto medico y comprension de imagenes radiologicas y dermatologicas). La version empleada como base es la conversion de Unsloth cuantizada a 4 bits con bitsandbytes, lo que reduce el coste de memoria para el fine-tuning.

El entrenamiento del adaptador se realizo mediante SFT con TRL y Unsloth, segun las etiquetas del repositorio. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, la tasa de aprendizaje, el rango de LoRA ni el numero de epochs. Tampoco se especifica si el adaptador entrena solo las capas de texto o tambien el proyector multimodal del modelo base.

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base MedGemma-4B-IT.
- Razonamiento sobre texto clinico y respuesta a preguntas tipo QA medico (capacidad del modelo base, no verificada para el adaptador).
- Procesamiento de imagenes medicas (radiologia, dermatologia) si el adaptador conserva el proyector multimodal del modelo base; no confirmado en la informacion disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible para el adaptador (el modelo base es multimodal de imagen y texto).

## Casos de uso

- Prototipado de asistentes de documentacion clinica: el adaptador puede probarse para resumir notas de historia clinica en entornos de investigacion, siempre con revision humana y sin uso diagnostico directo.
- Experimentacion academica con fine-tuning medico: sirve como ejemplo reproducible de SFT con LoRA y Unsloth sobre MedGemma, util para comparar tecnicas de ajuste.
- Generacion de borradores de respuestas a preguntas frecuentes de pacientes: el modelo puede redactar respuestas preliminares que un profesional revise antes de publicar.
- Extraccion estructurada de entidades clinicas: con prompts adecuados, puede intentar identificar diagnosticos, medicamentos y hallazgos en texto libre, sujeto a validacion.
- Educacion y simulacion: generacion de casos clinicos sinteticos o preguntas de autoevaluacion para estudiantes de medicina, con supervision docente.
- Investigacion en sesgos y seguridad de modelos medicos: el adaptador permite estudiar como el fine-tuning SFT altera el comportamiento del modelo base en dominios sensibles.
- Analisis de imagenes medicas en investigacion: si se conserva el proyector multimodal, podria emplearse para tareas exploratorias de descripcion de radiografias, nunca como herramienta diagnostica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB y se carga junto al modelo base de 4.000 millones de parametros.
- El modelo base en bnb-4bit requiere aproximadamente 2,5-3 GB de VRAM solo para pesos; con overhead de activaciones y cache KV, se recomienda un minimo de 6-8 GB de VRAM para inferencia en 4 bits.
- En precision bf16 completa, el modelo base necesitaria del orden de 8-9 GB de VRAM, por lo que cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: transformers con PEFT, vLLM (si se fusiona el adaptador con el modelo base), TGI, Ollama o llama.cpp tras conversion a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-v9-sft-lora (este) | adaptador sobre 4B | no disponible | no disponible | Hugging Face, 0 descargas |
| MedGemma-4B-IT (modelo base) | 4B | no disponible en esta ficha | licencia de Google (Gemma), no verificada | Hugging Face |
| Meditron-7B | 7B | 4.096 tokens (referencia general) | Llama 2 (uso comercial restringido) | Hugging Face |
| BioMistral-7B | 7B | 8.192 tokens (referencia general) | Apache 2.0 | Hugging Face |

Los datos de contexto y licencia de las alternativas se indican como referencia general y no se han verificado contra sus model cards en esta busqueda.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide reproducir el ajuste.
- Sin benchmarks publicados: no existe evidencia cuantitativa de mejora frente al modelo base.
- Riesgo elevado de alucinacion en contenido medico, agravado por tratarse de un ajuste no documentado.
- Licencia no declarada: no puede asumirse uso comercial; ademas, las restricciones del modelo base Gemma de Google se heredan.
- Sin descargas ni validacion de la comunidad: el adaptador no ha sido contrastado por terceros.
- Uso clinico desaconsejado: no debe emplearse para diagnostico, triaje ni decisiones terapeuticas sin validacion regulatoria y supervision profesional.
- Idiomas soportados no especificados; el rendimiento en castellano es incierto.
- Posibles sesgos heredados del corpus medico de entrenamiento del modelo base, no evaluados para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v9-sft-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- MedGemma (Google): https://huggingface.co/google/medgemma-4b-it
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Paper de eficiencia de entrenamiento citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
