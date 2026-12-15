# Jhonic/cero-nano-es

## Resumen

`cero-nano-es` es un modelo de lenguaje de 922.752 parámetros entrenado desde cero en español por Jhonic (Javier Cerón) como parte del proyecto educativo «Crear un LLM desde cero». No es un asistente de propósito general: es una herramienta docente cuyo objetivo es mostrar de forma transparente y reproducible todas las piezas de un LLM moderno, desde la tokenización BPE hasta el ajuste fino supervisado para conversación.

El modelo implementa un transformer decodificador con innovaciones habituales en modelos actuales (RoPE, RMSNorm pre-norma, SwiGLU, pesos de entrada y salida compartidos y ausencia de sesgos), pero a una escala mínima: 4 bloques, 4 cabezas de atención, ancho 128 y una ventana de contexto de 256 tokens. Se distribuye en dos variantes: `base/`, que continúa texto, y `chat/`, ajustada para conversar.

Su relevancia es fundamentalmente didáctica: el entrenamiento completo (preentrenamiento más SFT) tarda 72 segundos en una RTX 4070 de portátil y unos 6 minutos en CPU, y el proyecto incluye un curso de 13 clases y un laboratorio para inspeccionar el modelo por dentro. La licencia MIT y el código propio en PyTorch facilitan su uso en aulas y talleres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (RoPE, RMSNorm pre-norma, SwiGLU, embeddings atados, sin sesgos) |
| Parametros totales | 922.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documentan cuantizaciones) |
| Idiomas soportados | español |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), configuracion en `config.json`, tokenizador BPE en `tokenizador.json` |

Datos adicionales de arquitectura: 4 bloques, 4 cabezas de atención, dimensión de modelo 128. Tokenizador BPE a nivel de bytes con 1.024 tokens (764 fusiones, 256 bytes y 4 tokens especiales: inicio, usuario, asistente y fin).

## Arquitectura y entrenamiento

El modelo es un transformer decodificador «moderno» escrito desde cero en PyTorch, sin depender de la librería `transformers`. Incorpora rotatory positional embeddings (RoPE), normalización RMSNorm aplicada antes de cada subcapa, activación SwiGLU en el bloque feed-forward, pesos de embedding de entrada y salida compartidos y ninguna capa con sesgos. La configuración queda descrita en `config.json` y se carga mediante el paquete `cero`.

El preentrenamiento se realizó sobre 40.000 cuentos infantiles sintéticos en español generados por reglas (4,4 millones de tokens, con un 2 % reservado para validación), durante 1.500 pasos de 8 secuencias de 256 tokens (3,1 millones de tokens efectivos), con AdamW, tasa de aprendizaje 0,003, calentamiento y decaimiento coseno. Después se aplicó un ajuste fino supervisado (SFT) con 40.000 conversaciones fabricadas a partir del mismo mundo sintético (pedir cuentos, preguntas sobre ellos, sumas pequeñas, charla y respuestas de «no lo sé»), calculando la pérdida únicamente sobre los turnos del asistente, durante 2.000 pasos de 16 con tasa 0,001. El entrenamiento completo se ejecutó en precisión mixta bfloat16 en una RTX 4070 de portátil en 72 segundos. Todo el proceso es reproducible con `cero todo --receta nano`.

## Capacidades

- Generación de texto y continuación de cuentos infantiles en español dentro de un mundo sintético acotado (unos 40 tipos de animales y personajes y 80 nombres fijos).
- Conversación multi-turno básica en la variante `chat/`, con turnos delimitados por tokens especiales de usuario y asistente.
- Copia de nombres y entidades presentes en el contexto, incluso si nunca se vieron durante el entrenamiento (comportamiento atribuido a la atención).
- Sumas pequeñas de 0 a 10 memorizadas durante el SFT (22/25 aciertos en sumas vistas; 4/17 en sumas nuevas).
- Respuesta de «no lo sé» ante preguntas fuera de su dominio (9/10 en la evaluación del autor).
- Cierre autónomo del turno mediante el token de fin (199/202).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: solo español.

## Casos de uso

- Docencia universitaria y de formación profesional: el modelo se usa como ejemplo ejecutable para explicar tokenización BPE, atención, RoPE, RMSNorm y SwiGLU, ya que todo el código y los pesos están disponibles y el entrenamiento se reproduce en minutos en CPU o en una GPU de consumo.
- Talleres de «construye tu propio LLM»: los asistentes pueden entrenar la receta `nano` desde cero en una sesión de clase y comparar el modelo base con la versión ajustada para chat.
- Laboratorio de interpretabilidad: al ser un transformer de 4 bloques y 922.752 parámetros, es viable inspeccionar mapas de atención, embeddings y activaciones en un cuaderno interactivo sin infraestructura especial.
- Demostración de ajuste fino supervisado (SFT): el par `base/` y `chat/` permite ilustrar cómo el SFT transforma un modelo de continuación de texto en un chatbot con formato de turnos y pérdida enmascarada.
- Evaluación educativa de métricas: pérdida, perplejidad (1,52 en validación) y bits por carácter (0,176) sirven para enseñar a interpretar métricas de lenguaje en un caso controlado y reproducible.
- Prototipado de chatbots de juguete en entornos sin GPU: la inferencia funciona en CPU con el paquete `cero`, lo que permite integrar el modelo en prácticas de programación o demos locales sin dependencias pesadas.
- Estudio de límites de la memorización frente a la generalización: las pruebas con nombres nunca vistos y sumas nuevas ilustran de forma medible la diferencia entre copiar del contexto y generalizar.

