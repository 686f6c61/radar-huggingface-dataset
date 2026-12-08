# lordrishi/eyemeanit-v4

## Resumen

EyeMeanIt v4 es un adaptador LoRA sobre Qwen3.5-4B desarrollado por lordrishi para un caso de uso muy concreto dentro de la tecnología asistencial: la expansión de mensajes escritos con teclado de seguimiento ocular (eye-gaze) por personas con ELA o parálisis cerebral. El usuario teclea solo la inicial de cada palabra para ahorrar esfuerzo, y el modelo reconstruye hasta tres frases candidatas que encajan con esas letras, teniendo en cuenta que el gaze puede sustituir una letra por una vecina en QWERTY, omitirla o duplicarla. Además, marca con `safety_ambiguous` los casos en que dos interpretaciones plausibles tienen significados opuestos o críticos para la seguridad (no/more, start/stop, ayuda), para que la app pregunte en lugar de adivinar.

El adaptador se apoya en Qwen3.5-4B como modelo base y se distribuye en dos formatos: PEFT (safetensors) y GGUF f16 para llama.cpp. Según la model card, el adaptador tiene 42.467.328 parámetros y el repo ocupa 0,3 GB. Está pensado para ejecutarse sin fusionar con el modelo base, ya que la fusión y recuantización a 4 bits degrada gravemente el comportamiento aprendido.

