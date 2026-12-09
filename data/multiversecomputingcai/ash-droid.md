# MultiverseComputingCAI/Ash-DROID

## Resumen

Ash-DROID es un modelo de visión-lenguaje-acción (VLA, vision-language-action) desarrollado por Multiverse Computing (organización MultiverseComputingCAI) para robótica. Se trata de una versión comprimida del modelo DROID mediante la técnica CompactifAI, propietaria de Multiverse Computing, que combina cuantización y compresión tensorial para reducir el coste de inferencia manteniendo las capacidades del modelo original. El resultado es un modelo de aproximadamente 1.500 millones de parámetros empaquetado en safetensors, con un repositorio de 3,0 GB.

El modelo está diseñado para traducir instrucciones en lenguaje natural e imágenes de entrada en acciones motoras para robots, integrándose en pipelines de control robótico a través del pipeline `robotics` de Hugging Face. Al estar comprimido, apunta a despliegues en hardware con recursos limitados, un escenario habitual en robótica de borde (edge), donde las GPU de a bordo no pueden ejecutar modelos VLA de gran tamaño.

La relevancia actual del modelo radica en la tendencia hacia VLA compactos y eficientes que puedan ejecutarse en tiempo real sobre plataformas robóticas reales, no solo en laboratorio. El acceso es restringido (gated): es necesario aceptar los términos de la licencia `ash-droid-license-terms` en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); arquitectura base no detallada en la información disponible |
| Parámetros totales | 1.506.968.288 (≈1,5 mil millones) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Modelo ya comprimido mediante CompactifAI; tipos de cuantización adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | ash-droid-license-terms (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que Ash-DROID es un modelo vision-language-action, es decir, un modelo que combina un codificador visual, un modelo de lenguaje y una cabeza de acción para generar comandos motores a partir de observaciones visuales e instrucciones textuales. El modelo deriva de DROID y ha sido comprimido con CompactifAI, la técnica de Multiverse Computing que aplica compresión tensorial (descomposiciones tipo tensor network) junto con cuantización para reducir el número de parámetros efectivos y el coste computacional. El repositorio incluye la etiqueta `compressed` y `compactifai`, lo que confirma este proceso.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El repositorio referencia el dataset `owhan/PolaRiS-datasets` y varios artículos en arXiv (2403.12945, 2504.16054, 2602.11337, 2604.09860, 2510.03827, 2306.03310), que probablemente documentan la técnica de compresión y el modelo base, pero sus contenidos no se detallan en la información proporcionada.

## Capacidades

- Generación de acciones robóticas a partir de instrucciones en lenguaje natural e imágenes (visión-lenguaje-acción).
- Comprensión visual de escenas para guiar la manipulación y el control del robot.
- Ejecución de tareas guiadas por lenguaje en entornos robóticos.
- Modelo comprimido orientado a inferencia eficiente en hardware limitado.
- Soporte multilingüe limitado al inglés.
- No se ha confirmado soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se ha confirmado modo de razonamiento explícito (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Manipulación robótica guiada por lenguaje: el modelo recibe una instrucción textual ("coge la taza roja") y una imagen de la escena, y genera la acción motora correspondiente; su tamaño compacto permite ejecutarlo en el controlador del robot.
- Robótica de borde en drones o robots móviles: al estar comprimido a ~1,5 mil millones de parámetros, puede desplegarse en GPUs embebidas (por ejemplo, Jetson) donde un VLA completo no cabría.
- Automatización de tareas de pick-and-place en almacenes: integrado en un pipeline de control, traduce órdenes de un operador humano en secuencias de agarre y colocación.
- Investigación en VLA eficientes: sirve como referencia para estudiar el impacto de la compresión CompactifAI en la calidad de las políticas robóticas frente al modelo DROID original.
- Prototipado rápido de interfaces humano-robot: permite a desarrolladores probar instrucciones en lenguaje natural sobre un brazo robótico sin infraestructura de GPU de datacenter.
- Evaluación comparativa de compresión: útil para medir la degradación de rendimiento entre un VLA completo y su versión comprimida en tareas de manipulación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,5 mil millones de parámetros en safetensors, los pesos en precisión completa (fp32) ocuparían unos 6 GB; en fp16/bf16, unos 3 GB. La cuantización a 8 bits reduciría la huella a ~1,5 GB y a 4 bits a ~0,8 GB, aunque los formatos de cuantización adicionales no están confirmados.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o RTX 4090, así como en GPUs embebidas tipo Jetson Orin para robótica.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del modelo.
- Opciones de despliegue: no se detallan en la información disponible; al usar safetensors, sería compatible con frameworks de inferencia estándar, pero no se confirma soporte de vLLL, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ash-DROID | ~1,5 mil millones | No disponible | ash-droid-license-terms (gated) | Hugging Face, acceso restringido |
| DROID (modelo base) | No disponible en la información | No disponible | No disponible | No disponible |
| Alternativas VLA de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar los términos de la licencia `ash-droid-license-terms` en Hugging Face; las condiciones de uso comercial deben revisarse antes de cualquier despliegue en producción.
- Idioma: el modelo solo declara soporte de inglés, lo que limita su uso con instrucciones en castellano u otros idiomas.
- Al ser un modelo comprimido, puede presentar degradación de rendimiento frente al DROID original en tareas complejas; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación y de acciones incorrectas en entornos físicos: como todo VLA, puede generar comandos motores inseguros ante escenas no vistas durante el entrenamiento.
- No se documentan sesgos conocidos ni limitaciones de contexto en la información disponible.
- Uso en robótica real requiere validación de seguridad y supervisión humana; no debe desplegarse en entornos físicos sin pruebas controladas.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles restricciones adicionales de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/MultiverseComputingCAI/Ash-DROID
- Dataset referenciado: https://huggingface.co/datasets/owhan/PolaRiS-datasets
- arXiv 2403.12945: https://arxiv.org/abs/2403.12945
- arXiv 2504.16054: https://arxiv.org/abs/2504.16054
- arXiv 2602.11337: https://arxiv.org/abs/2602.11337
- arXiv 2604.09860: https://arxiv.org/abs/2604.09860
- arXiv 2510.03827: https://arxiv.org/abs/2510.03827
- arXiv 2306.03310: https://arxiv.org/abs/2306.03310
