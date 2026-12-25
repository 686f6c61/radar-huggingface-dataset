# iMaxxgx/openarm-imager-c2-sim-models

## Resumen

`openarm-imager-c2-sim-models` es un repositorio de checkpoints de política robotica basada en pi0.5 (vision-language-action) ajustados para la tarea "cell imager" sobre el brazo bimanual OpenArm. Lo publica el usuario iMaxxgx en Hugging Face y agrupa varias versiones del mismo pipeline: políticas entrenadas exclusivamente en simulacion (v1, v2 y v4) y una política entrenada con 72 demostraciones reales (30.000 pasos), exportadas a OpenVINO para su uso en el Physical AI Runtime.

El modelo resuelve una tarea concreta de laboratorio: coger una placa de cultivo, introducirla en una maquina para obtener una imagen, interpretar el resultado mostrado en la pantalla del dispositivo (verde/naranja o cian/rojo segun si la muestra esta lista para dividirse o necesita mas tiempo) y depositar la placa en el soporte correspondiente. Se controla con un prompt de texto fijo y tres camaras (`useful_right`, `overhead`, `useful_left`) a 480x640, con 16 articulaciones a 30 Hz.

Su relevancia es practica: documenta de forma inusualmente transparente las tasas de exito en simulacion, las diferencias entre checkpoints y los modos de fallo, ademas de las condiciones exactas de montaje (posiciones de los soportes en milimetros) necesarias para que la politica funcione. Ningun checkpoint ha sido validado aun en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (no se detalla la arquitectura interna en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: tres imagenes 480x640 mas prompt de texto) |
| Tipos de cuantizacion | no disponible (pesos exportados a OpenVINO) |
| Idiomas soportados | no disponible (prompts en ingles) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO (runtime Physical AI); el repo ocupa 31,4 GB |

## Arquitectura y entrenamiento

Las politicas derivan de pi0.5, un modelo vision-language-action, y se exportan a OpenVINO para ejecutarse en el Physical AI Runtime con "real-time chunking" (horizonte, guidance y delay configurables). La observacion combina tres camaras RGB (`overhead`, `useful_left`, `useful_right`) a 480x640 con un prompt textual fijo; la accion es un vector de 16 articulaciones del OpenArm bimanual a 30 Hz.

El entrenamiento varia por checkpoint. v1 se entreno 10.000 pasos (batch 32) con 428 demostraciones simuladas; v2, 20.000 pasos (batch 32) con 479 demostraciones que incluyen recuperaciones de errores; v4, 10.000 pasos (batch 33) sobre demostraciones simuladas nuevas, continuando desde v2 mediante 5.000 pasos en una v3 no publicada, e incorpora un nuevo patron de agarre (la pinza permanece abierta hasta rodear la placa y luego cierra despues), una mano izquierda mas suave, soportes en posiciones variables y datos de camara aerea con iluminacion desde oscura hasta sobreexpuesta. La politica real `imager_real_v1_30k_30000_ov_rtc_noisefix` parte de v4 y se entrena 30.000 pasos (batch 16) con 72 demostraciones reales grabadas por una persona. No se mencionan RLHF, DPO ni datos de preentrenamiento.

## Capacidades

- Generacion de trayectorias de accion para un robot bimanual de 16 articulaciones a 30 Hz a partir de imagenes y texto.
- Interpretacion visual de la pantalla de la maquina (verde/naranja o cian/rojo) para decidir el soporte de destino.
- Manipulacion diestra: apertura y cierre de la maquina, agarre de la placa, empuje de la bandeja y colocacion en soportes.
- Recuperacion de errores en v2, entrenada con demostraciones que incluyen recuperaciones; v2 recupero 9 de 12 ejecuciones tras perder la placa.
- Seguimiento de un prompt fijo en ingles que no debe modificarse.
- Control mediante real-time chunking configurable (horizonte, guidance, delay).
- No dispone de tool calling, agentes multi-paso, capacidades multilingues declaradas ni modos de razonamiento.

## Casos de uso

