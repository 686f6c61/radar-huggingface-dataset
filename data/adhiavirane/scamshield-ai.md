# AdhiAviRane/ScamShield-AI

## Resumen

ScamShield AI v1 es un adaptador LoRA de bajo rango (rank 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por AdhiAviRane para la Adaptive Intelligence Challenge de Adaption y HackCulture. Su proposito es la deteccion explicable de estafas digitales, phishing, fraude financiero e ingenieria social en comunicaciones digitales indias, devolviendo una evaluacion de riesgo estructurada en JSON en lugar de una clasificacion binaria de spam.

El modelo clasifica el riesgo en tres niveles (HIGH, MEDIUM, LOW), identifica nueve categorias de estafa mas dos etiquetas de control (NO_SCAM_DETECTED y UNVERIFIED), senala indicadores de alerta y propone una accion recomendada. Se entrena mediante fine-tuning supervisado de instrucciones con 1.200 ejemplos sinteticos y se distribuye como adaptador PEFT en formato SafeTensors (0,1 GB), no como modelo completo.

Su relevancia radica en el enfoque de "IA explicable" aplicada a seguridad financiera: el autor reporta mejoras de +20 puntos porcentuales en exactitud de clasificacion de riesgo y +32,95 puntos en F1 macro frente al modelo base, con un 100% de cumplimiento de esquema JSON en la evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA (rank 16, alpha 32) |
| Parametros totales | Aproximadamente 2 mil millones (modelo base); el adaptador LoRA anade un subconjunto reducido no cuantificado en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en SafeTensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, hindi, hinglish y kannada-ingles mixto (cobertura prevista; rendimiento por idioma no establecido de forma independiente) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rank 16 y alpha 32 montado sobre Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parametros. El entrenamiento se realizo mediante fine-tuning supervisado de instrucciones (SFT) sobre la plataforma Adaption AutoScientist, con restricciones de comportamiento basadas en "blueprint" para forzar respuestas JSON estructuradas.

El conjunto de datos final consta de 1.200 ejemplos de entrenamiento (600 HIGH, 240 MEDIUM, 360 LOW) y 90 ejemplos de evaluacion independiente, version v3 del dataset. Los datos iniciales se generaron de forma sintetica con la funcion "Invent a Dataset" de Adaption (1.000 ejemplos de entrenamiento y 150 de evaluacion originales) y se sometieron a un pipeline en Python para limpiar, estandarizar, deduplicar y rebalancear las clases, corrigiendo formatos JSON invalidos, etiquetas inconsistentes y desequilibrio de clases. El autor reporta una tasa de validacion estructural del 100%, cero prompts normalizados identicos entre train y test, y una puntuacion de calidad de dataset de 9/10 (grado A). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de riesgo de fraude en tres niveles: HIGH, MEDIUM y LOW.
- Deteccion de nueve categorias de estafa: JOB_SCAM, UPI_FRAUD, BANKING_FRAUD, PHISHING, INVESTMENT_SCAM, DELIVERY_SCAM, LOTTERY_SCAM, GOVERNMENT_IMPERSONATION y LOAN_SCAM, mas las etiquetas NO_SCAM_DETECTED y UNVERIFIED.
- Generacion de respuestas JSON estructuradas con campos `risk_level`, `scam_type`, `red_flags` y `recommended_action`.
- Identificacion explicable de indicadores de alerta (red flags) en el mensaje analizado.
- Recomendaciones de seguridad contextualizadas y accionables.
- Manejo de mensajes legitimos y ambiguos, no solo de estafas evidentes.
- Capacidad multilingue prevista para comunicaciones digitales indias (ingles, hindi, hinglish, kannada-ingles).
- Generacion de texto conversacional heredada del modelo base Qwen3.5-2B.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion de mensajes en aplicaciones de mensajeria: el modelo analiza el texto entrante y devuelve un JSON con nivel de riesgo y categoria de estafa, integrable en un filtro previo a la entrega al usuario para bloquear o etiquetar mensajes sospechosos.
- Proteccion de banca movil y pagos UPI: clasificacion de mensajes que solicitan transferencias o datos bancarios, con deteccion especifica de UPI_FRAUD y BANKING_FRAUD y recomendacion de accion para el usuario.
- Alertas antifraude en plataformas de empleo: deteccion de ofertas laborales con indicadores tipicos de JOB_SCAM (ganancias irreales, tarifas de registro anticipadas) para marcar anuncios antes de su publicacion.
- Soporte a equipos de atencion al cliente: generacion de explicaciones legibles de por que un mensaje es sospechoso, con indicadores de alerta y accion recomendada, utiles para agentes humanos que revisan casos escalados.
- Analisis de phishing en correo y SMS: clasificacion de mensajes con enlaces o solicitudes de credenciales como PHISHING o GOVERNMENT_IMPERSONATION, con salida estructurada consumible por un sistema de tickets.
- Formacion y concienciacion de usuarios: uso del campo de indicadores de alerta para mostrar explicaciones educativas en campanas de seguridad financiera.
- Investigacion sobre deteccion explicable de fraude: punto de partida reproducible (adaptador LoRA de 0,1 GB sobre Qwen3.5-2B) para experimentar con fine-tuning parametro-eficiente en dominios de seguridad.

## Benchmarks y rendimiento

Evaluacion independiente sobre 90 ejemplos sinteticos reservados, con prompts y ajustes de inferencia identicos para el modelo base y el modelo con adaptador:

| Metrica | Modelo base | ScamShield AI | Cambio |
|---|---:|---:|---:|
| Exactitud de clasificacion de riesgo | 73,33% | 93,33% | +20,00 pp |
| Exactitud de categoria de estafa | 57,78% | 78,89% | +21,11 pp |
| F1 macro de riesgo | 58,87% | 91,82% | +32,95 pp |
| Precision en riesgo alto | 78,13% | 96,00% | +17,88 pp |
| Recall en riesgo alto | 100,00% | 96,00% | -4,00 pp |
| Tasa de falsos positivos en riesgo bajo | 0,00% | 0,00% | Sin cambio |
| Tasa de objetos JSON validos | 100,00% | 100,00% | Sin cambio |
| Tasa de esquema JSON valido | 88,89% | 100,00% | +11,11 pp |

F1 por nivel de riesgo:

| Nivel de riesgo | Modelo base | ScamShield AI |
|---|---:|---:|
| HIGH | 87,72% | 96,00% |
| MEDIUM | 0,00% | 84,21% |
| LOW | 88,89% | 95,24% |

El autor reporta ademas una tasa de victoria comparativa del 75,00% en AutoScientist. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de aproximadamente 2.000 millones de parametros, el requisito depende del modelo base y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento y la evaluacion se realizaron en GPUs de Kaggle.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; el modelo base de 2B es de tamano reducido, pero no se documentan mediciones de VRAM.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base Qwen/Qwen3.5-2B sin adaptador, cuyos resultados figuran en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ScamShield AI v1 (adaptador sobre Qwen3.5-2B) | ~2B (base) | No disponible | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | No disponible en la ficha | Hugging Face |
| Alternativas de deteccion de estafa | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA, no el modelo completo; es necesario cargar Qwen/Qwen3.5-2B y aplicar el adaptador.
- La evaluacion se realizo sobre 90 ejemplos sinteticos reservados; el tamano reducido limita la significancia estadistica de las metricas.
- Los datos de entrenamiento son sinteticos y generados por plantillas; la validacion estructural no garantiza correccion semantica.
- La cobertura multilingue (hindi, hinglish, kannada-ingles) es prevista, pero el rendimiento por idioma no se ha establecido de forma independiente.
- La exactitud de categoria de estafa es la metrica mas debil (78,89%), por debajo de la exactitud de clasificacion de riesgo (93,33%).
- El recall en riesgo alto baja 4 puntos porcentuales respecto al modelo base (de 100% a 96%), lo que implica que algunos casos de fraude grave pueden clasificarse como no graves.
- Riesgo de alucinacion en los campos explicativos (`red_flags`, `recommended_action`) no cuantificado.
- Sesgos conocidos no documentados; el modelo esta orientado a comunicaciones digitales indias y puede no generalizar a otros contextos geograficos o linguisticos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa independiente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AdhiAviRane/ScamShield-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