## Benchmarks y rendimiento

Evaluación del modelo base en cuentos de validación no vistos durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida | 0,418 |
| Perplejidad | 1,52 |
| Bits por carácter | 0,176 |
| Referencia sin entrenar (ln 1024) | 6,93 |

Evaluación del chatbot con preguntas nuevas de respuesta comprobable y generación determinista (temperatura 0):

| Prueba | Aciertos |
|---|---:|
| Cuento sobre el personaje pedido | 25/25 |
| Cuento con el nombre pedido (nombre conocido) | 25/25 |
| Cuento con un nombre nunca visto, de sílabas corrientes | 25/25 |
| Cuento con un nombre nunca visto y letras raras (Zacarías, Greta…) | 0/25 |
| Responder sobre un cuento dado (nombres conocidos) | 16/25 |
| Responder sobre un cuento dado (nombres nunca vistos) | 20/25 |
| Sumas de 0 a 10 vistas al entrenar | 22/25 |
| Sumas nunca vistas | 4/17 |
| Decir «no lo sé» a preguntas nuevas fuera de su mundo | 9/10 |
| Termina solo su turno (token de fin) | 199/202 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 922.752 parámetros en fp32 los pesos ocupan aproximadamente 3,7 MB, por lo que cabe en cualquier GPU y en CPU.
- GPU recomendadas: no requiere GPU; el autor indica que funciona en CPU. El entrenamiento completo se realizó en una NVIDIA RTX 4070 de portátil en 72 segundos (unos 6 minutos en CPU).
- Cabe en cualquier GPU de consumo (incluidas integradas) y en Raspberry Pi o entornos similares.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI. Se usa con el paquete `cero` del proyecto (PyTorch + `safetensors` + `huggingface_hub`), cargando `config.json`, `model.safetensors` y `tokenizador.json` de la carpeta `base/` o `chat/`.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño del modelo se espera inferencia prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| cero-nano-es | 922.752 | 256 | MIT | Hugging Face + repo GitHub | Modelo docente en español, entrenado desde cero |
| cero-micro-es | 5,8 M | no disponible | no disponible | Hugging Face (Jhonic) | Misma familia, entrenado con TinyStories en español |
| cero-mini-es | 15,7 M | no disponible | no disponible | Hugging Face (Jhonic) | Misma familia, entrenado con TinyStories en español |
| cero-base-es | 35,7 M | no disponible | no disponible | Hugging Face (Jhonic) | Misma familia, entrenado con TinyStories en español |

Los tres modelos de la misma familia son las alternativas naturales; se desconoce su licencia y contexto exactos en la información disponible. No se dispone de comparativas con modelos de propósito general de tamaño similar (por ejemplo, modelos de menos de 1 M de parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Solo conoce un mundo de cuentos sintéticos: unos 40 tipos de animales y personajes y 80 nombres fijos, más nombres inventados. Cualquier pregunta fuera de ese dominio recibe una respuesta de «no lo sé» o una alucinación.
- No sabe sumar de forma general: memorizó la tabla de 0 a 10 y falla las sumas nuevas (4/17).
- No copia correctamente nombres con letras raras o poco frecuentes (0/25 en la prueba correspondiente).
- Ventana de contexto muy corta (256 tokens), insuficiente para documentos o conversaciones largas.
- Riesgo de alucinación alto fuera del dominio de entrenamiento; no debe usarse como asistente real.
- No es compatible con la librería `transformers` ni con servidores de inferencia estándar; requiere el paquete `cero` del proyecto.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está pensado para producción.
- No se documentan sesgos específicos; el corpus sintético puede introducir sesgos de género o de rol en los personajes de los cuentos.
- El tamaño del repositorio figura como 0.0 GB y el modelo no tiene descargas ni likes en el momento de la consulta; el proyecto es reciente (creado en noviembre de 2026 según los metadatos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jhonic/cero-nano-es
- Repositorio del proyecto «Crear un LLM desde cero»: https://github.com/jceronch1/Crear-LLM-desde-cero
- Modelo de la misma familia (5,8 M): https://huggingface.co/Jhonic/cero-micro-es
- Modelo de la misma familia (15,7 M): https://huggingface.co/Jhonic/cero-mini-es
- Modelo de la misma familia (35,7 M): https://huggingface.co/Jhonic/cero-base-es
