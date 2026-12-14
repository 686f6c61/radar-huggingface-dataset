# HawkBearPig/Ergo-EXL3-3.08bpw-v2

## Resumen

Ergo-EXL3-3.08bpw-v2 es una cuantización de precisión mixta en formato EXL3 del modelo Amazon Ergo, un transformer disperso (MoE) de aproximadamente 1,1 billones de parametros con 64 capas y 256 expertos enrutados por capa, de los cuales se seleccionan 8 por token. Lo publica el usuario independiente HawkBearPig sobre los pesos BF16 originales de Amazon-FMR/Ergo-bf16, y su objetivo es reducir el peso en disco y los requisitos de memoria de un modelo de escala frontera manteniendo una divergencia KL baja respecto al modelo de referencia en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización mixta que asigna 2, 3 o 4 bits por peso a cada proyección up y down de los expertos enrutados, 5 o 6 bits a atención y proyecciones densas, y conserva en FP32 el embedding de entrada y la normalización final. Por otro, evidencia las limitaciones prácticas de este tipo de packs: el layout ergoq-2 requiere un lector de referencia propio y no se puede cargar con un `from_pretrained` estándar de Transformers, y el repositorio ocupa 1.479,7 GB, lo que lo aleja de cualquier escenario de consumo.

La versión v2 mejora la pack original de 3,08 bpw con una reducción media de KL del 18,43% en la evaluación histórica de 154 filas, del 23,10% en una comparación separada de 825 filas y del 30,19% en un holdout de 88 sesiones con 8.192 tokens por sesión. El modelo está pensado para generación de texto y conversación en inglés, con soporte de tool calling y razonamiento, y se distribuye bajo la Amazon Ergo Open-Weights License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE), 64 capas, 256 expertos enrutados por capa, 8 seleccionados por token |
| Parametros totales | Aproximadamente 1,1 billones (1,1 T) |
| Parametros activos | No disponible (8 de 256 expertos enrutados por token, sin cifra oficial de parametros activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (la calibracion usa sesiones de hasta 8.192 tokens) |
| Tipos de cuantizacion | EXL3 de precisión mixta: 2, 3 o 4 bits por peso en proyecciones up/down de expertos enrutados; 6 bits en capas 0-6 y 5 bits en el resto para atención y proyecciones densas/compartidas; embedding de entrada FP32, normalización final FP32 y matriz de salida BF16 sin atar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Amazon Ergo Open-Weights License |
| Formato de pesos | EXL3 con layout `ergoq-2` (65 archivos de pesos, 437.035.776.355 bytes); requiere lector de referencia, no compatible con carga estándar de Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso de tipo mixture-of-experts con 64 capas y 256 expertos enrutados por capa, de los cuales se activan 8 por token. Esta cuantización no reentrena el modelo: parte de los pesos BF16 de Amazon-FMR/Ergo-bf16 y aplica una asignación de precisión por tensor. Las proyecciones up y down de cada experto enrutado reciben 2, 3 o 4 bits por peso de forma independiente; atención y proyecciones densas o compartidas usan 6 bits en las capas 0-6 y 5 bits en el resto; el embedding de entrada, la normalización final y la matriz de salida se mantienen en FP32 o BF16 sin cuantizar y sin atar.

La calibración empleó 1.440 secuencias de 2.048 tokens y 360 secuencias de 8.192 tokens, un total de 5.898.240 posiciones. El pack resultante declara 3,1158 bits por peso contando las anchuras nominales de las proyecciones enrutadas, densas, de atención y de salida, o 3,1056 bpw si se cuenta el payload de salida almacenado; ambas cifras excluyen embedding, tensores sin cuantizar, escalas y cabeceras. La innovación técnica principal es el layout `ergoq-2`, que admite anchuras por experto y codifica sin pérdida el embedding de entrada y la cabeza de salida, a costa de necesitar un lector de referencia específico (tools/v2/README.md) y de no poder cargarse con un `from_pretrained` convencional.

## Capacidades

- Generación de texto en inglés con foco en conversación multi-turno y respuesta a preguntas.
- Razonamiento en modo extendido: la evaluación separa posiciones de razonamiento (10.772 predicciones en el panel histórico) de las respuestas ordinarias del asistente.
- Generación y edición de código: el pack incluye evaluaciones específicas sobre código fuente y peticiones de programación.
- Tool calling y sesiones de herramientas: el modelo soporta sesiones sintéticas y coherentes con llamadas a funciones, con posiciones dentro del cuerpo de la llamada evaluadas de forma separada.
- Matemáticas: el panel de 825 filas incluye una categoría específica de matemáticas (8.615 predicciones).
- Escritura técnica y prosa literaria: categorías evaluadas de forma explícita en el panel histórico.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistencia conversacional en inglés: el modelo puede mantener diálogos multi-turno con contexto largo, apoyándose en la ventana de sesiones de hasta 8.192 tokens usada en la calibración y en la baja divergencia KL observada en conversación abierta (0,005580 en v2 frente a 0,006476 en el pack original).
- Agentes con tool calling: las sesiones de herramientas coherentes muestran una reducción de KL del 21,27% en v2, lo que lo hace adecuado para pipelines de agentes que encadenan llamadas a funciones y razonamiento intermedio.
- Generación de código en producción: con 98,04% de acuerdo en el top-1 frente a BF16 en peticiones de programación, puede integrarse en asistentes de código y revisión automatizada, aunque conviene validar la salida en CI/CD por el riesgo de divergencia en generación libre.
- Razonamiento matemático asistido: la categoría de matemáticas del panel de 825 filas muestra una mejora de KL del 9,66% frente al pack original, útil para tutores y verificadores de problemas.
- Redacción técnica y documentación: la mayor mejora relativa del pack v2 se da en escritura técnica (-45,96% de KL en el panel histórico), lo que lo hace idóneo para generar documentación y textos explicativos.
- Investigación en cuantización: el repositorio incluye evaluation.json, SHA256SUMS y un lector de referencia, lo que permite reproducir mediciones de KL y acuerdo top-1 para estudiar técnicas de precisión mixta en modelos MoE de gran escala.
- Despliegue en clústeres con memoria agregada: con 437 GB de pesos, encaja en nodos multi-GPU de gama alta (por ejemplo, 8×H100 de 80 GB) para servir el modelo con el lector de referencia o un runtime compatible con EXL3.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16), no benchmarks de tarea como MMLU o HumanEval.

