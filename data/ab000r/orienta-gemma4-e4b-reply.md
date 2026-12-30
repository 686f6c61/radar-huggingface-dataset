# AB000R/orienta-gemma4-e4b-reply

## Resumen

Orienta-gemma4-e4b-reply es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario AB000R. Forma parte de Orienta, un proyecto academico de asistente de triaje sanitario desarrollado en la ENSIA en 2026. Su funcion concreta es transformar las decisiones estructuradas de un motor de triaje deterministico (categoria de urgencia RED/YELLOW/GREEN y preguntas de seguimiento) en respuestas conversacionales para el paciente.

El adaptador no realiza diagnostico ni decide la urgencia: solo verbaliza la salida del motor de reglas en el idioma y alfabeto del paciente, cubriendo darija argelina (en alfabeto arabe o latino), code-switching darija-frances, frances, arabe estandar moderno e ingles. El modelo base Gemma 4 E4B es un modelo multimodal con arquitectura transformer y un tamano efectivo de 4B parametros (no se detalla la configuracion exacta de parametros activos en la informacion disponible).

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors con libreria PEFT. El autor declara explicitamente que no es un dispositivo medico y que su uso esta sujeto a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, rango 16) sobre transformer multimodal Gemma 4 E4B |
| Parametros totales | No disponible (adaptador de 0,1 GB sobre base de 4B efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cargada en 4-bit durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Arabe (darija argelina en alfabeto arabe y latino), frances, arabe estandar moderno, ingles |
| Licencia | No disponible (sujeta a la licencia del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre las proyecciones de atencion y MLP de la parte de texto del modelo base Gemma 4 E4B, dejando sin adaptar (previsiblemente) el resto de componentes multimodales. Hiperparametros declarados: rango 16, alpha 16, dropout 0,05, learning rate 2e-4, 2 epocas, batch efectivo 8 (batch_size 1, gradient_accumulation 8), semilla 21. El modelo base se cargó en 4-bit en la revision 4ecc2ba6.

El entrenamiento se ejecuto durante 664 pasos en 141,6 minutos sobre una porcion MIG (3g.47gb) de una NVIDIA H100 NVL. La perdida de validacion minima fue 1,1921, frente a 1,6287 en el paso 83. El dataset consta de 2.650 ejemplos de entrenamiento y 295 turnos de validacion retenidos (175 muestreados para evaluacion intermedia), con SHA-256 6b0b480d. No se menciona uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en darija argelina (alfabeto arabe o latino), code-switching darija-frances, frances, arabe estandar moderno e ingles.
- Verbalizacion controlada de categorias de urgencia (RED/YELLOW/GREEN) y preguntas de seguimiento generadas por un motor de triaje deterministico.
- Adaptacion al alfabeto o script que use el paciente (100 % de coincidencia de script en validacion tras el ajuste, frente al 90,8 % del modelo base).
- Evitacion de mencionar medicamentos o farmacos en las respuestas (100 % en validacion tras el ajuste, frente al 99,7 % del modelo base).
- Inclusión de orientacion de emergencia (numero 14 / UMC) en respuestas de categoria RED (100 % tanto antes como despues).
- Generacion de respuestas no vacias (100 % en validacion).
- Soporte de tool calling, agentes, vision o audio: no documentado ni disponible en la informacion proporcionada.

## Casos de uso

- Triage asistencial conversacional: el adaptador recibe la salida del motor deterministico (categoria de urgencia y pregunta siguiente) y la convierte en una respuesta en lenguaje natural dirigida al paciente en su idioma y alfabeto. Es adecuado porque centraliza la verbalizacion en un modelo ajustado, separando la logica clinica (motor de reglas) de la comunicacion.
- Atencion en darija argelina o code-switching darija-frances: en contextos sanitarios magrebi, un mismo paciente puede alternar alfabetos y idiomas; el adaptador fue evaluado especificamente con coincidencia de script del 100 %.
- Integracion en pipelines con doble adaptador: la model card indica que puede cargarse junto al adaptador de extraccion (AB000R/orienta-gemma4-e4b-extraction) sobre un unico Gemma 4 E4B en un Hugging Face Space, permitiendo intercambio en caliente para separar extraccion y generacion de respuestas.
- Prototipos academicos y de investigacion de triaje: el proyecto ENSIA 2026 enmarca el adaptador en una arquitectura modular reproducible, con metricas de seguridad automaticas sobre validacion (evitacion de farmacos, script coincidente, respuestas de emergencia).
- Comunicacion multimodal futura en el espacio de salud: el base es un modelo multimodal (AutoModelForMultimodalLM), por lo que el chequeo de scripts y chunks de mensaje puede extenderse a otros flujos de interaccion del paciente con el asistente.
- Evaluacion comparativa de adaptadores LoRA: por el modesto tamano (0,1 GB, rango 16) y los datos reproducibles del entrenamiento, es util como referencia para medir el efecto de LoRA sobre un modelo base de 4B en tareas de verbalizacion controlada.

## Benchmarks y rendimiento

Resultados automaticos sobre 295 turnos de validacion retenidos, comparando modelo base frente a base + adaptador:

| Metric | Antes | Despues |
|---|---|---|
| Respuestas no vacias | 100,0 % | 100,0 % |
| Sin menciones a medicamentos/farmacos | 99,7 % | 100,0 % |
| Coincidencia con el script del paciente | 90,8 % | 100,0 % |
| Orientacion de emergencia 14 / UMC en RED | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 0,1 GB; el modelo base de 4B puede inferirse en GPUs de 16-24 GB en bf16, o en menos con cuantizacion (la base se cargo en 4-bit durante el entrenamiento).
- Entrenamiento: se ejecuto en una porcion MIG 3g.47gb de una NVIDIA H100 NVL, es decir, un entorno con 47 GB de VRAM efectiva.
- GPU recomendadas para desarrollo/inferencia: RTX 4090 (24 GB) o superiores; A100/H100 para mayor throughput o entrenamiento. No se confirma explicitamente si cabe en GPUs consumer de 8-16 GB.
- Opciones de despliegue: la model card muestra uso con transformers + peft (`PeftModel.from_pretrained(...).merge_and_unload()`) y despliegue en Hugging Face Spaces con doble adaptador. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AB000R/orienta-gemma4-e4b-reply | Adaptador LoRA QLoRA (rango 16) | google/gemma-4-E4B-it | 0,1 GB de adaptador | ar (darija), fr, en (+ MSA) | No disponible (sujeta a base) | Hugging Face |
| google/gemma-4-E4B-it | Modelo base multimodal | No aplica | ~4B efectivos | No detallado en la info | No disponible | Hugging Face |
| AB000R/orienta-gemma4-e4b-extraction | Adaptador LoRA complementario | google/gemma-4-E4B-it | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: el adaptador solo debe verbalizar las decisiones del motor deterministico de triaje de Orienta; no debe usarse para consejo o diagnostico medico autonomo.
- Dependencia del motor de reglas: cualquier fallo o sesgo en el motor de triaje se propaga a las respuestas del adaptador.
- Licencia: el uso esta sujeto a la licencia de google/gemma-4-E4B-it, que no se detalla en la informacion disponible; habra que verificarla antes de uso comercial.
- Cobertura limitada al dominio de triaje sanitario y a los idiomas declarados; no hay datos sobre robustez fuera de ese dominio ni sobre idiomas distintos del arabe (darija), frances, arabe estandar e ingles.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion comunitaria independiente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; solo se midieronmetricas automaticas concretas (evitacion de farmacos, script coincidente, respuestas no vacias, orientacion de emergencia).
- Tamanos de dataset modestos (2.650 ejemplos de entrenamiento, 295 de validacion): el rendimiento fuera de la distribucion de entrenamiento no esta documentado.
- No hay informacion sobre context length, cuantizaciones de inferencia soportadas ni soporte de tool calling.

## Enlaces

- [Hugging Face: AB000R/orienta-gemma4-e4b-reply](https://huggingface.co/AB000R/orienta-gemma4-e4b-reply)
- [Hugging Face: AB000R/orienta-gemma4-e4b-extraction](https://huggingface.co/AB000R/orienta-gemma4-e4b-extraction)
- [Hugging Face: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
