# ankitkp9211/HaqAI-2B-v1

## Resumen

HaqAI-2B-v1 es un adaptador LoRA experimental publicado por el usuario ankitkp9211 sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo declarado es explorar el razonamiento multilingue sobre elegibilidad para programas de bienestar social del gobierno indio, cubriendo tareas como evaluacion preliminar de elegibilidad, identificacion de informacion faltante, razonamiento sobre excepciones de politica y generacion de respuestas JSON estructuradas en ingles, hindi y hinglish.

El adaptador se entreno con la herramienta Adaption AutoScientist a partir de 432 ejemplos originales anclados en reglas y 600 ejemplos de aumentacion de dominio solicitados, en una unica iteracion de entrenamiento supervisado de instrucciones durante una epoca. El propio autor reporta una tasa de exito (win rate) de AutoScientist del 27,17 %, muy por debajo del objetivo del 70 %, lo que indica que el adaptador no alcanza el rendimiento esperado en su tarea principal.

Se trata de un artefacto de investigacion y demostracion, no de un modelo listo para produccion. El autor advierte explicitamente que no debe usarse como unica autoridad de decision para la concesion de prestaciones y que debe combinarse con validacion determinista de politicas y confirmacion de datos del solicitante. El repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi); la model card menciona tambien hinglish |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT/LoRA (libreria peft); pesos del modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. No se modifican los pesos base: el adaptador anade matrices de bajo rango entrenadas especificamente para la tarea de razonamiento sobre elegibilidad de programas sociales. No se detalla el rango, el alpha ni las capas adaptadas del LoRA.

El entrenamiento se realizo con Adaption AutoScientist usando 432 ejemplos originales anclados en reglas y 600 ejemplos de aumentacion de dominio solicitados, en una sola iteracion de entrenamiento supervisado de instrucciones (SFT) y una epoca. No se reporta uso de RLHF, DPO ni otras tecnicas de alineacion. La tasa de exito de AutoScientist reportada es del 27,17 % frente a un objetivo del 70 %, lo que sugiere que el proceso de entrenamiento no convergio a la calidad pretendida.

## Capacidades

- Evaluacion preliminar de elegibilidad para programas de bienestar del gobierno indio.
- Identificacion de informacion faltante en una solicitud.
- Razonamiento sobre excepciones de politica.
- Generacion de respuestas estructuradas en JSON.
- Asistencia multilingue en ingles, hindi y hinglish.
- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen/Qwen3.5-2B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Demostraciones educativas de asistentes de politicas publicas: el adaptador puede ilustrar como un modelo pequeno razona sobre requisitos de elegibilidad a partir de reglas, siempre acompanado de validacion determinista y confirmacion de datos del solicitante.
- Prototipos de investigacion sobre razonamiento de elegibilidad: util para experimentar con prompts y evaluar la calidad de respuestas JSON estructuradas antes de escalar a modelos mayores.
- Generacion de borradores de respuesta en JSON para pipelines de formularios: el adaptador produce salidas estructuradas que pueden validarse con un esquema y descartarse si no cumplen.
- Asistencia multilingue en ingles, hindi y hinglish en entornos de prueba: permite evaluar la calidad de la comprension de consultas de ciudadanos en esos idiomas.
- Identificacion de informacion faltante en solicitudes incompletas: el modelo puede senalar campos ausentes como paso previo a la revision humana.
- Razonamiento sobre excepciones de politica en entornos controlados: util para generar hipotesis que un revisor humano debe confirmar contra la normativa oficial.
- No es adecuado para atencion al ciudadano en produccion ni para decisiones automaticas de concesion de prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado es la tasa de exito de AutoScientist durante el entrenamiento: 27,17 %, frente a un objetivo del 70 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al estar basado en un modelo de 2B, se espera que quepa en GPU de consumo, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente si, al tratarse de un modelo base de 2B, aunque no se documenta.
- Opciones de despliegue: no se documentan; al ser un adaptador PEFT, requeriria cargar Qwen/Qwen3.5-2B junto con el adaptador mediante la libreria peft o frameworks compatibles (vLLM, TGI, llama.cpp) si estos soportan el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para razonamiento de elegibilidad de programas sociales en hindi e ingles).

## Limitaciones y advertencias

- El autor advierte que el modelo puede generar decisiones de elegibilidad incorrectas, interpretaciones de politica no respaldadas o respuestas estructuradas invalidas.
- El conjunto de entrenamiento es sintetico y esta desbalanceado por clases.
- Los ejemplos de aumentacion generados automaticamente no fueron revisados de forma independiente.
- La tasa de exito de AutoScientist (27,17 %) esta muy por debajo del objetivo (70 %), lo que indica un rendimiento insuficiente en la tarea principal.
- No es adecuado como unica autoridad de decision para la concesion de prestaciones gubernamentales.
- El modelo no proporciona aprobacion oficial del gobierno ni determina derechos legales a prestaciones.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion externa.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma mas alla de las indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/ankitkp9211/HaqAI-2B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
