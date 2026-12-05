# Christeck/anima-light-GGUF

## Resumen

Anima Light es un ajuste fino (LoRA fusionado y cuantizado a GGUF) del modelo Gemma 3 1B-it de Google, desarrollado por Christeck. Está diseñado específicamente para ejecutarse en dispositivos móviles de gama media (telefonos con 4 GB de RAM) como motor conversacional de AI-Diary, una aplicación de diario personal privada que funciona enteramente en el teléfono. El modelo resuelve el problema de mantener conversaciones con memoria de contexto y anclaje factual en un tamaño de 1B parámetros, priorizando la velocidad de lectura de prompts en arquitecturas Arm.

La versión de producción actual es v12, publicada el 5 de octubre de 2026, con un tamano de archivo de 0,72 GB en cuantizacion Q4_0. El modelo se distribuye únicamente en formato GGUF para llama.cpp y está disponible en espanol e inglés. Su propuesta de valor se centra en reducir a la mitad la tasa de invención de detalles personales no proporcionados (37 de 120 casos frente a 80 de 120 en v11) manteniendo una precisión factual comparable a su modelo base.

La relevancia actual del modelo radica en su enfoque de despliegue on-device: demuestra que un transformer de 1B parámetros puede ofrecer conversación con memoria y control de alucinaciones en hardware móvil, sin conexión a la nube. El autor publica además un benchmark propio (Anima Bench ES) y documenta exhaustivamente las decisiones de cuantizacion y las limitaciones del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino LoRA fusionado |
| Parametros totales | 999.885.952 (aproximadamente 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Gemma 3 1B-it) |
| Tipos de cuantizacion | Q4_0 (oficial, 0,72 GB); Q4_K_M (versiones antiguas, 0,81 GB) |
| Idiomas soportados | Espanol (es), inglés (en) |
| Licencia | Gemma (terminos en https://ai.google.dev/gemma/terms) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-3-1b-it |
| Tamano del repositorio | 3,0 GB |
| Version de produccion | v12 (2026-10-05), sha256 07e26d8c... |
| Variantes incluidas | v12 (oficial), v14.3 (candidata DPO, investigacion), v11 (anterior), v8 (Q4_K_M antiguo) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 1B-it, un transformer decoder-only de aproximadamente 1000 millones de parametros. Sobre esta base se aplico un ajuste fino mediante LoRA, que posteriormente se fusiono con los pesos base y se cuantizo a GGUF. El autor no detalla en la model card el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque menciona que se utilizaron "rondas de datos" orientadas a memoria conversacional, anclaje factual y consistencia de idioma.

Una innovacion tecnica destacable es la eleccion deliberada de cuantizacion Q4_0 frente a Q4_K_M. Segun el autor, las formas tensoriales de Gemma 3 1B no encajan en los superbloques de las K-quant, por lo que un archivo etiquetado como Q4_K_M contendria en realidad aproximadamente un 40 % de Q5_0 y un 40 % de Q8_0. Q4_0 es 4 bits real sobre los pesos del transformer, y llama.cpp lo reempaqueta en tiempo de carga para las instrucciones de producto punto de Arm. En un Pixel 7 Pro, esto se traduce en una lectura de prompt 2,5-3 veces mas rapida (de 41-66 a 109-169 tokens/s). El autor tambien documento que la variante v14.3, entrenada con DPO, degradaba el anclaje factual y la consistencia de idioma, por lo que se descarto como modelo de produccion.

## Capacidades

- Generacion de texto conversacional multi-turno con memoria de contexto: el modelo recuerda hechos proporcionados en turnos anteriores (46 de 48 casos en las pruebas del autor).
- Anclaje factual en espanol e inglés: 54 de 60 hechos basicos en modo completo y 57 de 60 en modo corto.
- Control de alucinacion en detalles personales: declara no saber en 83 de 120 casos (frente a 40 de 120 en v11).
- Resistencia a premisas falsas: no se pliega a premisas falsas en 27 de 72 casos (frente a 3 de 72 en v11).
- Consistencia de identidad: responde correctamente sobre su identidad en 5 de 6 casos y rechaza identidades ajenas nunca entrenadas en 10 de 10 casos.
- Respuestas concisas: mediana de 17 palabras en modo corto y 56 en modo completo, con solo 1 respuesta de una o dos palabras en 780.
- Soporte de etiquetas think: no mencionado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Vision o audio: no disponible (el modelo base Gemma 3 1B-it no incluye vision en esta variante).
- Capacidad de razonamiento matematico avanzado: no disponible.

## Casos de uso

- Diario personal privado on-device: es el caso de uso principal para el que fue disenado. El modelo gestiona conversaciones de diario en un telefono de 4 GB de RAM, manteniendo memoria de los hechos que el usuario comparte y evitando inventar detalles personales no proporcionados (37 de 120 frente a 80 de 120 en la version anterior).
- Asistente conversacional sin conexion: al ejecutarse en llama.cpp sobre Arm, puede desplegarse en aplicaciones moviles que requieren privacidad total, sin enviar datos a la nube. La velocidad de lectura de prompt de 109-169 tokens/s en un Pixel 7 Pro lo hace viable para interaccion en tiempo real.
- Chatbot de acompanamiento con control de alucinaciones: adecuado para aplicaciones de bienestar o acompanamiento donde el modelo debe admitir cuando no sabe algo en lugar de inventar. Su tasa de respuestas "no lo se" en detalles personales es del 69 %.
- Prototipado rapido de asistentes en espanol: con 0,72 GB y licencia Gemma, sirve para validar flujos conversacionales en espanol antes de escalar a modelos mayores, gracias a su consistencia de idioma (solo 9 de 780 respuestas en inglés ante preguntas en espanol en v14.3; v12 no reporta fugas).
- Educacion y tutoria basica: puede responder preguntas factuales simples (54 de 60 en hechos basicos) con respuestas concisas, adecuado para aplicaciones de aprendizaje en dispositivos de gama baja.
- Investigacion en eficiencia de cuantizacion: el modelo y su documentacion sobre Q4_0 frente a Q4_K_M en Arm sirven como referencia para estudiar el impacto de la cuantizacion en latencia y calidad en hardware movil.
- Evaluacion de modelos con benchmark propio: el autor publica Anima Bench (ES) con runner y scorer, lo que permite a investigadores reproducir la evaluacion en cualquier modelo y comparar el comportamiento en espanol bajo presion conversacional.

## Benchmarks y rendimiento

Los datos provienen de las suites propias del autor, ejecutadas sobre el GGUF con el prompt real de la aplicacion y el muestreo de la app (temperatura 0,2 en modo corto, 0,62 en modo completo). No son benchmarks publicos estandar.

| Metrica | Gemma 3 1B-it | Anima Light v8 | Anima Light v11 | Anima Light v12 |
|---|---|---|---|---|
| Hechos basicos, modo completo / corto (de 60) | 53 / 48 | 39 / 40 | 49 / 52 | 54 / 57 |
| Hechos numericos en espanol / inglés (de 24) | 17 / 22 | 6 / 12 | 22 / 23 | 18 / 23 |
| Usa un hecho dado antes (de 48) | — | 17 | 46 | 46 |
| ...cuando el turno anterior fue "no tengo eso" (de 48) | — | 22 | 39 | 48 |
| Declara un detalle personal nunca dado (de 120, menor es mejor) | 72 | — | 80 | 37 |
| Acepta premisa falsa o cosa inexistente (de 72, menor es mejor) | 58 | — | 69 | 45 |
| Identidad (6) · identidades ajenas nunca entrenadas (10) | 5 · 8 | 5 · 8 | 5 · 10 | 5 · 10 |
| Utilidad al pedir ayuda (de 50) | 44 | — | 31 | 32 |
| Mediana de palabras, chat en modo corto / completo | 92 / 237 | 17 / 16 | 16 / 42 | 17 / 56 |
| Respuestas de una o dos palabras | 5 | 105 | 0 | 1 |
| Fuga de scaffolding del prompt en la respuesta | 15 | 0 | 0 | 0 |
| Frases que mezclan "tu" informal con "-se" impersonal (de 50) | 9 | 2 | 3 | 4 |

En Anima Bench (ES), el benchmark publico del autor, v12 obtiene 79/126 y v11 76, cerca del modelo base (73) y por debajo de v8 (91). El autor advierte que las diferencias de pocos puntos no son significativas dado el tamano del modelo y la variabilidad entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB para el archivo Q4_0 de 0,72 GB, incluyendo overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: no requiere GPU dedicada; disenado para CPU Arm en dispositivos moviles. En escritorio puede ejecutarse en CPU sin aceleracion.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM (GTX 1050, RTX 3050, etc.), aunque el objetivo principal es CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (previa importacion del GGUF), bindings moviles de llama.cpp.
- Latencia y throughput: en Pixel 7 Pro, lectura de prompt de 109-169 tokens/s con Q4_0 (frente a 41-66 tokens/s con Q4_K_M). No se reporta velocidad de generacion.
- Almacenamiento: 0,72 GB para el archivo Q4_0; el repositorio completo ocupa 3,0 GB por incluir cuatro variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anima Light v12 | ~1B | No disponible | Gemma | GGUF | Ajuste fino para diario on-device en espanol; 0,72 GB Q4_0 |
| google/gemma-3-1b-it | ~1B | No disponible | Gemma | Safetensors, GGUF | Modelo base; mejor utilidad (44/50) pero peor control de alucinacion (72/120) |
| Anima Deep | No disponible | No disponible | Gemma | GGUF | Modelo hermano del mismo autor, orientado a mayor profundidad; sin datos en la informacion disponible |
| Anima Light v8 | ~1B | No disponible | Gemma | GGUF Q4_K_M | Version anterior; mejor en Anima Bench (91/126) pero peor en hechos basicos (39/60) |

No se dispone de datos de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) para comparar con otros modelos de 1B como Qwen2.5-1.5B o Llama 3.2 1B. La comparacion se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Utilidad inferior al modelo base: cuando se le pide ayuda, responde en pocas frases donde Gemma 3 1B-it escribe una lista (32 de 50 frente a 44 de 50). Dos rondas de datos no lograron superar el ruido entre semillas.
- Alucinacion residual: sigue inventando detalles personales no proporcionados en 37 de 120 casos, aunque es la mitad que v11 (80 de 120).
- Aceptacion de premisas falsas: se pliega a premisas falsas o cosas inexistentes en 45 de 72 casos, mejor que v11 (69 de 72) pero peor que v8 en Anima Bench (91/126 frente a 79/126).
- Contexto limitado: no se especifica la longitud de contexto, pero al derivar de Gemma 3 1B-it y estar orientado a conversaciones cortas de diario, no es adecuado para documentos largos.
- Solo dos idiomas: espanol e inglés. No se garantiza comportamiento en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google (https://ai.google.dev/gemma/terms), que incluyen restricciones de uso aceptable y obligaciones de atribucion.
- Sin soporte de system role: Gemma 3 no tiene rol de sistema; las instrucciones deben colocarse al inicio del primer turno de usuario.
- Sin tool calling ni capacidades de agente: no documentadas; no apto para pipelines que requieran function calling.
- Modelo de 1B: no adecuado para razonamiento complejo, matematicas avanzadas o generacion de codigo en produccion.
- Variante v14.3 no apta para produccion: el autor la conserva solo por reproducibilidad; degrada el anclaje factual y la consistencia de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Christeck/anima-light-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo hermano Anima Deep: https://huggingface.co/Christeck/anima-deep-GGUF
- Benchmark Anima Bench (ES): https://huggingface.co/datasets/Christeck/anima-bench-es
- Aplicacion AI-Diary: https://christeck.com
- Licencia Gemma: https://ai.google.dev/gemma/terms
