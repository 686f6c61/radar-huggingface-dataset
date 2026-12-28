# bot-boyz/coffeebench-glimmer

## Resumen

CoffeeBench Glimmer es un adaptador LoRA publicado por bot-boyz sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un transformer de 30.000 millones de parámetros del que no se han detallado arquitectura interna ni ventana de contexto en la información disponible. Su tarea es muy concreta: a partir de la descripción de un café (origen, proceso, tueste, notas de cata), un método de preparación y una dosis, devuelve una receta de pour-over en JSON con agua, temperatura, molienda, tiempo total y vertidos.

Es relevante por dos motivos. Primero, por el tamaño: el adaptador ocupa 0,4 GB (rango 16 sobre base cuantizada en 4 bits), por lo que se puede aplicar sobre el modelo base sin reentrenar nada. Segundo, por la metodología de evaluación asociada: CoffeeBench (108 recetas de tostadores no vistos en entrenamiento) publica código de scoring y comparativas de coste, lo que permite situar el adaptador frente a un baseline de gradient boosting, un fine-tune público de DeepSeek Flash y una evaluación few-shot de Claude Fable 5.2.

El resultado declarado es una puntuación de 0,524 frente a 0,439 del base sin adaptar, con un coste estimado de unos 0,12 USD por cada 1.000 recetas. Es un ejemplo de fine-tuning de nicho extremadamente estrecho y de cómo evaluar un sistema generativo con un benchmark reproducible en lugar de comparaciones difusas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre transformer base meta-models/Muse-Glimmer-1.5-30B; arquitectura interna del base no disponible |
| Parametros totales | No disponible de forma directa; el base es de 30B y el adaptador LoRA (rango 16) ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con QLoRA sobre base en 4 bits; el adaptador se sirve en safetensors; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache 2.0 (la del adaptador; la del modelo base debe consultarse en su repositorio) |
| Formato de pesos | Safetensors (adapter LoRA); librería PEFT |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: base congelada cuantizada a 4 bits, rango 16, learning rate 5e-5 constante, 2 épocas y batch de 4. El conjunto de entrenamiento son 1.074 recetas de pour-over publicadas, procedentes de páginas de tostadores, guías de preparación y competiciones, y limitado a fuentes que permiten la reutilización; las fuentes restringidas o que rechazan el entrenamiento con IA fueron retiradas antes del entrenamiento. El dataset de entrenamiento no se libera.

El diseño experimental cuida la separación por tostador: ningún tostador presente en los conjuntos de desarrollo o test de CoffeeBench aparece en el entrenamiento. El modelo aprende un protocolo de salida estricto (JSON con los campos water_g, temp_c, grind, total_time_s y pours) a partir de un prompt de sistema exacto que el usuario debe reproducir literalmente, porque el adaptador ha aprendido el formato condicionado a ese texto. No consta RLHF, DPO ni ajuste por preferencias; es supervisión directa sobre recetas.

## Capacidades

- Generación de recetas de pour-over en JSON a partir de metadatos del café (origen, nivel de tueste, método de descafeinado, notas de cata), método de preparación y dosis.
- Producción consistente de campos estructurados: gramos de agua, temperatura en grados centígrados, ajuste de molienda por nombre de molinillo o en micras, tiempo total en segundos y vertidos con marcas de inicio y gramos acumulados.
- Primer vertido identificado como bloom.
- Ajuste de molienda a un ajuste concreto en molinillos vistos frecuentemente durante el entrenamiento, o conversión aproximada a micras para el resto.
- Inferencia por lotes sobre el modelo base mediante PEFT y transformers (patrón documentado con apply_chat_template y generación con do_sample=False).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; no hay etiquetas think involucradas en la tarea.
- Capacidades multilingües: no disponibles (la documentación y los ejemplos están en inglés).

## Casos de uso

- Atención al cliente en un TPV de café de especialidad: el adaptador genera una receta inicial al instante a partir de la ficha del café que el cliente ha comprado; el barista la usa como punto de partida y ajusta según su agua y molinillo.
- Onboarding de personal en cafeterías: la función de recetario automático devuelve el esquema JSON completo por método, lo que permite integrarlo en un manual de barra generado a partir del catálogo del tostador.
- Herramienta interna para tostadores: al añadir un café nuevo al catálogo, un pipeline llama al adaptador y obtiene receta y parámetros coherentes con las notas de cata declaradas, que el tostador revisa antes de publicar.
- Aplicación móvil de recetas: el adaptador corre sobre el modelo base en un servidor propio junto a una API REST que expone el JSON directamente como respuesta estandarizada para la app.
- Generación de tarjetas de cata y etiquetas informativas: la salida estructurada (agua, temperatura, molienda, vertidos) alimenta plantillas de impresión sin post-procesamiento complejo.
- Evaluación de colecciones de recetas: por su bajo coste declarado (≈0,12 USD por 1.000 recetas), se puede ejecutar sobre catálogos enteros para generar borradores y detectar cafés con parámetros atípicos frente a la distribución aprendida.
- Base para un ajuste posterior específico de un tostador: el adaptador LoRA sirve como inicialización para un fine-tune con las recetas internas del negocio, reduciendo el número de ejemplos necesarios.

