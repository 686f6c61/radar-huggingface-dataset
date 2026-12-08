# crymfox/laya-router-opencode-go

## Resumen

laya-router-opencode-go es un modelo de clasificación y enrutamiento desarrollado por el usuario crymfox, un fine-tune del checkpoint multilingüe de Laya. Su función es concreta: dado un prompt de usuario, seleccionar cuál de los 27 modelos del catálogo OpenCode Go debe responderlo. No genera texto libre, sino que resuelve una elección K-way sobre un catálogo fijo de modelos, con descripciones orientadas a capacidades (qué sabe hacer cada modelo) y sin información de coste o cuota en las etiquetas.

El modelo parte de convaiinnovations/laya-multilingual, cuyos pesos coinciden con la subcarpeta `multilingual` del repositorio Laya, y cuyo encoder es jhu-clsp/mmBERT-base, un modelo ModernBERT de 322 millones de parámetros bajo licencia MIT. El fine-tune se realizó a pesos completos sobre 2×T4 gratuitas de Kaggle con la herramienta laya-train, usando pérdida RLCD durante 24 épocas sobre un conjunto de 552 filas y 23 categorías generado por un profesor.

Es relevante porque ejemplifica el enrutamiento de modelos ejecutado en local: forma parte del motor de decisión Laya y corre en el dispositivo, sin servicio alojado, lo que permite seleccionar el modelo adecuado sin enviar el prompt a un tercero. Con 321,9 millones de parámetros y un repositorio de 2 GB, es un componente ligero dentro de una arquitectura de orquestación de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT) con cabeza de clasificación K-way |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; `head_max_len=512` en el entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (heredado del checkpoint base Laya multilingual); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una inicialización desde jhu-clsp/mmBERT-base (322M parámetros, licencia MIT), sobre la que se aplicó un fine-tune completo. La tarea es una clasificación K-way sobre 27 opciones fijas del catálogo OpenCode Go, con descripciones de cada modelo centradas en capacidades y sin señales de coste o cuota en las etiquetas. La longitud máxima de entrada usada en la cabeza de clasificación es de 512 tokens.

El entrenamiento se llevó a cabo el 4 de diciembre de 2026 sobre 2×T4 gratuitas de Kaggle con la herramienta laya-train, empleando pérdida RLCD y 24 épocas sobre un conjunto de 552 filas y 23 categorías generado por un profesor. El checkpoint base de partida es convaiinnovations/laya-multilingual en la revisión d271d5625fc09acfb6e28398584275fdbec9134f (2 de diciembre de 2026). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá del uso del encoder ModernBERT.

## Capacidades

- Enrutamiento de prompts: selecciona uno de 27 modelos del catálogo OpenCode Go a partir de la descripción de capacidades de cada uno.
- Clasificación K-way: salida de una única opción entre un conjunto fijo, no generación de texto libre.
- Multilingüe: hereda el comportamiento multilingüe del checkpoint base Laya multilingual.
- Ejecución local: forma parte del motor de decisión Laya y está pensado para correr en el dispositivo, sin servicio alojado.
- Integración con servidor HTTP de Laya: se sirve mediante `POST /v1/systemone` con `"model": "router"` y el contenido de `questions.json` como campo `questions`.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento local de peticiones: dado un prompt del usuario, el modelo elige el modelo OpenCode Go más adecuado según sus capacidades, lo que permite construir un despachador que no envía el prompt a un servicio externo.
- Orquestación de un catálogo de modelos: en un pipeline con 27 modelos disponibles, el router decide cuál invocar en cada petición, evitando reglas manuales y manteniendo la lógica de selección en el dispositivo.
- Selección de modelo por capacidades: al entrenarse con descripciones orientadas a qué sabe hacer cada modelo, sirve para escenarios donde la decisión depende de la tarea (código, razonamiento, idioma) y no del coste.
- Despliegue con el servidor HTTP de Laya: se integra en el endpoint `/v1/systemone` con `LAYA_EXTRA_MODELS={"router":"/models/router"}`, útil para entornos que ya usan el motor Laya.
- Evaluación y ajuste de políticas de enrutamiento: el conjunto de validación y el script de evaluación del repositorio Laya permiten medir la precisión frente a una política profesor y comparar variantes del router.
- Prototipado en hardware modesto: con 322M parámetros y 2 GB de repositorio, se puede servir en una GPU de consumo para experimentar con enrutamiento multilingüe en local.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Precisión de elección en 167 filas reservadas | 0,6886 |
| ECE en las mismas filas | 0,1605 |
| Precisión del checkpoint base en las mismas filas | 0,0659 |
| Azar (1/27) | 0,0370 |
| Comprobación en vivo de 29 prompts frente a la política profesor | 86,2 % (25/29) |
| Modelos distintos elegidos en la comprobación en vivo | 16 (sin colapso) |
| Comportamiento del checkpoint base en la comprobación en vivo | 2/29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321,9 millones de parámetros en safetensors, el repositorio ocupa 2,0 GB y la inferencia en precisión completa requiere del orden de 1,3 GB solo para pesos, más memoria de activaciones.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en 2×T4 gratuitas de Kaggle, lo que sugiere que la inferencia cabe en GPUs de gama media.
- GPU de consumo: por tamaño, es plausible en tarjetas con 4-8 GB de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: servidor HTTP de Laya con `LAYA_EXTRA_MODELS={"router":"/models/router"}`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-router-opencode-go | 321,9 M | 512 (entrenamiento) | Enrutamiento K-way sobre 27 modelos | Apache 2.0 | Hugging Face |
| convaiinnovations/laya-multilingual | no disponible | no disponible | Multilingüe base Laya | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 322 M | no disponible | Encoder multilingüe ModernBERT | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros routers de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo resuelve una elección entre 27 opciones fijas; no genera respuestas ni texto libre.
- La precisión en el conjunto reservado es 0,6886, con un ECE de 0,1605, lo que indica calibración imperfecta y margen de error considerable en la selección.
- El conjunto de entrenamiento es pequeño (552 filas, 23 categorías), lo que puede limitar la generalización a prompts fuera de esa distribución.
- El checkpoint base obtiene 0,0659 en el conjunto reservado, por lo que el fine-tune es determinante; usar el base como router no es viable.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque al ser un clasificador la salida siempre es una de las 27 opciones.
- La lista concreta de idiomas soportados no está disponible; solo se indica que es multilingüe por herencia del base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los 27 modelos del catálogo OpenCode Go a los que enruta.
- Requiere preguntar siempre con la pregunta de entrenamiento (`questions.json`, incluida en el repositorio); usarlo con otra formulación puede degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crymfox/laya-router-opencode-go
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio Laya: https://huggingface.co/convaiinnovations/laya
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GitHub de Laya: https://github.com/NandhaKishorM/laya
