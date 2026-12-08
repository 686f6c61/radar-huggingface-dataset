# JohnWang10086/BM-OPL-GS1-9B

## Resumen

BM-OPL-GS1-9B es un adaptador PEFT (LoRA) sobre el modelo base bigai/GS1-9B, un transformer denso de 8.800 millones de parametros con licencia Apache-2.0. Lo desarrolla el usuario JohnWang10086 y esta orientado a clasificacion de texto clinico en el dominio de salud mental: en lugar de generar texto, el modelo devuelve probabilidades calibradas para etiquetas clinicas a partir de conversaciones de consejeria o lineas de ayuda.

El modelo resuelve un problema concreto de la NLP clinica: convertir el juicio diagnostico implicito de un terapeuta en senales estructuradas y cuantificadas. Para ello define 48 etiquetas supervisadas agrupadas en areas como estado emocional del cliente, entorno familiar y riesgo suicida, y ofrece tres tipos de salida: eleccion ternaria (si/no/informacion insuficiente), probabilidad continua de 0 a 100 por ciento y escalas de severidad ordenadas.

Es relevante porque combina un modelo base grande (9B) con un cabezal de clasificacion calibrado, lo que permite obtener probabilidades en una sola pasada sin generacion autoregresiva, y porque admite etiquetas clinicas personalizadas descritas en lenguaje natural en tiempo de inferencia. El repositorio ocupa 0,1 GB y se distribuye como adaptador sobre el modelo base, con soporte declarado para ingles, chino, coreano, japones y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base bigai/GS1-9B) con adaptador PEFT/LoRA para clasificacion |
| Parametros totales | 8.800 millones (modelo base); el adaptador anade un numero no especificado de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (aproximadamente 34,5 GB) y 8-bit (aproximadamente 18 GB) segun la model card |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (adaptador LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre bigai/GS1-9B, un transformer denso de 8.800 millones de parametros. La tarea no es generativa: el adaptador transforma las representaciones del modelo base en un cabezal de clasificacion que emite probabilidades sobre un conjunto fijo de 48 etiquetas clinicas supervisadas, mas etiquetas personalizadas definidas en inferencia. El pipeline declarado en Hugging Face es text-classification.

Los datos de entrenamiento, segun la model card, son corpus anotados de consejeria y lineas de ayuda (counseling y helpline corpora), con etiquetas derivadas de marcos como CBT-BENCH (distorsiones cognitivas), Psy-Insight (emociones finas), DAIC-WOZ (mencion de condiciones psicologicas), Crisis Text Line (problematica principal) y el marco de cuatro familias de indicadores de riesgo suicida de UMD. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona calibracion como objetivo central del diseno.

## Capacidades

- Clasificacion clinica multitarea: 48 etiquetas supervisadas en areas de estado emocional del cliente, entorno familiar y social, y riesgo.
- Tres formatos de salida: eleccion ternaria (si/no/informacion insuficiente), probabilidad continua de 0 a 100 por ciento y escala de severidad ordenada (por ejemplo, 0 a 3 o 0 a 4 niveles).
- Etiquetas personalizadas: permite consultar etiquetas clinicas no incluidas en el conjunto fijo describiendolas en ingles o chino en tiempo de inferencia.
- Deteccion de riesgo suicida: escala de severidad (0 ninguno, 1 leve, 2 moderado, 3 severo) y probabilidad de cribado por parte del consejero.
- Analisis de conducta del terapeuta: clasificacion de preguntas abiertas frente a cerradas, entrega de consejo y omision de senales de seguridad.
- Distorsiones cognitivas: identificacion de los diez tipos del marco Beck (todo o nada, lectura de mente, adivinacion, personalizacion, razonamiento emocional, sobregeneralizacion, etiquetado, afirmaciones deberia, magnificacion y filtro mental).
- Emociones finas: once clases que incluyen culpa y verguenza ademas de las emociones basicas.
- Capacidades multilingues declaradas en cinco idiomas: ingles, chino, coreano, japones y espanol.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; la salida es exclusivamente probabilistica.

## Casos de uso

- Triaje de riesgo en lineas de ayuda: el modelo puede procesar una conversacion multi-turno y devolver la probabilidad de ideacion suicida y la severidad en escala 0-3, permitiendo priorizar la intervencion de un profesional humano cuando la probabilidad supera un umbral configurable.
- Supervision de calidad de consejeros: clasificar cada turno del terapeuta como pregunta abierta o cerrada (por ejemplo, 88 por ciento cerrada) y detectar omisiones de cribado de seguridad, para alimentar paneles de formacion y auditoria.
- Investigacion clinica cuantitativa: anotar grandes volumenes de transcripciones con etiquetas estandarizadas (emociones Psy-Insight, distorsiones CBT) y obtener probabilidades calibradas utilizables directamente en analisis estadistico sin post-procesado manual.
- Deteccion de distorsiones cognitivas en terapia CBT: marcar pensamientos del cliente con los diez tipos de distorsion para generar resumenes estructurados que el terapeuta revisa antes de la sesion.
- Analisis de tematicas y dominios vitales: clasificar la problematica principal de cada sesion (depresion, relaciones, autolesion) a partir de las taxonomias convergentes de care_bench, convcounsel y CPsDD.
- Cribado pre-diagnostico: detectar menciones explicitas de condiciones psicologicas previas o presentes en las intervenciones del cliente como senal temprana para derivacion.
- Investigacion sobre trauma: usar el paquete de metadatos de trauma (tipo, tema de sesion, conducta relacionada, condicion concurrente) para etiquetar corpus sinteticos o reales en estudios de mil voces de trauma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 34,5 GB en BF16 y aproximadamente 18 GB en cuantizacion de 8 bits, segun la model card.
- GPU recomendadas: A100 40 GB o H100 para BF16; A100 80 GB, L40S o RTX 6000 Ada para margen holgado; una RTX 4090 de 24 GB solo permite 8 bits con poco margen para el contexto.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 8 bits (18 GB), aunque el contexto adicional puede agotar la memoria.
- Opciones de despliegue: el adaptador se carga con la libreria peft sobre el modelo base; para servir el modelo completo pueden usarse frameworks compatibles con transformers como TGI o vLLM, aunque no se documenta soporte explicito del adaptador en estos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-9B | 8,8B (base) + adaptador | No disponible | Clasificacion clinica calibrada, 48 etiquetas | Apache-2.0 | Hugging Face (adaptador PEFT) |
| bigai/GS1-9B | 8,8B | No disponible | Modelo base generativo | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion clinica especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Modelo de investigacion: no es un dispositivo medico ni sustituye el juicio de un profesional sanitario; no debe usarse como unico criterio en decisiones clinicas.
- Riesgo de alucinacion en las probabilidades: aunque la salida es numerica, la calibracion puede degradarse en dominios o idiomas alejados de los corpus de entrenamiento.
- Sesgos potenciales: los corpus de consejeria y lineas de ayuda estan sesgados hacia poblaciones y contextos concretos; el rendimiento puede variar por demografia, cultura e idioma.
- Cobertura linguistica desigual: aunque declara cinco idiomas, los corpus citados son mayoritariamente en ingles; el rendimiento en espanol, coreano y japones no esta documentado.
- Longitud de contexto no especificada: no se conoce la ventana maxima, lo que limita el diseno de conversaciones largas.
- Dependencia del modelo base: requiere descargar bigai/GS1-9B por separado; el adaptador solo no es funcional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision, recall ni calibracion que permita validar su uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y etica del uso clinico recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B
- Modelo base: https://huggingface.co/bigai/GS1-9B
- Repositorio de codigo BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
