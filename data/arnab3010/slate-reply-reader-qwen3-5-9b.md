# arnab3010/slate-reply-reader-qwen3.5-9b

## Resumen

Slate reply reader es un adaptador LoRA de PEFT sobre el modelo base `togethercomputer/Qwen3.5-9B`, publicado por el usuario `arnab3010`. Su funcion es leer la respuesta de un creador de contenido a una oferta de colaboracion comercial y devolver un objeto JSON estructurado con las intenciones detectadas (interested, counter, question, rights_limit, ambiguous, decline, opt_out, withdrawal), los cambios de terminos con las palabras exactas que los respaldan, las preguntas abiertas, las notas relevantes y una marca que indica si requiere revision humana.

El adaptador se desarrollo para el proyecto Slate, presentado en OVO Hack 48 (Track 2, "Get the creator's yes"), donde el modelo actua como lector de respuestas y nunca trata una respuesta como reserva confirmada: el manager aprueba cada cambio. Es relevante porque muestra un caso de uso muy especifico de ajuste fino con LoRA para extraccion de intenciones en dominios de negocio, con salida JSON verificable y verificacion de citas literales.

El entrenamiento se realizo con Adaption AutoScientist mediante instrucciones supervisadas, 1 epoca y 22 pasos, sobre 2.321 pares prompt/completion. El adaptador ocupa aproximadamente 0,1 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 de 9B; rango r=16, alpha=32 en todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (entrenado en texto, correo y voz transcrita en ingles sobre acuerdos con creadores); otros idiomas no probados |
| Licencia | Sigue la licencia del modelo base Qwen 3.5 9B (no especificada en la ficha) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rango 16 y alpha 32 aplicado sobre todas las proyecciones de atencion y MLP del modelo base `togethercomputer/Qwen3.5-9B`. El modelo base es un transformer de 9.000 millones de parametros de la familia Qwen3.5; no se dispone de detalles adicionales sobre su arquitectura interna en la informacion proporcionada.

El entrenamiento se realizo con Adaption AutoScientist mediante ajuste supervisado de instrucciones, durante 1 epoca y 22 pasos, sobre 2.321 pares prompt/completion. Cada prompt combina los terminos de la oferta con la respuesta del creador, y cada completion es la lectura etiquetada en JSON. Los datos proceden de respuestas de practica etiquetadas manualmente por el equipo, mas respuestas generadas con Adaption, etiquetadas por el lector de Slate y conservadas solo cuando pasaban todas las comprobaciones automaticas. Se reservaron 200 filas para validacion. La perdida de entrenamiento bajo de 0,53 a 0,35 y la de validacion de 0,47 a 0,37.

## Capacidades

- Lectura de respuestas de creadores a ofertas de colaboracion y clasificacion de intenciones en ocho categorias: interested, counter, question, rights_limit, ambiguous, decline, opt_out y withdrawal.
- Extraccion de cambios de terminos con las palabras exactas que los respaldan (citas literales verificables).
- Deteccion de preguntas abiertas y notas relevantes para guardar.
- Generacion de salida JSON estructurada en un unico objeto, adecuada para consumo programatico.
- Marca de revision humana cuando la lectura es incierta.
- Generacion de texto conversacional (pipeline text-generation).
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Gestion de respuestas a ofertas de colaboracion: el modelo lee la respuesta del creador y devuelve un JSON con la intencion y los terminos modificados, lo que permite al manager revisar y aprobar cambios sin interpretar manualmente cada correo.
- Extraccion de condiciones contractuales: al citar las palabras exactas que respaldan cada cambio de terminos, el sistema puede verificar cada cita contra el texto original antes de aplicar nada, reduciendo el riesgo de aceptar condiciones inexistentes.
- Deteccion de contraofertas: la intencion "counter" y los cambios de terminos asociados permiten a un sistema de gestion comercial identificar rapidamente respuestas que proponen nuevas condiciones economicas o de derechos.
- Clasificacion de rechazos y bajas: las categorias decline, opt_out y withdrawal permiten enrutar automaticamente las respuestas negativas o de baja a los flujos correspondientes sin revision manual.
- Revision humana asistida: la marca de revision permite que solo las respuestas ambiguas o inciertas lleguen a una persona, mientras el resto se procesa de forma automatica.
- Analisis de preguntas abiertas: la extraccion de preguntas permite generar tareas de seguimiento para el equipo comercial antes de cerrar un acuerdo.
- Integracion en pipelines de CRM: la salida JSON estructurada se puede consumir directamente por un CRM o un sistema de ticketing para actualizar el estado de cada negociacion.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Adaption win rate frente al modelo base (objetivo 70%) | 83,65% |
| Perdida de entrenamiento | 0,53 a 0,35 |
| Perdida de validacion | 0,47 a 0,37 |
| Puntuacion propia sobre 200 respuestas reservadas (intenciones, terminos exactos, falsos "si") | Pendiente de publicacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el requisito real de VRAM depende del modelo base Qwen3.5-9B.
- Para el modelo base de 9B en precision completa (bf16/fp16) se estiman del orden de 18-20 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 10 GB; en 4 bits, aproximadamente 6 GB. Estas cifras son estimaciones generales para modelos de 9B, no datos publicados para este adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en precision completa; RTX 4090 (24 GB) para bf16 o 8 bits; GPUs consumer de 8-12 GB solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT (metodo indicado en la model card), vLLM, TGI o llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate reply reader (este) | Adaptador LoRA sobre Qwen3.5-9B | No disponible | Extraccion de intenciones de respuestas de creadores en JSON | Licencia del base Qwen 3.5 9B | Hugging Face (0 descargas) |
| togethercomputer/Qwen3.5-9B | 9B | No disponible | Modelo base generalista de generacion de texto | Licencia Qwen 3.5 9B | Hugging Face |
| Otros adaptadores LoRA para extraccion de intenciones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables directamente en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto en ingles, correo y voz transcrita sobre acuerdos con creadores; otros dominios e idiomas no han sido probados.
- Los importes economicos en los datos generados mezclaban dolares y centavos, por lo que se descartaron las filas con discrepancias; los importes en formatos inusuales pueden leerse de forma incorrecta.
- Toda lectura debe tratarse como una sugerencia: Slate verifica cada frase citada contra la respuesta original y envia lo incierto a una persona.
- Riesgo de alucinacion en la extraccion de terminos o intenciones no presentes en el texto; la verificacion de citas literales es la mitigacion principal.
- Restricciones de licencia comercial: dependen de la licencia del modelo base Qwen 3.5 9B, no detallada en la informacion disponible.
- El adaptador tiene 0 descargas y 0 likes en Hugging Face, y la puntuacion propia sobre el conjunto reservado esta pendiente de publicacion; no hay validacion independiente.
- La salida depende del formato de prompt exacto de Slate (`SYSTEM` y `userPrompt`); desviarse de ese formato puede degradar la calidad del JSON.

## Enlaces

- Hugging Face: https://huggingface.co/arnab3010/slate-reply-reader-qwen3.5-9b
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-9B
- Repositorio del proyecto Slate: https://github.com/sheetalj2205/slate
- Adaption AutoScientist: https://adaptionlabs.ai
