# NagaYu/claimcheck-rules

## Resumen

ClaimCheck Rule Pack v1.1.0 es un paquete de reglas versionado publicado por NagaYu bajo licencia Apache 2.0. No es un modelo neuronal: no contiene pesos, no se entrenó con gradientes y no es cargable con `transformers` pese a la etiqueta `library_name` que exige el Hub. Lo que contiene son expresiones regulares, tablas de normalización, listas de supresión y presets de política que alimentan ClaimCheck, un verificador determinista de respuestas de LLM frente al contexto suministrado.

El problema que aborda es la detección de alucinaciones en pipelines RAG y sistemas con guardrails. Su premisa es que, aunque no se puede detectar toda alucinación, las peligrosas suelen ser específicas (cifras, fechas, citas, entidades, URLs) y por tanto verificables como cadenas tras normalización. Cada afirmación extraída recibe uno de cinco estados: `supported`, `derived`, `approximate`, `unsupported` o `contradicted`, y el sistema informa siempre de la cobertura (`coverage`), es decir, qué proporción del texto no se comprobó.

La relevancia actual reside en su naturaleza determinista y su coste: verificación típica de 0,17 ms y un caso peor de 20.000 caracteres en 99 ms sobre 2 vCPU, con cero dependencias para la verificación. El paquete se publica separado de la aplicación para poder inspeccionarlo, compararlo con `diff` y citarlo de forma independiente, y todos los ficheros de `rules/` se generan programáticamente desde `python/app.py` para evitar divergencias entre código y documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de reglas determinista (regex, tablas de normalización, aritmética de 2-3 términos); no es una red neuronal |
| Parametros totales | 0 (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no hay ventana de atención; el límite práctico lo marca el coste de verificación: 20.000 caracteres en 99 ms como caso peor) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés y japonés (incluye factores de magnitud 千/万/億/兆 y offsets de eras japonesas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuyen ficheros JSON (`manifest.json`, `numeric.json`, `dates.json`, `entities.json`, `quotes.json`, `output_safety.json`, `leak_detection.json`, `sentences.json` y seis presets en `policies/`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El sistema es un verificador determinista que opera en cuatro fases: extracción de afirmaciones verificables como cadenas (números, fechas, citas, entidades, URLs), normalización de ambos lados (respuesta y contexto), comparación y asignación de estado. La fase `derived` permite validar cifras computables a partir de números del contexto mediante aritmética de dos o tres términos, devolviendo la fórmula empleada. La fase `contradicted` detecta valores cercanos pero distintos en el contexto, que es el caso de mayor valor para guardrails.

El paquete incluye tablas de normalización numérica con factores de magnitud para notación japonesa y anglosajona (k/M/B), patrones de fechas con offsets de eras japonesas y nombres de meses, más de 200 stopwords y códigos de divisa ISO para entidades, umbrales de similitud para citas, y módulos de seguridad de salida (prefijos de credenciales, validación Luhn, JWT, umbrales de entropía) y de detección de fugas (patrones de filtración de system prompt y eco de inyección de prompt). La segmentación de frases en `sentences.json` define el denominador de la métrica de cobertura. La implementación Python y su port a JavaScript en el Space mantienen, según el autor, un 100% de paridad de comportamiento sobre los 158 casos de evaluación.

## Capacidades

- Verificación de afirmaciones numéricas, fechas, citas textuales, entidades y URLs contra un contexto dado.
- Clasificación en cinco estados con retorno de la fórmula en los casos `derived`.
- Cálculo de `grounding_score` y `coverage` para cuantificar cuánto se comprobó y cuánto quedó sin verificar.
- Detección de contradicciones por valor cercano pero distinto, no solo por ausencia de respaldo.
- Seguridad de salida: detección de credenciales por prefijo, validación Luhn, JWT y umbrales de entropía.
- Detección de filtración de system prompt y de eco de inyección de prompt.
- Presets de política escalonados listos para usar como argumento `policy_json` del endpoint `/verify`.
- Soporte bilingüe inglés-japonés en normalización numérica y de fechas.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo generativo.

## Casos de uso

- Guardrail en pipelines RAG: tras generar una respuesta, se verifica cada cifra y fecha contra los fragmentos recuperados; el preset `02-numeric-date-only` ofrece la configuración de menor tasa de falsos positivos para empezar en producción.
- Validación de informes financieros generados: el estado `derived` permite comprobar márgenes y variaciones calculadas a partir de ingresos y beneficios presentes en el contexto, devolviendo la fórmula aplicada para auditoría.
- Reintento automático ante contradicción: con el preset `03-retry-on-contradiction` se dispara una regeneración solo cuando el contexto contiene un valor cercano pero distinto, lo que evita reintentos innecesarios por simples ausencias.
- Protección frente a filtración de prompts: `leak_detection.json` detecta ecos del system prompt y patrones de inyección en la salida antes de devolverla al usuario.
- Saneado de salidas con datos sensibles: `output_safety.json` bloquea cadenas con prefijos de credenciales, JWT válidos por estructura o alta entropía, útil en asistentes con acceso a configuraciones.
- Despliegue de alto rendimiento en CPU: el preset `05-low-latency` está pensado para entornos con CPU limitada y alto volumen, con verificación típica de 0,17 ms y sin dependencias externas.
- Evaluación comparativa de modelos: integrado en un arnés de evaluación, permite medir tasas de contradicción y cobertura por modelo y versión de prompt usando las etiquetas `tags_json`.
- Verificación en navegador sin envío de datos: el Space ejecuta un port JavaScript de las mismas reglas, adecuado para entornos donde el texto no puede salir del cliente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Conformidad con especificación | 158/158 (100%) sobre `NagaYu/claimcheck-eval` |
| Paridad Python-JavaScript | 100% de comportamiento sobre los 158 casos |
| Latencia típica de verificación | 0,17 ms |
| Caso peor (20.000 caracteres, 2 vCPU) | 99 ms |
| Dependencias para verificación | 0 (pandas y gradio solo para dashboard y UI) |

No se han publicado resultados de benchmarks comparativos con modelos de detección de alucinaciones neuronales en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la verificación corre en CPU.
- CPU: el caso peor documentado son 2 vCPU para 20.000 caracteres en 99 ms.
- GPU recomendadas: no aplica.
- Cabe en cualquier hardware consumer, incluidos entornos sin acelerador.
- Despliegue: API REST en Python (`python/`) para servidor, o el Space de Hugging Face para uso en navegador con port JavaScript.
- Dependencias: pandas y gradio únicamente para el dashboard y la interfaz; el núcleo de verificación no tiene dependencias.
- Throughput: no publicado de forma agregada; a partir de la latencia típica de 0,17 ms por verificación, el límite práctico lo fija el coste de serialización y red, no el cómputo.

## Comparativa con modelos similares

| Criterio | ClaimCheck Rule Pack | Verificadores neuronales (p. ej. clasificadores NLI) | Métricas tipo RAGAS o DeepEval |
|---|---|---|---|
| Naturaleza | Reglas deterministas | Red neuronal entrenada | Métricas y heurísticas combinadas |
| Pesos | Ninguno | Cientos de millones a miles de millones | Varía; a menudo depende de un LLM juez |
| Determinismo | Total | No determinista en generación; dependiente del umbral | Dependiente del juez |
| Coste por verificación | 0,17 ms típico, sin GPU | Milisegundos a decenas de milisegundos en GPU | Segundos si usa LLM juez |
| Cobertura declarada | Explícita (`coverage`) | Rara vez expuesta | Parcial |
| Idiomas | Inglés y japonés | Habitualmente multilingüe | Variable |
| Licencia | Apache 2.0 | Variable | Variable |

No se dispone de comparaciones numéricas directas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No detecta alucinaciones que no sean afirmaciones específicas verificables como cadenas; el propio autor lo declara explícitamente.
- No es un modelo neuronal: presentarlo como tal sería una afirmación falsa, y la etiqueta `library_name: transformers` del Hub es un requisito de plataforma, no una indicación de cargabilidad.
- Cobertura limitada por diseño: solo se comprueba lo que cae en los tipos de afirmación soportados; el resto queda fuera y solo se refleja en la métrica `coverage`.
- Soporte de idiomas restringido a inglés y japonés en normalización numérica y de fechas; otros idiomas no están cubiertos por las tablas.
- Riesgo de falsos positivos en el preset `04-strict`; el autor recomienda no arrancar en ese nivel y pasar por las etapas 1 a 3.
- El preset `06-tolerant-numbers` existe para fuentes que redondean; usarlo sin ese supuesto degrada la detección de contradicciones.
- Dependencia de la calidad del contexto: si el contexto recuperado es incorrecto, la verificación validará afirmaciones contra una fuente errónea.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; madurez y comunidad limitadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NagaYu/claimcheck-rules
- Space de ClaimCheck: https://huggingface.co/spaces/NagaYu/ClaimCheck
- Conjunto de evaluación: https://huggingface.co/datasets/NagaYu/claimcheck-eval
