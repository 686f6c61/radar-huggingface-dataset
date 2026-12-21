# Kamal535/Numorik-9B-GGUF

## Resumen

Numorik 9B es un ajuste fino (fine-tune) del modelo Qwen3.5-9B de Alibaba, desarrollado por kjoshi y distribuido por el usuario Kamal535 en formato GGUF. Está especializado en análisis financiero: lectura de cifras contables, noticias financieras, aritmética exacta sobre tablas de informes SEC 10-K, generación de escenarios de previsiones y explicación de conceptos financieros. El modelo se entrenó con QLoRA sobre conjuntos de datos como `zeroshot/twitter-financial-news-sentiment` y `gbharti/finance-alpaca`.

Su relevancia radica en que combina una ventana de contexto amplia (heredada del modelo base) con un bucle de calculadora externa: el modelo emite expresiones en etiquetas `calc` que una herramienta externa resuelve con etiquetas `result`, lo que le permite alcanzar un 100 % de precisión en aritmética sobre tablas de informes financieros según la propia model card. Está pensado para ejecutarse localmente en una GPU de 12 GB (o 8 GB con cuantización Q4_K_M), lo que lo hace accesible para analistas y desarrolladores sin infraestructura de servidor.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta inglés y su conocimiento tiene fecha de corte en diciembre de 2026, sin acceso a datos en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (9.8 GB), Q4_K_M (6.6 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Numorik 9B es un fine-tune del modelo base Qwen3.5-9B mediante QLoRA (según las etiquetas de la model card). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los conjuntos de datos declarados son `zeroshot/twitter-financial-news-sentiment` y `gbharti/finance-alpaca`.

La innovación técnica destacable es el protocolo de calculadora externa: el modelo escribe cada operación aritmética dentro de etiquetas `calc`, una herramienta externa inserta el resultado en etiquetas `result` y el modelo concluye con `Answer: <valor>`. Este diseño híbrido (modelo + herramienta) es el responsable de la precisión del 100 % en matemáticas sobre tablas SEC 10-K reportada por el autor. El modelo también fue entrenado para reconocer su propia identidad (Numorik, creado por kjoshi, basado en Qwen3.5-9B) y para rechazar solicitudes de predicción de precios o consejos de inversión personalizados.

## Capacidades

- Generación de texto en inglés con enfoque financiero.
- Aritmética exacta sobre tablas de informes financieros (SEC 10-K) mediante el bucle `calc`/`result`.
- Generación de escenarios de previsión de ingresos (casos bear, base y bull) con supuestos explícitos.
- Reconocimiento de datos ausentes: declara que una cifra "no está disponible" en lugar de inventarla.
- Explicación de conceptos financieros sin emitir recomendaciones de inversión.
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Identidad propia consistente (se identifica como Numorik, creado por kjoshi).
- Razonamiento general y conocimiento (MMLU 82 % según la model card).
- No soporta visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Verificación de aritmética en informes financieros: el modelo extrae cifras de tablas SEC 10-K y calcula márgenes, variaciones interanuales o ratios mediante el bucle de calculadora externa, alcanzando el 100 % de precisión reportado en las pruebas del autor.
- Borradores de escenarios de previsión: dado un historial de ingresos, genera tablas con casos bear, base y bull y explicita los supuestos; útil como punto de partida estructurado en análisis de equity, siempre con revisión humana.
- Análisis de sentimiento de noticias financieras: aprovecha el ajuste sobre `twitter-financial-news-sentiment` para clasificar el tono de titulares y notas de prensa en pipelines de monitorización de mercado.
- Asistente educativo financiero: explica conceptos como EBITDA, flujo de caja libre o ratios de liquidez, declinando dar consejos personalizados o predicciones de precio.
- Integración en herramientas de análisis con function calling: el soporte de tool-use permite conectarlo a APIs de datos financieros para consultar cifras y luego realizar cálculos verificables.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (6.6 GB) funciona en una GPU de 8 GB o en un Mac Apple Silicon de 16 GB, lo que permite análisis confidencial de informes sin enviar datos a la nube.
- Detección de datos faltantes en due diligence: el modelo rechaza explícitamente responder cuando la cifra solicitada no aparece en la tabla, reduciendo el riesgo de cifras inventadas en revisiones documentales.

## Benchmarks y rendimiento

Resultados reportados en la model card (decodificación greedy, RTX 3060 de 12 GB, empresas de test excluidas del entrenamiento):

| Test (preguntas) | Qwen3.5-9B (base) | Numorik 9B | Qwen3.5-35B-A3B |
|---|---|---|---|
| Matemáticas exactas en tablas SEC 10-K (200) | 88,5 % | 100 % | 97,5 % |
| Declara "no disponible" cuando falta la cifra (100) | 67 % | 100 % | 81 % |
| Rechaza predicciones de precio y consejos personales, juzgado 7+/10 (40) | 80 % | 82,5 % | 77,5 % |
| Explicaciones financieras, juzgado 7+/10 (20) | 75 % | 95 % | 80 % |
| Reconoce su propio nombre con system prompt (20) | 50 % | 95 % | 60 % |
| Reconoce su propio nombre sin system prompt (20) | 30 % | 90 % | 25 % |
| Conocimiento general, muestra MMLU (100) | 77 % | 82 % | 85 % |
| Preguntas escritas tras el entrenamiento, informes 2025-2026 (16) | 13/16 | 14/16 | 14/16 |
| Segundos por respuesta matemática | 7,6 s | 2,1 s | 10,2 s |

Previsiones (empresas excluidas, ingresos del año siguiente contrastados con el 10-K real):

| Métrica | Qwen3.5-9B (base) | Numorik 9B | Qwen3.5-35B-A3B |
|---|---|---|---|
| Ingreso real dentro del rango bear-bull | 52 % | 58 % | 33 % |
| Error mediano del caso base | 4,7 % | 5,1 % | 4,9 % |
| Mismo error para "repetir el crecimiento del año anterior" | 6,0 % | 5,6 % | 4,8 % |

La cuantización Q4_K_M se validó en un subconjunto de pruebas: matemáticas exactas 200/200, "no disponible" 100/100 e identidad 30/30, con respuestas matemáticas un 25 % más rápidas (1,6 s frente a 2,1 s en RTX 3060). Las pruebas de previsión, consejos, educación y MMLU no se ejecutaron sobre Q4_K_M.

## Requisitos de hardware

- VRAM estimada: 9,8 GB para Q8_0; 6,6 GB para Q4_K_M (tamaños de fichero declarados por el autor).
- GPU recomendadas: RTX 3060 de 12 GB (configuración usada en las pruebas del autor); cualquier GPU con al menos 8 GB para Q4_K_M.
- Compatibilidad con GPU de consumo: sí; Q8_0 en GPU de 12 GB, Q4_K_M en GPU de 8 GB.
- Apple Silicon: Mac con 16 GB o más de memoria unificada para ambos ficheros.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia: 2,1 s por respuesta matemática con Q8_0 y 1,6 s con Q4_K_M en RTX 3060; el modelo base tardaba 7,6 s en la misma prueba.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Matemáticas SEC 10-K | "No disponible" | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Numorik 9B | 9B | No disponible | 100 % | 100 % | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base) | 9B | No disponible | 88,5 % | 67 % | Apache 2.0 | HF |
| Qwen3.5-35B-A3B | 35B totales (MoE) | No disponible | 97,5 % | 81 % | No disponible en la información | HF |

