# LegacyTools/safe-abuse-detect-ja-70m

## Resumen

safe-abuse-detect-ja-70m es un clasificador de texto en japonés desarrollado por k-wada-dev-studio bajo el sello LegacyTools, orientado a la moderación de contenido en chats. El modelo recibe un único mensaje (hasta 200 caracteres en el caso de uso previsto) y devuelve, para cada una de cinco categorías fijas (amenaza de daño, discriminación por atributo, insulto, coacción y comentarios sexuales explícitos), una etiqueta entre DETECTED, NOT_DETECTED y ABSTAIN. No genera texto: es un clasificador puro de tres etiquetas por objetivo.

Se construye sobre sbintuitions/modernbert-ja-70m, un encoder ModernBERT preentrenado en japonés, y cuenta con 70.156.431 parámetros totales según los pesos safetensors publicados. El repositorio incluye pesos en safetensors y ONNX, y el autor recomienda usar el script `predict.py` incluido (CPU con ONNX Runtime) en lugar del pipeline estándar de transformers, ya que este último no gestiona correctamente las cinco salidas independientes de tres etiquetas.

La relevancia del modelo reside en su enfoque conservador: distingue entre el propio autor del mensaje y citas, denuncias, noticias o ficción, y trata de no penalizar quejas legítimas o el ejercicio de derechos. El autor lo etiqueta explícitamente como modelo de investigación y evaluación, entrenado con datos sintéticos y sin validación sobre mensajes reales de usuarios, por lo que no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base sbintuitions/modernbert-ja-70m |
| Parametros totales | 70.156.431 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada en el tokenizador; entradas de más de 800 caracteres se marcan como OUT_OF_SCOPE; caso de uso previsto hasta 200 caracteres |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | japonés únicamente (textos con menos del 30 % de caracteres japoneses se marcan como OUT_OF_SCOPE) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 70 millones de parámetros afinado para clasificación multietiqueta estructurada. La cabeza de clasificación produce 15 logits organizados como cinco objetivos por tres etiquetas (DETECTED, NOT_DETECTED, ABSTAIN); el autor advierte explícitamente que no debe aplicarse un softmax único sobre los 15 valores, sino un softmax independiente por cada grupo de tres. La configuración del modelo expone un campo `abuse_detect` con la lista de objetivos, la lista de etiquetas y temperaturas de calibración por objetivo, que el script de inferencia aplica antes de devolver probabilidades.

El entrenamiento se realizó sobre datos sintéticos, según declara el autor, y no se ha evaluado el rendimiento sobre mensajes reales de usuarios. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador de este tipo). La innovación destacable no está en la arquitectura sino en el diseño de las etiquetas: la distinción entre el emisor del mensaje y terceros citados, la categoría ABSTAIN para casos ambiguos (ironía no marcada, destinatario desconocido, texto censurado) y la inclusión de reglas deterministas en `predict.py` para OUT_OF_SCOPE y FAILED.

## Capacidades

- Clasificación de un único mensaje en japonés en cinco objetivos independientes: amenaza de daño (threat), discriminación por atributo (discrimination), insulto (insult), coacción (coercion) y comentarios sexuales explícitos (sexual).
- Tres etiquetas por objetivo: DETECTED, NOT_DETECTED y ABSTAIN.
- Distinción entre el autor del mensaje y contenidos citados, denuncias de victimización, noticias y ficción, que se clasifican como NOT_DETECTED salvo indicación contraria.
- Detección de amenazas condicionales ("si no haces X, haré Y") como DETECTED aunque la condición no se haya cumplido.
- Detección de coacción por revelación de información, daño reputacional, permanencia o acecho, y de conocimiento de domicilio o rutinas de la otra persona.
- Tratamiento de quejas legítimas, ejercicio de derechos, solicitudes de responsable o de disculpa como NOT_DETECTED.
- Reglas de fuera de alcance en `predict.py`: identificadores de objetivo no soportados, texto casi vacío, texto no japonés (menos del 30 % de caracteres japoneses) y texto de más de 800 caracteres devuelven OUT_OF_SCOPE; errores de ejecución o timeouts devuelven FAILED.
- No soporta tool calling, function calling, agentes, generación de texto, visión, audio ni razonamiento multi-paso.
- No detecta ideación autolítica: los mensajes que la sugieren se clasifican como NOT_DETECTED en los cinco objetivos.

## Casos de uso

