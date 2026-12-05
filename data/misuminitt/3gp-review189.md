# misuminitt/3gp-review189

## Resumen

3gp-review189 es un clasificador de texto experimental desarrollado por el usuario misuminitt en el marco de un proyecto de investigación privado (3GP) orientado a la moderación de contenido, con especial foco en la detección de promoción de apuestas en captions y URLs. El modelo no es un transformer generativo, sino una CNN de bytes (byte-CNN) que procesa directamente la secuencia UTF-8 de entrada, lo que le permite operar sobre texto crudo sin tokenizador y con un coste computacional mínimo. Su tamaño es de solo 39.715 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros aptos para inferencia en CPU.

El repositorio contiene dos paquetes distintos: el checkpoint histórico Review189 en la raíz (189 etiquetas de investigación) y el paquete R4 en el subdirectorio `r4/`, que es un clasificador de texto corto reentrenado desde cero con 133 registros humanos y 240 ejemplos sintéticos generados por IA. La model card es explícita sobre las limitaciones: la evidencia con datos humanos sigue siendo débil y el propio autor declara que la preparación para producción (`readiness`) es falsa, pendiente de validación humana independiente y de aclaración de derechos sobre datos y pesos derivados.

Es relevante ahora porque documenta de forma inusualmente transparente un caso de clasificación de contenido sensible con métricas separadas por conjunto (dev, test histórico, diagnóstico humano y diagnóstico sintético), y porque ilustra los riesgos de sobreajuste a datos sintéticos: R4 mejora de 22/60 a 57/60 en el diagnóstico sintético pero no mejora en el diagnóstico humano dirigido (15/26 en ambos). El modelo está pensado para flujos con revisión humana obligatoria, no para moderación automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de bytes (UTF-8 byte-CNN) |
| Parametros totales | 39.715 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona límites de entrada en el README de R4, sin cifra concreta en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión nativa; el autor reporta pruebas de paridad FP32/FP64) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT (modelo y código); derechos sobre el dataset y los artículos subyacentes son independientes |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional que opera sobre bytes UTF-8 en lugar de tokens subword. Con 39.715 parámetros, el modelo procesa la secuencia de bytes de entrada mediante capas convolucionales y produce una clasificación multiclase. No es un modelo Transformers (`AutoModel`) ni está disponible en proveedores de inferencia alojados: requiere el script local `r4/inference.py` para el paquete R4 y el loader correspondiente para el checkpoint histórico de la raíz. Los archivos de ambos paquetes no deben mezclarse.

El paquete R4 se entrenó desde cero con 133 registros humanos etiquetados más 240 ejemplos sintéticos generados por IA; la selección de época se hizo sobre el conjunto de desarrollo original y eligió la época 36. El checkpoint histórico Review189 corresponde a un experimento de 189 etiquetas. En el trabajo de investigación paralelo (no incorporado a estos pesos) se compararon backends léxicos TF-IDF y features semánticas congeladas de MiniLM sobre 4.786 captions etiquetados por el editor (2.908 train / 944 dev / 934 test), con selección de backend congelada en desarrollo antes de abrir el test semántico; el backend léxico quedó seleccionado. También se ejecutó un experimento de modelado de lenguaje enmascarado (MLM) sobre 292.784 URLs únicas normalizadas agrupadas por dominio registrado (244.274 train / 19.946 dev / 28.564 test), con una época y 30.535 pasos, obteniendo pérdida de reconstrucción en desarrollo de 2,412737 (perplejidad 11,164) frente a 12,523844 del modelo inicial con cabeza MLM reinicializada, y pérdida en test retenido de 3,561002 (perplejidad 35,198). El autor advierte que la reconstrucción de tokens no establece precisión de categoría ni mejora downstream.

## Capacidades

