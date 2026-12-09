# dow0w/smolvla-libero-test-time-verifier

## Resumen

El modelo `dow0w/smolvla-libero-test-time-verifier` es un verificador de 5,03 millones de parametros disenado para puntuar y seleccionar propuestas de accion generadas por una politica SmolVLA congelada en tareas de manipulacion robotica del benchmark LIBERO. No es una politica en si: es un modulo auxiliar que, en cada paso de decision, recibe K candidatos de chunks de accion, les asigna una puntuacion de resultado de episodio y permite ejecutar el candidato con mayor puntuacion sin modificar los pesos de la politica original.

Lo desarrolla el autor dow0w como artefacto asociado al paper *A Test-Time Verification Model for Robot Manipulation Tasks with Frozen Vision-Language-Action Models*. La relevancia practica es alta: demuestra que es posible mejorar el rendimiento de una politica VLA congelada entre 10 y 13 puntos porcentuales en tasa de exito sin reentrenar el modelo base, unicamente anadiendo un verificador ligero que se ejecuta en tiempo de inferencia.

El modelo cubre las 40 tareas de LIBERO (libero_spatial, libero_object, libero_goal y libero_10) con un unico conjunto de pesos, seleccionando la tarea mediante la entrada de lenguaje. La arquitectura combina una proyeccion de lenguaje, un MLP de dinamica con cuatro bloques residuales y un clasificador con auto-atencion sobre el estado del robot. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Verificador: proyeccion de lenguaje + MLP de dinamica (4 bloques residuales) + clasificador con auto-atencion y pooling por query aprendida |
| Parametros totales | 5.032.543 (5.028.969 segun la model card; el safetensors reporta 5.032.543) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa una observacion por paso de decision) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (las instrucciones se codifican via embeddings de SmolVLA; el modelo no genera texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con buffers de normalizacion incluidos) |

## Arquitectura y entrenamiento

El verificador (`PaperGate`) consta de tres modulos. Una proyeccion lineal de lenguaje (960 a 64, 61.504 parametros) comprime la media de los embeddings de tokens de instruccion de SmolVLA. Un MLP de dinamica (3.927.972 parametros) con capa de entrada, cuatro bloques residuales de anchura 512 y anchura interna 808, LayerNorm, ReLU y dropout 0,1, predice el cambio del estado del robot de 26 dimensiones para cada uno de los 10 pasos del chunk; los cambios se acumulan sobre el estado actual. Un clasificador con atencion sobre el estado (1.039.493 parametros) usa posiciones aprendidas, una capa de auto-atencion de 8 cabezas y anchura 256, FFN de 512, pooling por query aprendida y una cabeza 256 a 128 a 64 a 1. Las entradas y los cambios de estado se estandarizan con estadisticas fijas almacenadas en el checkpoint como buffers no entrenables.

Las entradas son: estado propioceptivo de 26 dimensiones (estado de 8 dimensiones, 9 posiciones articulares y 9 velocidades articulares), caracteristicas de imagen de 768 dimensiones (CLS de DINOv2 ViT-S/14 sobre vistas de agente y muneca, 384 cada una), lenguaje de 960 dimensiones (media de embeddings de tokens de SmolVLA) y acciones de forma (10, 7) correspondientes a los primeros 10 pasos de un chunk candidato de 50. La salida es un logit por candidato; su sigmoide es la puntuacion de resultado de episodio en [0, 1].

El entrenamiento sigue el algoritmo de auto-reentrenamiento iterativo descrito en el paper (Algoritmo 2). El verificador se entrena sobre datos recogidos con la politica congelada y se reentrena iterativamente. Los episodios de evaluacion (semillas 720000, 750000 y 760000) no se usan ni para entrenar ni para validar. Este checkpoint corresponde a la semilla de entrenamiento 0; las semillas 1 y 2 alcanzan resultados similares en los mismos tres test units (79,5% y 80,4% frente a 80,2%).

## Capacidades

- Puntuacion de chunks de accion: asigna un logit a cada uno de K candidatos de (10, 7) y permite seleccionar el de mayor puntuacion.
- Verificacion en tiempo de inferencia sobre politica congelada: no modifica los pesos de SmolVLA, solo anade una etapa de seleccion.
- Cobertura multitarea: un unico modelo cubre las 40 tareas de LIBERO (spatial, object, goal y libero_10) mediante la entrada de lenguaje.
- Prediccion de dinamica del estado del robot: modela el cambio del estado de 26 dimensiones a lo largo de 10 pasos.
- Fusion multimodal: integra estado propioceptivo, caracteristicas visuales DINOv2 y embeddings de lenguaje.
- No genera texto, no hace tool calling, no soporta agentes multi-paso ni capacidades de vision generativa; es un modulo discriminativo de puntuacion.

## Casos de uso

- Mejora de politicas VLA congeladas en produccion: en lugar de reentrenar SmolVLA, se despliega este verificador junto a la politica y se seleccionan los mejores candidatos en cada paso, obteniendo mejoras de 10 a 13 puntos en tasa de exito.
- Seleccion de acciones en entornos de manipulacion con multiples soluciones validas: cuando la politica muestrea K chunks, el verificador elige el mas prometedor, util en tareas como libero_10 donde la politica base rinde solo un 43,7%.
- Despliegue con presupuesto de computo ajustado: el verificador anade solo 1,05 ms para puntuar K = 5 candidatos en una RTX PRO 6000, con un coste por paso de decision de 350,6 ms frente a 321,3 ms de la politica sin verificar.
- Investigacion en test-time verification: sirve como referencia reproducible para experimentar con seleccion de candidatos sobre politicas VLA congeladas en LIBERO.
- Automatizacion de tareas de pick-and-place y goal-reaching: las suites libero_object (95,9%) y libero_goal (85,3%) muestran mejoras sustanciales utiles en escenarios de recogida y colocacion.
- Evaluacion comparativa de politicas roboticas: permite comparar el efecto de un verificador ligero frente a la politica cruda con el mismo protocolo de semillas y estados iniciales.

