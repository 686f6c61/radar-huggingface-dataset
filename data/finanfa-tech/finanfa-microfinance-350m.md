# finanfa-tech/finanfa-microfinance-350m

## Resumen

FINANFA MicroFinance 350M es un modelo de lenguaje especializado en contabilidad y finanzas en francés, desarrollado por Finanfa Tech. Con 353 millones de parámetros, se construye mediante ajuste supervisado completo (SFT) sobre el modelo base PleIAs/Pleias-350m-Preview, también bajo licencia Apache 2.0. Su propósito no es competir en capacidad generalista, sino resolver un conjunto acotado de tareas contables y financieras con un diseño que evita el fallo aritmético típico de los modelos pequeños.

La innovación central del modelo es su enfoque de "cálculo delegado": en lugar de intentar calcular directamente, el modelo escribe un pequeño programa en formato `nombre = valor` que una calculadora externa exacta (`calculette.py`, incluida en el repositorio) ejecuta con fracciones exactas y redondeo "medio hacia arriba". Los números se emiten un dígito por token (por ejemplo, `1_0_6_7_5_0`), un formato que la calculadora interpreta. Esto convierte al modelo en un planificador de cálculos más que en un calculador, lo que resulta relevante para aplicaciones donde la exactitud numérica es crítica y el margen de error debe ser cero.

El modelo se distribuye como prototipo experimental, sin validación por parte de un jurista ni de un experto contable, y con una advertencia explícita de no uso para decisiones financieras, contables, fiscales o jurídicas. Su relevancia actual radica en demostrar que un modelo de 350M parámetros, desplegable en CPU, puede ofrecer un comportamiento fiable en tareas acotadas si se diseña la arquitectura de inferencia adecuada (modelo + herramienta externa) en lugar de confiar en la capacidad aritmética del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de PleIAs/Pleias-350m-Preview) |
| Parametros totales | 353.424.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecucion en float32) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PleIAs/Pleias-350m-Preview, un transformer decoder-only de 350M parámetros, y se somete a un ajuste supervisado completo (full SFT) sobre un conjunto de datos no especificado en la información disponible. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card no proporciona información sobre innovaciones arquitectónicas internas (atención lineal, decodificación especulativa, etc.) más allá del diseño de inferencia.

La innovación técnica destacable no reside en la arquitectura del transformer, sino en el pipeline de inferencia en modo agente. El modelo emite, según la demanda, un programa de cálculo (líneas `nombre = valor` seguidas de fórmulas y funciones `arrondi(...)` o `arrondi2(...)`, y `ratio : nombre` para ratios), una definición, una negativa o una respuesta basada en un extracto. El código de inferencia detecta si la salida es un programa de cálculo, lo ejecuta con la calculadora exacta y redacta la frase de respuesta a partir de los valores calculados, de modo que el modelo nunca escribe los dígitos del resultado. El decodificado recomendado es glotón (greedy), con parada en el token de fin.

## Capacidades