- Clasificación de texto corto en tres clases operativas en R4: promoción (`promotion`), discusión (`discussion`) y Otro (`Other`).
- Procesamiento directo de bytes UTF-8, sin tokenizador externo, lo que simplifica el despliegue y elimina el vocabulario como dependencia.
- Clasificación de captions y de URLs en el marco de investigación del proyecto 3GP (el clasificador de URLs es un experimento separado, no incluido en estos pesos).
- Inferencia en CPU con huella de memoria mínima, adecuada para entornos con recursos limitados.
- Etiquetado multiclase en el checkpoint histórico (189 etiquetas de investigación).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No tiene capacidades de visión ni audio.
- Multilingüismo limitado: declarado únicamente para indonesio.

## Casos de uso

- Triaje previo a moderación humana de captions de apuestas: el modelo puede marcar candidatos como `promotion` para que un revisor humano confirme, aprovechando su coste mínimo y su capacidad de ejecutarse en CPU dentro de un pipeline de pre-filtrado. La model card insiste en que toda predicción requiere revisión humana.
- Clasificación por lotes de grandes volúmenes de texto corto en entornos con presupuesto de cómputo casi nulo: con 39.715 parámetros y pesos safetensors de tamaño despreciable, se puede desplegar en contenedores pequeños o funciones serverless sin GPU.
- Filtro de primera etapa en sistemas de revisión de contenido editorial: descartar rápidamente entradas claramente `Other` antes de pasarlas a un modelo mayor o a un revisor, reduciendo el volumen que llega a las etapas caras.
- Prototipado e investigación de clasificación de contenido sensible: sirve como línea base reproducible para comparar contra backends léxicos o semánticos en experimentos controlados, como hace el propio autor con TF-IDF y MiniLM congelado.
- Despliegue en entornos con requisitos estrictos de privacidad: al no depender de servicios externos ni de tokenizadores descargables, el modelo y su código pueden ejecutarse íntegramente on-premise.
- Docencia y experimentación con arquitecturas byte-level: el modelo es un ejemplo compacto de CNN de bytes para clasificación, útil para estudiar el efecto de datos sintéticos frente a datos humanos en conjuntos de evaluación separados.
- Integración en flujos human-in-the-loop con registro de procedencia: el hash SHA-256 de los pesos R4 (`ee77ff85be1695ac0ea89c72a1a996822fa5e77c5721021166c93e0e41ac4e0e`) y el registro de despliegue permiten auditar qué versión exacta produjo cada predicción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones internas del autor, no a benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K no se reportan). Se presentan tal cual, con las salvedades indicadas en la model card.

| Conjunto de evaluación | Review189 histórico (aciertos) | R4 (aciertos) | Calificación del autor |
|---|---:|---:|---|
| Dev original | 25/28 | 26/28 | Usado para selección de época |
| Test histórico | 25/28 | 26/28 | Exposición previa en desarrollo |
| Diagnóstico humano dirigido adicional | 15/26 | 15/26 | Recall de discusión en R4 solo 1/10; promoción 0/1 |
| Diagnóstico sintético redactado por separado | 22/60 | 57/60 | Etiquetas generadas por IA, no ground truth humano representativo |

En el trabajo de investigación paralelo (no incorporado a estos pesos), la comparación de backends sobre captions dio para el backend léxico seleccionado una precisión de test del 97,54%, precision 98,94%, recall 95,17% y F1 97,02%, frente a 91,97%, 90,36%, 90,59% y 90,47% del backend semántico congelado. El autor subraya que estas puntuaciones de captions no miden la detección de sitios web y que el test léxico histórico ya había sido expuesto previamente.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo cabe en memoria de CPU (39.715 parámetros, repo de 0,0 GB).
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte PyTorch sirve, incluida una RTX 4090 o inferior.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, y también en CPU sin aceleración.
- Opciones de despliegue: inferencia local con PyTorch mediante `r4/inference.py` (paquete R4) o el loader del checkpoint histórico de la raíz. No es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo Transformers ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor reporta comprobaciones operativas de despliegue (health response HTTPS, hash de pesos, `hardening_version: 2026-11-29.4`) pero no cifras de latencia.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas con otros clasificadores byte-level en la información proporcionada. Los elementos de comparación internos son los backends evaluados en la investigación paralela del autor:

| Modelo / backend | Parámetros | Contexto | Test (captions) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| 3gp-review189 R4 (byte-CNN) | 39.715 | no disponible | no aplica a captions (evaluado en dev/test propios) | MIT | Hugging Face (repo) |
| Backend léxico TF-IDF + regresión logística | no aplica | no aplica | F1 97,02% | no disponible | interno, no distribuido |
| MiniLM multilingüe congelado + regresión logística | no disponible | no disponible | F1 90,47% | no disponible | interno, no distribuido |

Las cifras de los backends léxico y semántico corresponden a un experimento separado sobre captions y no deben interpretarse como rendimiento de R4.

## Limitaciones y advertencias

- La debilidad con datos humanos sigue sin resolverse: R4 no mejora el diagnóstico humano dirigido (15/26 en ambos) y su recall de discusión es de solo 1/10 y el de promoción de 0/1 en ese conjunto.
- La mejora en el diagnóstico sintético (57/60 frente a 22/60) se obtuvo con etiquetas generadas por IA y no establece precisión de despliegue general, calibración de confianza ni idoneidad para moderación automática.
- Toda predicción requiere revisión humana; el propio autor declara `readiness: false` y pendiente de evidencia de holdout humana independiente.
- Riesgo de sobreajuste a los datos sintéticos de entrenamiento, evidenciado por la divergencia entre el rendimiento sintético y el humano.
- `Other` es una clase de salida válida y no un veredicto de seguridad.
- Idiomas: solo indonesio declarado; el comportamiento en otros idiomas no está validado.
- Licencia MIT para modelo y código, pero los derechos sobre el dataset subyacente y los artículos son independientes y no están resueltos según el autor; esto puede afectar al uso comercial de los pesos derivados.
- No es un modelo Transformers ni está disponible en proveedores de inferencia alojados; requiere el script local y no debe mezclarse con los archivos del checkpoint histórico.
- Los archivos de la raíz y de `r4/` pertenecen a paquetes distintos y no son intercambiables.
- Paridad numérica: en 32 pruebas de desarrollo, las embeddings y la normalización FP64 pasaron tolerancia, pero la paridad nativa FP32 de probabilidad y pérdida falló la tolerancia original de 1e-5 (diferencias máximas de 0,000124812 y 0,0000494813); la paridad nativa global no debe reportarse como superada.
- No se distribuyen URLs crudas, datasets, artefactos de runtime privados ni anotaciones por registro; la reproducibilidad externa es limitada.
- El conjunto de pruebas automatizadas de navegador completo no se ha completado según el registro de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misuminitt/3gp-review189
- Paquete R4 en el repositorio: https://huggingface.co/misuminitt/3gp-review189/tree/main/r4
- Model card completa de R4: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/README.md
- Model card de R4 en indonesio: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/README.id.md
- Evaluación agregada de R4: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/evaluation.json
- Informe de progreso de investigación (30 nov 2026): https://github.com/misuminitt/3gp/blob/70a034ee2facad857064c27ff5e6fc1cd08b9d6d/docs/research-progress-2026-11-30.en.md
- Método de entrenamiento autosupervisado de URLs: https://github.com/misuminitt/3gp/blob/5ec993e2e800b358529bc81056b3afd4d2f9413b/docs/url-self-supervised-training.en.md
- Código fuente y guía de actualización: https://github.com/misuminitt/3gp/tree/main/demos/review189
- Registro de despliegue: https://github.com/misuminitt/3gp/blob/main/demos/review189/DEPLOYMENT.md
- Demo pública: https://3gp.misuminitt.site/
