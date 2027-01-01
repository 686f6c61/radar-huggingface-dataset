# ambitionmagician/drbrentallenjensen-verified-math

## Resumen
Verified Math es un modelo especializado en resolucion de problemas aritmeticos y problemas de enunciado (word problems) con verificacion explicita. Lo publica el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) en el Hub de Hugging Face bajo el identificador `ambitionmagician/drbrentallenjensen-verified-math`.

El modelo se construye a partir de HuggingFaceTB/SmolLM2-360M-Instruct, al que se le aplica un adaptador LoRA de 300 pasos (r16, alpha 32, modulos lineales) entrenado sobre un paquete sintetico de matematicas verificadas de 2.400 filas. Tras fusionar el adaptador y cuantizar a GGUF Q4_K_M, el resultado ocupa 270.590.400 bytes (~271 MB) y se ejecuta en llama.cpp, Ollama u otros runners compatibles.

Su propuesta es acotada: resolver cada operacion paso a paso, autorrevisar el resultado contra los datos iniciales y terminar siempre con una linea `Final answer:` extraible. Es un asistente de estudio y calculadora de primer paso para problemas cotidianos, no un modelo de razonamiento matematico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct de base, LoRA fusionado) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud de secuencia 256) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`drbrentallenjensen-verified-math-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de SmolLM2-360M-Instruct (snapshot `a10cc151`) y conserva su arquitectura transformer decoder-only de 361,8 millones de parametros. Sobre ella se entrena un adaptador LoRA con r=16 y alpha=32, aplicado a todas las capas lineales, durante 300 pasos con batch efectivo de 8, longitud de secuencia 256, learning rate 2e-4 con schedule coseno y entrenamiento en CPU en fp32, completado el 28 de diciembre de 2026.

Los datos de entrenamiento proceden de un split de destilacion de matematicas verificadas de 2.400 filas (semilla 42), con 2.200 filas de entrenamiento y 100 de validacion. El formato de prompt empleado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`. El autor reporta una evaluacion sellada sobre 100 items (prompts enviados a un asiento de puntuacion separado de las respuestas doradas, decodificacion greedy, max 320 tokens nuevos, token-set F1 y exact match de la respuesta final): la token-F1 pasa de 0,3006 a 0,9671 y el exact match de respuesta final pasa de 0,15 a 0,77, con un delta medio de +0,6665 F1 (sha256 del examen sellado `c8dd8a4cd936a17c7348f7537f51c2bee532bc51817b5e5a3f375a237a743c7f`). No se indica uso de RLHF ni DPO.

## Capacidades
- Resolucion de aritmetica multi-paso: porcentajes, cambio, tarifas, ratios, areas y perimetros.
- Problemas de enunciado cotidianos con varios pasos encadenados.
- Generacion de la solucion paso a paso con los numeros explicitos en cada linea.
- Autorrevision antes de comprometer la respuesta (recalcular, sumar de vuelta el cambio, comprobar unidades).
- Salida estructurada con linea `Final answer:` extraible de forma automatica.
- Ejecucion completamente offline en hardware modesto, sin dependencias de nube.
- Modelo puramente textual; no se declaran capacidades de tool calling, agentes, vision ni audio.
- Multilingue: solo ingles (etiqueta `en`).

## Casos de uso
- Asistente de estudio de primaria y secundaria: el estudiante plantea un problema en formato `### Instruction:` y recibe la derivacion completa, lo que permite localizar el error concreto en lugar de copiar el resultado.
- Calculadora de primer paso en scripts de pequeno negocio: cambio en ventas, costes por unidad, contenido de tarifas; el formato `Final answer:` permite parsear la respuesta desde un wrapper en Python.
- Evaluacion y auditoria de cadenas de razonamiento: servir como modelo de referencia para comparar la trazabilidad de otros modelos pequenos en tareas aritmeticas.
- Pruebas de pipelines locales en llama.cpp u Ollama: modelo de 271 MB util para validar integraciones de inferencia offline, plantillas de prompt y runners en entornos sin GPU.
- Educacion en entornos sin conectividad: aulas o bibliotecas con equipos sin acceso a internet donde se necesita soporte matematico basico sin cuentas ni telemetria.
- Generacion y validacion de datos sinteticos: usar el modelo como generador de soluciones paso a paso con `Final answer:` para construir o ampliar conjuntos de drill aritmetico.
- Aplicaciones de borde (edge): prototipos en Raspberry Pi o portatil de gama baja donde un modelo de 360M en Q4_K_M cabe en memoria sin GPU dedicada.