## Benchmarks y rendimiento

Test de CoffeeBench: 108 recetas de tostadores no vistos en entrenamiento.

| Sistema | Puntuación | Coste por 1.000 recetas |
|---|---|---|
| Este adaptador | 0,524 | ~0,12 USD |
| Fine-tune público de DeepSeek Flash | 0,531 | ~0,009 USD |
| Claude Fable 5.2 (24 ejemplos resueltos) | 0,501 | ~17 USD |
| Baseline de gradient boosting | 0,469 | ~0 USD |
| Muse Glimmer 1.5 sin adaptar | 0,439 | ~1,21 USD |

Diferencias declaradas por el autor:
- Frente al baseline de gradient boosting: +0,055 (IC 95 % de +0,012 a +0,097).
- Frente a Claude Fable 5.2: +0,023 (IC 95 % de −0,019 a +0,066); no significativa.

Desglose por campo: ratio 0,567, temperatura 0,485, molienda 0,517, tiempo 0,561 y vertidos 0,515. El coste se calcula con el precio del modelo base en OpenRouter, estimando 4 caracteres por token.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base (30B) y de su cuantización. En 4 bits, como en el entrenamiento, el modelo base se mueve en el entorno de 16-20 GB de VRAM, a los que se suma el adaptador (0,4 GB en disco) y los búferes de contexto; en FP16 el base exigiría alrededor de 60-64 GB. No hay cifras oficiales publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para servir el base en FP16 con holgura; A100 40 GB con cuantización de 8 bits; RTX 4090 (24 GB) viable con cuantización de 4 bits y contextos cortos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y modelos con 24 GB o más aplicando cuantización de 4 bits al base; en tarjetas de 12-16 GB el margen es muy justo y no está confirmado.
- Opciones de despliegue: PEFT + transformers es el camino documentado en la model card. Al ser un adaptador LoRA sobre base estándar, debería poder integrarse con vLLM o TGI fusionando o cargando el adaptador, aunque no hay guía oficial. La cuantización GGUF/llama.cpp requeriría fusionar el adaptador con el base y convertir, sin soporte documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base / tamaño | Puntuación CoffeeBench | Coste / 1.000 recetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bot-boyz/coffeebench-glimmer | LoRA sobre 30B | Muse Glimmer 1.5-30B | 0,524 | ~0,12 USD | Apache 2.0 | Hugging Face |
| bot-boyz/coffeebench-deepseek-flash | Fine-tune | DeepSeek Flash | 0,531 | ~0,009 USD | No disponible | Hugging Face |
| bot-boyz/coffeebench-clef | Fine-tune | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Claude Fable 5.2 (24 ejemplos) | Prompting few-shot | Propietario | 0,501 | ~17 USD | Propietaria | API propietaria |
| Baseline gradient boosting | Modelo tabular clásico | No es LLM | 0,469 | ~0 USD | No disponible | Código en CoffeeBench |
| Muse Glimmer 1.5 stock | Modelo base sin ajuste | 30B | 0,439 | ~1,21 USD | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador ha aprendido recetas publicadas que siguen el estilo de cada tostador; no conoce la calibración de tu molinillo, tu agua ni tu gusto. La salida es un punto de partida, no una receta validada.
- Los ajustes de molinillo para modelos poco frecuentes en el entrenamiento se derivan de micras y son aproximados.
- Genera una sola receta por petición: no explica ni reajusta la receta después de otra cata, ni mantiene un diálogo iterativo sobre el resultado.
- Delimita la utilidad al dominio del pour-over; no es un modelo generalista y no aporta capacidades de razonamiento, código, tool calling o multilingüismo.
- El ID del prompt de sistema es parte del contrato: si se modifica o se traduce, el formato de salida puede degradarse.
- Riesgo de alucinación: no disponible como análisis explícito, pero la naturaleza generativa de los valores numéricos (temperatura, gramos, tiempo) implica que conviene validar rangos antes de usar las recetas en producción.
- Licencia del adaptador Apache 2.0, pero el uso comercial depende también de la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que no se detalla en la información disponible y debe verificarse.
- El dataset de entrenamiento no se libera, lo que impide auditar la composición exacta más allá de la declaración de fuentes permitidas.
- Repositorio sin descargas ni «me gusta» en el momento de la consulta y creado el mismo día: trazabilidad y mantenimiento no verificables.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/bot-boyz/coffeebench-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Benchmark, código de scoring y leaderboard de CoffeeBench: https://github.com/bot-boyz/coffeebench
- Otro fine-tune: https://huggingface.co/bot-boyz/coffeebench-deepseek-flash
- Otro fine-tune: https://huggingface.co/bot-boyz/coffeebench-clef