Es relevante ahora porque aborda un problema de accesibilidad real con un enfoque de etiquetado determinista (las etiquetas se calculan a partir de la geometría del teclado, no las genera un modelo) y porque documenta con transparencia sus resultados frente al modelo base en un benchmark propio. No obstante, es un proyecto de hackathon, sin revisión clínica y con un rendimiento absoluto todavía bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre transformer Qwen3.5-4B |
| Parametros totales | 42.467.328 (adaptador); modelo base Qwen3.5-4B aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el despliegue de referencia (`-c 4096`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Base Q4_K_M (4 bits) en el despliegue medido; adaptador en f16; PEFT en safetensors |
| Idiomas soportados | en, hi (Hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador f16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre Qwen3.5-4B, entrenado durante 5 épocas sobre 6.000 filas. El entrenamiento se realizó con Adaption AutoScientist en modo raw, es decir, usando las etiquetas tal cual se calcularon. Las etiquetas (abreviaturas, deslizamientos de gaze y flag `safety_ambiguous`) se computan a partir de la geometría del teclado QWERTY mediante código propio, nunca se generan con un modelo, lo que reduce el riesgo de etiquetas ruidosas.

Los datos de entrenamiento se construyeron con Adaption Adaptive Data: 201 plantillas semilla escritas a mano se expandieron a 3.805 plantillas cortas de respuesta AAC en primera persona, en inglés y Hinglish, además de pares de "context-flip". Cada llamada a Adaption quedó registrada en un libro de créditos de 81 entradas, lo que permite trazar el linaje de los datos. No se mencionan RLHF ni DPO. La innovación principal no es arquitectónica sino de diseño del problema: modelar explícitamente el ruido del gaze y la ambigüedad semántica peligrosa como salida estructurada en JSON.

## Capacidades

- Expansión de abreviaturas: convierte iniciales espaciadas (`m s`) en hasta tres frases completas ordenadas por probabilidad.
- Tolerancia al ruido de gaze: admite sustitución por tecla vecina, omisión y duplicación de letras.
- Detección de ambigüedad de seguridad: activa `safety_ambiguous` cuando dos candidatas tienen significados opuestos o críticos.
- Salida estructurada en JSON con el esquema `{"candidates": [...], "safety_ambiguous": bool}`.
- Condicionamiento por contexto conversacional: usa la última línea del cuidador para desambiguar.
- Soporte de dos idiomas: inglés y Hinglish.
- Modo thinking desactivado explícitamente en el prompt de referencia.
- No se documentan tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Comunicación AAC asistida: la app envía la última frase del cuidador y las iniciales tecleadas; el modelo devuelve candidatas que la interfaz muestra como botones grandes para que la persona elija, evitando que el sistema hable por ella.
- Confirmación de mensajes críticos: cuando `safety_ambiguous` es verdadero, la app presenta las dos interpretaciones opuestas (por ejemplo "more sugar" y "no sugar") antes de enviar nada, reduciendo el riesgo de malentendidos peligrosos.
- Corrección de errores de gaze en tiempo real: al permitir sustituciones por teclas vecinas, el modelo recupera frases que la comprobación literal de letras descartaría.
- Soporte bilingüe para usuarios de Hinglish: cubre hablantes que mezclan hindi e inglés, un perfil poco atendido por asistentes generalistas.
- Integración en pipelines de CI/CD para validación de etiquetas: el código de etiquetado determinista y el benchmark público permiten reentrenar y comparar versiones de forma reproducible.
- Investigación en accesibilidad: sirve como línea base reproducible para estudiar expansión de abreviaturas ruidosas con modelos pequeños en CPU.
- Despliegue en hardware modesto: al correr en CPU de portátil con llama.cpp, encaja en entornos domésticos o clínicos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre tests held-out, base en 4 bits en CPU de portátil, decodificación greedy:

| Test | Base Qwen3.5-4B | EyeMeanIt v4 |
|---|---|---|
| Mensajes cotidianos con deslizamientos simulados (222): top-1 | 6,8 % | 17,6 % |
| Pares context-flip (27): frase correcta en top-3 | 11,1 % | 35,2 % |
| Los 15 mensajes donde un desliz invierte el significado: protegidos / invertidos | 0 / 4 | 5 / 0 |
| Significado erróneo en primera posición, sobre 460 filas | 27 | 2 |
| Frase correcta en top-3, sobre 460 filas | 71 | 122 |
| Filas Hinglish, top-3 | 1,7 % | 11,7 % |
| Tiempo por mensaje (8 hilos, i5 a 15 W) | no disponible | 5-6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/CPU: el despliegue medido usa base Q4_K_M más adaptador f16 en CPU de portátil (i5 a 15 W, 8 hilos), sin GPU.
- GPU recomendadas: no disponible; el proyecto está orientado a CPU.
- Cabe en GPU de consumo: previsiblemente sí con el base cuantizado a 4 bits, aunque no se documenta.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--lora`; PEFT con transformers para el adaptador safetensors.
- Latencia: 5-6 s por mensaje en el hardware de referencia; throughput no disponible.
- Advertencia de despliegue: usar el adaptador sin fusionar; la fusión y recuantización a 4 bits reduce el top-3 de context-flip de 35 % a 13 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EyeMeanIt v4 | Adaptador 42,4 M sobre Qwen3.5-4B | 4096 en despliegue | Expansión AAC con flag de seguridad | apache-2.0 | Hugging Face + GitHub |
| Qwen3.5-4B (base) | 4B | no disponible | LLM generalista | no disponible en la información | Hugging Face |
| Asistentes AAC comerciales | no disponible | no disponible | Propietario, cerrado | propietaria | Comercial |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No ha sido revisado clínicamente ni probado con usuarios reales según la model card.
- Rendimiento absoluto bajo: top-1 del 17,6 % en mensajes cotidianos y top-3 del 35,2 % en pares context-flip.
- La fusión del adaptador con el base y la recuantización a 4 bits degradan el comportamiento; debe usarse sin fusionar.
- Requiere un prompt exacto, un solo turno de usuario, letras espaciadas y thinking desactivado; desviarse del formato puede degradar la salida.
- El modelo puede pedir confirmación innecesariamente sin la comprobación adicional de la app (43 % de filas seguras frente a 7,4 % con `grade.letter_check`).
- Cobertura lingüística limitada a inglés y Hinglish; el rendimiento en Hinglish es notablemente inferior (11,7 % top-3).
- Riesgo de alucinación en candidatas que no encajan con las letras tecleadas; la app debe validar cada candidata.
- Proyecto de hackathon (Adaption × HackCulture, diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento inciertos.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de validación clínica desaconseja su uso en producción sanitaria sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lordrishi/eyemeanit-v4
- Repositorio de código, app y resultados: https://github.com/Rishikoli/Eyemeanit
- Resultados completos: https://github.com/Rishikoli/Eyemeanit/blob/main/RESULTS.md
- Benchmark: https://huggingface.co/datasets/lordrishi/eyemeanit-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF del base: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
