# Midory568/bachelor-thesis-wam-models

## Resumen

`bachelor-thesis-wam-models` es un repositorio de la tesis de grado de Midory568 que reúne checkpoints de modelos World-Action Model (WAM) entrenados desde cero para control robótico en los benchmarks LIBERO y LIBERO-Plus. Los modelos combinan un backbone generativo de vídeo `Wan2.2-TI2V-5B` con un cabezal de acciones `ActionDiT` (1024 dimensiones ocultas) para predecir acciones a partir de observaciones visuales e instrucciones en lenguaje natural. Se publican siete variantes completas (`fastwam`, `jepa-wam`, `vjepa2-wam` y `dcwam`) con resultados de evaluación sobre 84.210 episodios, además del código de entrenamiento, preprocesado y evaluación.

El interés de esta publicación es doble: por un lado, ofrece una comparativa reproducible de arquitecturas WAM bajo una inicialización común (Step-0 idéntico, batch global 128, 10 pasos de denoising y 10 de ejecución, semilla 42); por otro, publica los logs brutos de evaluación por episodio, algo poco habitual en trabajos de robótica. El repositorio ocupa 623,1 GB, lo que refleja el peso de los checkpoints y los datos de evaluación. No se especifican parámetros totales, longitud de contexto ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World-Action Model (WAM) sobre backbone `Wan2.2-TI2V-5B` + cabezal `ActionDiT` (1024 dim ocultas); variantes JEPA-WAM, V-JEPA2-WAM, DC-WAM |
| Parámetros totales | no disponible (el backbone de referencia es Wan2.2-TI2V-5B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural del benchmark LIBERO) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (EMA) con metadatos JSON/JSONL; no se indica safetensors ni GGUF |
| Tamaño del repositorio | 623,1 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

Los modelos son World-Action Models: parten de un modelo de difusión de vídeo (`Wan2.2-TI2V-5B`, texto-a-imagen/vídeo) al que se acopla un `ActionDiT` de 1024 dimensiones ocultas para generar secuencias de acciones condicionadas por la observación y la instrucción. La inicialización común (`ActionDiT_linear_interp_Wan22_alphascale_1024hdim.pt`) permite comparar variantes de representación: `fastwam` (nativa y v3.1 AMR), `jepa-wam` (v1 y v2), `vjepa2-wam-v2` (representaciones V-JEPA2) y `dcwam` (reproducción de DC-WAM). Las variantes JEPA incorporan objetivos de predicción en el espacio latente, mientras que DC-WAM usa mapas dinámicos generados con SAM ViT-B y CoTracker3.

El entrenamiento se realizó desde cero con dos configuraciones: `openpi` con 10.850 pasos (5 épocas) y `none` (sin aumento) con 21.700 pasos (10 épocas). Todos los modelos comparten batch global 128, 10 pasos de denoising, 10 pasos de ejecución y semilla 42. Una variante adicional (`dcwam_v2`, reproducción 1:1 con 26.250 pasos) estaba en entrenamiento en el momento de la publicación. No se documentan número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (tareas LIBERO).
- Planificación implícita mediante predicción de mundo (world modeling) en el espacio de vídeo/latente.
- Evaluación robusta frente a perturbaciones: cámara, robot, lenguaje, iluminación, fondo, ruido y layout (subconjuntos de LIBERO-Plus).
- Variantes con representaciones auto-supervisadas (JEPA, V-JEPA2) para mejorar la generalización visual.
- Soporte de instrucciones en lenguaje natural del benchmark LIBERO (no se declara multilingüismo general).
- No se documenta tool calling, function calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Manipulación robótica en laboratorio: ejecutar tareas de pick-and-place y ensamblaje sobre el benchmark LIBERO usando los checkpoints `fastwam` o `jepa-wam` como política de control.
- Evaluación de robustez de políticas: emplear los logs de LIBERO-Plus para medir degradación ante cambios de cámara, iluminación o fondo antes de desplegar en un robot real.
- Investigación en world models: comparar objetivos de representación (Wan2.2 nativo, JEPA, V-JEPA2, DC-WAM) bajo una inicialización idéntica para aislar el efecto de cada técnica.
- Reproducción académica: usar el código de `code/` y los shards del dataset companion para replicar el entrenamiento con `openpi` y 10.850 pasos.
- Desarrollo de políticas condicionadas por lenguaje: integrar el modelo como cabezal de acción sobre un backbone de vídeo para tareas guiadas por instrucciones textuales.
- Análisis de fallos por subconjunto: explotar los logs por episodio (`evals/server-32561/`, `evals/server-30585/`) para identificar qué perturbaciones causan mayor caída de éxito (por ejemplo, el subconjunto Robot, con tasas del 36 % al 57 %).

