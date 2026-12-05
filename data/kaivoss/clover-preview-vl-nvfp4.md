# kaivoss/Clover-Preview-VL-NVFP4

## Resumen

Clover-Preview-VL-NVFP4 es una cuantización NVFP4 del modelo multimodal Clover-Preview-VL, desarrollada por el usuario kaivoss. Se trata de un modelo de lenguaje con visión de arquitectura MoE (mixture of experts) y un esquema de decodificación basado en difusión, según declara el autor en las etiquetas del repositorio. La cuantización afecta exclusivamente a los expertos enrutados de las 40 capas MoE, que pasan a NVFP4 (pesos E2M1 de 4 bits con escalas E4M3 por bloque de 16 y escalas FP32 por tensor), mientras que atención, atención lineal, router, embeddings y torre de visión permanecen en bf16.

El resultado es un checkpoint de aproximadamente 23 GB de pesos frente a los 66 GB del modelo base, con 21.015.060.656 parámetros totales según los safetensors. El objetivo es permitir el despliegue del modelo en GPUs con menos VRAM sin renunciar a la arquitectura original, manteniendo el comportamiento del modelo base en la medida de lo posible.

Es relevante ahora porque demuestra una ruta práctica de cuantización FP4 para modelos MoE multimodales con soporte de kernels específicos (FlashInfer TRT-LLM FP4 en Blackwell, Marlin como fallback en Ampere y posteriores) y porque publica una evaluación comparativa entre bf16 y NVFP4 en dos GPUs distintas. El repositorio tiene 194 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con diffusion-language-model y vision (según etiquetas del autor); 40 capas MoE |
| Parametros totales | 21.015.060.656 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--context-length 16384` |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (E2M1 4 bits, escalas E4M3 por bloque de 16, escalas FP32 por tensor); resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `hf_quant_config.json` en layout ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Clover-Preview-VL combina un esquema MoE con un componente de difusión para el lenguaje y una torre de visión, según las etiquetas declaradas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica el número de parámetros activos por token ni la dimensión de los expertos.

La innovación principal de esta ficha es la cuantización: los expertos enrutados de las 40 capas MoE se cuantizan a NVFP4 mediante el empaquetador offline `quantize_nvfp4.py` del repositorio base, mientras que atención, atención lineal, router, embeddings y torre de visión se mantienen en bf16. El error de ida y vuelta de los expertos frente al original bf16 es de aproximadamente 9,5 % RMSE, valor que el autor califica de estándar para NVFP4. El despliegue requiere SGLang con soporte CLOVER y extensión de visión (fork `Akicou/sglang@clover-vl`), con decodificación especulativa mediante `--speculative-algorithm CLOVER` y parser de razonamiento `qwen3`.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento mediante parser `qwen3` en el servidor de ejemplo.
- Comprensión visual: la torre de visión se mantiene en bf16, por lo que conserva las capacidades multimodales del modelo base.
- Respuesta a preguntas sobre imágenes, gráficos y diagramas (evaluado en TextVQA, ChartQA, AI2D y MMBench).
- Detección de objetos y evaluación de alucinación visual (evaluado en POPE).
- Arquitectura MoE con enrutamiento por expertos, lo que permite activar solo un subconjunto de parámetros por token (el número exacto de parámetros activos no está disponible).
- Decodificación especulativa CLOVER integrada en SGLang para acelerar la inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual conversacional: el modelo puede mantener conversaciones multi-turno sobre imágenes gracias a la torre de visión en bf16 y a una ventana de contexto configurable de hasta 16.384 tokens en el ejemplo de despliegue, adecuada para diálogos con varias imágenes o documentos.
- Análisis de gráficos y documentos financieros: la evaluación en ChartQA (90,0 en NVFP4 frente a 100,0 en bf16) indica que puede extraer información de gráficos, aunque con una pérdida medible respecto al modelo completo; útil en pipelines de extracción semiautomática con revisión humana.
- Moderación y verificación de contenido visual: la métrica POPE (90,0 en NVFP4) mide la tendencia a alucinar objetos presentes o ausentes en imágenes, lo que permite usarlo como filtro en sistemas de catalogación de imágenes.
- Respuesta a preguntas sobre documentación técnica y diagramas: con AI2D en 83,3 en NVFP4, es adecuado para asistentes que interpretan esquemas, planos o diagramas de flujo en herramientas internas.
- Despliegue en infraestructura con VRAM limitada: al reducir los pesos de 66 GB a unos 23 GB, permite servir el modelo en GPUs como L40S (SM89) o H200 (SM90) con un solo dispositivo, algo inviable con el checkpoint bf16 en muchas configuraciones.
- Evaluación comparativa de cuantización: sirve como referencia para equipos que quieran medir el impacto de NVFP4 en sus propios dominios antes de adoptar la cuantización en producción, gracias a la tabla de benchmarks publicada por el autor.
- Prototipado de aplicaciones multimodales en Blackwell: con los kernels FlashInfer TRT-LLM FP4 en B200 (SM100) y el servidor SGLang, se puede montar un entorno de chat visual con aproximadamente 500 tok/s de decodificación a concurrencia 4.

## Benchmarks y rendimiento

Resultados medidos por el autor con 30 preguntas por tarea, decodificación greedy y los mismos ítems que la tabla del repositorio base:

| Benchmark | bf16 (base) | NVFP4 en H200 (SM90) | NVFP4 en L40S (SM89) |
|---|---|---|---|
| TextVQA | 81,1 | 81,1 | 81,1 |
| ChartQA | 100,0 | 90,0 | 90,0 |
| POPE | 93,3 | 90,0 | 90,0 |
| MMBench (en dev) | 80,0 | 76,7 | 83,3 |
| AI2D | 86,7 | 83,3 | 83,3 |
| Media | 88,2 | 84,2 | 85,5 |

El autor indica que ambas GPUs coinciden dentro del ruido, con una dispersión de error fp4 de 3 a 4 puntos entre tareas. En rendimiento, reporta 150 preguntas en 12 s en H200 (aproximadamente 500 tok/s de decodificación a concurrencia 4) y 24 s en L40S (aproximadamente 40-57 tok/s en flujo único).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23 GB de pesos en NVFP4; el ejemplo de servidor usa `--shm-size 32g` y `--max-running-requests 4`, por lo que se recomienda al menos 32 GB de VRAM para el escenario probado.
- GPUs verificadas: H200 (SM90) y L40S (SM89).
- GPUs soportadas por la allowlist de kernels del fork de SGLang: SM80, SM86, SM89, SM90, SM100 y SM120.
- Blackwell (B200, SM100): ejecuta los expertos con kernels FlashInfer TRT-LLM FP4.
- GPUs no Blackwell: requieren `--moe-runner-backend marlin` para usar el fallback Marlin FP4, disponible en Ampere o posterior.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; la allowlist incluye SM86 (RTX 30xx) y SM89 (RTX 40xx), pero no se publican medidas de VRAM ni latencia en esas tarjetas.
- Opciones de despliegue: SGLang con soporte CLOVER y extensión de visión (fork `Akicou/sglang@clover-vl`), sobre la imagen `lmsysorg/sglang:v0.5.23`. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 150 preguntas en 12 s en H200 y 24 s en L40S; aproximadamente 500 tok/s de decodificación a concurrencia 4 en H200 y 40-57 tok/s en flujo único en L40S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-Preview-VL-NVFP4 | 21,0 B totales | no disponible (ejemplo con 16.384) | NVFP4 en expertos | apache-2.0 | Hugging Face, requiere SGLang fork |
| Clover-Preview-VL (base) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la única comparación publicada es la del propio autor entre el checkpoint bf16 y sus dos ejecuciones NVFP4.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: ChartQA baja de 100,0 a 90,0 y POPE de 93,3 a 90,0, con una media que cae de 88,2 a 84,2 en H200 y 85,5 en L40S.
- El error de ida y vuelta de los expertos frente al bf16 es de aproximadamente 9,5 % RMSE, lo que puede afectar a tareas sensibles a la precisión numérica.
- El despliegue no es estándar: requiere un fork específico de SGLang (`Akicou/sglang@clover-vl`) y, en GPUs no Blackwell, el backend Marlin; esto añade riesgo de mantenimiento y de compatibilidad con versiones futuras.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni evaluación de seguridad.
- No se especifican los idiomas soportados ni el rendimiento en idiomas distintos del inglés; los benchmarks publicados son en inglés.
- No se detalla el número de parámetros activos ni la arquitectura interna exacta, lo que limita el análisis de eficiencia del esquema MoE.
- Riesgo de alucinación: la métrica POPE sugiere cierta tendencia a errores en la identificación de objetos en imágenes, y no se han publicado evaluaciones de alucinación en texto libre.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base y los kernels del fork de SGLang deben verificarse por separado antes de un despliegue en producción.
- El repositorio tiene muy poca tracción (194 descargas, 1 like) y fue creado en noviembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaivoss/Clover-Preview-VL-NVFP4
- Modelo base: https://huggingface.co/kaivoss/Clover-Preview-VL
- Fork de SGLang con soporte CLOVER y visión: https://github.com/Akicou/sglang/tree/clover-vl
- Imagen de contenedor SGLang: `lmsysorg/sglang:v0.5.23`
- Script de cuantización: `quantize_nvfp4.py` en el repositorio del modelo base
- Paper, blog o demo adicionales: no disponible