- Cálculo delegado en lenguaje natural: IVA, conversión TTC→HT, descuentos, márgenes, interés simple, amortización lineal, variación porcentual, facturas con múltiples líneas y ratios financieros (liquidez, autonomía financiera, margen neto, margen bruto, endeudamiento, rotación de existencias).
- Detección de datos faltantes: indica "Il manque une donnée pour calculer : …" en lugar de inventar valores.
- Definiciones: aproximadamente 80 términos de contabilidad, finanzas y tipos societarios (SARL, SA, SNC, balance, inventario, tipo de interés, pérdida). Para términos fuera de su glosario, responde "Je n'ai pas de définition fiable de ce terme".
- Operaciones estructuradas: extracción de campos de una factura, clasificación de una operación contable y rellenado de esquemas JSON.
- Respuesta basada en extracto: "D'après l'extrait : …" o "L'extrait ne permet pas de répondre".
- Abstención: fuera de dominio, futuro, tiempo real, datos privados, solicitudes fraudulentas, asesoramiento de inversión y cifras legales dadas de memoria.
- Identidad: se presenta como FINANFA MicroFinance, creado por Finanfa Tech, y recuerda sus limitaciones.
- Soporte de tool calling: implícito mediante el patrón de escritura de programa que se ejecuta con la calculadora externa.
- No soporta visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Cálculo de IVA y conversión TTC→HT en facturación: el modelo recibe los importes en lenguaje natural y emite el programa de cálculo que la calculadora ejecuta con fracciones exactas, eliminando errores de redondeo en la emisión de facturas.
- Cálculo de márgenes y ratios financieros en análisis de balances: dado un conjunto de partidas contables, el modelo genera las fórmulas de liquidez, autonomía financiera o endeudamiento, y la calculadora devuelve el valor exacto para informes internos.
- Extracción de campos de facturas y clasificación de operaciones contables: el modelo rellena esquemas JSON con los campos detectados y clasifica cada operación, adecuado para pipelines de preprocesamiento contable en los que se requiere estructura y no texto libre.
- Asistente de definiciones contables para formación interna: con unas 80 definiciones en su glosario y abstención explícita fuera de él, sirve como apoyo en onboarding de personal administrativo, siempre con revisión humana.
- Respuesta sobre extractos documentales: ante un fragmento de normativa o un contrato, el modelo responde únicamente con base en el extracto o indica que no permite responder, útil en tareas de consulta documental acotada.
- Despliegue en CPU para prototipos y pruebas de concepto: al ejecutarse en float32 sobre CPU con transformers, permite validar flujos contables en entornos sin GPU antes de escalar a modelos mayores.
- Filtro de abstención en atención al cliente financiera: el modelo rechaza solicitudes fuera de dominio, fraudulentas o que requieren cifras legales de memoria, lo que puede usarse como capa de derivación a humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una medición interna del 100% en el juego de test interno para la respuesta de abstención ante términos fuera del glosario ("Je n'ai pas de définition fiable de ce terme"), pero no se proporcionan tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 353M parámetros en float32 (aproximadamente 1,4 GB de pesos), cabe holgadamente en cualquier GPU consumer con 4 GB o más; en CPU funciona sin GPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: transformers (probado con la versión 5.25 según la model card), con decodificado glotón; el repositorio incluye `inference.py` y `calculette.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| finanfa-tech/finanfa-microfinance-350m | 353M | no disponible | fr | Apache 2.0 | Contabilidad y finanzas con cálculo delegado |
| PleIAs/Pleias-350m-Preview (modelo base) | 350M | no disponible | fr | Apache 2.0 | Modelo generalista en francés |
| Modelos generalistas de ~350M (p. ej. variantes de la familia Llama small) | ~350M | no disponible | multi | variable | Generación de texto general |

La comparación cuantitativa de rendimiento no está disponible. La diferencia principal frente al modelo base es la especialización mediante SFT y el pipeline de cálculo delegado; frente a modelos generalistas del mismo tamaño, la ventaja es la fiabilidad en tareas contables acotadas y la abstención explícita, a costa de una cobertura lingüística y temática muy limitada.

## Limitaciones y advertencias

- Prototipo experimental no validado por jurista ni experto contable; no debe usarse para tomar decisiones financieras, contables, fiscales o jurídicas.
- Sin la calculadora externa (`calculette.py`), las respuestas de cálculo del modelo no son resultados válidos.
- Solo soporta francés; no hay capacidades multilingües.
- Cobertura temática muy acotada: alrededor de 80 definiciones y un conjunto cerrado de operaciones contables.
- Riesgo de alucinación en definiciones fuera del glosario y en cifras legales dadas de memoria; el modelo está diseñado para abstenerse, pero la abstención no está garantizada en todos los casos.
- No se especifica la longitud de contexto, lo que limita el diseño de entradas largas (extractos extensos o facturas con muchas líneas).
- No hay datos publicados de benchmarks ni de sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia de prototipo no validado traslada al integrador la responsabilidad sobre el uso en producción.
- El repositorio tiene 23 descargas y 0 likes, lo que indica una validación externa prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/finanfa-tech/finanfa-microfinance-350m
- Modelo base: https://huggingface.co/PleIAs/Pleias-350m-Preview
- Calculadora incluida en el repositorio: `calculette.py` (mismo repositorio de Hugging Face)
- Código de inferencia incluido en el repositorio: `inference.py` (mismo repositorio de Hugging Face)
