# Flipoe/NanoCAP-0.2-1B

## Resumen
NanoCAP 0.2 1B es un asistente de instrucciones pequeno para tareas breves de codigo y lenguaje general, desarrollado por Flipoe como fine-tune LoRA de Gemma 3 1B Instruct (unsloth/gemma-3-1b-it). El modelo base tiene aproximadamente 1.026 millones de parametros totales y la adaptacion LoRA de rango 32 anade 26.091.520 parametros entrenables (2,54% del total). Resuelve el problema de disponer de un asistente ligero ejecutable en dispositivos con recursos muy limitados (telefonos, tabletas, PCs solo CPU), combinando generacion de codigo Python breve con respuestas concisas a preguntas generales.

Es relevante por su enfoque minimalista y reproducible: entrenamiento supervisado con Unsloth sobre 2.000 ejemplos filtrados (1.000 de codigo y 1.000 de conversacion), una sola epoca y 112 pasos de optimizacion en una Tesla T4 en unos 7 minutos y 36 segundos. Se distribuye tanto como adaptador PEFT (safetensors) como en formato GGUF cuantizado Q5_K_M listo para llama.cpp, Ollama y aplicaciones moviles. Es una version temprana y ligeramente entrenada, orientada a experimentacion y uso en dispositivo, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 1B Instruct) con adaptador LoRA de rango 32 |
| Parametros totales | 1.025.977.472 (base); 26.091.520 entrenables en el adaptador (2,54%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; secuencias empaquetadas a 2.048 tokens durante el entrenamiento |
| Tipos de cuantizacion | GGUF Q5_K_M (incluido en el repo); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use (licencia "gemma"), con OCNL para la contribucion del autor |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelo fusionado y cuantizado Q5_K_M) |

## Arquitectura y entrenamiento
El modelo parte de Gemma 3 1B Instruct y se adapta mediante LoRA de rango 32 (alpha 32, dropout 0) aplicado a todas las capas de proyeccion de atencion y MLP: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El fine-tuning es supervisado (SFT) con la perdida calculada unicamente sobre las respuestas del asistente, dejando enmascarados los turnos del usuario, y usando la plantilla de chat de Gemma 3 con secuencias empaquetadas a 2.048 tokens (los 2.000 ejemplos se convirtieron en 335 filas empaquetadas).

Los datos de entrenamiento son 2.000 ejemplos de un unico turno tras filtrar los que superaban 3.500 caracteres: 500 de ise-uiuc/Magicoder-Evol-Instruct-110K y 500 de iamtarun/python_code_instructions_18k_alpaca para codigo, y 1.000 de HuggingFaceTB/smoltalk (configuracion "all", solo primer turno de usuario y asistente) para lenguaje general. Se uso AdamW de 8 bits con tasa de aprendizaje 2e-4, programacion coseno, 10 pasos de calentamiento y decaimiento de peso de 0,01, en una sola epoca con 112 pasos (tamano de lote 1 por dispositivo con 3 pasos de acumulacion de gradiente). La precision fue float32 porque Gemma 3 resulta inestable en fp16 sobre T4. La perdida paso de aproximadamente 1,67 en el paso 10 a 0,94 en el paso 110. Tras el entrenamiento, el adaptador se fusiono con los pesos base, se convirtio a GGUF y se cuantizo a Q5_K_M con llama.cpp. El software empleado fue Unsloth 2026.12.16, Transformers 5.18.0, PEFT 0.22.0, TRL 1.20.0 y PyTorch 2.14.1.

## Capacidades
- Generacion de texto breve y respuestas concisas a preguntas generales en ingles.
- Generacion de fragmentos cortos de codigo Python y explicaciones simples de codigo.
- Conversacion de un solo turno con plantilla de chat de Gemma 3.
- Uso en dispositivo via GGUF Q5_K_M en llama.cpp, Ollama y aplicaciones moviles compatibles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento con etiquetas think.
- Capacidades multilingues: solo ingles segun la informacion disponible.

