# Farhanitrate0/triage-extractor-qwen3.5-2b-lora

## Resumen

`triage-extractor-qwen3.5-2b-lora` es un adaptador LoRA desarrollado por Farhanitrate0 sobre el modelo base Qwen/Qwen3.5-2B, un modelo causal de 2.000 millones de parametros. Su proposito es extraer hallazgos clinicos estructurados en JSON a partir de mensajes breves de pacientes escritos en ingles, hindi romanizado (hinglish) o frances. Es la pieza de extraccion de informacion del proyecto Clinical-triage-dashboard, donde sustituye a una llamada a la API alojada de Gemini.

El adaptador no decide el nivel de triaje: solo devuelve un objeto JSON con sintomas activos, sintomas negados, sintomas pasados y banderas rojas (red flags) de una lista cerrada de siete categorias. Sobre esa salida se aplican reglas fijas y legibles que sugieren un nivel CTAS. El modelo se entreno exclusivamente con texto sintetico y se presenta explicitamente como prototipo de investigacion, no como dispositivo medico ni validado clinicamente.

Su relevancia radica en que un modelo de 2B ejecutable en la GPU de un portatil, sin enviar texto de pacientes a terceros, obtiene una precision del 95,6 % en el conjunto de test sintetico frente al 89,4 % de Gemini 3.1 Flash-Lite, aunque rinde claramente peor que la API en hinglish escrito por humanos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-2B, transformer causal de solo texto |
| Parametros totales | No disponible (adaptador de ~0,3 GB sobre base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta ~2.000 caracteres) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16) |
| Idiomas soportados | Ingles (en), hindi romanizado/hinglish (hi), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un modelo de lenguaje causal de 2.000 millones de parametros. El entrenamiento se realizo exclusivamente sobre texto sintetico generado para la tarea de extraccion de sintomas, sin datos de pacientes reales. La entrada es el mensaje del paciente sin system prompt (solo el turno de usuario), y la salida esperada es un objeto JSON con cuatro listas: `active_symptoms`, `negated_symptoms`, `past_symptoms` y `red_flags`.

La version v4, la publicada, incorpora 1.106 filas adicionales de hinglish estilo WhatsApp procedentes de una segunda especificacion de datos, tras detectar que la version v3 fallaba con hinglish tecleado en movil: solo el 10 % del hinglish de entrenamiento usaba ortografia de telefono frente al 85 % de los mensajes reales. La especificacion de datos de v4 se redacto despues de observar los fallos de v3 en el conjunto de test 3, por lo que ese conjunto no es completamente virgen para v4. No hay informacion sobre RLHF, DPO ni otros metodos de alineacion.

## Capacidades

- Extraccion de informacion clinica estructurada: devuelve JSON con sintomas activos, negados, pasados y banderas rojas.
- Deteccion de banderas rojas restringida a siete categorias: `unresponsive_or_not_breathing`, `active_seizure`, `anaphylaxis`, `stroke_signs`, `severe_bleeding`, `poisoning_or_overdose` y `self_harm_risk`.
- Normalizacion a terminos medicos breves en ingles independientemente del idioma de entrada.
- Manejo de mensajes no medicos (saludos, texto irrelevante) devolviendo las cuatro listas vacias.
- Capacidad multilingue limitada a ingles, hinglish y frances.
- Generacion de texto conversacional heredada del modelo base, aunque el adaptador esta especializado en la tarea de extraccion.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion previa de triaje en un panel clinico: el adaptador extrae sintomas y banderas rojas del mensaje del paciente y unas reglas fijas sugieren un nivel CTAS; el modelo nunca elige el nivel, lo que hace el flujo auditable.
- Prototipado de asistentes de salud en contextos con privacidad estricta: al ejecutarse en local sobre una GPU de portatil, el texto del paciente no sale del entorno, a diferencia de una API alojada.
- Investigacion sobre extraccion de informacion en hinglish: sirve como referencia reproducible para estudiar el efecto de la ortografia de telefono en modelos pequenos.
- Evaluacion comparativa de modelos pequenos frente a APIs alojadas en tareas de extraccion estructurada, con scripts de evaluacion estadistica incluidos en el repositorio del proyecto.
- Generacion de datos etiquetados para entrenar o validar clasificadores de triaje posteriores, usando la salida JSON como pseudoetiquetas revisadas por clinicos.
- Demostraciones academicas de pipelines de triaje explicables: la salida estructurada y las reglas deterministas permiten mostrar al usuario por que se sugiere cada nivel.

## Benchmarks y rendimiento

