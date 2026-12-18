# Eurong2/rldx2-openarm-v5sq20

## Resumen

RLDX-2 OpenArm policies (v5sq20) es un conjunto de politicas de robotica bimanual publicadas por el usuario Eurong2 sobre el backbone Cosmos3-Nano, adaptadas mediante fine-tuning a la plataforma OpenArm. El modelo genera comandos de articulacion de 28 dimensiones en secuencias de 32 pasos a 20 Hz, es decir, una politica de control de accion continua para tareas de pick-and-place con dos brazos. El problema que resuelve es el control visuomotor de un manipulador bimanual a partir de observaciones RGB (y opcionalmente un render del robot), sin necesidad de disenar controladores especificos por tarea.

El repositorio agrupa tres ejecuciones de entrenamiento (60k pasos, batch 32) que difieren en la entrada de la politica: solo RGB, RGB mas render del robot, y RGB actual mas render del robot. Se publican checkpoints intermedios cada 10k pasos de las ejecuciones que siguen entrenando. El entrenamiento combina 7.412 episodios simulados de pick-and-place generados con aumento de posicion v5 (como maximo 20 episodios por cuadrado de 5 cm x 5 cm de posicion inicial) con 348 episodios reales de teleoperacion muestreados al 10 %.

La relevancia actual es de nicho: se trata de un artefacto de investigacion en robotica, no de un modelo de lenguaje, con un tamano de repositorio de 666,2 GB y sin descargas ni likes en el momento de la consulta. No hay informacion publicada sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Cosmos3-Nano con fine-tuning como politica visuomotora (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato DCP, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | DCP (.metadata + ficheros `__*_0.distcp`) |
| Dimension de accion | 28 comandos de articulacion (bimanual) |
| Horizonte de prediccion | 32 pasos a 20 Hz |
| Entradas de la politica | RGB (y render del robot en las ejecuciones `oursie` y `rgbcurie`) |
| Tamano del repositorio | 666,2 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Cosmos3-Nano y se fine-tunea como politica de control para el robot OpenArm. La salida es un tensor de acciones de forma [32, 28]: 32 pasos temporales a 20 Hz con 28 comandos de articulacion por paso, lo que cubre 1,6 segundos de trayectoria por inferencia. Las tres ejecuciones publicadas se diferencian en la modalidad de entrada: `oa_v5sq20_v3_norender_rel_b32_60k` usa solo RGB; `oa_v5sq20_v3_oursie_rel_b32_60k` anade un render del robot; `oa_v5sq20_v3_rgbcurie_rel_b32_60k` usa RGB actual mas render del robot. Todas se entrenaron 60k pasos con batch 32.

Los datos de entrenamiento son 7.412 episodios simulados de pick-and-place con aumento de posicion v5: el objeto puede aparecer en cualquier punto de la mesa con x entre 0,15 y 0,55 m e y de +-0,20 m, con el contenedor arriba o a la derecha, y con un maximo de 20 episodios por (objeto, posicion de contenedor) dentro de cada cuadrado de 5 cm x 5 cm. A esto se suman 348 episodios reales de teleoperacion (`openarm_teleop_v3`) muestreados al 10 %. El aumento de imagen aplicado en entrenamiento (solo split de train, un sorteo por clip) es un recorte de area 0,9 en posicion aleatoria reescalado al tamano original, con brillo, contraste y saturacion escalados cada uno por U(0,8, 1,2) (`OA_RGB_AUG=crop_weak`). El servidor de politica aplica por su cuenta el recorte central de 0,9, por lo que debe enviarse la imagen completa de camara. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de comandos de articulacion bimanual de 28 dimensiones en secuencias de 32 pasos a 20 Hz.
- Control visuomotor de pick-and-place a partir de imagenes RGB.
- Soporte opcional de render del robot como entrada adicional en las ejecuciones `oursie` y `rgbcurie`.
- Modo target-aux en las ejecuciones `target_aux`: con `OA_TARGET_AUX=1` y `OA_TARGET_MODE` en `corners`, `centre` o `mask` se activa una rama auxiliar de objetivo.
- Servidor HTTP de inferencia (`policy_server_openarm.py`) con endpoint `POST /act` que acepta RGB en base64, estado de 28 dimensiones y caption.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Control de pick-and-place simulado en OpenArm: la politica recibe la imagen RGB de la camara y devuelve 32 comandos de articulacion a 20 Hz, suficiente para ejecutar un ciclo de agarre y colocacion en un entorno simulado con objetos en la mesa.
- Transferencia sim-a-real con teleoperacion: los 348 episodios reales muestreados al 10 % permiten evaluar la brecha de dominio entre simulacion y robot fisico antes de desplegar en hardware.
- Evaluacion de aumento de posicion: las ejecuciones v5sq20 permiten medir la robustez de la politica frente a la posicion inicial del objeto, ya que el entrenamiento cubre explicitamente una rejilla de 5 cm x 5 cm en x 0,15-0,55 m e y +-0,20 m.
- Servido remoto de politica: el servidor HTTP expone `POST /act` con RGB en base64 y estado de 28 dimensiones, lo que permite integrar la politica en un bucle de control externo que envia observaciones y ejecuta las acciones devueltas.
- Comparativa de modalidades de entrada: las tres ejecuciones (solo RGB, RGB mas render, RGB actual mas render) permiten medir el impacto de anadir el render del robot en el exito de la tarea.
- Investigacion en politicas visuomotoras bimanuales: el repositorio publica checkpoints intermedios cada 10k pasos de las ejecuciones en curso, util para estudiar la evolucion del aprendizaje y la estabilidad del entrenamiento.
- Rama target-aux: con `OA_TARGET_AUX=1` y modo `corners`, `centre` o `mask` se puede condicionar la politica a la localizacion del objetivo, util para tareas donde el objeto destino se especifica externamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 666,2 GB, pero no se indica el tamano de un checkpoint individual ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` del repositorio `https://github.com/EuroMinyoung186/openarm-mine`, invocado con `.venv/bin/python rj/policy_server_openarm.py <run dir> <iter> <port> [num_steps=4] [guidance=3.0]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de robotica bimanual ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los pesos.
- El modelo es una politica de robotica, no un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; el campo `caption` del endpoint `/act` es una entrada adicional no documentada en detalle.
- Dominio de tarea muy restringido: pick-and-place bimanual con objetos en una mesa de x 0,15-0,55 m e y +-0,20 m; no hay evidencia de generalizacion fuera de ese rango.
- Entrenamiento mayoritariamente simulado (7.412 episodios simulados frente a 348 reales al 10 %): riesgo de brecha sim-a-real no cuantificada en la informacion disponible.
- El servidor aplica un recorte central de 0,9 sobre la imagen; enviar una imagen ya recortada degradaria la entrada respecto al entrenamiento.
- Los checkpoints se publican en formato DCP (`.metadata` + `__*_0.distcp`), no en safetensors ni GGUF, lo que complica su carga fuera del codigo del autor.
- El `config.yaml` de cada ejecucion contiene rutas de cluster (checkpoint base, VAE, `OA_INDEX`), por lo que la reproducibilidad fuera de ese entorno no esta garantizada.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la generacion de trayectorias invalidas o inseguras para el robot, sin mecanismo de seguridad documentado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-v5sq20
- Codigo: https://github.com/EuroMinyoung186/openarm-mine
- Model card del autor: incluida en la pagina de Hugging Face del repositorio
