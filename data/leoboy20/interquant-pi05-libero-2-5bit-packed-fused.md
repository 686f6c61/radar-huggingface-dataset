# leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused es una política vision-language-action (VLA) derivada de π₀.₅ (pi05) y cuantizada a 2,5 bits mediante el esquema InterQuant, empaquetada y fusionada para el backend SM89 (arquitectura Ada Lovelace de NVIDIA). La publica el usuario leoboy20 en Hugging Face y está orientada a la ejecución de tareas robóticas de manipulación en el benchmark LIBERO.

El modelo ocupa 1,85 GiB en disco (2,0 GB de repositorio) y cuenta con 789.994.189 parámetros según los metadatos del Hub. Su relevancia radica en que logra un 96,85 % de éxito agregado en las 2.000 episodios de LIBERO (1.937 aciertos) ejecutándose en una GPU de consumo de la serie RTX 4090, lo que reduce de forma drástica los requisitos de memoria frente a una política VLA sin cuantizar.

Es un artefacto muy especializado: no es un modelo de propósito general, sino un checkpoint de despliegue para robótica con licencia Gemma y soporte exclusivo de inglés en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π₀.₅ (pi05); detalles internos no disponibles |
| Parametros totales | 789.994.189 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits (InterQuant, formato packed-fused para SM89) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (packed-fused) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una política vision-language-action basada en π₀.₅, cuantizada con el esquema InterQuant a 2,5 bits y empaquetada/fusionada para el backend SM89. No se proporcionan detalles sobre el número de capas, el codificador visual, el mecanismo de atención ni la composición del dataset de entrenamiento original de π₀.₅.

Tampoco se documenta si hubo ajuste fino específico sobre LIBERO, ni datos sobre RLHF, DPO o procesos de destilación. La única información técnica verificable es el resultado de la cuantización: 1,85 GiB de archivos de despliegue en disco y una tasa de éxito del 96,85 % en LIBERO ejecutando con el backend packed-fused sobre SM89.

## Capacidades

- Política vision-language-action para control robótico de manipulación: recibe observaciones visuales y produce acciones.
- Evaluada en las cuatro suites de LIBERO: Spatial, Object, Goal y Long (LIBERO-10).
- Ejecución optimizada para GPUs NVIDIA con arquitectura SM89 (Ada Lovelace, serie RTX 4090).
- Soporte de cuantización de 2,5 bits con empaquetado y fusión de operadores para reducir huella de memoria.
- Capacidades de generación de texto, tool calling, agentes o multilingüismo: no disponibles o no documentadas.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Evaluación de manipulación robótica en LIBERO: el modelo está pensado para reproducir el benchmark con un 96,85 % de éxito agregado, útil como referencia de política cuantizada en experimentos de investigación.
- Despliegue en robots de bajo presupuesto con GPU de consumo: al ocupar 1,85 GiB en disco y ejecutarse en una RTX 4090, permite prototipar políticas VLA sin infraestructura de centro de datos.
- Investigación en cuantización extrema de modelos VLA: sirve como caso de estudio de InterQuant a 2,5 bits con backend packed-fused y su impacto en la tasa de éxito.
- Comparación de políticas en tareas de largo horizonte: la suite LIBERO-10 (92,80 %) permite medir el deterioro de la cuantización en tareas multi-paso.
- Integración en pipelines de simulación robótica: el checkpoint puede cargarse en entornos LIBERO para generar trayectorias y evaluar generalización espacial, de objeto y de objetivo.
- Base para ajuste fino posterior en dominios robóticos específicos: al ser un checkpoint cuantizado y compacto, puede servir como punto de partida para experimentos de adaptación, siempre que la licencia Gemma lo permita.

## Benchmarks y rendimiento

| Suite | Aciertos | Tasa de exito |
|---|---:|---:|
| Spatial | 493 / 500 | 98,60 % |
| Object | 498 / 500 | 99,60 % |
| Goal | 482 / 500 | 96,40 % |
| Long (LIBERO-10) | 464 / 500 | 92,80 % |
| **Total** | **1.937 / 2.000** | **96,85 %** |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 1,85 GiB de archivos de despliegue (2,0 GB de repositorio).
- VRAM estimada para inferencia: no disponible de forma explícita; la model card indica que el pico de memoria en GPU depende del runtime.
- GPU objetivo: NVIDIA con arquitectura SM89 (Ada Lovelace), validada en una GeForce RTX 4090.
- Compatibilidad con otras GPU (A100, H100, series RTX 30 o anteriores): no disponible; el backend packed-fused está específicamente orientado a SM89.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según la model card.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato packed-fused es específico del backend SM89.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused | 789.994.189 | no disponible | 96,85 % (2.000 episodios) | gemma | Hugging Face |
| π₀.₅ (pi05) sin cuantizar | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas VLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint altamente especializado en LIBERO y robótica; no está pensado para tareas generales de texto o visión.
- La cuantización a 2,5 bits puede degradar el rendimiento fuera de las suites evaluadas; no hay datos de generalización a otros entornos robóticos.
- El backend packed-fused está orientado a SM89 (Ada Lovelace); su uso en otras arquitecturas de GPU no está documentado y puede fallar o ser ineficiente.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- Idioma declarado únicamente en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; en robótica, los errores de política pueden traducirse en acciones físicas incorrectas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente de los resultados reportados.
- No se documentan requisitos de versión de CUDA, controladores o dependencias del backend packed-fused.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused
