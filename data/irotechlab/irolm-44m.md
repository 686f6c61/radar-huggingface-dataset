# irotechlab/IROLM-44M

## Resumen

IROLM-44M es un modelo de lenguaje de 44,8 millones de parámetros desarrollado por IROTechLab y entrenado desde cero para conversación cotidiana en Hinglish (hindi romanizado combinado con inglés), hindi en devanagari e inglés. Su propósito es ofrecer un asistente conversacional ultraligero, capaz de funcionar en CPU o en hardware muy modesto, con robustez frente a fragmentos y variaciones de ortografía, mayúsculas y puntuación.

La arquitectura es un transformer de estilo GPT con 8 capas, dimensión de modelo de 640 y 10 cabezas de atención, con una ventana de contexto de solo 256 tokens (unos 150 palabras) y un vocabulario BPE personalizado de 8194 entradas que incluye los tokens especiales de ChatML. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M (aproximadamente 36 MB), con el tokenizador y la plantilla de chat embebidos, lo que permite ejecutarlo directamente con llama.cpp sin descargar pesos sin cuantizar.

Es relevante ahora porque representa un caso de entrenamiento desde cero y publicación en abierto (licencia MIT) de un modelo conversacional específico para un registro lingüístico poco cubierto, el Hinglish, en un tamaño que cabe en cualquier portátil. La versión publicada es la final previa al lanzamiento, ajustada con varias etapas de fine-tuning para que el modelo termine sus respuestas con el token de fin de turno en lugar de continuar el diálogo como si fuera el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo GPT, 8 capas, d_model 640, 10 cabezas de atencion |
| Parametros totales | 44.797.440 (44,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (aproximadamente 150 palabras) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 36 MB); no se publican otros niveles |
| Idiomas soportados | Hindi (devanagari), ingles y Hinglish (hindi romanizado + ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tokenizador y plantilla ChatML embebidos); no se incluyen pesos sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de estilo GPT con 8 capas, dimensión de modelo de 640 y 10 cabezas de atención, con un vocabulario de 8194 tokens BPE personalizado que incluye los tokens especiales `im_start` e `im_end` propios de ChatML. El checkpoint final es `irolm-v3c6-step800`. No se documentan innovaciones de atención alternativa ni mecanismos de decodificación especulativa; el foco técnico del proyecto está en el ajuste conversacional incremental sobre un modelo base diminuto.

