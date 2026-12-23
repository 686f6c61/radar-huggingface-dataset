# Farhanitrate0/triage-extractor-qwen3.5-2b-lora

## Resumen

triage-extractor-qwen3.5-2b-lora es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario Farhanitrate0. Su funcion es extraer sintomas y banderas rojas de mensajes breves de pacientes escritos en ingles, hindi romanizado (hinglish) o frances, devolviendo un objeto JSON estructurado con listas de sintomas activos, negados, pasados y senales de alarma. Forma parte del proyecto Clinical-triage-dashboard, donde sustituye a una llamada a la API de Gemini para la etapa de extraccion de informacion.

El modelo no decide el nivel de triaje: esa tarea la realizan reglas fijas y legibles a partir del JSON extraido. El adaptador ocupa aproximadamente 0,3 GB en el repositorio y esta pensado para ejecutarse en una GPU de portatil sin enviar texto de pacientes a terceros. La licencia es Apache 2.0 y el modelo esta etiquetado como prototipo de investigacion, no validado clinicamente y entrenado exclusivamente con texto sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen3.5-2B) |
| Parametros totales | No disponible (adaptador de ~0,3 GB; el modelo base tiene 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada de hasta ~2.000 caracteres) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 sobre el base) |
| Idiomas soportados | Ingles, hindi romanizado (hinglish), frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT sobre la clase causal-LM de Qwen3.5-2B, un transformer de 2.000 millones de parametros. El entrenamiento se realizo sobre texto sintetico generado con un "Invent spec", sin datos de pacientes reales. La version v4 anadio 1.106 filas de hinglish con estilo WhatsApp tras detectar que la version v3 fallaba en mensajes reales escritos en telefono (solo el 10 % del hinglish de entrenamiento usaba ortografia de telefono frente al 85 % de los mensajes reales).

El adaptador se entreno con el mensaje desnudo, sin prompt de sistema, y se recomienda decodificacion greedy. La salida debe ser un unico objeto JSON con las claves `active_symptoms`, `negated_symptoms`, `past_symptoms` y `red_flags`; esta ultima solo admite siete valores cerrados. Los hallazgos se expresan en terminos medicos breves en ingles independientemente del idioma de entrada.

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre de pacientes en JSON con sintomas activos, negados y pasados.
- Deteccion de banderas rojas: identifica siete categorias cerradas (inconsciencia o ausencia de respiracion, crisis convulsiva activa, anafilaxia, signos de ictus, hemorragia grave, intoxicacion o sobredosis y riesgo de autolesion).
- Multilingue: procesa ingles, hinglish y frances, normalizando la salida a ingles.
- Manejo de texto no medico: saludos y mensajes sin contenido clinico devuelven cuatro listas vacias.
- No soporta tool calling, agentes ni razonamiento multi-paso; su funcion es una unica extraccion por mensaje.
- No es multimodal: el adaptador es solo de texto.

## Casos de uso

- Clasificacion previa en un panel de triaje clinico: el adaptador extrae sintomas y banderas rojas de cada mensaje y unas reglas fijas asignan el nivel CTAS; el modelo nunca elige el nivel, lo que facilita la auditabilidad.
- Prototipos de investigacion en entornos sin conexion: al ejecutarse en una GPU de portatil y no enviar texto a terceros, permite experimentar con datos sinteticos sin exponer informacion sensible.
- Evaluacion de tecnicas de adaptacion LoRA en dominios medicos: sirve como caso de estudio reproducible con codigo de evaluacion incluido (`hackathon/eval/stats.py`).
- Extraccion de sintomas en aplicaciones multilingues de bajo coste: cubre mensajes en ingles, hinglish y frances con un unico modelo de 2B.
- Generacion de conjuntos de datos etiquetados: puede usarse para preanotar mensajes sinteticos antes de revision humana.
- Comparacion de modelos locales frente a APIs alojadas: el repositorio incluye pruebas pareadas (McNemar exacto) frente a Gemini 3.1 Flash-Lite que pueden reproducirse.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (180 frases escritas a mano, 69 emergencias):

