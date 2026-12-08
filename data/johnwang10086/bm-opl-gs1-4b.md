# JohnWang10086/BM-OPL-GS1-4B

## Resumen

BM-OPL-GS1-4B es un adaptador PEFT (LoRA) publicado por JohnWang10086 sobre el modelo base bigai/GS1-4B, un transformer de 4.700 millones de parametros con licencia Apache-2.0. El adaptador convierte el modelo generativo en un clasificador de texto especializado en conversaciones de salud mental y lineas de ayuda (helplines), devolviendo probabilidades calibradas para etiquetas clinicas en una sola pasada, sin generar texto libre.

El modelo resuelve un problema concreto: la evaluacion estructurada de riesgo y estado clinico en transcripciones de consejeria psicologica. En lugar de pedir a un LLM que "razone" y produzca una respuesta textual, BM-OPL-GS1-4B emite directamente distribuciones de probabilidad sobre 48 etiquetas supervisadas organizadas en areas como estado emocional del cliente, entorno familiar y riesgo suicida. Esto facilita la integracion en pipelines de triaje y auditoria donde se requiere una salida numerica calibrada y auditable.

Es relevante por su enfoque de "system-one" (respuesta rapida y directa, sin cadena de razonamiento) y por su mecanismo de calibracion, que distingue entre etiquetas tipo eleccion (Yes/No/Not enough info), probabilidad continua (0%-100%) y escalas ordinales de severidad. El repositorio ocupa 0,4 GB y la model card esta disponible en ingles y chino. El modelo fue creado el 8 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base bigai/GS1-4B) con adaptador PEFT (LoRA) para clasificacion |
| Parametros totales | 4.700 millones (modelo base); el adaptador anade un numero no especificado de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~18,5 GB) y 8-bit (~9,5 GB) segun la model card; no se detallan otras |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (adaptador LoRA); el modelo base en formato no especificado (probablemente safetensors) |

## Arquitectura y entrenamiento

El adaptador se construye sobre bigai/GS1-4B, un transformer decoder-only de 4.700 millones de parametros. La capa PEFT (LoRA) se entrena para una tarea de clasificacion multi-etiqueta con salida probabilistica calibrada, empleando el codigo del repositorio BM-OPL (https://github.com/ZeqiangWangAI/BM-OPL). El modelo no genera texto: en una sola pasada forward produce distribuciones de probabilidad sobre las etiquetas solicitadas.

El entrenamiento supervisado cubre 48 etiquetas clinicas derivadas de corpus anotados de consejeria y helplines (CBT-BENCH, Psy-Insight, DAIC-WOZ, CrisisTextLine, UMD Suicidality, entre otros). La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el esquema de calibracion en tres tipos de salida (eleccion ternaria, probabilidad continua y escala ordinal) y la capacidad de consultar etiquetas personalizadas mediante descripcion en lenguaje natural en tiempo de inferencia.

## Capacidades

- Clasificacion de conversaciones de salud mental con salida probabilistica calibrada (no generativa).
- Tres tipos de salida: eleccion ternaria (Yes / No / Not enough info), probabilidad continua (0%-100%) y escala ordinal de severidad (por ejemplo 0-3 o 0-4).
- 48 etiquetas clinicas supervisadas en areas como estado emocional del cliente, distorsiones cognitivas CBT, riesgo suicida, entorno familiar, tema de sesion y comportamiento del consejero.
- Soporte de etiquetas personalizadas definidas en tiempo de inferencia mediante descripcion en ingles o chino.
- Capacidad multilingue declarada para ingles, chino, coreano, japones y espanol.
- Deteccion de senales de seguridad (por ejemplo, si el consejero paso por alto una senal de riesgo) y de tipo de pregunta (abierta vs cerrada).
- No soporta tool calling, function calling ni razonamiento multi-paso agentico; es un clasificador de una sola pasada.

## Casos de uso

- Triaje automatizado en lineas de ayuda: el modelo procesa transcripciones multi-turno y devuelve probabilidad de suicidalidad y severidad de riesgo, permitiendo priorizar casos que requieren intervencion humana inmediata.
- Auditoria de calidad de consejeros: evalua si el profesional realizo preguntas abiertas, dio consejo no solicitado o paso por alto senales de seguridad, generando metricas por sesion para supervision clinica.
- Investigacion clinica y anotacion asistida: aplica las 48 etiquetas supervisadas sobre corpus de consejeria para pre-anotar datos y reducir el coste de etiquetado manual por expertos.
- Monitorizacion de salud mental en plataformas de mensajeria: clasifica conversaciones de soporte entre pares para detectar mencion explicita de condiciones psicologicas o indicadores de riesgo.
- Deteccion de distorsiones cognitivas: identifica los 10 tipos de distorsion del marco CBT (todo o nada, lectura de mente, catastrofismo, etc.) en utterances del cliente para alimentar sistemas de terapia digital.
- Analisis de temas y dominio vital: clasifica el tema principal de la sesion (depresion, relaciones, autolesion, etc.) para enrutar casos al recurso adecuado.
- Generacion de informes post-conversacion: reproduce el campo de informe que el consejero rellena tras la sesion (problema principal, riesgo) de forma automatica y comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,5 GB en BF16 y aproximadamente 9,5 GB en 8-bit, segun la model card.
- GPU recomendadas: A100 (40/80 GB) o H100 para BF16 sin restricciones; RTX 4090 (24 GB) suficiente para BF16; RTX 3090 (24 GB) o RTX 4080 (16 GB) para 8-bit.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con BF16 y en GPUs de 16 GB con cuantizacion 8-bit.
- Opciones de despliegue: el adaptador PEFT se carga sobre el modelo base; puede servirse con vLLM o TGI si se fusiona el adaptador, o con transformers + peft para inferencia directa. No se documenta soporte nativo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-4B | 4,7B (base) + LoRA | No disponible | Clasificacion clinica calibrada | Apache-2.0 | Hugging Face (0 descargas) |
| bigai/GS1-4B (base) | 4,7B | No disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Modelos de clasificacion clinica genericos | No disponible | No disponible | Clasificacion de texto | Variable | No disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no ha sido validado por la comunidad ni auditado externamente.
- No es un dispositivo medico: las probabilidades clinicas no deben usarse como unico criterio para decisiones de diagnostico o intervencion en crisis.
- Riesgo de alucinacion de etiquetas: al permitir etiquetas personalizadas en tiempo de inferencia, la calibracion puede degradarse fuera de las 48 etiquetas entrenadas.
- Sesgos desconocidos: la model card no documenta analisis de sesgo por genero, etnia, edad o idioma; los corpus de origen (mayoritariamente en ingles) pueden introducir sesgo cultural.
- Limitaciones de contexto: la longitud de contexto no esta especificada, lo que impide garantizar el manejo de transcripciones largas.
- Soporte multilingue declarado pero no verificado: coreano, japones y espanol figuran como idiomas soportados sin evidencia de rendimiento publicada.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y etica del despliegue en entornos clinicos recae en el integrador.
- Dependencia del modelo base bigai/GS1-4B: cualquier limitacion o cambio en el modelo base afecta al adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-4B
- Modelo base: https://huggingface.co/bigai/GS1-4B
- Repositorio de codigo BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
