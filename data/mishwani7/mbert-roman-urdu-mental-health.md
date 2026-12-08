# mishwani7/mBERT-Roman-Urdu-Mental-Health

## Resumen

mBERT-Roman-Urdu-Mental-Health es un ajuste fino del checkpoint `bert-base-multilingual-cased` (mBERT) orientado a la clasificación de texto clínico en roman urdu, la variante del urdu escrita con alfabeto latino que se usa de forma habitual en redes sociales y mensajería. Lo desarrolla Abu Zar Mishwani (usuario `mishwani7` en Hugging Face) y aborda un problema concreto: la detección de severidad depresiva en texto social escrito en una variedad lingüística de bajos recursos y sin ortografía estandarizada.

La aportación técnica principal no es el ajuste supervisado en sí, sino la calibración mediante *conformal risk control* (CRC), un marco de inferencia conforme que permite acotar la tasa de falsos negativos con garantías distribucionales. El autor fija un umbral de cribado de 0,2437 para un FNR objetivo de alpha <= 0,05 y un umbral de grado exacto de 0,0720. El modelo distingue cuatro clases de severidad: sin depresión, leve, moderada y grave.

Con 177,86 millones de parámetros y un repositorio de 0,7 GB, es un modelo compacto pensado para cribado y triaje, no para diagnóstico clínico. Su relevancia actual reside en la combinación de un dominio poco atendido (salud mental en roman urdu) con una metodología de calibración que aporta garantías estadísticas explícitas sobre el error, algo poco habitual en clasificadores de texto clínico de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingüe, `bert-base-multilingual-cased`) |
| Parametros totales | 177.856.516 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mBERT base admite 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | ur, multilingual (entrenado específicamente para roman urdu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-multilingual-cased`, un encoder transformer de 12 capas y 177,86 M de parámetros con tokenizador WordPiece y vocabulario multilingüe. Sobre esa base se realiza un ajuste fino para clasificación de secuencias en cuatro clases de severidad depresiva (0 a 3). El checkpoint base está preentrenado con objetivos enmascarados sobre corpus multilingües, lo que le da cierta cobertura del urdu y del roman urdu aunque este último no esté representado de forma explícita en el vocabulario.

El elemento diferencial es la calibración con *conformal risk control*. En lugar de aplicar un umbral de decisión fijado a mano o por validación cruzada convencional, el autor deriva umbrales que acotan la tasa de falsos negativos con una garantía distribucional: 0,2437 para el cribado binario (FNR <= 5 %) y 0,0720 para la asignación de grado exacto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o normalización ortográfica del roman urdu. Tampoco se documenta RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto en cuatro clases de severidad depresiva (sin depresión, leve, moderada, grave).
- Cribado binario calibrado con cota explícita de falsos negativos (FNR <= 5 % con el umbral 0,2437).
- Procesamiento de roman urdu, la variante latina del urdu usada en texto social.
- Cobertura multilingüe heredada del checkpoint mBERT base, aunque el ajuste está especializado en roman urdu.
- Inferencia rápida y de bajo coste por tratarse de un encoder de 177 M de parámetros.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni de audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.

## Casos de uso

- Cribado de salud mental en foros y redes sociales: el modelo clasifica publicaciones en roman urdu según severidad depresiva, con un umbral calibrado que limita los falsos negativos al 5 %, lo que resulta adecuado para sistemas de alerta temprana que priorizan no dejar casos sin detectar.
- Triaje en líneas de ayuda digitales: integrado en un chatbot o formulario de admisión, permite enrutar a los usuarios hacia recursos humanos según la severidad estimada, usando la clase predicha como señal de prioridad.
- Moderación de comunidades online: detectar contenido que sugiera riesgo de depresión para activar protocolos de intervención o mostrar recursos de ayuda, con la ventaja de que el modelo procesa texto en roman urdu que los filtros basados en inglés no cubren.
- Investigación en salud mental digital: servir como línea base reproducible y calibrada para estudios sobre detección de depresión en variedades lingüísticas de bajos recursos, con umbrales documentados y licencia MIT.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en roman urdu en estudios epidemiológicos o de bienestar, aprovechando la calibración para reportar tasas de falsos negativos controladas.
- Pipeline de anonimización y derivación: como primer filtro en un sistema de procesamiento de mensajes, marcando los casos que requieren revisión humana antes de cualquier acción clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los umbrales de calibración conforme (0,2437 y 0,0720) y los parámetros del procedimiento CRC, pero no incluye métricas como accuracy, F1, precisión o recall sobre conjuntos de test, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,7 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16: alrededor de 0,35 GB de pesos, holgado en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), `text-embeddings-inference` o servidores de inferencia tipo TorchServe; al ser un encoder, vLLM y llama.cpp no son las herramientas habituales, aunque `llama.cpp` no aplica aquí.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y throughput de cientos a miles de muestras por segundo en lote, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mBERT-Roman-Urdu-Mental-Health | 177,86 M | no disponible (base 512) | Clasificación de severidad depresiva en roman urdu | MIT | Hugging Face |
| `bert-base-multilingual-cased` (base sin ajustar) | 177,86 M | 512 | Modelo base multilingüe, sin cabeza de clasificación clínica | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 | Modelo base multilingüe, sin ajuste clínico | MIT | Hugging Face |

La comparación directa con alternativas específicas para salud mental en urdu o roman urdu no está disponible en la información proporcionada. Frente al mBERT base, la diferencia es el ajuste fino supervisado y la calibración conforme; frente a XLM-RoBERTa, este modelo ofrece menor tamaño pero también menor capacidad de representación multilingüe, aunque está especializado en la tarea concreta.

## Limitaciones y advertencias

- No es una herramienta de diagnóstico clínico: la propia naturaleza del cribado y la falta de validación externa publicada impiden usarlo para decisiones médicas sin supervisión profesional.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en texto ambiguo, irónico o con ortografía roman urdu muy variable.
- Sesgos potenciales derivados del corpus de entrenamiento, cuya composición no se documenta: puede sobrerrepresentar ciertos registros o dialectos y fallar en subgrupos demográficos no cubiertos.
- Limitación de idioma: aunque el tag incluye `multilingual`, el ajuste está orientado a roman urdu; el rendimiento en urdu en escritura árabe o en otras lenguas no está garantizado.
- Longitud de contexto limitada por la base mBERT (512 tokens); textos más largos requieren truncado o segmentación.
- La calibración conforme depende de que la distribución de producción sea similar a la de calibración; en dominios distintos la cota de FNR puede no cumplirse.
- Licencia MIT permite uso comercial, pero la responsabilidad ética y legal del uso en contextos de salud recae en el integrador.
- Modelo con muy poca adopción (39 descargas, 0 likes) y sin validación independiente conocida; conviene tratarlo como prototipo de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/mishwani7/mBERT-Roman-Urdu-Mental-Health
- Cita del autor: Mishwani, Abu Zar (2026), "Script-Invariant Conformal Risk Control for Urdu and Roman Urdu Clinical Screening" (referencia bibtex incluida en la model card; no se proporciona URL del paper).
