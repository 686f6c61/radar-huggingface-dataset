# luyu1021/FlashT2AV

## Resumen

FlashT2AV es un proyecto de generación conjunta de audio y vídeo a partir de texto (text-to-audio-video) desarrollado por el usuario luyu1021, orientado a la aceleración de la inferencia mediante técnicas de destilación (DMD, Distribution Matching Distillation). El repositorio público aloja en la actualidad un checkpoint de ablación denominado "Vanilla joint audio-video DMD step-7000", que el propio autor advierte que no corresponde al modelo principal FlashT2AV recién entrenado ni contiene la pila completa de aceleración de inferencia en sus pesos.

El artefacto publicado es un checkpoint FSDP shardeado en 16 rangos (50 ficheros, 226.716.529.452 bytes) que incluye pesos del modelo, estado del optimizador y ficheros de estado/RNG por rango, junto con la configuración de entrenamiento y manifiestos de integridad. El modelo se apoya en los componentes base de LTX-2 y en el codificador de texto Gemma, que son dependencias externas no incluidas en este repositorio.

Su relevancia radica en que documenta un paso intermedio reproducible de un pipeline de destilación para generación audiovisual conjunta, con auditoría paper-to-code pública y verificación de hashes SHA-256, lo que facilita la investigación sobre aceleración de modelos de difusión vídeo-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación conjunta de audio y vídeo (basado en LTX-2), con destilación DMD; detalles de bloques no disponibles |
| Parametros totales | No disponible (checkpoint de 226.716.529.452 bytes en 16 rangos FSDP, incluye optimizador y estado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (license: other) |
| Formato de pesos | Checkpoint FSDP shardeado (16 rangos) en PyTorch, con ficheros de modelo, optimizador y RNG/estado por rango |

## Arquitectura y entrenamiento

El repositorio contiene un checkpoint de ablación de destilación DMD "vanilla" para generación conjunta de audio y vídeo, entrenado hasta el paso 7.000. El entrenamiento se realizó con FSDP en 16 rangos, y el artefacto incluye el estado completo del optimizador y los estados RNG por rango, lo que indica que está pensado para reanudar o auditar el proceso de entrenamiento más que para inferencia directa. El modelo se construye sobre los componentes de LTX-2 (checkpoint base) y utiliza Gemma como codificador de texto, ambos como dependencias separadas no incluidas en este repositorio.

La innovación técnica principal es la aplicación de Distribution Matching Distillation (DMD) al espacio conjunto audio-vídeo, una técnica que busca reducir el número de pasos de muestreo necesarios en modelos de difusión. El autor indica explícitamente que este checkpoint no incorpora la pila completa de aceleración de inferencia en sus pesos, por lo que representa una ablación de referencia ("vanilla") frente al modelo principal FlashT2AV. El repositorio de código asociado incluye una auditoría paper-to-code que documenta la correspondencia entre el artículo y la implementación. No se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación conjunta de audio y vídeo a partir de texto (text-to-audio-video).
- Generación de vídeo a partir de texto (pipeline declarado: text-to-video).
- Destilación DMD para aceleración de inferencia (en el marco del proyecto; este checkpoint concreto es la ablación vanilla).
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio de entrada: no disponible (la modalidad de salida es audio+vídeo).

## Casos de uso

- Investigación en destilación de modelos de difusión: el checkpoint permite reproducir y auditar la ablación vanilla DMD en el paso 7.000, comparando curvas de entrenamiento y calidad de muestreo frente al modelo principal FlashT2AV.
- Reanudación de entrenamiento: al incluir estado del optimizador y RNG por rango en 16 shards FSDP, es adecuado para continuar el entrenamiento desde el paso 7.000 en un clúster con 16 GPUs.
- Reproducibilidad y auditoría de pipelines: los manifiestos SHA-256 y la auditoría paper-to-code permiten verificar la integridad de los pesos y la fidelidad de la implementación respecto al artículo.
- Generación de clips audiovisuales de prueba: con el código de inferencia del repositorio FlashT2AV y las dependencias LTX-2 y Gemma, puede emplearse para generar vídeo con audio sincronizado en experimentos de laboratorio.
- Estudio de aceleración de inferencia: sirve como línea base para medir cuántos pasos de muestreo elimina la pila DMD completa frente a la variante vanilla.
- Docencia y formación técnica: ejemplo real de checkpoint FSDP shardeado con verificación de integridad, útil para enseñar flujos de entrenamiento distribuido en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 226,7 GB e incluye estado del optimizador, por lo que no es un artefacto de inferencia directa.
- GPU recomendadas: no disponible. El entrenamiento se realizó con FSDP en 16 rangos, lo que sugiere un clúster de 16 GPUs de gama alta (A100/H100), aunque el autor no especifica el hardware.
- Cabe en consumer GPU: no disponible; el tamaño del checkpoint (226,7 GB) excede con holgura la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: no disponible. El autor indica que debe usarse con la configuración de entrenamiento "Vanilla" y la revisión de código correspondiente del repositorio FlashT2AV; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashT2AV (Vanilla DMD step-7000) | Difusión audio-vídeo destilada | No disponible (checkpoint 226,7 GB con optimizador) | No disponible | LTX-2 Community License | Hugging Face (luyu1021/FlashT2AV) |
| LTX-2 (base) | Difusión vídeo/audio | No disponible | No disponible | LTX-2 Community License | Dependencia externa citada por el autor |
| FlashT2AV (modelo principal) | Difusión audio-vídeo con pila DMD completa | No disponible | No disponible | LTX-2 Community License | No publicado en este repositorio |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint publicado no es el modelo principal FlashT2AV: es una ablación vanilla DMD en el paso 7.000 y no incluye la pila completa de aceleración de inferencia en sus pesos.
- No es un artefacto listo para producción: incluye estado del optimizador y RNG por rango, y requiere la configuración de entrenamiento y la revisión de código correspondientes.
- Dependencias externas no incluidas: el checkpoint base de LTX-2 y el codificador de texto Gemma deben obtenerse por separado.
- Licencia restrictiva: se aplica la LTX-2 Community License Agreement; es necesario revisar sus términos antes de cualquier uso o redistribución, especialmente en contextos comerciales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el repositorio no declara idiomas soportados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks ni métricas de calidad de generación.

## Enlaces

- Hugging Face: https://huggingface.co/luyu1021/FlashT2AV
- Repositorio de código FlashT2AV: https://github.com/liuyuxiang1021/FlashT2AV
- Auditoría paper-to-code: https://github.com/liuyuxiang1021/FlashT2AV/blob/main/PAPER_IMPLEMENTATION_AUDIT.md
- Licencia LTX-2 Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