## Benchmarks y rendimiento
El autor publica una unica evaluacion propia, no benchmarks estandar (MMLU, GSM8K, HumanEval, etc.) ni comparaciones con otros modelos:

| Metrica (examen sellado, 100 items) | Base SmolLM2-360M-Instruct | Verified Math (Q4_K_M) | Delta |
|---|---|---|---|
| Token-set F1 | 0,3006 | 0,9671 | +0,6665 |
| Exact match respuesta final | 0,15 | 0,77 | +0,62 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~271 MB de pesos en Q4_K_M; en la practica cabe en 0,5-1 GB de RAM/VRAM incluyendo KV cache con contexto corto.
- GPU recomendadas: no requiere GPU; funciona en CPU con llama.cpp u Ollama. En GPU cabe en cualquier tarjeta consumer (GTX 1050, RTX 2060, 3060, 4090), incluso iGPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU actual y en muchas integradas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (`ollama run ambitionmagician/drbrentallenjensen-verified-math`), cualquier runner compatible con GGUF; no se documentan pesos safetensors para vLLM o TGI.
- Latencia y throughput estimados: no disponible. El autor indica que entra en hardware modesto, pero no publica cifras de tokens/s ni latencia.
- Longitud de secuencia de entrenamiento: 256 tokens. El examen sellado se ejecuto con greedy decoding y max 320 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento reportado |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-verified-math | 361,8 M | no disponible | Apache-2.0 | en | F1 0,9671 / exact 0,77 (examen propio) |
| HuggingFaceTB/SmolLM2-360M-Instruct (base) | 361,8 M | no disponible en esta ficha | Apache-2.0 | en | F1 0,3006 / exact 0,15 (mismo examen) |
| Qwen2.5-0.5B / Llama-3.2-1B u otros de tamano similar | no disponible | no disponible | no disponible | multilingue | no disponible en la informacion | 

Comparativa limitada: solo se dispone de los datos del propio modelo y de su base declarada. No se han proporcionado resultados de terceros para contrastar.

## Limitaciones y advertencias
- Es un modelo de 360M: puede ser fluido y estar equivocado. El formato paso a paso facilita detectar errores, no los elimina.
- Distribucion sintetica de entrenamiento: el delta de F1 prueba aprendizaje en esa distribucion concreta, no dominio matematico general.
- Unica metrica publicada: examen propio hecho por el autor; no hay evaluaciones independientes ni benchmarks estandar.
- Exact match de respuesta final del 0,77: aproximadamente uno de cada cuatro problemas del examen sellado no acaba en la respuesta correcta exacta.
- Solo ingles; no multilingue.
- Sin tool calling ni agentes; fuera de su tema (matematicas verificadas) no esta entrenado.
- Contexto de entrenamiento corto (256 tokens) y no se especifica la ventana extendida de inferencia.
- No usar como consejo profesional (medicina, ingenieria, finanzas, seguridad): el propio autor lo declara como ayuda de estudio y calculadora de primera pasada.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar avisos de licencia y a no reclamar respaldo del autor.
- No se documentan sesgos conocidos; siendo un modelo entrenado en ingles y en problemas sinteticos, cabe esperar sesgos de distribucion en moneda, unidades y contexto cultural estadounidense.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-verified-math
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-verified-math
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Kits y pagina del autor: https://drbrentallenjensen.gumroad.com
