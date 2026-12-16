# loh0607/inkling-2-mini-tuned-lens

## Resumen

`loh0607/inkling-2-mini-tuned-lens` es un conjunto de lentes ajustadas (tuned lenses) para el modelo Inkling 2 Mini de Thinking Machines, un transformer con bucles (looped transformer) en el que las capas 6 a 17 se ejecutan tres veces, dando lugar a 48 visitas de capa por token a partir de 24 capas. No es una copia del modelo base: contiene únicamente 48 traductores lineales de 2304 × 2304 que proyectan el estado oculto de cada visita de capa al espacio de la capa final, de modo que el propio head de salida del modelo puede interpretar la predicción intermedia.

La técnica sigue el artículo "Eliciting Latent Predictions from Transformers with the Tuned Lens" (Belrose et al., 2023): cada traductor se entrena para aproximar la distribución de salida final del modelo mediante divergencia KL, partiendo de la identidad (equivalente al logit lens). El resultado es una herramienta de interpretabilidad que permite observar cómo se forma la respuesta del modelo a lo largo de las distintas visitas de capa, incluidas las tres pasadas del bucle.

Su relevancia radica en que los transformers con bucles son una arquitectura emergente y poco explorada, y este repositorio ofrece una implementación lista para usar con la librería oficial `tuned-lens`, con resultados medidos en pasajes retenidos. El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores lineales por visita de capa (tuned lens) sobre un transformer con bucles (looped transformer) |
| Parametros totales | 48 traductores de 2304 × 2304 (matriz A) más sesgo b de 2304; el modelo base no está incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en fp16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `translators.safetensors` (safetensors) y `params.pt` (PyTorch) en el formato de la librería tuned-lens |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini, es un transformer con bucles de 24 capas en el que las capas 6 a 17 se ejecutan tres veces, lo que produce 48 visitas de capa por token: visitas 0–5 corresponden al preludio (capas 0–5), visitas 6–17 al primer ciclo del bucle, 18–29 al segundo, 30–41 al tercero y 42–47 a la coda (capas 18–23). Cada traductor es una transformación afín `A @ h + b` que se aplica al estado oculto en la entrada de cada visita, seguida de la normalización final y la tabla de salida del propio Inkling. Una particularidad documentada es que el modelo reinicia cada ciclo del bucle desde la salida del preludio y pasa el trabajo del ciclo anterior mediante "mensajes" con compuerta dentro de las capas, por lo que la entrada de la capa 6 es idéntica en los tres ciclos (visitas 6, 18 y 30).

El entrenamiento utilizó 150 pasajes (texto de TinyStories y preguntas breves en formato de chat), con unas 30 posiciones por pasaje, lo que da 4.127 posiciones por visita (3.303 de entrenamiento y 824 retenidas, divididas por pasaje). El objetivo es la divergencia KL entre la predicción de la lente y la predicción real del modelo en la capa final, usando la tabla de salida y la normalización final reales de Inkling. Cada traductor se inicializa como "sin cambio" (exactamente el logit lens) y se entrena durante 4 épocas con Adam. La librería oficial no aplica el logit soft cap de Inkling (tanh a 30), lo que deja invariantes las predicciones principales.

## Capacidades

- Interpretabilidad de modelos: lectura de predicciones latentes en cada una de las 48 visitas de capa, incluidas las tres pasadas del bucle.
- Visualización de la formación de la respuesta a lo largo de la profundidad del modelo, no solo en las capas finales.
- Compatibilidad directa con la librería `tuned-lens` de Alignment Research mediante la variable de entorno `TUNED_LENS_REPO_ID`.
- Correspondencia verificada con la implementación de referencia en `translators.safetensors` en el 100 % de las posiciones retenidas.
- No incluye generación de texto, tool calling, agentes, visión ni capacidades multilingües propias: es un artefacto de análisis, no un modelo generativo.

## Casos de uso

