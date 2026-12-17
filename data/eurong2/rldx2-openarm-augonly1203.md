# Eurong2/rldx2-openarm-augonly1203

## Resumen

RLDX-2 OpenArm es un conjunto de políticas de robótica (checkpoints de un modelo de difusión para control robótico) publicadas por el usuario Eurong2 en Hugging Face, derivadas del modelo base RLDX-2 (release 2026-11) con backbone Cosmos3-Nano. El modelo está ajustado (fine-tuned) como política bimanual para el robot OpenArm, generando comandos articulares de 28 dimensiones en secuencias de 32 pasos a 20 Hz. El entrenamiento se realizó durante 60.000 pasos con batch 32 sobre 2.467 episodios.

El problema que resuelve es el control de manipulación robótica pick-and-place mediante políticas de imitación entrenadas con datos simulados (augmentación por posición) y 348 episodios reales de teleoperación (openarm_teleop_v3). Es relevante porque documenta una receta concreta de aumento de datos por reubicación del objeto en la mesa y explora variantes con render del robot y cabezas auxiliares de objetivo (centre, corners, mask), lo que permite comparar configuraciones de entrada y supervisión auxiliar en un mismo repositorio.

El repositorio ocupa 1142,3 GB e incluye múltiples runs de entrenamiento con checkpoints intermedios cada 10.000 pasos. No se proporcionan resultados de benchmarks ni métricas de éxito en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para políticas robóticas (RLDX-2) con backbone Cosmos3-Nano |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (política de control; entrada por paso de observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | DCP (Distributed Checkpoint): `.metadata` + `__*_0.distcp` |

## Arquitectura y entrenamiento

RLDX-2 es un modelo de difusión para generación de acciones robóticas construido sobre el backbone Cosmos3-Nano. La política produce comandos articulares de 28 dimensiones en secuencias de 32 pasos a 20 Hz, con opción de condicionamiento por imagen RGB y, en algunas variantes, por un render del robot. El servidor de políticas admite parámetros de inferencia `num_steps` (por defecto 4) y `guidance` (por defecto 3,0), coherentes con muestreo por difusión con guiado.

El entrenamiento se realizó durante 60.000 pasos con batch 32 sobre 2.467 episodios: episodios simulados de pick-and-place generados únicamente por augmentación de posición (v4: demos fuente reproducidas con el objeto desplazado por toda la mesa y el contenedor en la posición central, con un máximo de 15 episodios por celda de 1 cm x 1 cm), más 348 episodios reales de teleoperación (openarm_teleop_v3). Se aplicó augmentación de imagen en el split de entrenamiento, un recorte de área 0,9 en posición aleatoria reescalado y variaciones de brillo, contraste y saturación escaladas por U(0,8, 1,2) (`OA_RGB_AUG=crop_weak`). El servidor de políticas aplica por su cuenta el recorte central 0,9, por lo que debe enviarse la imagen completa de cámara.

El repositorio incluye ocho runs con distintas configuraciones de entrada y supervisión: solo RGB; RGB más render del robot; y variantes con cabezas auxiliares de objetivo (`centre`, `corners`, `mask`) que se sirven desde `target_aux/` activando `OA_TARGET_AUX=1` y `OA_TARGET_MODE`. Los checkpoints se guardan cada 10.000 pasos.

## Capacidades

- Generación de acciones robóticas: comandos articulares de 28 dimensiones en secuencias de 32 pasos a 20 Hz para el robot bimanual OpenArm.
- Control pick-and-place: política entrenada para recoger y colocar objetos sobre una mesa con contenedor en posición central.
- Condicionamiento multimodal: entrada RGB y, en las variantes correspondientes, render del robot.
- Supervisión auxiliar de objetivo: cabezas auxiliares opcionales para centro, esquinas o máscara del objeto objetivo.
- Inferencia configurable: número de pasos de difusión y escala de guiado ajustables en el servidor de políticas.
- Servicio HTTP: endpoint `POST /act` que acepta lotes de observaciones (imagen RGB en base64, estado de 28 dimensiones, caption y render opcional) y devuelve las acciones.
- No dispone de capacidades de lenguaje, visión general, tool calling ni razonamiento multi-paso; es un modelo específico de control robótico.

## Casos de uso

- Manipulación pick-and-place en laboratorio: desplegar el checkpoint de 60.000 pasos con entrada RGB para controlar el robot OpenArm en tareas de recogida y colocación sobre mesa, aprovechando el entrenamiento con augmentación de posición que cubre todo el espacio de trabajo.
- Evaluación de augmentación de datos por posición: comparar el run `norender` frente al run con render del robot para medir el impacto de la representación visual en el éxito de la política.
- Investigación en cabezas auxiliares de objetivo: usar las variantes `tgtcentre`, `tgtcorners` y `tgtmask` para estudiar si la supervisión auxiliar de localización del objeto mejora la precisión de colocación.
- Integración en pipelines de simulación: servir la política mediante `rj/policy_server_openarm.py` y conectar el endpoint `/act` a un entorno simulado para validar checkpoints intermedios antes de desplegarlos en hardware real.
- Transferencia sim-a-real: combinar los episodios simulados con los 348 episodios reales de teleoperación para ajustar una política que opere en el robot físico con el mismo formato de observación.
- Control bimanual a 20 Hz: emplear la salida de 32 pasos por inferencia para reducir la frecuencia de llamadas al servidor manteniendo el control en tiempo real del robot.
- Reproducción de experimentos: el repositorio incluye `config.yaml` por run e índices de episodios (`openarm_index/`), lo que permite repetir el entrenamiento y auditar las configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de simulación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1142,3 GB, pero corresponde al conjunto de todos los runs y checkpoints, no al tamaño de un checkpoint individual.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas propio (`rj/policy_server_openarm.py`) con endpoint HTTP `POST /act`; los pesos están en formato DCP (Distributed Checkpoint), orientado a entrenamiento distribuido, no a GGUF ni llama.cpp.
- Latencia y throughput: no disponibles; el servidor admite `num_steps=4` por defecto, lo que reduce el coste de muestreo por difusión, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados ni especificaciones de políticas robóticas comparables (por ejemplo, otras políticas de difusión para robots bimanuales), por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Sin métricas de rendimiento: no hay tasas de éxito ni evaluaciones publicadas que permitan estimar la fiabilidad de la política.
- Dominio restringido: entrenado exclusivamente para pick-and-place sobre mesa con contenedor en posición central; no hay evidencia de generalización a otras tareas, objetos o entornos.
- Dependencia de la configuración de cámara: el servidor aplica un recorte central 0,9, por lo que enviar imágenes ya recortadas degradaría la entrada; debe enviarse la imagen completa.
- Pesos en formato DCP: requieren el código de servicio y las rutas de configuración (`config.yaml` con rutas de clúster, checkpoint base, VAE y `OA_INDEX`), lo que complica el despliegue fuera del entorno original.
- Checkpoints intermedios: muchos runs solo tienen checkpoints parciales (10k, 20k, 30k, 50k) y no el de 60.000 pasos, lo que limita la comparación justa entre variantes.
- Riesgo de sobreajuste a la augmentación: el entrenamiento usa un máximo de 15 episodios por celda de 1 cm x 1 cm y solo 348 episodios reales, lo que puede reducir la diversidad efectiva de la política.
- Sin información sobre sesgos ni comportamiento fuera de distribución: no se documentan fallos, modos de error ni límites de seguridad para operación con hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-augonly1203
- Código: https://github.com/EuroMinyoung186/openarm-mine
