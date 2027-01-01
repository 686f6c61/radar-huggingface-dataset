# jinzijie-bupt/deixis-xvla-libero

## Resumen

Deixis X-VLA Libero es una política de robótica de tipo vision-language-action (VLA) desarrollada por jinzijie-bupt, orientada al condicionamiento por puntos (*point-conditioning*) sobre el benchmark LIBERO. Se trata de un ajuste fino del modelo base 2toINF/X-VLA-Libero con 879.738.545 parámetros de pesos completos, que emite comandos de efector final y acciones de pinza a partir de imágenes RGB de cámara frontal y de muñeca, más el estado del robot.

La particularidad del modelo es que no procesa directamente la instrucción de la tarea: utiliza un *prompt* fijo (`pick up the object and place it in the basket`) y delega la lectura de la instrucción en un modelo puntero externo (deixis-pointer-base o deixis-pointer-negation) que marca el punto de recogida y el punto de colocación. El modelo reencuadra la imagen frontal sobre ese punto en un lienzo gris del doble de ancho y expresa el estado y las acciones de forma relativa al punto mediante calibración y profundidad local.

Es relevante porque propone un mecanismo para seguir instrucciones contrafactuales (CF-Spatial, CF-Object y negación) sin reentrenar el *backbone* de visión-lenguaje, separando la localización del objeto de la generación de la trayectoria. Su licencia es Apache-2.0 y los pesos están publicados en formato safetensors con código personalizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | X-VLA (vision-language-action), ajuste fino de 2toINF/X-VLA-Libero; decodificador de acciones con características extra de centro de imagen |
| Parámetros totales | 879.738.545 (~0,9 B) |
| Parámetros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible (entrada multimodal: RGB frontal, RGB de muñeca y estado del robot) |
| Tipos de cuantización | No disponible (entrenamiento en bf16 con pesos maestros fp32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (prompt fijo en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería pytorch, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de 2toINF/X-VLA-Libero y realiza un ajuste fino completo que actualiza 0,9 B de parámetros durante 3.000 pasos. La entrada combina las imágenes RGB de cámara frontal y de muñeca con el estado del robot; el prompt es fijo y la cabeza recibe características adicionales correspondientes al centro de la imagen y a su contenido visual. La imagen frontal se reencuadra sobre el punto marcado por el puntero y se centra en un lienzo gris del doble de ancho; tras la calibración y la profundidad local, las coordenadas horizontales del estado y de la acción se expresan de forma relativa al punto, mientras que la altura se mantiene absoluta. La salida es una secuencia de comandos de efector final y acciones de pinza, con traslaciones relativas que deben restaurarse antes de ejecutar el *chunk*.

El entrenamiento utiliza LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales de cuencos de LIBERO-90, con pesos de muestreo de 0,32, 0,24, 0,15 y 0,12 respectivamente, y predicciones de puntero en caché. La mitad de las aproximaciones se deforman hasta 12 cm y el entrenador enmascara la vista de muñeca para desplazamientos de al menos 2 cm. Se usa AdamW con β = (0,9, 0,95), *gradient clipping* en 1,0, tamaño de lote efectivo de 32 (acumulación de dos lotes de 16), 300 pasos de *warm-up* y decaimiento coseno del *learning rate* de 1e-4 al 10 % de ese valor. El *backbone* de visión-lenguaje se entrena a 0,1 veces la tasa máxima y la computación se realiza en bf16 con pesos maestros fp32.

## Capacidades

- Generación de acciones robóticas de manipulación: comandos de efector final y acciones de pinza a partir de observaciones multimodales.
- Condicionamiento por puntos: reencuadre de la vista frontal sobre un punto consultado y predicción de acciones relativas a ese punto.
- Consulta secuencial de puntos: punto de recogida antes de cada *chunk* hasta el cierre de la pinza y punto de colocación después.
- Integración con modelos puntero externos (deixis-pointer-base para LIBERO-CF y deixis-pointer-negation para la prueba de negación).
- Uso de dos vistas de cámara (frontal y de muñeca) más estado del robot.
- Soporte de instrucciones contrafactuales mediante el mecanismo de puntero, sin acceso independiente a la instrucción en texto.
- Capacidad multilingüe: no disponible (solo inglés como idioma declarado y prompt fijo en inglés).

## Casos de uso

- Evaluación en LIBERO-CF: el modelo se empareja con deixis-pointer-base para ejecutar tareas contrafactuales de tipo *Spatial* y *Object* en simulador, donde el objeto objetivo cambia de posición o identidad y la instrucción se resuelve mediante el punto marcado.
- Prueba de negación: combinado con deixis-pointer-negation, sirve para evaluar si la política sigue instrucciones negadas, un escenario habitual en la verificación de robustez de agentes robóticos.
- Investigación sobre desacoplamiento instrucción-política: permite analizar hasta qué punto la localización del objeto puede separarse del *backbone* VLA y qué errores introduce cuando el puntero falla.
- Aprendizaje por imitación con escenas deformadas: el ajuste con aproximaciones deformadas hasta 12 cm y enmascarado de vista de muñeca se orienta a políticas tolerantes a ruido de calibración; útil en prototipos con cámaras de bajo coste.
- *Baseline* para comparativas de VLA: con 0,9 B de parámetros y licencia Apache-2.0, es adecuado como referencia ligera frente a políticas VLA de mayor tamaño en experimentos de manipulación pick-and-place.
- Reutilización del decodificador de acciones: el mecanismo de coordenadas relativas al punto y altura absoluta puede trasladarse a otros entornos pick-and-place con calibración de cámara y profundidad local.

## Benchmarks y rendimiento

Resultados de test en LIBERO publicados en la model card (episodios exitosos sobre el total):

| Test | Política semilla 0 | Agregado |
|---|---:|---:|
| Original spatial | 141/150 (94,0 %) | 426/450 (94,7 %) |
| CF-Spatial | 84/150 (56,0 %) | 715/1.350 (53,0 %) |
| CF-Object | 48/150 (32,0 %) | 315/1.350 (23,3 %) |
| Negación, tercer conjunto | 102/108 (94,4 %) | 808/972 (83,1 %) |

La columna «política semilla 0» empareja la semilla 0 de política con la semilla 0 del puntero. La columna agregada recoge tres semillas de política; las instrucciones originales usan el primer puntero y CF-Spatial, CF-Object y negación promedian además tres semillas de puntero. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 879.738.545 parámetros, la inferencia en bf16 requiere del orden de 2 GB solo para pesos, más las activaciones de las dos vistas RGB y el estado del robot; no se publica una medición.
- GPU recomendadas: no disponible. El entrenamiento se ejecuta en bf16 con pesos maestros fp32 y lote efectivo de 32, lo que exige memoria de entrenamiento notablemente mayor que la inferencia, pero no se documenta hardware concreto.
- Compatibilidad con GPU de consumo: no disponible; no se especifica ninguna GPU concreta.
- Opciones de despliegue: el autor solo documenta el flujo de evaluación del repositorio Deixis con `scripts/eval_libero_cf.py`, entorno Python separado para el puntero (`envs/pointer/bin/python`) y carga del checkpoint con la CLI de Hugging Face (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-xvla-libero | 879.738.545 | RGB frontal + RGB muñeca + estado del robot | Original spatial 141/150 (94,0 %), CF-Spatial 84/150 (56,0 %), CF-Object 48/150 (32,0 %) | Apache-2.0 | Hugging Face |
| 2toINF/X-VLA-Libero (modelo base) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |
| deixis-pointer-base | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |

No se han encontrado en la información disponible otros modelos comparables de la misma categoría con datos de rendimiento verificables.

## Limitaciones y advertencias

- El simulador varía el objeto objetivo, pero el destino permanece fijo dentro de cada conjunto de test; los resultados no cubren cambios de destino.
- Si el puntero marca el objeto equivocado, la política no tiene acceso independiente a la instrucción, por lo que el error es irrecuperable dentro del *chunk*.
- Requiere una cámara frontal calibrada y profundidad; sin calibración las coordenadas relativas al punto no son fiables.
- El prompt es fijo y solo en inglés; el modelo no interpreta instrucciones de texto de forma autónoma.
- Riesgo de alucinación: no evaluado en la información disponible; los fallos documentados provienen de errores de localización del puntero y de la calibración.
- Sesgos conocidos: no disponible; el entrenamiento se limita a escenas de LIBERO (Spatial, Object, subconjunto de 90 y escenas relacionales de cuencos), por lo que la generalización fuera de esa distribución no está demostrada.
- Licencia Apache-2.0: permite uso comercial, pero los activos del simulador y las demostraciones robóticas originales se distribuyen por separado, con sus propias condiciones.
- El modelo usa `custom_code`, por lo que la carga requiere `trust_remote_code` o el entorno de X-VLA indicado por el autor.
- Para reproducir los resultados de CF-Spatial, CF-Object y negación se deben replicar las semillas de política y de puntero y el protocolo de evaluación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-xvla-libero
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Modelo base: https://huggingface.co/2toINF/X-VLA-Libero
- Puntero base: https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Puntero de negación: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Artículo: https://arxiv.org/abs/2612.46275