- Análisis de mecanismos en transformers con bucles: investigar cómo evoluciona la predicción del modelo a través de los tres ciclos de las capas 6–17, comparando la información disponible en cada visita.
- Auditoría de razonamiento intermedio: estudiar si el modelo "decide" la respuesta en el bucle o en la coda, como muestra el ejemplo publicado con la pregunta sobre Yo-Yo Ma.
- Investigación en interpretabilidad comparada: contrastar el comportamiento de un transformer con bucles frente a uno estándar usando la misma metodología de tuned lens.
- Docencia y divulgación: ilustrar de forma práctica cómo funciona el logit lens y su versión entrenada sobre un modelo real.
- Desarrollo de sondas y probes: usar las representaciones traducidas como entrada para clasificadores o probes que detecten pasos intermedios ocultos.
- Validación de técnicas de interpretabilidad: reproducir el experimento de Belrose et al. (2023) en una arquitectura no estándar y medir la mejora frente al logit lens.
- Integración en pipelines de análisis con NDIF: cargar el modelo base a través de NDIF y aplicar las lentes desde este repositorio para estudiar activaciones sin infraestructura local.

## Benchmarks y rendimiento

Resultados publicados en pasajes retenidos (frecuencia con la que la palabra principal de la lente coincide con la predicción final real de Inkling):

| Zona | Logit lens | Tuned lens |
|---|---|---|
| Preludio (capas 0–5) | 1–7 % | 46–58 % |
| Ciclos 1–3 del bucle (capas 6–17) | 1–27 % | 47–69 % |
| Coda (capas 18–23) | 12–71 % | 66–87 % |

Ejemplo en vivo con la pregunta "Which instrument is Yo-Yo Ma famous for playing? Answer in one word." (respuesta real: "Cel"): el logit lens solo encuentra la respuesta en las dos últimas capas, mientras que el tuned lens la muestra formándose en el bucle y convirtiéndose en la predicción principal durante el tercer ciclo (visita 9 de la capa, tercer ciclo: "Cel" como primera opción).

## Requisitos de hardware

- VRAM estimada para inferencia: los traductores ocupan 1,9 GB en fp16; el modelo base Inkling 2 Mini no está incluido y sus requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponibles para el modelo base; las lentes caben en cualquier GPU consumer con al menos 2–3 GB de VRAM libre.
- Cabe en GPU consumer: sí, para las lentes; el modelo base requiere acceso aparte (por ejemplo, mediante NDIF).
- Opciones de despliegue: librería `tuned-lens` (PyTorch) y carga directa de `translators.safetensors`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loh0607/inkling-2-mini-tuned-lens` | Tuned lens sobre transformer con bucles | 48 traductores 2304 × 2304 | No disponible | Apache 2.0 | Hugging Face |
| Tuned lens estándar para transformers (Belrose et al., 2023) | Tuned lens sobre transformer convencional | Un traductor por capa | No aplica | No disponible | Librería `tuned-lens` |
| Logit lens (técnica sin entrenamiento) | Proyección directa sin parámetros | 0 | No aplica | No aplica | Implementación de referencia |

No se dispone de datos de benchmarks comparativos frente a otras lentes publicadas para modelos de la misma categoría.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño: 4.127 posiciones por visita, lo que puede limitar la generalización a dominios distintos de TinyStories y preguntas de chat breves.
- Pesos en fp16, sin versiones cuantizadas publicadas.
- La lente lee lo que el modelo está a punto de decir; según el autor, no revela pasos de razonamiento intermedio ocultos (nombró a la persona oculta con una frecuencia similar a la de un nombre no relacionado del prompt), mientras que un probe entrenado sobre el paso oculto sí lo hizo.
- La librería oficial no aplica el logit soft cap (tanh a 30) de Inkling, aunque las predicciones principales no cambian.
- La entrada de la capa 6 es idéntica en los tres ciclos del bucle (visitas 6, 18 y 30), por lo que esos tres traductores ven los mismos datos.
- No es un modelo generativo: no debe usarse para producir texto, código ni respuestas; requiere el modelo base Inkling 2 Mini para funcionar.
- Los idiomas soportados no están documentados.
- Aunque la licencia es Apache 2.0, el uso comercial de las lentes depende también de los términos del modelo base Inkling 2 Mini, que no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loh0607/inkling-2-mini-tuned-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artículo del tuned lens: https://arxiv.org/abs/2303.08112
- Librería tuned-lens: https://github.com/AlignmentResearch/tuned-lens
- Código y scripts de entrenamiento: https://github.com/Lohitha0607/looped-reasoning
- Entrada de blog: https://lohitha0607.github.io/2026/11/27/looped-reasoning.html
- NDIF: https://ndif.us