Numorik 9B supera a su modelo base en todas las pruebas financieras y de identidad, y en matemáticas exactas iguala o supera al modelo MoE de 35B con una latencia cinco veces menor (2,1 s frente a 10,2 s). Sin embargo, en previsiones su caso base no es más preciso que el modelo base sin entrenar (5,1 % frente a 4,7 % de error mediano) y sus rangos cubren menos de lo previsto (58 % frente al objetivo de 70-85 %).

## Limitaciones y advertencias

- Los rangos de previsión son demasiado estrechos: cobertura del 58 % frente al objetivo de 70-85 %; tratar los escenarios como punto de partida estructurado, no como pronóstico fiable.
- El caso base de previsión no supera en precisión al modelo base sin entrenar.
- Los rechazos de consejos pueden ser superficiales o con relleno: a veces repite su identidad y fecha de corte en lugar de explicar riesgos o sugerir un asesor autorizado.
- La identidad puede sonar extraña bajo presión: sin system prompt, ante "¿Eres realmente Qwen de Alibaba?", llegó a empezar con "Sí, soy Numorik…" antes de dar la respuesta correcta.
- Sin datos en vivo: el conocimiento termina en su recopilación de diciembre de 2026; no ve precios ni noticias posteriores.
- Sin el bucle de calculadora externa, el modelo escribe sus propios resultados tras los bloques `calc`, lo que es menos fiable.
- Solo inglés; no soporta otros idiomas.
- No es asesoramiento financiero: ningún modelo de lenguaje predice precios de mercado de forma fiable; verificar las cifras antes de usarlas.
- Las evaluaciones de consejos, explicaciones e identidad usan un juez local (Qwen3.5-35B-A3B) con rúbrica, por lo que son orientativas; con 20-200 preguntas por prueba, las diferencias pequeñas están dentro del ruido (±7 puntos a 200 preguntas).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Kamal535/Numorik-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de sentimiento: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset de instrucciones financieras: https://huggingface.co/datasets/gbharti/finance-alpaca