- Automatizacion de laboratorio con placas de cultivo: la politica ejecuta el ciclo completo de imagen y clasificacion de la muestra si se monta la maquina a 400 mm del centro del robot y los soportes en las posiciones documentadas.
- Integracion en el Physical AI Runtime: los pesos ya estan exportados a OpenVINO y las camaras se ordenan por nombre desde el 28 de octubre de 2026 (physicalai #411), lo que simplifica el despliegue en produccion.
- Validacion en gemelo digital: antes de tocar hardware se puede medir la tasa de exito en simulacion (v2: 47 de 48 con soportes verde/naranja; v4: 18 de 48 con soportes en posiciones aleatorias).
- Prototipado de politicas VLA: el repositorio sirve como linea base reproducible para comparar entrenamiento sim-a-real con 428, 479 o 72 demostraciones.
- Tareas de pick-and-place con verificacion visual intermedia: el bucle "coger placa, pasar por maquina, leer pantalla, depositar" es trasladable a otros flujos con una comprobacion visual entre acciones.
- Investigacion en recuperacion de fallos: v2 demuestra recuperacion tras perder la placa, util para estudiar politicas robustas ante perturbaciones.
- Despliegue en entornos con iluminacion controlada: la politica real fue entrenada con una sola habitacion, una sola posicion de maquina y una sola luz, lo que la hace adecuada para celdas fijas y no para entornos variables.

## Benchmarks y rendimiento

Metricas declaradas por el autor (no son tasas de exito en robot real):

| Checkpoint | Metrica | Valor |
|---|---|---|
| real 30.000 pasos | Error de posicion de la mano a 1,6 s | 14 mm |
| real 10.000 pasos | Error de posicion de la mano a 1,6 s | 17 mm |
| real 30.000 pasos | Aperturas y cierres de pinza predichos | 99,3 % |
| real 10.000 pasos | Aperturas y cierres de pinza predichos | 98,6 % |
| real 30.000 pasos | Soporte correcto | 98 % (cian 100 %, rojo 97 %) |
| real 10.000 pasos | Soporte correcto | 95 % |
| real 30.000 pasos | Ejecuciones completas en simulacion | 3 de 12 |
| real 10.000 pasos | Ejecuciones completas en simulacion | 0 de 12 |
| real 30.000 pasos | Placa caida en simulacion | 4 de 12 |
| real 10.000 pasos | Placa caida en simulacion | 10 de 12 |
| v4 (simulacion) | Ejecuciones completas | 18 de 48 |
| v2 (simulacion, verde/naranja) | Exito | 47 de 48 |
| v2 (simulacion, cian/rojo) | Exito | 33 de 48 |
| v1 (simulacion, verde/naranja) | Exito | 36 de 48 |
| v1 (simulacion, cian/rojo) | Exito | 35 de 48 |

Las metricas de los modelos reales se midieron sobre 8 demostraciones no vistas y comparan el movimiento planificado con el grabado. Las pruebas en simulacion de v1 y v2 usan los mismos 48 layouts fuera del entrenamiento. La simulacion no ha demostrado predecir el exito en el robot real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio de 31,4 GB incluye varios checkpoints, no un unico modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al ejecutarse en OpenVINO, depende de la plataforma Physical AI Runtime.
- Opciones de despliegue: Physical AI Runtime con pesos OpenVINO y real-time chunking; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica control a 30 Hz, pero sin mediciones de inferencia.
- Configuracion de chunking sugerida para la politica real: horizonte 25, guidance 5, delay 3 pasos (sin ajustar para ese checkpoint). En v1 y v2 se probo horizonte 15; en v4, horizonte 25, y con horizonte 15 un checkpoint anterior de 5.000 pasos se congelaba a menudo antes de abrir la maquina.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de modelos comparables (otros VLA como pi0.5 base, OpenVLA o RT-2) con parametros, contexto, rendimiento o licencia contrastables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenArm imager C2 (este repo) | no disponible | no disponible | 47 de 48 en simulacion (v2, verde/naranja) | no disponible | Hugging Face, OpenVINO |
| Alternativas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ningun checkpoint, incluido el entrenado con datos reales de 30.000 pasos, ha sido probado aun en un robot real.
- Dependencia estricta del montaje: v1 y v2 solo conocen una disposicion de soportes (verde/cian a 125 mm al frente y 185 mm a la derecha; naranja/rojo a 65 mm al frente y 325 mm a la derecha, con tolerancia de 15 mm); v4 permite posiciones variables con centros separados al menos 146 mm y a 190 mm o mas a la derecha.
- El prompt debe usarse sin cambios; la redaccion difiere entre versiones (verde/naranja en v1 y v2, cian/rojo en v4 y en la politica real).
- Los nombres de camara (`useful_right`, `overhead`, `useful_left`) son obligatorios; en runtimes anteriores al 28 de octubre de 2026 deben listarse en ese orden.
- Sesgo de dominio: la politica real se entreno con 72 demostraciones de una sola habitacion, una sola posicion de maquina y una sola iluminacion; en simulacion, cambios de luz impidieron a menudo que la version de 10.000 pasos arrancara.
- Modos de fallo conocidos: dejar caer la placa al recogerla o al colocarla en la bandeja (4 de 12 en la politica real; 10 de 12 a 10.000 pasos), abrir y cerrar la maquina repetidamente, y en v4 la mano izquierda deja de empujar la bandeja 1 a 15 mm antes de introducirla del todo (23 de 30 fallos).
- v2 con soportes cian/rojo falla principalmente en el cian (10 de 24 completadas frente a 23 de 24 en rojo) porque ambas politicas se entrenaron solo con verde y naranja.
- Restricciones de licencia para uso comercial: no disponible; la licencia no aparece en la informacion proporcionada, por lo que no puede asumirse su reutilizacion comercial.
- Los datos de camara y las posiciones de seguridad requieren supervision humana: el autor recomienda mantener la mano en la parada de emergencia y comprobar camaras y posicion de la maquina antes de la primera ejecucion.
- Riesgo de alucinacion visual en la lectura de la pantalla del dispositivo; la politica depende de los colores propios de la pantalla y de la ausencia de film.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iMaxxgx/openarm-imager-c2-sim-models
- Dataset de v1: https://huggingface.co/datasets/iMaxxgx/openarm-imager-c2-sim-v1
- Referencia al runtime Physical AI (issue #411, orden de camaras por nombre): physicalai #411, sin URL disponible en la informacion proporcionada.
