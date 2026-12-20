# ItsMayuri26/banking77-minilm-router

## Resumen

Triage77 es un clasificador de intenciones para mensajes cortos de soporte bancario en inglés, construido sobre el encoder `sentence-transformers/all-MiniLM-L6-v2` congelado y una cabeza de regresión logística multinomial de 77 clases entrenada sobre el conjunto de datos Banking77 de PolyAI. Su rasgo diferencial es que incorpora clasificación selectiva: si la probabilidad máxima de la predicción no alcanza un umbral de 0,68, el modelo devuelve `human_review` en lugar de forzar una etiqueta, lo que permite derivar a un operador humano los casos ambiguos.

El modelo lo publica el usuario ItsMayuri26 en Hugging Face y está pensado como componente de enrutamiento en pipelines de atención al cliente con intervención humana (human-in-the-loop). Con 22,7 millones de parámetros totales en el encoder y un tamaño de repositorio de 0,1 GB, la inferencia puede ejecutarse en CPU, y el entrenamiento de la cabeza se completó en unos 2,2 segundos en 12 núcleos lógicos.

Es relevante porque demuestra que un enfoque ligero y reproducible (encoder congelado más clasificador lineal) supera a una línea base clásica de TF-IDF con LinearSVC en 3,93 puntos de exactitud y reduce los errores un 35,8%, manteniendo una calibración razonable (ECE de 15 bins de 0,0276) que hace utilizable la probabilidad como señal de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT (all-MiniLM-L6-v2) congelado + cabeza de regresión logística multinomial scikit-learn |
| Parametros totales | 22.713.216 (encoder); cabeza logística no cuantificada en los metadatos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia del encoder) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoder) + joblib (cabeza clasificadora) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en dos etapas. Primero, el texto se codifica con `sentence-transformers/all-MiniLM-L6-v2`, que permanece congelado y produce un embedding normalizado de 384 dimensiones. Segundo, ese vector se pasa por una regresión logística multinomial de 77 clases con penalización L2, solver LBFGS y `C=30.0`, entrenada con `max_iter=3000` y semilla 42. La decisión final aplica un umbral de abstención de 0,68 sobre la probabilidad máxima: por encima se emite `auto_route` con la intención principal; por debajo se emite `human_review` con las tres mejores candidatas.

El conjunto de entrenamiento es una versión limpia de Banking77 (PolyAI, CC BY 4.0): 8.999 filas de entrenamiento, 1.000 de validación y 3.079 de test, con 77 etiquetas. La limpieza incluyó normalización de espacios y eliminación de duplicados exactos (4 en entrenamiento, 1 en test), con partición de validación estratificada y semilla 42. Las 1.000 filas de validación se reincorporaron al ajuste final, de modo que la cabeza se entrenó con 9.999 filas. El hiperparámetro C se seleccionó sobre validación entre {1, 3, 10, 30}, con exactitudes de 0,915, 0,924, 0,928 y 0,934 respectivamente; ganó C=30. El umbral se eligió como el mayor valor de cobertura en validación con exactitud enrutada de al menos 0,975 y un mínimo de 30 filas enrutadas.

El coste de ajuste fue de aproximadamente 56 segundos para embeber todas las particiones y 2,2 segundos para entrenar la cabeza en CPU con 12 núcleos lógicos. La línea base de comparación fue TF-IDF de palabras con n-gramas de 1 a 2 (`min_df=2`, TF sublineal) más `LinearSVC(C=2.0)`, con C elegido entre {0,5, 1, 2, 4}.

## Capacidades

