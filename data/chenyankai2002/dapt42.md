# ChenYanKai2002/DAPT42

## Resumen

DAPT42 es un checkpoint de investigación derivado de Qwen3.8-27B, publicado por ChenYanKai2002 en Hugging Face. Se trata de un ajuste mediante *continual pretraining* (DAPT, *domain-adaptive pretraining*) en el que los pesos de lenguaje del modelo base se han modificado con un corpus especializado en ciencia de materiales y semiconductores: películas finas (*thin films*), deposición, interfaces y dispositivos semiconductores.

El checkpoint corresponde a dos pasadas sobre la cuarta revisión del corpus, y termina en el paso 1.444, antes de la fase de ajuste supervisado (SFT) del proyecto. Es, por tanto, un modelo intermedio de investigación, no un modelo afinado para instrucciones ni listo para producción. Su pipeline declarado es image-text-to-text, heredado de la arquitectura multimodal del modelo base.

Su relevancia es acotada pero interesante para investigadores en IA aplicada a materiales y semiconductores: demuestra el uso de DAPT sobre un modelo de 27.781.427.952 parámetros con licencia Apache 2.0, aunque no incluye evaluación publicada de benchmarks ni datos de rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5` de transformers); tipo transformer multimodal image-text-to-text, no disponible más detalle |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia reportada en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers, repo de 55,6 GB) |

## Arquitectura y entrenamiento

DAPT42 parte de Qwen3.8-27B, sobre el que se aplicó *continual pretraining* de dominio. Según la model card, únicamente los pesos de lenguaje fueron modificados; el entrenamiento consistió en dos pasadas sobre la cuarta revisión de un corpus que cubre películas finas, deposición, interfaces y dispositivos semiconductores, hasta completar el paso 1.444. La model card no detalla el número de tokens del corpus, su composición exacta ni si se aplicaron fases de RLHF o DPO; tampoco describe innovaciones técnicas específicas más allá del propio DAPT.

El uso reportado se realizó en BF16 sobre una única GPU H100 de 80 GB, con el tokenizador y la plantilla de chat incluidos en el repositorio, un esfuerzo de razonamiento «medio» (*medium reasoning effort*), temperatura 1,0, top-p 0,95 y top-k 20. El modelo base es multimodal (pipeline image-text-to-text), por lo que la arquitectura conserva la cabecera de imagen del upstream, aunque la model card no describe el entrenamiento de esa parte.

## Capacidades

- Generación de texto en el dominio de ciencia de materiales y semiconductores (películas finas, deposición, interfaces, dispositivos).
- Inferencia multimodal image-text-to-text heredada del modelo base Qwen3.8-27B (sin detalle sobre el rendimiento tras el DAPT).
- Modo de razonamiento configurable (la model card indica «medium reasoning effort» como ajuste empleado).
- Plantilla de chat incluida en el repositorio, apta para uso conversacional con `transformers`.
- Capacidades de código, matemáticas, tool calling o agentes: no documentadas específicamente para este checkpoint; se heredan, si acaso, del modelo base, sin evaluación publicada.
- Capacidades multilingües: no documentadas (idiomas no disponibles en metadatos).

## Casos de uso

- Asistencia en literatura técnica de semiconductores: el modelo ha visto dos pasadas sobre un corpus de ciencias de materiales, por lo que puede usarse para resumir, reformular o explicar conceptos de deposición, interfaces y dispositivos dentro de un flujo de revisión interna.
- Prototipado de preguntas y respuestas sobre procesos de películas finas: útil para explorar cómo un modelo de 27,8B responde tras DAPT, siempre con verificación humana de cifras y unidades.
- Generación de borradores de hipótesis experimentales: el modelo puede proponer combinaciones de materiales o condiciones de deposición como punto de partida para que un especialista las revise, no como recomendación final.
- Fine-tuning posterior (SFT/RLHF): el checkpoint está explícitamente pensado como *stage* intermedio antes de la fase supervisada del proyecto, por lo que es el punto de partida natural para instrucción downstream en el dominio.
- Investigación en DAPT: sirve como caso reproducible de *continual pretraining* de un modelo Qwen3.8-27B sobre un corpus científico, para estudiar degradación de capacidades generales frente a ganancia de dominio.
- Evaluación de pipelines multimodales en textos con figuras técnicas: al conservar la cabecera image-text-to-text del base, permite probar extracción de información de diagramas o tablas de proceso acompañados de texto.
- Integración en asistentes internos de I+D: con despliegue en H100 y BF16, puede servirse como endpoint conversacional para equipos de materiales, con validación obligatoria de conclusiones cuantitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 55,6 GB de pesos (27.781.427.952 parámetros × 2 bytes) más caché KV y activaciones; se ha ejecutado en una H100 de 80 GB según la model card.
- En FP8/INT8 la huella de pesos bajaría a ~28 GB; en cuantización de 4 bits, ~14-16 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: H100 80 GB (configuración validada por el autor); A100 80 GB como alternativa razonable por tamaño; GPU consumer de 24 GB solo viables con cuantización agresiva (no verificada para este checkpoint).
- Despliegue: biblioteca `transformers` (formato safetensors) y endpoint compatible según las etiquetas del Hub; `llama.cpp`/GGUF, Ollama, vLLM o TGI no están documentados como soportados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DAPT42 | 27,78B | no disponible | Apache 2.0 | Checkpoint DAPT multimodal sobre Qwen3.8-27B, especializado en materiales y semiconductores |
| Qwen3.8-27B (base) | no disponible | no disponible | no disponible en esta ficha | Modelo base declarado; capacidades generales sin el ajuste de dominio |
| Otros modelos de 27B en el Hub | no disponible | no disponible | no disponible | No se han facilitado comparables en la información disponible |

## Limitaciones y advertencias

- El propio autor advierte de errores en asunciones físicas, unidades, cálculos y recomendaciones experimentales; las conclusiones cuantitativas deben contrastarse con evidencia e cálculos independientes.
- No se incluyen herramientas científicas externas, datasets experimentales ni artículos fuente en el repositorio.
- Es un checkpoint intermedio (paso 1.444) previo al ajuste supervisado: no está optimizado para instrucciones ni para uso en producción sin SFT adicional.
- Las capacidades generales y multimodales pueden haber experimentado *catastrophic forgetting* tras el DAPT; no se publica evaluación que lo mida.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar calidad multilingüe o usar ventanas largas sin probarlas.
- Licencia Apache 2.0, permisiva para uso comercial, pero se trata de un checkpoint modificado de forma independiente por su autor y sin garantías.
- Sesgos conocidos: no documentados; al ser un modelo de dominio científico, cabe esperar sesgo hacia literatura y terminología en inglés y de materiales/semiconductores.
- Riesgo de alucinación en cifras, propiedades de materiales y citas: alto, por la naturaleza del entrenamiento de dominio sin verificación factual.

## Enlaces

- [Hugging Face: ChenYanKai2002/DAPT42](https://huggingface.co/ChenYanKai2002/DAPT42)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- Paper, blog y demo: no disponibles en la información proporcionada.
