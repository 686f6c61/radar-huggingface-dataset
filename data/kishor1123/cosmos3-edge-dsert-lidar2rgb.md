# kishor1123/Cosmos3-Edge-DSERT-LiDAR2RGB

## Resumen

Cosmos3-Edge-DSERT-LiDAR2RGB es un modelo de generacion de video condicionada (video-to-video) desarrollado por el usuario kishor1123 mediante ajuste fino de nvidia/Cosmos3-Edge, el modelo de mundo para conduccion autonoma de NVIDIA. El modelo transforma una "video de control" derivada de LiDAR junto con una descripcion textual en un video RGB realista de camara frontal de vehiculo. La senal de control combina reflectividad de la superficie de la carretera (que revela marcas viales pintadas) y profundidad LiDAR en el resto de la imagen.

El modelo tiene 3.773.848.496 parametros (~3,77 mil millones) y se distribuye en formato safetensors con codigo personalizado, requiriendo la libreria cosmos y el repositorio cosmos-framework de NVIDIA para su inferencia. Su relevancia radica en que demuestra que la fusion de reflectividad y profundidad LiDAR en una unica imagen de control mejora sustancialmente la fidelidad de las marcas viales generadas (F1 de 0,64 frente a 0,30 del modelo solo-profundidad), un aspecto critico para simulacion y aumento de datos en percepcion de conduccion autonoma.

