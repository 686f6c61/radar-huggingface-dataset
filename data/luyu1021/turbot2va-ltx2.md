# luyu1021/turbot2va-ltx2

## Resumen

TurboT2VA-LTX2 es un paquete de investigación publicado en Hugging Face por el usuario luyu1021 que contiene quince snapshots de entrenamiento del modelo de generación de vídeo con audio LTX-2 (19B) de Lightricks, junto con una referencia de inferencia del generador y el código de entrenamiento. No es un modelo nuevo ni un adaptador LoRA: es una colección de artefactos DCP (checkpoints distribuidos) procedentes de experimentos de destilación con métodos DCM, SCM, RCM y DMD sobre el modelo base Lightricks/LTX-2. El objetivo es documentar y reproducir trayectorias de destilación para generación conjunta de audio y vídeo.

El repositorio es fundamentalmente un archivo de investigación: ocupa 1,36 TB, de los cuales unos 1,32 TB corresponden a los checkpoints DCP y unos 37,75 GB a la referencia del generador. Incluye recetas anotadas en chino y código de entrenamiento en el directorio `code/`. La licencia es la ltx-2-community, heredada del modelo base, y los idiomas declarados son inglés y chino.

Su relevancia es acotada: no se ha publicado una evaluación formal a gran escala ni comparativas de calidad subjetiva para esta release, y el propio autor advierte que algunos snapshots son trayectorias de fallo o de control. Sirve como material de referencia para investigadores que trabajen en destilación de modelos de vídeo-audio, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Lightricks/LTX-2, modelo de generación de vídeo con audio) |
| Parametros totales | 19B (según la model card: "LTX-2 dev 19B") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 en la referencia del generador) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | ltx-2-community (licencia "other" en Hugging Face) |
| Formato de pesos | DCP (`.distcp` + `sharded/.metadata` + `metadata.pth`) para checkpoints; `.pth` BF16 para la referencia del generador |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-2 de Lightricks, un modelo de generación de vídeo con audio de 19B de parámetros. Esta release no describe la arquitectura interna más allá de su procedencia y del pipeline de destilación aplicado. Los snapshots publicados corresponden a experimentos de destilación con cuatro familias de métodos: DCM (con variantes de beta1=0 y beta1=0.9), SCM (incluyendo continuaciones sobre prefijos comunes), RCM (variantes directas y sobre prefijos SCM) y DMD-only. Algunos checkpoints incluyen tanto generador como crítico para la combinación conjunta RCM/DMD.

El entrenamiento se realizó en configuraciones de 8 GPUs, y cuatro de los artefactos publicados incluyen estado completo de optimizador y RNG para reanudación con el mismo world size. El resto solo contiene capas de modelo. La referencia de inferencia del generador contiene 3510 tensores BF16 y está etiquetada como stage3/3500, aunque el autor aclara que no se ha demostrado equivalencia tensor a tensor con el checkpoint local exp5. No se han publicado detalles sobre el volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación conjunta de vídeo y audio: el modelo base LTX-2 produce vídeo con pista de audio asociada.
- Destilación para reducción de pasos: los snapshots DCM, SCM, RCM y DMD están orientados a destilar el modelo base en generadores más rápidos.
- Reanudación de entrenamiento: cuatro artefactos incluyen estado de optimizador y RNG para continuar el entrenamiento con 8 ranks.
- Evaluación de trayectorias: los checkpoints permiten comparar puntos de control intermedios y de control (incluidas trayectorias de fallo).
- Soporte multilingüe limitado a inglés y chino en la documentación y recetas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni modo de pensamiento.

## Casos de uso

- Investigación en destilación de modelos de vídeo-audio: los quince snapshots permiten reproducir y comparar las trayectorias DCM, SCM, RCM y DMD sobre LTX-2, con puntos de control intermedios y de fallo claramente etiquetados.
- Reanudación de entrenamiento distribuido: los cuatro artefactos con estado de optimizador y RNG permiten retomar el entrenamiento en configuraciones de 8 GPUs con el mismo world size y layout de parámetros.
- Análisis de métodos de destilación: la comparación entre variantes beta1=0 y beta1=0.9 de DCM y SCM facilita estudiar el efecto del parámetro beta en la convergencia.
- Generación de referencia para validación: la referencia del generador (`inference/published_turbot2av_main/model.pth`) sirve para ejecutar inferencia con el runner incluido en `code/` y comparar con los checkpoints DCP.
- Estudio de estabilidad de entrenamiento: los snapshots marcados como "failure/control trajectory" permiten analizar modos de fallo en destilación de modelos generativos.
- Reproducción de recetas: las diez recetas anotadas en chino del directorio `code/` permiten replicar configuraciones de entrenamiento en entornos con PyTorch 2.7.0+cu128.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente sondas de entrenamiento (8 prompts x 1 semilla) y un protocolo de diversidad de 200 prompts x 8 semillas, con medidas de similitud audiovisual Javis/AVH, pero no presenta cifras concretas ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la referencia del generador ocupa 37,75 GB en BF16, por lo que se requiere al menos una GPU con más de 40 GB para cargarla sin cuantización.
- GPU recomendadas: para el tamaño de 19B en BF16 se necesitan A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: el repositorio indica el uso del entorno fijado PyTorch 2.7.0+cu128 y el runner incluido en `code/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TurboT2VA-LTX2 | 19B | No disponible | ltx-2-community | Hugging Face (1,36 TB) |
| Lightricks/LTX-2 (base) | 19B | No disponible | ltx-2-community | Hugging Face |
| Otros modelos de vídeo-audio | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre TurboT2VA-LTX2 y otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un paquete de snapshots de investigación, y el propio autor advierte que algunos son trayectorias de fallo o de control.
- El checkpoint más reciente no implica mejor calidad; los snapshots de exp6 muestran puntuaciones AV más bajas en etapas posteriores.
- No se ha ejecutado una evaluación a gran escala ni evaluación humana para esta release.
- Las medidas Javis/AVH son de similitud audiovisual, no de calidad subjetiva completa.
- El protocolo de prompts raw200 local tiene 16 solapamientos textuales exactos con el mapeo de entrenamiento, lo que puede sesgar evaluaciones.
- La referencia del generador no permite recuperar el estado del optimizador para reanudar entrenamiento.
- La reanudación completa exige el mismo world size, layout de parámetros, dependencias y datos/base disponibles.
- El repositorio ocupa 1,36 TB; la descarga de los checkpoints DCP requiere bajar todos los shards, `.distcp` y metadatos.
- Licencia ltx-2-community: es necesario revisar el archivo `LICENSE` para conocer las restricciones de uso comercial.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luyu1021/turbot2va-ltx2
- Modelo base: https://huggingface.co/Lightricks/LTX-2
- Repositorio GitHub (privado según la model card): https://github.com/liuyuxiang1021/turbot2va-ltx2
- Documentación de inferencia: `code/docs/INFERENCE.md` (dentro del repositorio de Hugging Face)
- Documentación de entrenamiento: `code/docs/TRAINING.md` (dentro del repositorio de Hugging Face)
- Documentación de evaluación: `code/docs/EVALUATION.md` (dentro del repositorio de Hugging Face)
