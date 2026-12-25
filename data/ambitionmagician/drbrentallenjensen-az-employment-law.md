# ambitionmagician/drbrentallenjensen-az-employment-law

## Resumen

`ambitionmagician/drbrentallenjensen-az-employment-law` es un modelo especializado en derecho laboral del estado de Arizona, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de usuario `ambitionmagician` en Hugging Face. Se trata de un ajuste fino (adapter fusionado) del modelo base `HuggingFaceTB/SmolLM2-1.7B` de 1.711.376.384 parámetros, cuantizado posteriormente en formato GGUF con el esquema Q4_K_M.

El modelo cubre tres areas concretas: excepciones al empleo a voluntad (at-will employment) vigente en Arizona, trazabilidad de reclamaciones salariales desde la demanda hasta la via administrativa, y comparacion de marcos de represalia (retaliation) estatales frente a federales. Su proposito es servir como ayuda de investigacion ejecutable en local, sin conexion a la nube ni cuentas externas, sobre hardware convencional.

Es relevante por su enfoque de "un tema por modelo" y por publicar un recibo de evaluacion sellado antes del entrenamiento: el autor reporta un F1 medio por conjuntos de tokens (mean token-set F1) que pasa de 0,1878 en el modelo base a 0,8719 tras el ajuste, un delta de +0,6841 sobre un examen retenido de derecho laboral de Arizona. El propio autor advierte que el delta mide aprendizaje sobre una distribucion sintetica y no dominio del tema en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B, con adapter especializado fusionado); detalles internos de capas y cabezas no disponibles |
| Parametros totales | 1.711.376.384 (1,7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1,7 mil millones de parametros, y le incorpora un adapter especializado en derecho laboral de Arizona que se fusiona en los pesos antes de cuantizar a GGUF Q4_K_M (tamano del repositorio: 1,1 GB). No se dispone de informacion sobre el numero exacto de capas, dimensiones de atencion, tipo de posicional encoding ni longitud de contexto nativa del modelo base en la informacion proporcionada.

El entrenamiento del adapter se realizo sobre datos sinteticos con formato de plantilla (templated synthetic training), segun reconoce el autor. No se documentan tecnicas de RLHF ni DPO. La evaluacion se realizo contra un examen sellado y congelado antes del entrenamiento: la metrica mean token-set F1 sube de 0,1878 (base) a 0,8719 (modelo ajustado), con un umbral de aceptacion de delta >= +0,05. La cuantizacion se aplica como ultimo paso, de modo que la evaluacion reportada corresponde al checkpoint antes de cuantizar.

## Capacidades

- Generacion de texto en ingles orientada al dominio del derecho laboral de Arizona.
- Identificacion de excepciones al empleo a voluntad (at-will employment) vigentes en el estado.
- Trazabilidad del proceso de reclamacion salarial: desde la demanda inicial hasta la via administrativa.
- Comparacion de marcos de represalia (retaliation) estatales y federales.
- Respuesta a preguntas factuales del dominio (ejemplos del autor: plazos de pago de salarios finales en Arizona, que constituye actividad protegida, tramitacion de una charge ante la Arizona Civil Rights Division).
- Ejecucion completamente offline en hardware convencional, sin dependencia de la nube.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el metadato `language: en`.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Consulta de investigacion previa a reclamaciones salariales: el modelo puede responder preguntas como cuando deben pagarse los salarios finales en Arizona y estructurar el recorrido desde la demanda hasta la agencia competente, util para abogados e investigadores que necesitan una primera orientacion documental antes de verificar fuentes primarias.
- Acercamiento academico de derecho laboral comparado: permite contrastar marcos de represalia estatales y federales mediante preguntas encadenadas, con la ventaja de ejecutarse en local sin exponer material de investigacion a servicios en la nube.
- Generacion de borradores de material didactico: el modelo sirve para producir esbozos de guion o preguntas de estudio sobre excepciones al at-will employment que luego se revisan contra fuentes oficiales.
- Soporte documental en despachos con restricciones de confidencialidad: al ejecutarse en Ollama o llama.cpp sobre hardware propio, no requiere que la consulta salga de la organizacion, lo que encaja con flujos internos sensibles.
- Prototipado rapido de asistentes especializados: al ser un GGUF de 1,1 GB, sirve como base para probar integraciones de recuperacion aumentada (RAG) en local sobre normativa y jurisprudencia de Arizona antes de invertir en modelos mayores.
- Filtro y clasificacion inicial de consultas: puede etiquetar si una pregunta pertenece al ambito de derecho laboral de Arizona (at-will, salarios, discriminacion, represalias) para enrutarla a la herramienta o al especialista humano correspondiente.
- Docencia y autoaprendizaje guiado: el modelo responde preguntas de ejemplo propuestas por el autor (actividad protegida, proceso de charge en la Arizona Civil Rights Division) como herramienta de repaso en entornos educativos sin conexion.

## Benchmarks y rendimiento

Unica metrica publicada en la informacion disponible: recibo de evaluacion sellado del propio autor sobre un examen retenido de derecho laboral de Arizona, con metrica mean token-set F1.

| Evaluacion | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado de derecho laboral de Arizona (mean token-set F1) | 0,1878 | 0,8719 | +0,6841 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al rededor de 1,1-1,5 GB en formato GGUF Q4_K_M (el fichero pesa aproximadamente 1,1 GB y el repositorio 1,1 GB en total), mas overhead de contexto KV; cifra exacta de contexto no disponible.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente; A100, H100 o RTX 4090 estan sobradamente capacitadas. Para CPU pura, un equipo con 4-8 GB de RAM puede ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual y modelos de varios anios (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-az-employment-law`), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI en plataformas compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-az-employment-law | 1,7B | no disponible | Derecho laboral de Arizona (ingles) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (modelo base) | 1,7B | no disponible | Generico (ingles) | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF del mismo autor | no disponible | no disponible | Otros dominios legales por tema | Apache-2.0 (segun el catalogo del autor) | Hugging Face y Ollama |

No hay en la informacion proporcionada terceros modelos comparables de la misma categoria (especialistas legales de 1-2B en GGUF) con datos de rendimiento verificables; la unica referencia cuantitativa es el propio modelo base, frente al que se reporta el delta de F1 indicado en la seccion de benchmarks.

## Limitaciones y advertencias

- El autor advierte explicitamente que es "un modelo compacto y especializado que puede ser fluido y estar equivocado"; todo dato que sostenga una decision debe verificarse contra fuentes primarias.
- El delta de F1 (+0,6841) se obtuvo sobre datos de entrenamiento sinteticos con plantilla; prueba aprendizaje sobre esa distribucion sintetica, no dominio real de la materia.
- No es asesoramiento legal: el propio autor indica que para un asunto concreto hay que consultar a un abogado admitido en Arizona.
- Riesgo de alucinacion relevante en un dominio normativo, donde plazos, articulos y procedimientos son datos criticos.
- Idioma unico: ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no disponible: no conviene usar el modelo para documentos largos sin verificar experimentalmente el limite real.
- Cero descargas y cero likes en el momento de la consulta; se trata de una publicacion muy reciente (creada el 25 de diciembre de 2026), sin validacion externa por parte de la comunidad.
- Datos de entrenamiento sinteticos y no documentados en detalle (composicion, volumen de tokens), lo que dificulta auditar sesgos o cobertura.
- Licencia Apache-2.0: permisiva para uso comercial, pero el contenido generado sobre derecho laboral de Arizona no exime de responsabilidad profesional ni de verificacion legal.
- El tag `base_model_relation: quantized` y la mencion de un adapter fusionado implican que no se publica el adapter original ni el proceso de ajuste, solo el resultado cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-az-employment-law
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-az-employment-law
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B (referenciado como `base_model` en los metadatos)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
