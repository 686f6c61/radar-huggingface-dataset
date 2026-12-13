# cofferdamxyz/cofferdam-e2b-system-one

## Resumen

Cofferdam System One es un ajuste fino de google/gemma-4-E2B-it desarrollado por cofferdamxyz para la competicion White Circle Halo. El modelo responde preguntas de eleccion multiple sobre ocupaciones y competencias: que concepto nombra una frase, si un rol posee una habilidad, cuanta de un requisito necesita un rol, si un perfil encaja y en que nivel de seniority. No genera texto libre; deposita su masa de probabilidad sobre una letra de opcion.

La relevancia tecnica esta en el formato de lectura: el modelo se evalua como lo hace la Decision API de LiteRT-LM, tomando las log-probabilidades del siguiente token para ` A`, ` B`, etc. tras abrir el turno del asistente con `Answer:`. Esto lo convierte en una pieza de clasificacion probabilistica calibrada, no en un chatbot generativo.

Se entrena en dos etapas LoRA sobre una NVIDIA B200 con Halo 1.3.0, partiendo de un Gemma 4 E2B-it con la torre de audio eliminada y publicando unicamente el modelo de texto (`Gemma4ForCausalLM`, 4.647 millones de parametros). Los pesos se distribuyen en safetensors bajo licencia Apache 2.0. El repositorio ocupa 19 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B-it, `Gemma4ForCausalLM`), torres de audio y vision eliminadas |
| Parametros totales | 4.647.449.891 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (entrenamiento con filas empaquetadas de 4.096 tokens) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes); otros esquemas no documentados |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B-it y conserva su arquitectura transformer decoder-only, descartando las torres de audio y vision para quedarse con el modelo de texto puro. El entrenamiento se realizo en dos etapas LoRA secuenciales, cada una fusionada en los pesos antes de la siguiente. La etapa A parte del modelo base sin torre de audio, con 137.183 filas (la mezcla gold, con las tareas de requisitos vistas dos veces), 1.470 pasos y perdida media de 0,82. La etapa B parte de la etapa A fusionada, con 90.772 filas (80.772 filas de decision y 10.000 filas de la etapa A replicadas), 1.205 pasos y perdida media de 0,22.

La configuracion LoRA usa rango 64, alpha 64 y dropout 0,05 sobre las proyecciones de atencion (q, k, v, o) y el MLP denso (gate, up, down) de todas las capas. El learning rate es 1e-4 con scheduler coseno y 32 pasos de calentamiento. Las filas se empaquetan en secuencias de 4.096 tokens, cuatro por paso de optimizador, y la perdida se calcula solo sobre el turno del asistente con el modo thinking desactivado. Todos los datos de entrenamiento y evaluacion son de texto.

## Capacidades

- Clasificacion de conceptos ocupacionales: identifica que concepto nombra una frase (tipo de pregunta "snap").
- Evaluacion de posesion de habilidades: determina si un rol posee una competencia concreta (tipo "skill-held").
- Ajuste de perfil a puesto: decide si un perfil encaja en un rol (tipo "fit").
- Estimacion de seniority: infiere el nivel de seniority requerido (tipo "seniority").
- Nivel de requisito: estima cuanta de una competencia necesita un rol (tipo "requirement-level").
- Salida probabilistica calibrada sobre letras de opcion, apta para umbrales de confianza.
- Soporte multilingue heredado del modelo base.
- No soporta tool calling, agentes, vision ni audio (torres eliminadas).
- No es un modelo generativo de texto libre en su uso previsto.

## Casos de uso

