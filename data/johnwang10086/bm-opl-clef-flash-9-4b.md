# JohnWang10086/BM-OPL-Clef-Flash-9.4B

## Resumen

BM-OPL-Clef-Flash-9.4B es un adaptador PEFT (LoRA) sobre el modelo base Cloudflare/clef-flash (9.4B parametros, licencia Apache-2.0) publicado por el usuario JohnWang10086. A diferencia de un modelo generativo al uso, esta pensado como clasificador de texto especializado en NLP clinico y de salud mental: lee conversaciones de counseling o lineas de ayuda y devuelve probabilidades calibradas para etiquetas clinicas, sin generar texto libre.

El modelo cubre 48 etiquetas supervisadas organizadas en areas como estado emocional del cliente, riesgo de suicidio, distorsiones cognitivas CBT, topicos vitales, ecologia familiar y comportamiento del consejero. Soporta tres formatos de salida: eleccion ternaria (Yes / No / Not enough info), probabilidad continua 0-100% y escalas ordinales de severidad. Ademas permite consultar etiquetas clinicas personalizadas descritas en lenguaje natural en tiempo de inferencia.

Su relevancia radica en el enfoque "system-one": una unica pasada hacia adelante produce probabilidades calibradas, lo que lo hace adecuado para triaje y anotacion automatica en entornos clinicos donde la latencia y la calibracion importan mas que la generacion de texto. El repositorio ocupa 0.5 GB (solo pesos del adaptador), y el modelo completo en BF16 requiere aproximadamente 22 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Cloudflare/clef-flash) con adaptador PEFT/LoRA |
| Parametros totales | 9.4B (modelo base); el adaptador PEFT ocupa 0.5 GB en disco |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | Ingles, chino, coreano, japones y espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre Cloudflare/clef-flash, un transformer de 9.4B parametros con licencia Apache-2.0. La arquitectura subyacente es la del modelo base; el adaptador anade las cabezas de clasificacion necesarias para producir las 48 etiquetas clinicas supervisadas. El pipeline declarado en Hugging Face es `text-classification`, y el modelo se apoya en el codigo del repositorio BM-OPL (https://github.com/ZeqiangWangAI/BM-OPL) para la inferencia y el formateo de etiquetas.

El entrenamiento se realizo sobre corpus anotados de counseling y lineas de ayuda (se citan CBT-BENCH, Psy-Insight, DAIC-WOZ, CrisisTextLine, UMD Suicidality, entre otros). No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el diseno "system-one" con calibracion explicita: el modelo produce distribuciones de probabilidad normalizadas en una sola pasada, distinguiendo entre ausencia de evidencia ("Not enough info") y negacion explicita ("No"), lo que reduce falsos negativos en etiquetas clinicas sensibles.

## Capacidades

- Clasificacion de texto clinico en 48 etiquetas supervisadas organizadas en areas: estado emocional del cliente, riesgo de suicidio, distorsiones cognitivas CBT, topicos vitales, ecologia familiar y comportamiento del consejero.
- Tres formatos de salida: eleccion ternaria (Yes / No / Not enough info), probabilidad continua 0-100% y escalas ordinales de severidad (por ejemplo 0-3 o 0-4).
- Consulta de etiquetas clinicas personalizadas mediante descripcion en lenguaje natural en tiempo de inferencia.
- Deteccion de riesgo suicida con familias de indicadores (pensamientos, sentimientos, logistica, contexto) y escalas de severidad.
- Identificacion de distorsiones cognitivas segun el catalogo CBT-BENCH (10 tipos Beck).
- Clasificacion de emociones finas en 11 clases, incluyendo emociones autoconscientes (culpa, verguenza).
- Analisis de comportamiento del consejero: preguntas abiertas frente a cerradas, consejos, senales de seguridad omitidas.
- Multilingue en ingles, chino, coreano, japones y espanol.
- No genera texto libre; no se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Triaje automatico en lineas de ayuda: el modelo clasifica en una sola pasada cada conversacion entrante y devuelve probabilidades de riesgo suicida y severidad, permitiendo priorizar las sesiones que requieren atencion humana inmediata gracias a su salida calibrada.
- Anotacion automatica de corpus clinicos: investigadores pueden etiquetar grandes volumenes de transcripciones de counseling con las 48 etiquetas supervisadas, acelerando la construccion de datasets de entrenamiento o evaluacion.
- Supervision de calidad de consejeros: la probabilidad de "pregunta abierta frente a cerrada" y de "senal de seguridad omitida" permite auditar sesiones y generar informes de adherencia a protocolos.
- Deteccion de distorsiones cognitivas en terapia CBT: el modelo identifica los 10 tipos de distorsion Beck sobre las intervenciones del cliente, util para seguimiento terapeutico y para sistemas de apoyo a terapeutas.
- Clasificacion de topicos vitales y problemas principales: la etiqueta de Main Issue / Topic Life Domain permite enrutar conversaciones hacia el recurso o especialista adecuado en plataformas de salud mental.
- Investigacion en psicologia clinica: la salida de emociones finas (11 clases) y de condiciones psicologicas explicitas facilita estudios poblacionales sobre prevalencia de sintomas en conversaciones anonimizadas.
- Analisis de ecologia familiar y trauma: las etiquetas de familia y metadata de trauma permiten caracterizar factores contextuales del cliente en estudios de caso o sistemas de recomendacion de intervencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB en BF16 para el modelo base de 9.4B; el adaptador PEFT anade 0.5 GB en disco. En cuantizacion de 8 bits se estima alrededor de 11-12 GB, y en 4 bits alrededor de 6-7 GB (estimaciones derivadas del tamano del base, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) es suficiente para BF16 justo al limite y comoda en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con BF16 o cuantizacion, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: el adaptador PEFT se carga con la libreria `peft` sobre el modelo base; el base es compatible con vLLM, TGI y llama.cpp/Ollama en sus formatos cuantizados, aunque la inferencia de clasificacion requiere el codigo de BM-OPL para formatear las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-Clef-Flash-9.4B | 9.4B (base) + adaptador PEFT | No disponible | Clasificacion clinica multi-etiqueta | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Cloudflare/clef-flash | 9.4B | No disponible | Modelo base generativo | Apache-2.0 | Hugging Face |
| Modelos de clasificacion clinica especializados (p. ej. basados en BERT/RoBERTa) | 100M-1B tipicamente | 512-4096 tokens | Clasificacion de una o pocas etiquetas | Variable | Variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de BM-OPL-Clef-Flash-9.4B con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus clinicos anotados, puede heredar sesgos de anotacion y de composicion demografica de los datasets fuente.
- Riesgo de alucinacion: el modelo no genera texto libre, por lo que no hay alucinacion en el sentido generativo; sin embargo, las probabilidades calibradas pueden estar mal calibradas en dominios o idiomas poco representados en el entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara para cinco idiomas, pero no se especifica el rendimiento por idioma ni si el entrenamiento fue equilibrado entre ellos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base Cloudflare/clef-flash tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion comunitaria; no se han publicado benchmarks ni evaluaciones independientes. Al ser un adaptador PEFT, requiere cargar el modelo base y el codigo de BM-OPL para funcionar. Su uso en entornos clinicos reales debe acompanarse de supervision humana y validacion local, dado el caracter sensible de las etiquetas (riesgo suicida, trauma, condiciones psicologicas).

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-Clef-Flash-9.4B
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