Conjunto de test retenido de 180 frases escritas a mano (69 emergencias, nunca vistas en entrenamiento). Intervalos de confianza del 95 % entre corchetes.

| Sistema | Precision | Recall de emergencias | Subtriaje | Sobretriaje | Coste de error por 100 mensajes |
|---|---|---|---|---|---|
| Qwen3.5-2B sin ajustar (base) | 62,2 % [55,0-69,0] | 43,5 % (30/69) [31,6-56,0] | 23,3 % | 14,4 % | 111,1 |
| Este modelo (v4) | 95,6 % [91,5-97,7] | 95,7 % (66/69) [87,8-99,1] | 1,7 % | 2,8 % | 4,4 |
| v3 (menos datos de hinglish) | 93,9 % [89,4-96,6] | 95,7 % (66/69) | 2,8 % | 3,3 % | 6,1 |
| v2 (primera version funcional) | 92,2 % [87,4-95,3] | 95,7 % (66/69) | 2,2 % | 5,6 % | 7,8 |
| Qwen3.5-4B, mismos datos que v2, en 4 bits | 89,4 % [84,1-93,1] | 87,0 % (60/69) | 6,1 % | 4,4 % | 39,4 |
| Gemini 3.1 Flash-Lite (API alojada, referencia) | 89,4 % [84,1-93,1] | 98,6 % (68/69) [92,2-100] | 0,6 % | 10,0 % | 10,6 |

Conjunto 3: 41 mensajes de hinglish tecleados por humanos en movil (10 emergencias).

| Sistema | Precision | Emergencias detectadas | Subtriaje |
|---|---|---|---|
| Qwen3.5-2B sin ajustar | 56,1 % | 5/10 | 29,3 % |
| v3 | 53,7 % | 6/10 | 14,6 % |
| Este modelo (v4) | 61,0 % | 6/10 | 12,2 % |
| Gemini 3.1 Flash-Lite | 85,4 % | 9/10 | 4,9 % |

Pruebas pareadas (McNemar exacto sobre las mismas 180 frases): v4 frente a base, 61 aciertos frente a 1, p < 0,001; v4 frente a Gemini, 16 frente a 5, p = 0,027; v4 frente a v3, 5 frente a 2, p = 0,45; v4 frente a v2, 8 frente a 2, p = 0,11; v4 frente a 4B, 15 frente a 4, p = 0,019.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa ~0,3 GB y el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4090; el autor indica que se ejecuta en la GPU de un portatil.
- Cabe en GPU consumer: si, en tarjetas de gama media con 6 GB o mas en bfloat16.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), decodificacion greedy (`do_sample=False`), `max_new_tokens=200`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test 180 frases) | Recall emergencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (v4) | 2B + LoRA | No disponible | 95,6 % | 95,7 % (66/69) | Apache 2.0 | Hugging Face, local |
| Qwen3.5-2B sin ajustar | 2B | No disponible | 62,2 % | 43,5 % (30/69) | No disponible | Hugging Face |
| Qwen3.5-4B (4 bits, mismos datos que v2) | 4B | No disponible | 89,4 % | 87,0 % (60/69) | No disponible | Hugging Face |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 89,4 % | 98,6 % (68/69) | Propietaria | API alojada |

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico ni esta validado clinicamente; no debe usarse con pacientes reales ni para decisiones clinicas.
- Entrenado y probado solo con texto sintetico; el rendimiento cae drasticamente en hinglish escrito por humanos reales (61,0 % frente al 85,4 % de Gemini).
- El conjunto de test 3 no es completamente virgen para v4, porque la especificacion de datos de v4 se redacto tras observar los fallos de v3 en ese conjunto.
- Riesgo de alucinacion en terminos medicos y en la clasificacion de banderas rojas; toda salida debe revisarse por un clinico cualificado.
- El adaptador se entreno con el mensaje desnudo y sin system prompt; anadir una instruccion larga queda fuera de la distribucion de entrenamiento.
- Aviso de nombres de pesos: el archivo exportado por Adaption usa `...model.language_model.layers...` (disposicion multimodal), mientras que `AutoModelForCausalLM` espera `...model.layers...`; PEFT omite silenciosamente los pesos del adaptador con solo un aviso y se obtiene el modelo sin ajustar. El `adapter_model.safetensors` en la raiz del repositorio corrige este problema.
- Licencia Apache 2.0 permisiva para uso comercial, pero las advertencias clinicas del autor siguen aplicando.
- Solo texto; no soporta vision, audio ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Farhanitrate0/triage-extractor-qwen3.5-2b-lora
- Repositorio del proyecto: https://github.com/farhanitrate0/Clinical-triage-dashboard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
