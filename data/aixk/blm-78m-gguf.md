# aixk/blm-78m-GGUF

## Resumen

baarlm-77m es un modelo de generacion de texto multilingue ultracompacto de 77,5 millones de parametros, publicado por el usuario aixk en Hugging Face bajo el identificador aixk/blm-78m-GGUF. Segun su model card, esta disenado para funcionar en entornos con recursos muy limitados y cubrir cinco idiomas: coreano, ingles, japones, chino simplificado y espanol. El repositorio distribuye unicamente pesos en formato GGUF, orientados a inferencia en CPU y GPU de gama baja mediante motores compatibles con llama.cpp.

La relevancia de este modelo radica en su huella de memoria: con 77,5 millones de parametros, el fichero completo pesa alrededor de 0,4 GB, lo que permite ejecutarlo en dispositivos moviles, Raspberry Pi o navegadores. Es un ejemplo de la tendencia a modelos de bolsillo para tareas acotadas (clasificacion, generacion corta, asistentes embebidos) donde no es viable desplegar modelos de miles de millones de parametros. La informacion publicada por el autor es muy escasa: no se detalla arquitectura interna, datos de entrenamiento, licencia ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "baarlm"; no se especifica si es transformer, MoE o hibrida) |
| Parametros totales | 77.529.728 (aproximadamente 78M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (no se detallan los niveles concretos incluidos en el repo) |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), chino simplificado (zh), espanol (es) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La etiqueta "baarlm" sugiere una familia propia del autor, pero la model card no indica si se trata de un transformer decoder-only, un modelo hibrido o una variante MoE. Tampoco se especifican la longitud de contexto nativa, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la informacion disponible es nula: no se indica el numero de tokens utilizados, la composicion del dataset, si hubo fases de ajuste fino supervisado, RLHF o DPO, ni que tecnicas de tokenizacion se aplicaron para cubrir los cinco idiomas. Toda esta informacion figura como no disponible en la documentacion publicada.

## Capacidades

- Generacion de texto conversacional en cinco idiomas (coreano, ingles, japones, chino simplificado y espanol), segun la etiqueta "conversational" del repositorio.
- Modelo etiquetado como "endpoints_compatible", lo que indica compatibilidad con la infraestructura de inference endpoints de Hugging Face.
- Capacidad multilingue declarada por el autor para los cinco idiomas listados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documentan capacidades de generacion de codigo ni de matematicas mas alla de lo que un modelo de 78M puede ofrecer de forma generica.

## Casos de uso

- Asistentes embebidos en dispositivos moviles: con 77,5M de parametros y pesos GGUF de unos 0,4 GB, el modelo puede ejecutarse en telefonos o tablets para respuestas cortas en conversaciones de dominio acotado, sin depender de la nube.
- Clasificacion y etiquetado de texto multilingue: su cobertura de cinco idiomas permite usarlo como base para tareas de moderacion, deteccion de idioma o categorizacion de mensajes en pipelines de bajo coste.
- Prototipado rapido de aplicaciones conversacionales: al caber en CPU, permite iterar sobre prompts y flujos conversacionales en entornos de desarrollo sin GPU.
- Generacion de respuestas en sistemas de atencion al cliente de bajo trafico: para consultas simples y respuestas plantilla, un modelo de este tamano puede servir como primera capa antes de escalar a un modelo mayor.
- Educacion y experimentacion: util para docentes y estudiantes que quieran estudiar el comportamiento de modelos de lenguaje pequenos, tecnicas de cuantizacion GGUF o despliegue en hardware modesto.
- Integracion en aplicaciones de escritorio o plugins locales: mediante llama.cpp u Ollama, puede incorporarse como motor de generacion offline en herramientas de escritorio con requisitos minimos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues, y no se ha encontrado comparacion con modelos similares en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion de 4 bits (el repo completo ocupa 0,4 GB); en FP16 rondaria los 155 MB de pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo esta pensado para CPU y GPUs integradas. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de memoria, incluidas GTX 1050, RTX 3050 o GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; tambien compatible con inference endpoints de Hugging Face segun la etiqueta del repo.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| baarlm-77m (aixk/blm-78m-GGUF) | 77,5M | no disponible | ko, en, ja, zh, es | no disponible | GGUF |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8K (segun documentacion publica) | principalmente ingles | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32K (segun documentacion publica) | multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2,6B | 8K (segun documentacion publica) | multilingue | Gemma Terms | safetensors, GGUF |

La comparativa es aproximada: los datos de los modelos alternativos provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda, por lo que deben verificarse antes de usarse en produccion. baarlm-77m es el mas pequeno de la lista, lo que reduce sus requisitos de hardware pero tambien su calidad esperada en tareas complejas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor (admin@baar.uk) antes de desplegarlo en produccion.
- Documentacion muy escasa: no hay datos de arquitectura, entrenamiento, contexto ni evaluaciones, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion elevado: los modelos de 78M de parametros tienen capacidad limitada para mantener coherencia factual y contexto largo.
- Cobertura multilingue declarada pero no verificada: no hay benchmarks que confirmen el rendimiento en espanol, japones, chino o coreano.
- Contexto desconocido: no se puede planificar su uso en conversaciones multi-turno largas sin conocer la ventana real.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.
- No apto para tareas que requieran razonamiento complejo, codigo de produccion o precision matematica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aixk/blm-78m-GGUF
- Sitio web oficial del autor: https://baar.uk/model/
- Contacto del autor: admin@baar.uk
