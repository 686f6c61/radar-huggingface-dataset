# humanwhoexplores/mini-ijepa-cifar10

## Resumen

mini-ijepa-cifar10 es un codificador visual (vision encoder) basado en I-JEPA (Image Joint-Embedding Predictive Architecture), una arquitectura de aprendizaje auto-supervisado propuesta por Meta que predice representaciones de parches enmascarados en el espacio latente en lugar de reconstruir píxeles. Lo desarrolla el usuario humanwhoexplores como parte del proyecto jepa-from-zero y se entrena desde cero sobre CIFAR-10 sin utilizar etiquetas.

El modelo es un ViT pequeño (192 dimensiones, 6 capas, 3 cabezas, sin token [CLS]) que procesa imágenes RGB de 32x32 con parches de 4x4. Con 2.678.976 parámetros, su interés es didáctico y de investigación: demuestra que el paradigma JEPA puede aplicarse a resolución baja y datasets pequeños, y sirve como punto de partida reproducible para experimentar con aprendizaje auto-supervisado.

Su relevancia radica en la reproducibilidad y el coste mínimo: se entrena en 100 épocas sobre CIFAR-10, se distribuye en safetensors con licencia MIT y alcanza un 64,5 % de precisión en un linear probe frente al 37,6 % de una inicialización aleatoria, lo que confirma que el preentrenamiento aporta representaciones útiles para clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (vision transformer) para I-JEPA, sin token [CLS] |
| Parametros totales | 2.678.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 32x32 RGB, parches 4x4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue el esquema I-JEPA: un codificador ViT con dimensión de embedding 192, 6 capas y 3 cabezas de atención, sin token [CLS]. La entrada son imágenes RGB de 32x32 normalizadas con la media y desviación estándar de CIFAR-10, tokenizadas en parches de 4x4. Los pesos distribuidos corresponden al codificador objetivo (EMA target encoder), no al codificador de contexto original.

El entrenamiento es auto-supervisado y se realizó desde cero sobre CIFAR-10 sin etiquetas durante 100 épocas, usando el mecanismo de predicción en espacio latente característico de I-JEPA (enmascarado de bloques de parches y predicción de sus representaciones objetivo). No se indica en la información disponible si hubo ajuste fino posterior con datos etiquetados ni detalles sobre el optimizador, la tasa de aprendizaje o la composición exacta de las máscaras.

## Capacidades

- Extracción de características visuales: produce representaciones por parche de dimensión 192 y un vector de imagen de 192 dimensiones tras un pooling medio.
- Aprendizaje auto-supervisado: el preentrenamiento no requiere etiquetas, lo que facilita su uso en datasets sin anotar.
- Clasificación por linear probe: las características congeladas permiten entrenar un clasificador lineal ligero (64,5 % de precisión en test de CIFAR-10).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes de bajo coste: congelar el codificador y entrenar un clasificador lineal sobre las características de 192 dimensiones para tareas de 10 clases como CIFAR-10, con un coste de entrenamiento mínimo.
- Investigación en aprendizaje auto-supervisado: servir como referencia reproducible para comparar variantes de I-JEPA (número de capas, tamaño de parche, estrategias de enmascarado) en un entorno de cómputo reducido.
- Docencia y formación: ilustrar el funcionamiento de JEPA y del enmascarado en espacio latente con un modelo que se entrena en minutos en una GPU de consumo.
- Prototipado de búsqueda por similitud visual: usar el vector de imagen de 192 dimensiones como embedding para recuperación de imágenes cercanas mediante distancia coseno o euclídea.
- Extracción de características para modelos downstream: alimentar clasificadores, detectores o modelos de segmentación con las representaciones por parche (B, num_patches, 192).
- Validación de pipelines de entrenamiento: comprobar la corrección de implementaciones propias de I-JEPA comparando el linear probe obtenido con el 64,5 % de referencia.
- Experimentos de ablación sobre datos: evaluar cómo cambia la calidad de las representaciones al reducir el número de épocas o el tamaño del dataset.

## Benchmarks y rendimiento

| Linear probe, CIFAR-10 test | Random init | I-JEPA |
|---|---|---|
| Accuracy | 37,6 % | 64,5 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un codificador visual y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 2,68 millones de parámetros en fp32 los pesos ocupan unos 10,7 MB; los activaciones para lotes pequeños de imágenes de 32x32 son mínimas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problemas.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo (la model card proporciona el cargador `jepa.hub.load_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por lote en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-ijepa-cifar10 | 2,68 M | Imagen 32x32, parches 4x4 | 64,5 % linear probe CIFAR-10 | MIT | Hugging Face |
| ViT-Tiny (timm, supervisado) | ~5,7 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 | timm / Hugging Face |
| DINO ViT-S/16 | ~21 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (codificadores visuales auto-supervisados) no está disponible con datos de rendimiento en la información proporcionada; las filas de ViT-Tiny y DINO se incluyen solo como referencia de tamaño y licencia, sin cifras comparables verificadas.

## Limitaciones y advertencias

- Resolución muy baja: solo acepta imágenes de 32x32 con parches de 4x4; no es adecuado para imágenes de mayor resolución sin rediseño.
- Rendimiento limitado: 64,5 % de precisión en CIFAR-10 con linear probe es bajo frente a modelos supervisados modernos; el modelo no está pensado para producción.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento solo con CIFAR-10 limita la diversidad de clases y dominios cubiertos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las representaciones pueden ser poco fiables fuera de la distribución de CIFAR-10.
- Limitaciones de idioma: no aplica; es un modelo exclusivamente visual.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- Caveats para producción: los pesos corresponden al EMA target encoder, no al codificador de contexto; el uso previsto es extracción de características congeladas, no clasificación directa sin entrenar una cabeza.
- Sin datos de cuantización ni de despliegue optimizado; no se ha validado en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/humanwhoexplores/mini-ijepa-cifar10
- Repositorio de código: https://github.com/humanwhoexplores/jepa-from-zero
- Instalación del paquete: `pip install "jepa[hub] @ git+https://github.com/humanwhoexplores/jepa-from-zero"`
- Paper original de I-JEPA: no disponible en la información proporcionada.
