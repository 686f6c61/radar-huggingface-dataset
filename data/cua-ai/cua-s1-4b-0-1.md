# cua-ai/cua-s1-4b-0.1

## Resumen

`cua-s1-4b-0.1` es un par de adaptadores LoRA de investigación para decisiones de tipo computer-use con opciones cerradas. Dado un estado de pantalla descrito en lenguaje natural y un conjunto enumerado de candidatos (elemento, acción), el modelo selecciona una de las opciones. Lo desarrolla el equipo de cua-ai dentro de la familia de investigación Cua-S1, y se entrena sobre el modelo base congelado Qwen/Qwen3.5-4B.

El modelo no es un asistente de propósito general ni un agente de GUI autónomo: es un clasificador de opciones cerradas. Recibe un prompt con plantilla de chat que describe la pantalla y lista hasta 26 candidatos etiquetados con letras, ejecuta un único forward pass y convierte los logits de las letras de opción en probabilidades mediante softmax. Existe en dos variantes entrenadas de forma independiente: una de texto, que describe la pantalla con un árbol de accesibilidad, y otra multimodal, que la describe con una captura de pantalla.

Es relevante ahora como pieza de investigación y como referencia de ablación frente a `cua-s1-4b-0.2`, un checkpoint entrenado por separado sobre la misma base que obtiene mejores resultados en las evaluaciones publicadas fuera de distribución y en entornos reales. El autor recomienda usar `0.2` para trabajo nuevo y reservar `0.1` para comparación y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B congelado |
| Parametros totales | 4B en el modelo base; adaptadores LoRA de rango 16 (tamaño del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización dependería del base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT; sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, guardado con PEFT 0.18.1, sobre el modelo base congelado Qwen/Qwen3.5-4B. El adaptador de texto aplica LoRA sobre las proyecciones de atención y MLP del modelo de lenguaje. El adaptador multimodal añade además las proyecciones del fusionador de visión (`linear_fc1`, `linear_fc2`). El repositorio contiene una copia raíz del adaptador de texto, idéntica byte a byte a la de `text/`.

Ambos adaptadores se entrenaron con supervisión fina (SFT) sobre el split `data/v1` de las familias de tareas GUI núcleo de `cua-bench-s1`: `form_filling`, `login_auth`, `consent_checkbox`, `multi_step_submit`, `pagination` y `search_filter`. El dataset se construye con el generador sintético de la propia suite y con conversores para AndroidControl (Apache-2.0) y GUI-360 (MIT). La receta aplica entropía cruzada con etiquetas suaves sobre los logits de las letras de opción, con masa objetivo uniforme entre todas las opciones correctas. No hubo etapa de aprendizaje por refuerzo. El adaptador multimodal solo vio datos sintéticos de las seis familias núcleo en la misma distribución, por lo que no generaliza a familias fuera de distribución como `chess` o `game_control`.

## Capacidades

- Selección de opciones cerradas de computer-use: elige entre un máximo de 26 candidatos (elemento, acción) etiquetados con letras, cada una un único token del tokenizer.
- Modo texto: interpreta descripciones de pantalla mediante árbol de accesibilidad.
- Modo multimodal: interpreta capturas de pantalla mediante el adaptador multimodal.
- Puntuación probabilística por opción: devuelve probabilidades softmax por candidato, útil para análisis de confianza y abstención.
- Soporte de familias de tareas concretas: rellenado de formularios, autenticación, casillas de consentimiento, envío multi-paso, paginación y búsqueda con filtros.
- No soporta tool calling ni function calling de propósito general.
- No soporta razonamiento multi-paso abierto ni agentes autónomos.
- No dispone de modo de razonamiento extendido ni capacidades de audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre decisiones de computer-use: usar el modelo como sujeto de estudio en entornos controlados, alimentándolo con estados de pantalla y conjuntos de acciones enumeradas para analizar cómo puntúa cada opción.
- Baseline y ablación frente a `cua-s1-4b-0.2`: comparar ambos checkpoints sobre `cua-bench-s1` para aislar el efecto de las diferencias de entrenamiento en las mismas familias de tareas.
- Estudio de modos de fallo y abstención: el modelo puede abstenerse o elegir mal en peticiones sintéticas, lo que lo hace útil para caracterizar límites de supervisión humana y criterios de rechazo.
- Evaluación de pipelines de selección cerrada: integrar el adaptador en un orquestador que enumere candidatos y use las probabilidades por letra como señal de confianza antes de ejecutar una acción.
- Reproducción de resultados publicados: el checkpoint permite reproducir las cifras del split multimodal en distribución y del split de texto entre datasets.
- Pruebas de infraestructura de inferencia con PEFT: al ser un adaptador pequeño (0,2 GB) sobre un base de 4B, sirve para validar despliegues con carga de adaptadores, cambios de modalidad y ejecución en `mps` o GPU.
- Docencia y demostraciones sobre agentes GUI: ejemplifica el patrón de decisión cerrada frente a la generación abierta, con un coste computacional de un solo forward pass.

## Benchmarks y rendimiento

Resultados medidos en `cua-bench-s1` según la model card:

| Evaluación | Resultado |
|---|---|
| Split de texto entre datasets (held-out), por familia | Exactitud a nivel de tarea de 0,167 a 0,571 |
| Split multimodal en distribución, seis familias núcleo | 1,000 |
| `chess` (subconjunto de 15 posiciones) | 0,000 |
| `game_control` | 0,000 |
| `safety_gate` zero-shot | 0,071 |
| `general_decision` externo zero-shot | 0,563 |

En pruebas locales de ejecución a través del selector jev-use (Apple M1 Ultra, `mps`, `float16`, 25-09-2026), el checkpoint falló en dos de tres peticiones sintéticas en ambas modalidades: se abstuvo en el fixture positivo versionado, donde la respuesta esperada era `submit-form`, y eligió el objetivo equivocado en una petición con 12 regiones y 8 candidatos. El modelo base sin adaptador superó el fixture positivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un base de 4B más adaptadores LoRA de 0,2 GB, la inferencia en `float16` requiere del orden de 8-10 GB de memoria, y en cuantización de 4 bits del orden de 3-4 GB, como estimación orientativa no publicada por el autor.
- GPU recomendadas: no disponible en la documentación; por tamaño, cualquier GPU con al menos 8 GB de VRAM en `float16` debería poder cargar el base y el adaptador.
- GPU de consumo: cabe en tarjetas consumer con 8 GB o más en `float16` y en tarjetas con 4-6 GB si se cuantiza el base.
- Opciones de despliegue: PEFT sobre transformers para cargar los adaptadores; el autor menciona ejecución en `mps` con `float16`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponible; el diseño implica un único forward pass por decisión, lo que reduce el coste frente a la generación abierta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cua-s1-4b-0.1` | 4B (base) + LoRA r16 | no disponible | 0,167-0,571 en texto entre datasets; 1,000 en multimodal en distribución; 0,000 en `chess` y `game_control` | Apache-2.0 | Hugging Face |
| `cua-s1-4b-0.2` | 4B (base) + LoRA | no disponible | Superior a `0.1` en evaluaciones held-out entre datasets y en entornos reales; inferior solo en el split multimodal en distribución | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base sin adaptador) | 4B | no disponible | Superó el fixture positivo en la prueba local; sin cifras publicadas en `cua-bench-s1` | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- No es un asistente de propósito general ni un agente de GUI autónomo; solo elige entre opciones que el llamador proporciona, con un máximo de 26.
- Un resultado en una familia de tareas no es evidencia de fiabilidad fuera de ella.
- El adaptador multimodal solo generaliza dentro de la distribución de las seis familias núcleo; falla en `chess` y `game_control` (0,000, sin superar la corrección por azar).
- La selección de una opción o una probabilidad alta no demuestra que la acción sea correcta, segura o que haya tenido éxito; tampoco valida que el conjunto de opciones sea seguro, completo o esté bien delimitado.
- Uso fuera de alcance declarado: operación abierta de ordenadores, cuentas de producción o datos sensibles sin supervisión, acciones con consecuencias financieras, legales, médicas, laborales o de seguridad, y elusión de controles de acceso, consentimiento o límites de servicio.
- Riesgo de abstención y de elección errónea documentado en pruebas locales (fallo en dos de tres peticiones sintéticas).
- Idioma limitado al inglés.
- El resultado `safety_gate` "finetuned" de `cua-bench-s1` proviene de un LoRA separado no publicado en este repositorio.
- Licencia Apache-2.0, que permite uso comercial, pero el autor restringe explícitamente los usos de alto impacto indicados.
- Sin datos publicados sobre sesgos, longitud de contexto o cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cua-ai/cua-s1-4b-0.1
- Checkpoint alternativo `cua-s1-4b-0.2`: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Suite de evaluación cua-bench-s1: https://github.com/trycua/cua/tree/main/libs/cua-bench-s1
- Receta de entrenamiento: https://github.com/trycua/cua/blob/main/libs/cua-s1/training/train_4b.py
- Implementación `FourBModel`: https://github.com/trycua/cua/blob/main/libs/cua-s1/python/src/cua_s1/four_b.py
- Origen de datos de cua-bench-s1: https://github.com/trycua/cua/tree/main/libs/cua-bench-s1#data-sources-and-provenance
- AndroidControl: https://github.com/google-research/google-research/tree/master/android_control