La licencia es openmdw1.1-license, aunque el autor recomienda explicitamente uso solo de investigacion debido a la ambiguedad de la licencia del dataset DSERT-RoLL (CC BY 4.0 en Hugging Face, CC BY-NC-SA 4.0 en el paper).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Edge (espacio latente de video con VAE Wan2.2; detalles completos de la arquitectura base no disponibles) |
| Parametros totales | 3.773.848.496 (~3,77 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (libreria cosmos, codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del generador de nvidia/Cosmos3-Edge (revision 09e9b12), no un LoRA, entrenado con la receta `vision_sft_edge` de NVIDIA anadiendo un flujo de video de control. La arquitectura base corresponde a un modelo de mundo generativo de video en espacio latente que utiliza el VAE de Wan2.2 (no incluido en el repositorio; lo descarga el framework). El modelo acepta una imagen de control en la clave `depth` y un prompt en formato JSON estructurado de Cosmos3.

El entrenamiento se realizo sobre el dataset DSERT-RoLL (revision a8e1162): 119 clips de entrenamiento (15.274 fotogramas) y 48 de validacion (5.040 fotogramas), tras excluir 5 clips inutilizables y 18 con menos de 61 fotogramas. La distribucion meteorologica fue: despejado 63, niebla 20, lluvia ligera 12, lluvia fuerte 11, nieve ligera 8, nieve fuerte 5. Las leyendas se generaron con Qwen3-VL-8B-Instruct incorporando clima e iluminacion de las etiquetas del dataset. La mezcla de tareas fue de 5 partes LiDAR→RGB y 3 partes RGB imagen/texto→video. Se entrenaron 1.500 pasos con lotes de 16 clips (8 GPU, acumulacion 2), tasa de aprendizaje 1e-4, betas 0,9/0,95, weight decay 0, gradiente clip 0,1, 50 pasos de calentamiento y decaimiento hasta cero en el paso 1.500, en precision bfloat16. Los clips son de 480p, 61 fotogramas a 10 fps.

## Capacidades

- Generacion de video RGB realista de camara frontal a partir de video de control LiDAR y prompt textual.
- Fusion de dos senales LiDAR en una imagen de control: reflectividad en la superficie de la carretera (marcas viales visibles) y profundidad en el resto (mas cercano = mas brillante).
- Generacion condicionada por descripcion textual en formato JSON estructurado de Cosmos3.
- Capacidad de generacion RGB imagen/texto→video heredada del modelo base (mezcla de tareas 5:3 durante el entrenamiento).
- Resolucion de trabajo de 832×480 a 10 fps con 61 fotogramas por clip.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Aumento de datos para percepcion de conduccion autonoma: generar videos RGB sinteticos a partir de grabaciones LiDAR existentes para ampliar datasets de entrenamiento de detectores de carriles y marcas viales, aprovechando la mejora en F1 de marcas (0,64 frente a 0,30 del modelo solo-profundidad).
- Simulacion de escenarios meteorologicos: producir variantes de video bajo condiciones de niebla, lluvia o nieve a partir de la misma secuencia LiDAR, util para pruebas de robustez de sistemas de vision.
- Validacion de pipelines LiDAR-RGB: comparar la salida generada con la camara real para detectar desalineaciones de calibracion o problemas de sincronizacion entre sensores.
- Prototipado de interfaces de visualizacion: crear representaciones RGB interpretables de datos LiDAR para revision humana en herramientas de anotacion o auditoria.
- Investigacion en modelos de mundo: estudiar como la reflectividad LiDAR aporta informacion semantica (marcas viales) frente a la profundidad pura en modelos generativos de video.
- Generacion de clips de validacion para pruebas de regresion: usar el modelo con semilla fija (2026) y guidance 1,0 para producir referencias reproducibles en tests de integracion de sistemas de conduccion.

## Benchmarks y rendimiento

Evaluacion sobre 12 clips reservados del split oficial de validacion del dataset, semilla 2026, guidance 1,0. El modelo de comparacion usa la misma receta con video de control solo-profundidad (paso 800, su mejor checkpoint).

| Metrica | Modelo solo-profundidad | Este modelo (paso 1.500) | Nivel de azar |
|---|---|---|---|
| Precision de marcas viales (pintura dibujada que es real) | 0,27 | 0,61 | 0,20–0,22 |
| Recall de marcas viales (pintura real que se dibuja) | 0,38 | 0,70 | 0,27–0,29 |
| F1 de marcas viales | 0,30 | 0,64 | 0,22–0,24 |
| SSIM | 0,575 | 0,605 | — |
| PSNR (dB) | 15,6 | 16,4 | — |
| Correlacion de bordes | 0,188 | 0,238 | — |
| Brillo relativo al real (mediana) | 0,95 | 0,84 | — |

- Las puntuaciones de marcas usan los 10 clips donde la pintura es visible para la camara; los otros dos estan sobreexpuestos. El F1 mejoro en los 10.
- "Pintura" se define como pixeles de carretera mas de un 30 % mas brillantes que su entorno, emparejados en un radio de 5 pixeles. El azar corresponde al mismo video desplazado 45 pixeles lateralmente. El orden se mantiene con umbrales del 20 % y 40 %.
- Cuando al checkpoint del paso 750 de esta ejecucion se le dio entrada solo-profundidad, su F1 de marcas cayo a 0,24 (azar 0,22), lo que indica que la mejora proviene de la senal de reflectividad.
- El checkpoint y el valor de guidance se eligieron sobre estos mismos 12 clips, por lo que se esperan puntuaciones algo inferiores en datos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,77 mil millones de parametros en bfloat16 los pesos ocupan aproximadamente 7,5 GB, mas el VAE de Wan2.2 y las activaciones de video (61 fotogramas a 832×480), lo que situa el requisito practico por encima de 16 GB.
- GPU recomendadas: no disponible; el entrenamiento uso 8 GPU con un clip por GPU y acumulacion 2, sin especificar modelo.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o mas (por ejemplo RTX 3090/4090) segun el calculo de pesos y activaciones, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: el autor indica usar NVIDIA cosmos-framework (probado en el commit b52271d) con `python -m cosmos_framework.scripts.inference --parallelism-preset=latency`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-DSERT-LiDAR2RGB (este) | ~3,77 mil millones | no disponible | F1 marcas 0,64; SSIM 0,605; PSNR 16,4 dB | openmdw1.1-license | Hugging Face (kishor1123) |
| Modelo solo-profundidad (misma receta, paso 800) | ~3,77 mil millones | no disponible | F1 marcas 0,30; SSIM 0,575; PSNR 15,6 dB | no disponible | no disponible |
| nvidia/Cosmos3-Edge (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (nvidia) |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es de media algo mas oscura que el video real (brillo relativo mediano 0,84).
- Escenas sobreexpuestas, noche con lluvia y noche con nieve siguen siendo de baja calidad.
- La pintura amarilla a veces aparece naranja y las letras de la carretera son tenues.
- Edificios, senales y apariencia de vehiculos son plausibles pero no reales: el LiDAR no los registra.
- La entrada de reflectividad fusiona barridos de 1,2 s antes y despues de cada fotograma, por lo que requiere datos **grabados**, no un flujo en directo.
- Entrenado con 119 clips de una unica configuracion de sensores. Otros vehiculos, LiDAR o regiones no estan probados. El split de validacion usado no contiene clips de nieve intensa.
- No validado para uso critico de seguridad ni como verdad de referencia para percepcion.
- El checkpoint y el guidance se seleccionaron sobre los mismos 12 clips de evaluacion, por lo que las puntuaciones en datos nuevos seran inferiores.
- Licencia del dataset ambigua: Hugging Face lista CC BY 4.0, pero el paper se distribuye bajo CC BY-NC-SA 4.0. El autor recomienda uso solo de investigacion y consultar con los autores del dataset antes de cualquier uso comercial.
- El VAE de Wan2.2 no esta incluido en el repositorio; lo descarga el framework durante la inferencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de las limitaciones visuales descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/Cosmos3-Edge-DSERT-LiDAR2RGB
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset DSERT-RoLL: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- Framework cosmos-framework: https://github.com/NVIDIA/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- DOI: 10.57967/hf/12763