- Clasificación de intenciones en 77 categorías de soporte bancario en inglés (tarjetas, transferencias, cargos, cuentas, etc.).
- Clasificación selectiva con abstención: devuelve `human_review` cuando la confianza es inferior a 0,68.
- Devuelve probabilidades por clase y las tres mejores candidatas, lo que permite ajustar el umbral según la capacidad de revisión humana.
- Confianza calibrada: ECE de 15 bins de 0,0276 en el conjunto de test.
- Ejecución en CPU con latencia baja una vez cargado el encoder.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas y probabilidades.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: cada mensaje entrante se clasifica en una de las 77 intenciones y se asigna automáticamente al equipo correspondiente si la probabilidad máxima supera 0,68, lo que en el conjunto de test cubre el 89,38% de los tickets con una exactitud del 97,13%.
- Derivación a revisión humana en colas de atención al cliente: el 10,62% de los tickets con menor confianza se envía a un operador con las tres candidatas principales, concentrando el 63,6% de los errores totales en esa bandeja.
- Triaje previo a un modelo generativo: usar Triage77 como primera etapa para decidir si un mensaje requiere respuesta automática o intervención humana, reduciendo el coste de invocar un LLM en casos ambiguos.
- Monitorización de calidad y auditoría: al devolver probabilidades calibradas, permite establecer alertas cuando la distribución de confianza se desplaza, señal de cambios en el tráfico o en las intenciones.
- Clasificación por lotes en pipelines de datos: el modelo procesa lotes en CPU y puede integrarse en trabajos nocturnos para etiquetar históricos de tickets y construir conjuntos de entrenamiento para modelos mayores.
- Prototipado rápido en entornos sin GPU: al caber en 0,1 GB y ejecutarse en CPU, sirve para validar taxonomías de intenciones antes de invertir en un modelo más grande.
- Filtrado de consultas para bases de conocimiento: enrutar preguntas a la sección correcta de una FAQ bancaria según la intención detectada.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (3.079 tickets de Banking77 tras limpieza):

| Metrica | TF-IDF + LinearSVC (baseline) | Triage77 |
|---|---:|---:|
| Accuracy | 89,02% | 92,95% |
| Macro F1 | 0,8901 | 0,9294 |
| Weighted F1 | 0,8901 | 0,9294 |
| Top-3 accuracy | no disponible | 98,34% |
| Log loss | no disponible | 0,2639 |
| ECE (15 bins) | no disponible | 0,0276 |

Comportamiento con el umbral de 0,68 en test:

| Decision | Tickets | Porcentaje | Resultado |
|---|---:|---:|---|
| Auto-routed (prob. max >= 0,68) | 2.752 | 89,38% | 97,13% de exactitud (79 errores) |
| Enviados a revision humana | 327 | 10,62% | 138 errores dentro, 63,6% de todos los errores |

La mejora frente a la línea base es de 3,93 puntos de exactitud y de macro F1, con una reducción del 35,8% en errores (de 338 a 217).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,7 millones de parámetros en el encoder, el modelo cabe holgadamente en menos de 1 GB en FP32 y en torno a unos cientos de MB en cuantizaciones de 8 bits.
- GPU recomendadas: no se especifican; el autor ejecuta la inferencia en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: `sentence-transformers` con scikit-learn y joblib para la cabeza; el repositorio incluye compatibilidad con text-embeddings-inference y endpoints compatibles según las etiquetas del Hub, aunque la cabeza logística requiere carga separada.
- Latencia y throughput: no se publican cifras de inferencia; el coste de carga del encoder domina el arranque y el entrenamiento de la cabeza tardó 2,2 segundos en 12 núcleos lógicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triage77 (este modelo) | 22,7 M (encoder) + cabeza logistica | 256 tokens | Encoder congelado + regresion logistica con abstención | Apache 2.0 | Hugging Face |
| Baseline TF-IDF + LinearSVC | no aplica (modelo clasico) | no aplica | Bolsa de palabras + SVM lineal | no disponible | Referencia interna del autor |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Encoder de proposito general para embeddings | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros clasificadores de intenciones específicos de Banking77 en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; los mensajes en otros idiomas no están cubiertos.
- La longitud máxima de entrada es de 256 tokens, adecuada para mensajes cortos pero no para conversaciones largas o documentos.
- El umbral de 0,68 se calibró para el conjunto de validación de Banking77; en producción con otra distribución de tráfico puede requerir reajuste.
- El modelo está entrenado sobre 77 intenciones fijas de Banking77; no reconoce intenciones fuera de esa taxonomía y las forzará a la clase más cercana o a revisión humana si la confianza es baja.
- No es un modelo generativo: no puede redactar respuestas ni mantener conversaciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando el mensaje es ambiguo o contiene varias intenciones.
- La cabeza clasificadora se distribuye como `classifier.joblib`, no en safetensors, lo que requiere cargar dos artefactos y añade una dependencia de scikit-learn y joblib.
- La licencia Apache 2.0 permite uso comercial, pero los datos de origen Banking77 tienen licencia CC BY 4.0 y conviene revisar sus condiciones de atribución.
- El modelo tiene 27 descargas y 0 likes en el Hub; no hay evidencia de adopción en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ItsMayuri26/banking77-minilm-router
- Repositorio GitHub del proyecto: https://github.com/Mayuri-kub-26/triage77
- Dataset Banking77 (PolyAI): https://github.com/PolyAI-LDN/task-specific-datasets/tree/master/banking_data
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