El entrenamiento se realizó desde cero en fases, con un total de 13.600 pasos: 9.000 de entrenamiento base de diálogo, 600 de ajuste de hechos y autopresentación, 1.500 de ajuste a ChatML con pérdida solo en el turno del asistente, 500 de paráfrasis, 600 de saludos con y sin bloque de sistema, 600 de robustez de formato de cabecera y 800 de hechos multiturno. Las etapas posteriores se añadieron para corregir un fallo conocido del modelo base: continuar la transcripción adoptando el rol del usuario. Los datos provienen de conjuntos permisivos y atribuidos (conversaciones Hinglish diarias con licencia MIT, un conjunto instructivo de Hinglish con Apache-2.0, diálogos diarios en inglés con CC-BY-4.0 y particiones de validación y test de DailyDialog con CC-BY-NC-SA-4.0), junto con diálogos semilla escritos a mano, bloques de saludos, variantes con ruido tipográfico y una base de conocimiento de hechos básicos sobre India y sobre la identidad de IROTechLab e IROLM, en inglés, Hinglish e hindi. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional breve en inglés, Hinglish y hindi, orientada a charla cotidiana.
- Formato ChatML nativo, con parada limpia en el token de fin de turno del asistente.
- Robustez ante fragmentos de texto y variaciones de ortografía, mayúsculas y puntuación, gracias a copias con ruido tipográfico en el entrenamiento.
- Respuesta a preguntas sobre un conjunto reducido de hechos básicos de India (primer ministro, presidente, capital, moneda) y sobre la identidad de IROLM e IROTechLab, en los tres idiomas.
- Reconocimiento de paráfrasis de las entradas de su base de conocimiento, tras la etapa de fine-tuning dedicada.
- Manejo de conversaciones multiturno de forma muy limitada, acotado a la ventana de 256 tokens.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de chat ultraligero en dispositivos de bajos recursos: el GGUF Q4_K_M ocupa unos 36 MB y se ejecuta en llama.cpp sobre CPU, por lo que puede integrarse en una Raspberry Pi o en un portátil modesto para charla básica en inglés y Hinglish sin conexión.
- Pruebas de concepto de ajuste conversacional con ChatML: al estar entrenado en fases documentadas (base, ChatML con pérdida solo del asistente, robustez de cabecera, multiturno), sirve como referencia reproducible de cómo corregir la generación del turno del usuario en modelos diminutos.
- Demostración de robustez tipográfica en robots del hogar o quioscos: el entrenamiento con variantes y ruido tipográfico permite respuestas aceptables aunque la transcripción por voz o teclado llegue fragmentada o con erratas.
- Prototipado de pipelines de inferencia GGUF: útil para validar integraciones con llama.cpp, plantillas embebidas y modo conversación antes de invertir en un modelo mayor.
- Educación y experimentación sobre modelos desde cero: con 44,8 M de parámetros y una receta de datos completamente descrita, es adecuado para laboratorios docentes que quieran estudiar el efecto de cada etapa de fine-tuning.
- Chat de apoyo para usuarios de Hinglish con expectativas acotadas: saludos, small talk y un puñado de datos conocidos sobre India, con temperatura recomendada de 0,5 a 0,7 y limpieza de historial cuando se acerca al límite de 256 tokens.
- Evaluación cualitativa de plantillas de chat: la inclusión de `eval.txt` y `gguf-test.txt` permite recrear y comparar generaciones antes de desplegar el modelo en un entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el archivo `eval.txt` recoge generaciones de muestra sin métricas y debe leerse como demostración cualitativa, no como puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con GGUF Q4_K_M, cuyo archivo ocupa aproximadamente 36 MB; el modelo completo de 44,8 M de parámetros en precisión de 16 bits rondaría los 90 MB.
- Cabe en cualquier GPU de consumo, incluidas integradas, y también en CPU sin aceleración; con 36 MB de pesos no hay requisito real de VRAM dedicada.
- GPU recomendadas: no aplica por tamaño; cualquier GPU con soporte de llama.cpp (desde RTX 3050 o una iGPU) ofrece margen de sobra. En CPU, 4 hilos ya son suficientes.
- Opciones de despliegue: llama.cpp (modo `llama` o `llama chat` con la plantilla embebida, y `llama-completion` con prompt ChatML en bruto). Al ser un repositorio solo GGUF, no se ejecuta directamente con el pipeline de transformers; el autor indica explícitamente que se usen backends compatibles con llama.cpp. No se menciona soporte de vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponible. El autor recomienda temperatura entre 0,5 y 0,7, mensajes cortos y `/clear` cuando el historial se acerque a 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IROLM-44M | 44,8 M | 256 tokens | Ingles, hindi, Hinglish | MIT | GGUF Q4_K_M en Hugging Face |
| Alternativas comparables (mismos parametros y tarea) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada sobre modelos comparables de la misma categoría (pequeños modelos conversacionales de 40 a 100 millones de parámetros con soporte de Hinglish e hindi), por lo que no se pueden dar cifras de parámetros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- Alcance muy reducido: solo small talk y un conjunto pequeño de hechos básicos de India y la identidad de IROLM. No es un modelo de conocimiento general.
- Las respuestas factuales pueden ser incorrectas, incompletas o estar mal formuladas; no debe confiarse en él para nada factual.
- Las respuestas largas sobre hechos pueden alcanzar 90 a 135 tokens, lo cual es verboso para un modelo de este tamaño.
- El hindi en devanagari es el idioma más débil de los tres; las respuestas suelen ser incompletas o desviarse del tema. El inglés y el Hinglish funcionan mejor.
- Deriva de tema en generaciones largas; con temperaturas altas la deriva es más acusada.
- La ventana de contexto es de solo 256 tokens (unas 150 palabras); es necesario limpiar el historial cuando crece.
- La plantilla ChatML es obligatoria en modo completion; el formato de usuario o asistente con etiquetas de rol no funciona correctamente.
- Uso de datos con CC-BY-NC-SA-4.0 (particiones de DailyDialog) durante el entrenamiento: conviene revisar el cumplimiento si el uso es comercial, aunque la licencia publicada del modelo sea MIT.
- Riesgo de alucinación elevado por la escala del modelo; no debe usarse en producción sin verificación de las respuestas.
- El repositorio no incluye pesos sin cuantizar, solo GGUF Q4_K_M, lo que limita el reentrenamiento o la recuantización a partir de los pesos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/irotechlab/IROLM-44M
- GitHub de IROTechLab: https://github.com/IROTECHLAB
- Telegram: https://t.me/irotechdev
