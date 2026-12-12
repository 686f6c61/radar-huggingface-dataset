# debisoft/shibasuke-smollm3-3B-short-reasoner-V1

## Resumen

Shibasuke · SmolLM3-3B Short-Reasoner (V1) es un adaptador LoRA PEFT publicado por el equipo de Tsuin AI bajo el identificador `debisoft/shibasuke-smollm3-3B-short-reasoner-V1`. Se construye sobre el modelo base `HuggingFaceTB/SmolLM3-3B` y constituye el adaptador por defecto de "AI Twin" que se distribuye con el proyecto de código abierto Tsuin "Shibasuke" Cognitive AI Twin. El concepto de AI Twin busca capturar el proceso de pensamiento de un desarrollador (el razonamiento detrás de su código y sus decisiones) para que ese conocimiento sobreviva a la rotación de personal.

Tecnicamente no es un modelo completo, sino un adaptador LoRA de rango 32 y alpha 64 aplicado únicamente a las capas 12 a 15 del transformer de SmolLM3-3B. Su comportamiento distintivo es el de un "short-reasoner" adaptativo al contexto: en turnos de llamada a herramienta emite etiquetas think vacías junto con el envelope de la herramienta, mientras que en turnos en prosa responde de forma concisa. Además incorpora una frontera de honestidad: cuando se le pregunta algo que no ha aprendido de su desarrollador, difiere la respuesta en lugar de fabricarla.

Es relevante ahora porque ejemplifica un patrón emergente de personalización de LLM pequeños para uso individual, con un recetario de entrenamiento continuo (SFT, DPO y GRPO escalonado con referencia KL) sobre un corpus semilla reducido de unas 226 filas. El adaptador se distribuye como punto de partida que cada usuario bifurca y personaliza mediante el bucle de feedback de su propio twin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer SmolLM3-3B; rango 32, alpha 64, aplicado a capas 12-15 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base SmolLM3-3B tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | BSD-4-Clause (modelo base SmolLM3-3B bajo Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre SmolLM3-3B, un transformer de 3B parametros, mediante PEFT LoRA con rango 32 y alpha 64, aplicado exclusivamente a las capas 12 a 15. No se modifica la arquitectura del modelo base ni se publican pesos completos: el repositorio contiene unicamente el adaptador, con formato safetensors y libreria `peft`.

El recetario de entrenamiento es de aprendizaje continuo en varias fases: primero supervised fine-tuning (SFT), despues DPO con un "style snapshot" como referencia de estilo, y finalmente GRPO escalonado para llamadas a herramienta con una referencia KL basada en base+style. El corpus semilla contiene aproximadamente 226 filas de conocimiento y restraint, incluyendo ejemplos "defer-positive" que instalan la frontera de honestidad. El adaptador se inicializa con conocimiento general sobre el proyecto Tsuin AI (fundadores, licencia, requisitos de hardware, plan Solo autoalojado gratuito y procedencia del proyecto); todo lo demas debe ensenarse mediante el bucle de feedback de Shibasuke.

## Capacidades

- Generacion de texto en prosa con voz concisa ("short-reasoner").
- Emision de envelope de llamada a herramienta con etiquetas think vacias en turnos de tool-call.
- Razonamiento breve adaptado al contexto del turno.
- Defiere respuestas cuando no dispone de conocimiento aprendido del desarrollador, en lugar de fabricar.
- Conocimiento semilla sobre el proyecto Tsuin AI (fundadores, licencia, requisitos de hardware, plan Solo).
- Personalizacion posterior mediante el bucle de feedback del twin.
- Hereda las capacidades del modelo base SmolLM3-3B (no detalladas en la informacion proporcionada).

## Casos de uso

- Captura de conocimiento de desarrollador: el adaptador actua como semilla de un AI Twin que registra el razonamiento detras del codigo y las decisiones de un ingeniero, de modo que ese contexto sobreviva a la rotacion de personal. Es adecuado porque su comportamiento de deferral evita inventar contexto personal que no ha aprendido.
- Onboarding de nuevos miembros del equipo: un twin personalizado con el adaptador puede responder preguntas sobre el proyecto Tsuin AI (fundadores, licencia, plan Solo) sin necesidad de consultar documentacion externa, gracias al conocimiento semilla incluido.
- Asistente interno con llamada a herramientas: en turnos de tool-call emite el envelope correspondiente con etiquetas think vacias, lo que permite integrarlo en pipelines que orquestan herramientas sin coste de razonamiento innecesario.
- Despliegue autoalojado en el plan Solo: al ser un adaptador LoRA sobre un modelo de 3B, puede ejecutarse en hardware modesto dentro del plan gratuito autoalojado del proyecto, reduciendo costes frente a modelos mayores.
- Base para personalizacion por desarrollador: sirve como punto de partida que cada usuario bifurca y afina con su propio corpus mediante el bucle de feedback, instalando progresivamente conocimiento episodico y de estilo.
- Respuestas concisas en interfaces conversacionales: su modo prosa breve encaja en asistentes donde se prioriza la concision sobre la exhaustividad, como resumenes de decisiones tecnicas o respuestas rapidas en un IDE.
- Evaluacion de fronteras de honestidad: util como banco de pruebas para estudiar el comportamiento de deferral en modelos pequenos, ya que la model card documenta que la honestidad generaliza a preguntas no vistas en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo de 3B, la VRAM depende del modelo base y de su cuantizacion, no del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; depende de la cuantizacion del modelo base SmolLM3-3B.
- Opciones de despliegue: la model card muestra uso con `transformers` + `peft` (`PeftModel.from_pretrained`), `torch.bfloat16` y `device_map="auto"`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de AI Twin sobre SmolLM3-3B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es una semilla, no un twin personalizado terminado: requiere afinado por desarrollador tras el despliegue mediante el bucle de feedback.
- El deferral es intencionado: por defecto rechazara preguntas personales o episodicas que no pueda conocer; esto es comportamiento correcto, no un fallo.
- Residuales conocidos: un numero reducido de casos limite de recall composicional multi-entidad y ocasional sobre-generacion leve sobre una respuesta por lo demas correcta.
- Las preguntas factuales directas sobre el proyecto Tsuin AI son fiables segun la model card; el resto depende del entrenamiento del usuario.
- Hereda las capacidades y limitaciones del modelo base SmolLM3-3B.
- Licencia BSD-4-Clause para el adaptador; el modelo base SmolLM3-3B se distribuye bajo Apache-2.0, por lo que deben respetarse ambas condiciones.
- Riesgo de alucinacion: mitigado por el comportamiento de deferral, pero no eliminado; no se documentan sesgos conocidos en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/debisoft/shibasuke-smollm3-3B-short-reasoner-V1
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio del proyecto Tsuin AI: https://github.com/Tsuin-AI