| Sistema | Precision | Recall de emergencias | Subtriaje | Sobretriaje | Coste de error por 100 msgs |
|---|---|---|---|---|---|
| Qwen3.5-2B sin ajustar (base) | 62,2 % | 43,5 % (30/69) | 23,3 % | 14,4 % | 111,1 |
| Este modelo (v4) | 95,6 % | 95,7 % (66/69) | 1,7 % | 2,8 % | 4,4 |
| v3 (menos hinglish) | 93,9 % | 95,7 % (66/69) | 2,8 % | 3,3 % | 6,1 |
| v2 (primera version) | 92,2 % | 95,7 % (66/69) | 2,2 % | 5,6 % | 7,8 |
| Qwen3.5-4B, mismos datos que v2, en 4 bits | 89,4 % | 87,0 % (60/69) | 6,1 % | 4,4 % | 39,4 |
| Gemini 3.1 Flash-Lite (API alojada, referencia) | 89,4 % | 98,6 % (68/69) | 0,6 % | 10,0 % | 10,6 |

En hinglish real escrito en telefono (41 mensajes, 10 emergencias):

| Sistema | Precision | Emergencias detectadas | Subtriaje |
|---|---|---|---|
| Qwen3.5-2B sin ajustar | 56,1 % | 5/10 | 29,3 % |
| v3 | 53,7 % | 6/10 | 14,6 % |
| Este modelo (v4) | 61,0 % | 6/10 | 12,2 % |
| Gemini 3.1 Flash-Lite | 85,4 % | 9/10 | 4,9 % |

Pruebas pareadas con McNemar exacto sobre las mismas 180 frases: v4 frente al base, 61 aciertos frente a 1 (p < 0,001), ganancia de +33,3 puntos; v4 frente a Gemini, 16 frente a 5 (p = 0,027), ganancia de +6,1 puntos; v4 frente a 4B, 15 frente a 4 (p = 0,019).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa ~0,3 GB y el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en bfloat16; no se especifican modelos concretos.
- Cabe en GPU de consumo (por ejemplo, RTX 3060, 4060 o 4090) segun el tamano del base de 2B.
- Despliegue: la model card solo documenta carga con `transformers` y `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia tecnica: el archivo Adaption exporta los pesos con nombres `...model.language_model.layers...` (disposicion multimodal), mientras que `AutoModelForCausalLM` espera `...model.layers...`; PEFT omite silenciosamente los pesos del adaptador con solo un aviso, por lo que se obtiene el modelo sin ajustar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v4) | Base 2B + LoRA | No disponible (~2.000 caracteres de entrada) | 95,6 % | Apache 2.0 | Hugging Face, PEFT |
| Qwen3.5-2B sin ajustar | 2B | No disponible | 62,2 % | Apache 2.0 (base) | Hugging Face |
| Qwen3.5-4B (4 bits, mismos datos que v2) | 4B | No disponible | 89,4 % | Apache 2.0 (base) | Hugging Face |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 89,4 % (sintetico); 85,4 % (hinglish real) | Propietaria | API alojada |

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico ni esta validado clinicamente; no debe usarse con pacientes reales ni para decisiones clinicas.
- Entrenado y evaluado solo con texto sintetico; el rendimiento en hinglish real escrito en telefono cae al 61,0 % frente al 95,6 % del test sintetico, y Gemini sigue muy por delante en ese escenario.
- El conjunto de prueba de hinglish real (set 3) no es completamente independiente para v4, porque la especificacion de datos de v4 se escribio tras observar los fallos de v3.
- Requiere revision por un clinico cualificado antes de cualquier uso.
- Debe usarse con el mensaje desnudo y sin prompt de sistema; anadir instrucciones largas queda fuera de lo entrenado.
- Riesgo de alucinacion en la extraccion de sintomas no presente en el texto; no se han documentado sesgos especificos.
- Problema de nombres de pesos al cargar con `AutoModelForCausalLM`: PEFT omite el adaptador sin error.
- Solo texto; no admite vision ni audio.
- Solo tres idiomas (ingles, hinglish, frances).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Farhanitrate0/triage-extractor-qwen3.5-2b-lora
- Proyecto Clinical-triage-dashboard: https://github.com/farhanitrate0/Clinical-triage-dashboard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