## Benchmarks y rendimiento

Resultados del paper sobre 30 test units (12.000 episodios), tasa de exito media mas menos desviacion tipica:

| Semilla de evaluacion | Politica cruda | Con verificador (K = 5) |
|---|---|---|
| 720000 | 67,7 ± 3,2% | 77,6 ± 2,6% |
| 750000 | 67,5 ± 2,2% | 80,8 ± 2,2% |
| 760000 | 67,5 ± 2,4% | 78,6 ± 1,5% |
| Todas (30 test units) | 67,6 ± 2,5% | 79,0 ± 2,5% |
| IC 95% de la media | [66,6; 68,5] | [78,1; 79,9] |

Por suite (politica cruda a con verificador): libero_spatial 63,7% a 76,9%, libero_object 88,9% a 95,9%, libero_goal 74,1% a 85,3%, libero_10 43,7% a 57,9%.

Un test unit por semilla (400 episodios cada uno):

| Semilla de evaluacion | Politica cruda | Con verificador (K = 5) |
|---|---|---|
| 720000 | 267 (66,8%) | 310 (77,5%) |
| 750000 | 278 (69,5%) | 338 (84,5%) |
| 760000 | 268 (67,0%) | 314 (78,5%) |
| Total (1.200) | 813 (67,8%) | 962 (80,2%) |

Intervalos de Wilson al 95% sobre 1.200 episodios: cruda [65,1; 70,3], verificador [77,8; 82,3]. Diferencia pareada +12,4 puntos porcentuales, intervalo bootstrap al 95% [9,6; 15,2]; prueba exacta de McNemar p < 0,001 (235 episodios resueltos solo con el verificador, 86 solo con la politica cruda). Por suite en estos 1.200 episodios: libero_spatial 63,3% a 75,7%, libero_object 91,0% a 94,7%, libero_goal 71,7% a 87,7%, libero_10 45,0% a 62,7%.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 5,03 millones de parametros (unos 20 MB en fp32, unos 10 MB en fp16), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA; las mediciones del paper usan una NVIDIA RTX PRO 6000. Una RTX 4090, RTX 3090 o incluso GPUs de gama media son suficientes para el verificador.
- Cabe en GPU consumer: si, sin restricciones practicas por parte del verificador. El cuello de botella es la politica SmolVLA congelada y los extractores DINOv2, no el verificador.
- Opciones de despliegue: el repo incluye `load.py` con `load_verifier` y `score_candidates`, y `features.py` para extraer caracteristicas desde observaciones LeRobot LIBERO. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: puntuar K = 5 candidatos tarda 1,05 ± 0,02 ms en una RTX PRO 6000; un paso de decision completo tarda 350,6 ± 1,5 ms con verificador frente a 321,3 ± 4,2 ms de la politica cruda (media mas menos desviacion tipica sobre 100 mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dow0w/smolvla-libero-test-time-verifier | 5,03 M | Verificador de chunks para SmolVLA congelado en LIBERO | No aplica | Apache 2.0 | Hugging Face |
| HuggingFaceVLA/smolvla_libero | No disponible en la informacion | Politica VLA base (congelada) sobre LIBERO | No aplica | No disponible en la informacion | Hugging Face |
| Verificadores de otros papers sobre LIBERO | No disponible | Verificacion en tiempo de inferencia | No aplica | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, mas alla de la propia politica SmolVLA congelada que sirve de linea base en la evaluacion.

## Limitaciones y advertencias

- La puntuacion no es una probabilidad calibrada de exito: el paper reporta un error de calibracion esperado de aproximadamente 0,1; la puntuacion solo debe usarse para ordenar candidatos dentro del mismo paso de decision.
- Dependencia de la politica base: el verificador esta entrenado especificamente para SmolVLA (`HuggingFaceVLA/smolvla_libero`) en LIBERO; no se garantiza su transferencia a otras politicas, tareas o entornos.
- Dependencia de extractores externos: requiere DINOv2 ViT-S/14 y los embeddings de lenguaje de SmolVLA, lo que anade dependencias y coste de extraccion de caracteristicas.
- Varianza de evaluacion: un solo test unit varia unos 2,5 puntos porcentuales, por lo que una evaluacion de 400 episodios no basta para comparar dos condiciones.
- Ambito limitado: cubre solo las 40 tareas de LIBERO; no es un modelo general de robotica ni de proposito general.
- Sin capacidades generativas ni de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; el despliegue en produccion requiere validacion propia.
- Riesgo de sobreajuste a las semillas de entrenamiento: aunque los episodios de evaluacion no se usan en entrenamiento, el auto-reentrenamiento iterativo podria introducir sesgos hacia la distribucion de datos recogida con la politica congelada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dow0w/smolvla-libero-test-time-verifier
- Repositorio de codigo (recoleccion de datos, entrenamiento y evaluacion): https://github.com/Dowon-Study/recovering-latent-capability-in-frozen-vision-language-action-policies-via-test-time-verification
- Politica base SmolVLA en LIBERO: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Extractor visual DINOv2 ViT-S/14: https://huggingface.co/facebook/dinov2-small
- Paper: *A Test-Time Verification Model for Robot Manipulation Tasks with Frozen Vision-Language-Action Models* (referenciado en la model card; enlace directo no disponible en la informacion proporcionada)