- Clasificacion de ofertas de empleo: dado un texto de puesto, el modelo asigna la ocupacion ESCO u O*NET mas probable leyendo las log-probabilidades de las letras de opcion, integrable en pipelines de enriquecimiento de datos.
- Normalizacion de taxonomias ocupacionales: mapear titulos de puesto heterogeneos a codigos ISCO-08 o ESCO mediante preguntas de eleccion multiple, con la probabilidad como medida de confianza.
- Evaluacion de currículos frente a requisitos: comprobar si un perfil posee una competencia concreta ("skill-held") y con que nivel, para sistemas de matching.
- Deteccion de seniority en descripciones de puesto: usar la tarea "seniority" para etiquetar automaticamente el nivel requerido en ofertas o perfiles.
- Analisis de brechas de competencias: comparar el nivel de requisito estimado ("requirement-level") con el nivel declarado de un perfil para priorizar formacion.
- Filtrado con umbral de confianza: al estar calibrado (temperatura optima cercana a 1), permite descartar automaticamente las respuestas de baja probabilidad en produccion.
- Enriquecimiento de bases de datos de RRHH: procesar grandes volumenes de registros ocupacionales con inferencia por lotes, usando padding a la derecha.

## Benchmarks y rendimiento

Conjunto de test retenido de 37.145 preguntas, precision de la letra mas probable, frente a Gemma 4 E2B-it sin ajustar leido del mismo modo. Los intervalos son al 95 % y remuestrean conceptos.

| Tipo de pregunta | Sin ajustar | Este modelo | Diferencia |
|---|---|---|---|
| snap (que concepto) | 0,607 | 0,847 | +0,240 (+0,227 a +0,254) |
| skill-held | 0,488 | 0,771 | +0,283 (+0,270 a +0,296) |
| fit | 0,641 | 0,806 | +0,165 (+0,150 a +0,179) |
| seniority | 0,343 | 0,664 | +0,321 (+0,219 a +0,416) |
| requirement-level | 0,581 | 0,634 | +0,054 (+0,045 a +0,062) |

Las probabilidades estan calibradas: la temperatura que mejor se ajusta a cada tipo de pregunta es cercana a 1, frente a 5-10 del modelo sin ajustar.

En 4 bits (NF4, bitsandbytes), el modelo ocupa 6,6 GB en GPU en lugar de 9,3 GB, y la precision de validacion varia -0,009 (snap), -0,003 (skill-held), -0,002 (requirement-level) y -0,011 (fit); la de seniority, -0,086, se apoya en solo 35 filas (intervalo al 95 % de -0,229 a +0,029).

## Requisitos de hardware

- VRAM estimada: 9,3 GB en bfloat16; 6,6 GB con cuantizacion 4-bit NF4.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); cualquier GPU con al menos 10 GB de VRAM para bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) en bfloat16; con 4-bit NF4 cabe en tarjetas de 8 GB.
- Opciones de despliegue: transformers (referencia), bitsandbytes para 4-bit; vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo esta pensado para puntuar una pregunta cada vez o con padding a la derecha; el padding a la izquierda altero log-probabilidades en las comprobaciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Cofferdam System One | 4,647 B | no disponible | Clasificacion ocupacional por eleccion multiple | Apache 2.0 |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal instruct | no disponible en la informacion |
| Modelos de clasificacion ocupacional especializados | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la unica comparacion publicada es contra el modelo base sin ajustar en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo no genera texto libre: su uso previsto es la lectura de log-probabilidades sobre letras de opcion, no la generacion conversacional.
- Solo conserva el modelo de texto; no procesa audio ni vision pese a heredar de un modelo multimodal.
- La tarea de seniority muestra una degradacion notable en 4-bit (-0,086) sobre solo 35 filas, por lo que la estimacion es fragil.
- El padding a la izquierda altera las log-probabilidades; hay que puntuar una pregunta cada vez o usar padding a la derecha.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre taxonomias ESCO, O*NET e ISCO-08, puede heredar sesgos de esas clasificaciones.
- Riesgo de alucinacion: limitado al formato de eleccion multiple, pero las respuestas de baja probabilidad deben filtrarse con umbral.
- La cobertura multilingue depende del modelo base y no se detalla por idioma.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de datos (ESCO, O*NET, ISCO-08) tienen sus propias atribuciones y condiciones que deben respetarse.
- Los cambios sobre ESCO v1.2.1 no han sido revisados ni respaldados por la Comision Europea; O*NET es marca de USDOL/ETA, que no ha aprobado las modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cofferdamxyz/cofferdam-e2b-system-one
- Dataset de entrenamiento: https://huggingface.co/datasets/cofferdamxyz/cofferdam-system-one-data
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de Halo: https://github.com/whitecircle/halo