Panel histórico de 154 filas (197.781 predicciones):

| Texto | KL original | KL v2 | Cambio KL | Acuerdo original | Acuerdo v2 |
|---|---:|---:|---:|---:|---:|
| Chat | 0,011265 | 0,010847 | -3,71% | 97,62% | 97,76% |
| Sesiones sintéticas de herramientas | 0,111077 | 0,086087 | -22,50% | 91,82% | 92,82% |
| Código fuente | 0,013091 | 0,010802 | -17,49% | 98,64% | 98,81% |
| Escritura técnica | 0,015510 | 0,008381 | -45,96% | 98,59% | 99,02% |
| Prosa literaria | 0,006134 | 0,004544 | -25,92% | 99,39% | 99,56% |
| Todas las filas históricas | 0,023693 | 0,019326 | -18,43% | 97,34% | 97,62% |

Panel separado de 825 filas (excluido de calibración):

| Texto | KL original | KL v2 | Cambio KL | Acuerdo original | Acuerdo v2 |
|---|---:|---:|---:|---:|---:|
| Conversación abierta | 0,006476 | 0,005580 | -13,85% | 97,58% | 97,83% |
| Respuesta a preguntas | 0,034974 | 0,032123 | -8,15% | 94,44% | 94,88% |
| Peticiones de código | 0,012868 | 0,012906 | +0,29% | 98,06% | 98,04% |
| Matemáticas | 0,029740 | 0,026868 | -9,66% | 96,33% | 96,51% |
| Sesiones coherentes de herramientas | 0,004896 | 0,003855 | -21,27% | 99,03% | 99,20% |

