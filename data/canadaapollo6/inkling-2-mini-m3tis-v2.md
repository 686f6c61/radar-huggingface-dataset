# CanadaApollo6/Inkling-2-Mini-M3TiS-v2

## Resumen

Inkling-2-Mini-M3TiS-v2 es un empaquetado de pesos cuantizados del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab, preparado por el usuario CanadaApollo6 para su uso con el motor de inferencia M3TiS. Se trata de un modelo de mezcla de expertos (MoE) con un núcleo recurrente que ejecuta tres pasadas por las capas intermedias, y que procesa entradas de imagen y texto para producir respuestas conversacionales. El checkpoint base emplea una combinación de pesos NVFP4 y MXFP8 publicada por el propio laboratorio.

La relevancia de este repositorio es fundamentalmente práctica: adapta un modelo multimodal de aproximadamente 26.400 millones de parámetros totales para que pueda ejecutarse en una única GPU de consumo, concretamente una NVIDIA RTX 3090 con 24 GiB de VRAM, apoyándose en RAM del sistema cuando el espacio de VRAM es insuficiente. El bundle ocupa unos 19 GiB en disco y se distribuye bajo licencia Apache 2.0.

El modelo base incorpora además un cabezal de predicción multitoken (MTP) que actúa como drafter nativo para decodificación especulativa, y el catálogo M3TiS lo empareja con un adaptador LoRA (Pi) y un drafter adicional (DFlash2). El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicación muy reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con núcleo recurrente (tres pasadas por capas intermedias) |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos en capas 0-19) y MXFP8 (expertos en capas 20-23); cuantización de 8 bits vía modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único shard `model-00001-of-00001.safetensors` más `mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con un componente recurrente: el núcleo del modelo realiza tres pasadas a través de las capas intermedias, lo que incrementa la profundidad efectiva de cómputo sin aumentar proporcionalmente el número de parámetros. El modelo es multimodal, con pesos de visión y de lenguaje integrados en el mismo shard principal. La cuantización es mixta por capas: los expertos de las capas 0 a 19 almacenan pesos en NVFP4 (formato de 4 bits con escala de bloque de NVIDIA), mientras que los de las capas 20 a 23 usan MXFP8 (formato de 8 bits con escala de bloque compartida). Los pesos cuantizados fueron publicados por Thinking Machines Lab junto con el checkpoint base, no generados por el autor del empaquetado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base incluye un cabezal MTP (multitoken prediction) que se distribuye como archivo separado y que M3TiS puede usar como drafter nativo DSpark para decodificación especulativa, una técnica que acelera la generación al proponer varios tokens por paso y verificarlos en paralelo.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): el modelo acepta imágenes como entrada junto con instrucciones textuales.
- Decodificación especulativa mediante el drafter nativo DSpark incluido en `mtp.safetensors`.
- Compatibilidad con adaptadores LoRA externos: el catálogo M3TiS referencia el adaptador Pi (`harness-hub/Inkling-2-Mini-pi-adapted`) y el drafter adicional `incoai/Inkling-2-Mini-DFlash2`.
- Capacidades de razonamiento y código: no confirmadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal en una estación de trabajo con una sola RTX 3090: el bundle está dimensionado para 24 GiB de VRAM con 64 GiB de RAM de sistema, lo que permite ejecutar inferencia de imagen y texto sin infraestructura de centro de datos.
- Prototipado de asistentes visuales: al aceptar pares imagen-texto, puede emplearse para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados en entornos de desarrollo.
- Evaluación de cuantización mixta NVFP4/MXFP8: el repositorio sirve como banco de pruebas para medir la degradación de calidad al comparar los expertos en 4 bits de las capas iniciales con los de 8 bits de las capas finales.
- Investigación sobre decodificación especulativa: la inclusión del drafter MTP permite experimentar con aceleración de generación y medir la tasa de aceptación de tokens en hardware de consumo.
- Ajuste fino con LoRA sobre un modelo multimodal: la integración con el adaptador Pi en el catálogo M3TiS facilita experimentos de personalización sin reentrenar el modelo completo.
- Servicio de API local para herramientas de desarrollo: el motor `metis` expone un servidor HTTP en `127.0.0.1:8080`, lo que permite integrar el modelo en scripts, editores o pipelines internos sin depender de servicios en la nube.
- Docencia y experimentación académica: al ser Apache 2.0 y ejecutable en hardware asequible, es adecuado para cursos sobre modelos multimodales y técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB (RTX 3090 de referencia); el cargador puede colocar pesos de expertos en RAM del host fijada (pinned) cuando la VRAM es insuficiente, por lo que el requisito real depende de la longitud de contexto y de la carga concurrente.
- RAM de sistema: 64 GiB en la estación de referencia.
- Almacenamiento: 19 GiB en NVMe para el bundle, más espacio adicional para drafter, adaptador y cachés locales.
- GPU recomendadas: NVIDIA RTX 3090 (objetivo declarado). No se especifican otras GPU compatibles; el soporte de NVFP4 está ligado a arquitecturas NVIDIA recientes.
- Cabe en GPU de consumo: sí, en RTX 3090 según el autor; no se confirma compatibilidad con GPU de menor VRAM.
- Sistema operativo: Linux.
- Opciones de despliegue: motor M3TiS (`metis pull` / `metis run`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de contexto estructural:

| Modelo | Parametros totales | Contexto | Licencia | Despliegue en consumer GPU |
|---|---|---|---|---|
| Inkling-2-Mini-M3TiS-v2 | ~26,4 mil millones | no disponible | Apache 2.0 | Sí (RTX 3090, 24 GiB) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia pública de calidad de inferencia.
- Dependencia de un motor específico: el bundle está diseñado para M3TiS y no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, TGI), lo que limita la portabilidad.
- La cuantización mixta NVFP4/MXFP8 puede introducir degradación de calidad respecto al checkpoint en precisión completa; no se aportan métricas de esa pérdida.
- El requisito de 24 GiB de VRAM más el desbordamiento a RAM del host implica que contextos largos o cargas concurrentes pueden degradar gravemente la latencia.
- No se especifican los idiomas soportados ni el rendimiento multilingüe; el uso en castellano no está garantizado.
- Riesgo de alucinación y sesgos: no documentados por el autor; deben asumirse los habituales en modelos de lenguaje sin evaluación publicada.
- Aunque la licencia es Apache 2.0, el modelo base está sujeto a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El repositorio tiene fecha de creación de diciembre de 2026, posterior a la mayoría de referencias del ecosistema; conviene verificar la vigencia del motor M3TiS y de los artefactos enlazados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CanadaApollo6/Inkling-2-Mini-M3TiS-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Drafter adicional DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Adaptador LoRA Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia: https://huggingface.co/CanadaApollo6/Inkling-2-Mini-M3TiS-v2/blob/main/LICENSE