## Casos de uso
- Asistencia de codigo en dispositivo: generar funciones Python breves (por ejemplo, comprobar palindromos) directamente en un telefono o tableta mediante llama.cpp o apps como PocketPal AI, aprovechando el GGUF Q5_K_M.
- Educacion y aprendizaje de programacion: explicar fragmentos de codigo simples en una o dos frases para principiantes, dado el entrenamiento con instrucciones de Magicoder y python_code_instructions.
- Prototipado rapido de asistentes conversacionales: validar plantillas de chat y flujos de respuesta breve en entornos de investigacion donde no se quiere depender de APIs externas.
- Pruebas de pipelines de cuantizacion y despliegue local: servir como caso de estudio de fusión de adaptador LoRA, conversion a GGUF y ejecucion con Ollama usando un Modelfile con la linea FROM.
- Respuestas generales cortas sin conexion: atender preguntas divulgativas (por ejemplo, por que el cielo es azul) en entornos sin red, con generacion limitada a unos cientos de tokens.
- Investigacion sobre eficiencia de entrenamiento: reproducir el ciclo completo de SFT con Unsloth en una T4 en menos de 8 minutos para estudiar el efecto de LoRA y del tamano del dataset en modelos de 1B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no se ha evaluado en benchmarks formales y que las unicas comprobaciones fueron algunas preguntas manuales.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 1B en float32 requiere aproximadamente 4 GB (se recomienda float32 o bfloat16, ya que Gemma 3 es inestable en fp16); el GGUF Q5_K_M reduce considerablemente el consumo y permite ejecucion en CPU y moviles, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4 (Google Colab); para inferencia en GPU de consumo cabe en tarjetas modernas con unos 4-6 GB de VRAM disponibles en bfloat16.
- Cabe en GPU de consumo: si, en GPUs de gama media con soporte de bfloat16; tambien disenado para CPU y dispositivos moviles mediante el GGUF Q5_K_M.
- Opciones de despliegue: Transformers + PEFT (adaptador sobre unsloth/gemma-3-1b-it), llama.cpp (llama-cli con el archivo GGUF), Ollama (ollama create con un Modelfile FROM) y aplicaciones basadas en llama.cpp como PocketPal AI. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible. El autor recomienda temperatura 0,3-0,5 y top_p 0,95; el ejemplo de la model card usa max_new_tokens 256 con temperatura 0,4 y top_p 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NanoCAP 0.2 1B | 1,03B base + 26M adaptador | No disponible (secuencias empaquetadas a 2.048 en entrenamiento) | Gemma Terms of Use + OCNL | Repo de Hugging Face, GGUF Q5_K_M | Fine-tune LoRA ligero, solo ingles, sin benchmarks |
| unsloth/gemma-3-1b-it (modelo base) | 1,03B | No disponible en la informacion | Gemma | Hugging Face | Modelo instructivo original; NanoCAP parte de el |
| Otros modelos de 1B | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparaciones de modelos comparables |

## Limitaciones y advertencias
- Es un modelo pequeno y poco entrenado (2.000 ejemplos, 1 epoca): comete errores, inventa hechos y falla en programas largos o complejos.
- Las respuestas de codigo son cortas y a veces simplistas; el propio autor senala que la funcion de palindromos generada convierte a minusculas pero no ignora espacios ni puntuacion. Revisar y probar siempre el codigo generado.
- Riesgo de alucinacion alto por tamano y falta de entrenamiento extensivo.
- Idioma: entrenado y probado unicamente en ingles; no hay garantias en otros idiomas, incluido el castellano.
- Sin evaluacion en benchmarks formales; solo pruebas manuales puntuales.
- Seguridad: no incluye entrenamiento de seguridad adicional al de Gemma 3 1B Instruct. No usar para decisiones que afecten a salud, seguridad, dinero o derechos legales.
- Licencia: se rige por Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial debe cumplir dichas condiciones. La contribucion del autor usa la licencia OCNL. Revisar tambien las licencias de los datasets (Magicoder-Evol-Instruct-110K, python_code_instructions_18k_alpaca y smoltalk) antes de reutilizar o redistribuir el modelo.
- Estabilidad numerica: Gemma 3 puede volverse inestable en float16; usar float32 o bfloat16.
- Orientado a experimentacion y uso en dispositivo, no a produccion.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/Flipoe/NanoCAP-0.2-1B
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Datasets: ise-uiuc/Magicoder-Evol-Instruct-110K, iamtarun/python_code_instructions_18k_alpaca, HuggingFaceTB/smoltalk (en Hugging Face)
- Software relacionado: Unsloth, llama.cpp, Ollama, PocketPal AI (no se proporcionan URLs concretas en la informacion disponible)