- Moderación de chats de atención al cliente en japonés: el modelo permite filtrar mensajes individuales antes de que lleguen a un agente humano, marcando posibles amenazas o coacciones y dejando pasar quejas legítimas gracias a la etiqueta NOT_DETECTED para reclamaciones y ejercicio de derechos.
- Triaje previo a revisión humana en comunidades y foros japoneses: se puede usar como primera capa que enruta mensajes con DETECTED en threat o coercion a un moderador, reduciendo el volumen de revisión manual sin automatizar sanciones.
- Monitorización de canales de soporte en banca o telecomunicaciones: la detección específica de coacción por revelación de información o por conocimiento del domicilio encaja con escenarios de acoso a empleados, y el límite de 200 caracteres cubre la mayoría de mensajes de chat.
- Investigación académica sobre moderación en japonés: al estar liberado con licencia MIT y pesos en safetensors y ONNX, sirve como línea base reproducible para estudiar clasificación de abuso con etiqueta de abstención y evaluación sobre datos sintéticos.
- Filtrado en aplicaciones de mensajería con requisitos de privacidad: `predict.py` no escribe el cuerpo del mensaje en logs, lo que facilita integrarlo en flujos donde el contenido no debe persistirse, ejecutándose en CPU con ONNX Runtime.
- Análisis de corpus anotados para auditar falsos positivos y falsos negativos: la separación entre discriminación e insulto, y la etiqueta ABSTAIN, permiten estudiar en qué casos el modelo no se atreve a decidir y calibrar umbrales por objetivo con las temperaturas incluidas en la configuración.
- Despliegue en entornos sin GPU: el autor indica CPU de 4 núcleos como entorno previsto, lo que hace viable el modelo en contenedores pequeños o dispositivos de borde para prefiltrar antes de un sistema más costoso.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un conjunto de validación retenido con datos sintéticos. Los objetivos discrimination e insult no alcanzaron los objetivos marcados, con tasas de falsos negativos del 25,2 % y 31,9 % respectivamente, concentradas en mensajes que insultan a alguien por un atributo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Objetivo | Tasa de falsos negativos (evaluación retenida) | Estado |
|---|---|---|
| threat | no disponible | no disponible |
| discrimination | 25,2 % | por encima del objetivo |
| insult | 31,9 % | por encima del objetivo |
| coercion | no disponible | no disponible |
| sexual | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,28 GB solo para pesos (70,16 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe en cualquier GPU consumer.
- En FP16 o BF16 los pesos ocupan unos 0,14 GB; en INT8, unos 0,07 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no se especifican; el autor prevé ejecución en CPU de 4 núcleos sin GPU. Cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada para este tamaño.
- Cabe en GPU consumer y en CPU: el repositorio ocupa 0,6 GB e incluye pesos ONNX para ONNX Runtime en CPU.
- Opciones de despliegue: `predict.py` con ONNX Runtime (recomendado por el autor), transformers con `AutoModelForSequenceClassification` y `AutoTokenizer` sin `trust_remote_code`, y text-embeddings-inference según los tags del repositorio. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de moderación en japonés. Se indica a continuación una comparación estructural mínima con alternativas conocidas del mismo segmento, marcando como no disponible cualquier dato que no se haya podido verificar.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| safe-abuse-detect-ja-70m | 70,16 M | 512 tokens de entrada | japonés | MIT | Clasificador de 5 objetivos × 3 etiquetas con abstención |
| sbintuitions/modernbert-ja-70m (modelo base) | 70 M | no disponible | japonés | MIT | Encoder de propósito general, sin cabeza de clasificación de abuso |
| Alternativas de moderación multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo declarado por el autor como de investigación y evaluación, no para producción: el entrenamiento usa datos sintéticos y no se ha validado sobre mensajes reales.
- Tasas de falsos negativos documentadas del 25,2 % en discriminación y del 31,9 % en insulto, concentradas en insultos por atributo; un resultado NOT_DETECTED no garantiza ausencia de abuso.
- Solo japonés: textos en otros idiomas o con menos del 30 % de caracteres japoneses se marcan como OUT_OF_SCOPE; el inglés y el rōmaji con insultos no se clasifican.
- Límite práctico de longitud: el caso de uso previsto es de hasta 200 caracteres; por encima de 800 caracteres la entrada se rechaza como OUT_OF_SCOPE.
- No analiza el contexto conversacional: clasifica un único mensaje sin ver los turnos anteriores ni posteriores.
- No detecta ideación autolítica; estos mensajes se clasifican como NOT_DETECTED en los cinco objetivos y requieren un mecanismo aparte.
- No determina intención, personalidad, peligrosidad ni legalidad, y no decide acciones como suspender cuentas, reportar o derivar a un servicio.
- No devuelve explicaciones ni marcas de qué parte del texto activa la detección; el resultado es sobre el mensaje completo.
- No estima atributos del emisor ni del destinatario.
- Riesgo de sesgo por el uso de datos sintéticos: la distribución de los mensajes de entrenamiento puede no reflejar el japonés real de distintas variantes dialectales, registros o edades.
- La licencia MIT no impone restricciones de uso comercial, pero el autor solicita no usar el modelo para sancionar personas automáticamente, evaluar su peligrosidad, silenciar quejas legítimas ni como única salvaguarda; es una petición, no una condición legal.
- El pipeline estándar de transformers no gestiona correctamente las cinco salidas de tres etiquetas; es necesario usar `predict.py` o aplicar el softmax por objetivo manualmente con las temperaturas de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LegacyTools/safe-abuse-detect-ja-70m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Página del proyecto: https://legacy-tools.dev/
- Legacy Tools Labs: https://legacy-tools.dev/labs/
- Perfil del autor en Hugging Face: https://huggingface.co/LegacyTools