Holdout de 88 sesiones con 8.192 tokens por sesión: reducción media de KL del 30,19% frente al pack original. En el panel de 825 filas, los desacuerdos en la predicción top-1 frente a BF16 bajaron de 6.177 a 5.417 sobre 348.847 posiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 437,04 GB en disco (407,02 GiB) repartidos en 65 archivos; la memoria necesaria para cargarlo es del orden de esa cifra más overhead de runtime, sin margen para una sola GPU comercial actual.
- GPU recomendadas: nodos multi-GPU de gama alta, por ejemplo 8×H100 de 80 GB (640 GB agregados) o configuraciones equivalentes con A100 de 80 GB; no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo.
- Cabe en consumer GPU: no.
- Opciones de despliegue: el layout `ergoq-2` exige el lector de referencia incluido en tools/v2/README.md; no es cargable con `from_pretrained` estándar de Transformers. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Al ser un MoE de 1,1 T con 8 expertos activos por token, el coste por token depende fuertemente del ancho de banda de memoria y del número de GPUs; no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ergo-EXL3-3.08bpw-v2 (este) | ~1,1 T (MoE, 8/256 expertos) | No disponible | Amazon Ergo Open-Weights License | EXL3 `ergoq-2`, 437 GB | Cuantización mixta 2-4 bits en expertos; requiere lector propio |
| Ergo-EXL3-3.08bpw (pack original) | ~1,1 T (MoE, 8/256 expertos) | No disponible | Amazon Ergo Open-Weights License | EXL3, 435 GB aprox. | Baseline de v2; KL media 18,43% superior en el panel histórico |
| Amazon-FMR/Ergo-bf16 (modelo base) | ~1,1 T (MoE, 8/256 expertos) | No disponible | Amazon Ergo Open-Weights License | BF16 (safetensors) | Referencia de fidelidad; mayor peso en disco y memoria |

No se dispone de datos de benchmarks de tarea para comparar con otros modelos de la misma categoría (por ejemplo, otros MoE de escala billón de parámetros) en la información proporcionada.

## Limitaciones y advertencias

- El layout `ergoq-2` no se puede cargar con un `from_pretrained` estándar de Transformers; es obligatorio usar el lector de referencia y verificar SHA256SUMS antes de cargar.
- Las mediciones de KL y acuerdo top-1 usan teacher forcing y no garantizan un comportamiento correcto en generación libre ni en la ejecución real de herramientas; la propia model card lo advierte.
- En el cuerpo de las llamadas a herramientas (905 posiciones) el KL solo baja un 5,55% con un intervalo del -18,34% al +2,72%, y los desacuerdos top-1 aumentan de 51 a 61 frente a BF16: el soporte de tool calling es el punto más frágil del pack.
- En peticiones de código del panel de 825 filas el KL empeora ligeramente (+0,29%) y el acuerdo top-1 baja de 98,06% a 98,04%; conviene validar el código generado.
- El modelo solo declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a un modelo generativo de esta escala; no se documentan mitigaciones específicas en la información disponible.
- La licencia Amazon Ergo Open-Weights License es de tipo "other": es imprescindible revisar LICENSE.md antes de cualquier uso comercial, ya que puede imponer restricciones de redistribución o de uso.
- El tamaño del repositorio (1.479,7 GB en total, 437 GB de pesos) y la necesidad de hardware multi-GPU limitan su uso a entornos de investigación o despliegues con presupuesto elevado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Modelo base (Amazon Ergo BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Revisión del modelo base citada: https://huggingface.co/Amazon-FMR/Ergo-bf16/tree/173c7520f36aca27fd694aeb5835c42b1a182827
- Pack original de 3,08 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- Lector de referencia del layout v2: tools/v2/README.md (dentro del repositorio)
- Sumas de verificación: SHA256SUMS (dentro del repositorio)
- Datos de evaluación: evaluation.json (dentro del repositorio)
- Licencia: LICENSE.md (dentro del repositorio)