## Benchmarks y rendimiento

Resultados publicados en la model card (84.210 episodios evaluados):

| Modelo | Setup | Clean (2.000) | LIBERO-Plus (10.030) | Cam | Robot | Lang | Light | Bg | Noise | Layout |
|---|---|---|---|---|---|---|---|---|---|---|
| `fastwam-scratch-native-5ep` | openpi, 10.850 | 88,70 % | 61,71 % | 59,04 % | 39,35 % | 68,12 % | 82,49 % | 53,53 % | 69,64 % | 62,69 % |
| `fastwam-scratch-v31amr-5ep` | openpi, 10.850 | 92,00 % | 59,82 % | 52,72 % | 38,32 % | 66,49 % | 82,75 % | 50,19 % | 68,08 % | 63,34 % |
| `jepa-wam-libero-scratch-10850` | openpi, 10.850 | 86,45 % | 62,16 % | 35,65 % | 51,74 % | 71,05 % | 80,21 % | 75,65 % | 65,90 % | 64,66 % |
| `jepa-wam-v2-libero-scratch-10850` | openpi, 10.850 | 91,80 % | 63,52 % | 46,84 % | 41,55 % | 73,32 % | 87,65 % | 75,46 % | 67,02 % | 63,28 % |
| `vjepa2-wam-v2-libero-scratch-10850` | openpi, 10.850 | 89,90 % | 64,53 % | 60,54 % | 40,84 % | 70,85 % | 82,05 % | 70,82 % | 69,02 % | 64,13 % |
| `dcwam-libero-scratch-openpi-5ep` | openpi, 10.850 | 91,95 % | 59,18 % | 51,34 % | 36,26 % | 71,50 % | 82,57 % | 42,19 % | 66,58 % | 64,98 % |
| `dcwam-libero-scratch-noaug-10ep` | none, 21.700 | 97,70 % | 53,69 % | 12,07 % | 57,55 % | 74,69 % | 85,64 % | 49,44 % | 38,85 % | 66,89 % |

Observaciones: el mejor resultado en Clean lo obtiene `dcwam-libero-scratch-noaug-10ep` (97,70 %), pero sufre una caída severa en LIBERO-Plus (53,69 %), especialmente en perturbaciones de cámara (12,07 %). El mejor rendimiento agregado en LIBERO-Plus corresponde a `vjepa2-wam-v2-libero-scratch-10850` (64,53 %).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el backbone de referencia es Wan2.2-TI2V-5B, lo que sugiere requisitos de al menos varios GB en precisión completa, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline es `robotics` y los pesos son checkpoints PyTorch).
- Latencia y throughput: no disponible.
- Nota práctica: el repositorio completo ocupa 623,1 GB, por lo que conviene descargar únicamente los checkpoints y logs necesarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `bachelor-thesis-wam-models` (este repo) | WAM sobre Wan2.2-TI2V-5B | no disponible | no disponible | Clean hasta 97,70 %; LIBERO-Plus hasta 64,53 % | MIT | Hugging Face |
| `openpi` (referencia de setup) | Política robótica | no disponible | no disponible | no disponible | no disponible | no disponible |
| DC-WAM (reproducción de paper) | World-Action Model | no disponible | no disponible | no disponible (en entrenamiento) | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- No se publican parámetros totales, contexto, cuantizaciones ni idiomas soportados; la ficha queda incompleta en esos apartados.
- El rendimiento cae de forma notable bajo perturbaciones: el subconjunto Robot se sitúa entre el 36,26 % y el 57,55 % en todos los modelos, y Cam llega a 12,07 % en la variante `noaug-10ep`.
- Los modelos están entrenados específicamente para tareas LIBERO; no hay evidencia de generalización fuera de ese dominio.
- La licencia MIT permite uso comercial, pero el backbone subyacente `Wan2.2-TI2V-5B` y los componentes SAM ViT-B / CoTracker3 tienen sus propias licencias que deben verificarse antes de un despliegue comercial.
- El repositorio es un artefacto de tesis con 0 descargas y 1 like; no hay evidencia de validación independiente.
- `dcwam_v2` no estaba finalizado en el momento de la publicación, por lo que la reproducción 1:1 de DC-WAM no está disponible.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe riesgo de predicciones de acción inválidas fuera de la distribución de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Midory568/bachelor-thesis-wam-models
- Dataset companion: https://huggingface.co/datasets/Midory568/bachelor-thesis-wam-libero-data
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
