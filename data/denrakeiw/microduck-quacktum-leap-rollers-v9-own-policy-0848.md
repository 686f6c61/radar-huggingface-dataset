# DenRakEiw/microduck-quacktum-leap-rollers-v9-own-policy-0848

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v9-own-policy-0848` es una política de control entrenada por refuerzo para el robot microduck de Pollen Robotics, en su variante con ruedas (rollers). La publica el usuario DenRakEiw como entrada de la competición "Arena" del proyecto, con un tiempo declarado de 0,848 s sobre las cinco salidas oficiales. No es un modelo de lenguaje: es un artefacto de robótica que se carga en una ranura de política del daemon del robot y se ejecuta a 50 Hz con observaciones de 61 dimensiones y 14 acciones.

El autor indica que la red entrenada (capas ocultas de 384 y 256 unidades, con entradas adicionales de velocidad, altura, distancia y giro de rueda) no está incluida en el repositorio: el fichero publicado replica cinco trayectorias grabadas que se reconocen por la pose de salida, y desde cualquier otra pose entra en juego una red de marcha anterior no entrenada con ruedas. El modelo base declarado es `a1rb4Ck/microduck-roller-2m`, usado como profesor para aprender a rodar; después se afinó con PPO en una copia GPU de la física de la Arena.

Es relevante ahora como ejemplo temprano de políticas publicadas en Hugging Face para un robot open source de bajo coste, con un formato de intercambio (ONNX más manifiesto JSON) y reglas de competición que limitan el uso a simulación. Su fecha de creación es el 28 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control (capas ocultas de 384 y 256 según la model card); tipo exacto no disponible |
| Parametros totales | No disponible; el tamaño del repositorio es de 0,0 GB (ONNX, sin pesos de la red entrenada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política perpetua por control de 61-D de observación a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; `manifest.json` acorde al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card describe una red de política con dos capas ocultas de 384 y 256 unidades que, además de la observación estándar de 61 dimensiones, recibe velocidad, altura, distancia y giro de rueda. El entrenamiento se hizo en dos fases: primero la red aprendió a rodar en el modo "gait" de `a1rb4Ck/microduck-roller-2m`, que actúa únicamente como profesor (sin usar las tablas grabadas de ese repositorio); después se afinó para ganar velocidad con PPO en una copia GPU de la física de la Arena. Parte del entrenamiento usó como referencia de ritmo (distancia sobre tiempo) la entrada anterior `quacktum-leap-rollers-v1-0883`, a su vez un remix de ejecuciones públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz, y más tarde la de `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ambos casos se usó solo el ritmo, no las acciones grabadas. La idea de mantenerse erguido durante el arranque en lugar de agacharse proviene de observar a esa segunda política.

Hay dos caveats técnicos relevantes. Primero, la red entrenada no se distribuye porque la Arena no expone a las entradas la velocidad, la altura y la distancia que necesita: el fichero publicado reproduce cinco trayectorias grabadas deducidas de la pose de salida, y desde cualquier otra pose recurre a una red de marcha anterior no entrenada con ruedas. Segundo, el propio autor señala que el código se escribió con agentes de IA y que la exportación proviene de un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452` del repositorio `pollen-robotics/microduck_rl`).

## Capacidades

- Control de locomoción sobre ruedas (rollers) para el robot microduck, a 50 Hz, con observaciones de 61 dimensiones y 14 acciones.
- Política perpetua: se ejecuta de forma continua hasta que se le envía una orden de parada.
- Reconocimiento de las cinco posiciones de salida oficiales de la Arena, a partir de la pose de inicio.
- Normalización de observaciones integrada en `policy.onnx`, de modo que se alimentan observaciones en bruto.
- Cumplimiento del manifiesto de políticas de microduck en su esquema 2, cargable en una ranura mediante `robotctl policy load`.
- No dispone de generación de texto, visión, tool calling, capacidades multilingües ni razonamiento multi-paso: es exclusivamente un controlador motor.

## Casos de uso

- Competición simulada en la Arena: la política cubre las cinco salidas oficiales con un tiempo declarado de 0,848 s y se carga como entrada que se compara con otras políticas de la misma categoría.
- Referencia de profesor para entrenar nuevas políticas: el autor permite explícitamente usar esta política como profesor sin condiciones, de modo que un equipo puede inicializar su propio entrenamiento de ruedas a partir de ella.
- Banco de pruebas de física en GPU: la copia de la física de la Arena usada para el PPO a 50 Hz sirve para medir velocidad, altura y distancia en entornos de simulación antes de tocar hardware.
- Validación del daemon y del firmware: al cargarse con `robotctl policy load` y un manifiesto de esquema 2, puede emplearse para verificar el flujo de carga de políticas, el normalizador integrado y la frecuencia de control de 50 Hz.
- Aprendizaje de tacto en el arranque: la variante de arranque erguido frente a agachado documentada en la model card sirve como punto de partida para estudiar estrategias de arranque en ruedas.
- Replicación de resultados experimentales: al haber códigos de repositorio, rama y commit, se puede reproducir la tubería de entrenamiento PPO sobre el modelo base `a1rb4Ck/microduck-roller-2m`.
- Investigación sobre transferencia desde simulación: las trayectorias grabadas y el modo "gait" pueden analizarse para estudiar la brecha entre simulación y robot real, aunque el propio autor avisa de que no es para un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es un tiempo de 0,848 s sobre las cinco salidas oficiales de la Arena, en simulación.

## Requisitos de hardware

- Inferencia en robot: el artefacto publicado es un ONNX de una red de 384 y 256 unidades ocultas; la RAM y la VRAM exactas no están disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: no disponible; por el tamaño de la red, es esperable que quepa en hardware de consumo, pero no hay datos que lo respalden en la model card.
- Despliegue: carga en la ranura de política del daemon de microduck con `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v9-own-policy-0848`; inferencia a 50 Hz. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: la frecuencia de control especificada es de 50 Hz (20 ms por paso); no se detallan latencias medidas ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-rollers-v9-own-policy-0848` | Política RL para microduck con ruedas (Arena) | Red de 384/256 según model card; pesos no incluidos | No aplica (control a 50 Hz) | 0,848 s en las cinco salidas oficiales, simulación | No disponible | ONNX y manifiesto en Hugging Face |
| `a1rb4Ck/microduck-roller-2m` | Modelo base y profesor para el anterior | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| `DenRakEiw/quacktum-leap-rollers-v1-0883` | Entrada anterior de la Arena, remix de ejecuciones públicas | No disponible | No aplica | Ritmo de referencia para el v9; tiempo no disponible | No disponible | No disponible en la información proporcionada |
| `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` | Política de ruedas usada como referencia de ritmo | No disponible | No aplica | No disponible | No disponible | Hugging Face |

La comparación es desigual porque solo el modelo v9 publica un tiempo concreto (0,848 s) y porque los datos de licencia, parámetros y rendimiento de las alternativas no figuran en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de texto: no aplica ninguno de los usos habituales de dichos modelos.
- La red entrenada no se incluye en el repositorio; el fichero fundamentalmente replica cinco ejecuciones grabadas reconocidas por la pose de salida.
- Fuera de las cinco salidas oficiales, toma el control una red de marcha anterior no entrenada con ruedas, con comportamiento desconocido sobre rollers.
- Declarado explícitamente como solo simulación y no apto para un robot real.
- Licencia no disponible: no se puede confirmar el uso comercial. La única regla indicada es "de palabra": si solo se pule, edita o empalma las ejecuciones grabadas, el resultado debe llamarse "DenRakEiw's Unpaid Intern". Usar la política como profesor es libre, sin condiciones.
- Sesgos y alucinaciones: no aplica el concepto de alucinación; no hay datos sobre sesgos porque no hay datos de entrenamiento extensos documentados.
- Integridad de los resultados: el código se escribió con agentes de IA y la exportación proviene de un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), lo que reduce la reproducibilidad.
- Reputación del artefacto: 0 descargas y 0 "likes" en el momento de la consulta, creado y actualizado el 28 de diciembre de 2026.
- Aviso de la model card: recomienda no usar la política en un robot real; cualquier despliegue físico quedaría fuera del alcance declarado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v9-own-policy-0848
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`, commit `6c0b5d452`): https://github.com/pollen-robotics/microduck_rl
- Entrada anterior del mismo autor (citada en la model card): https://huggingface.co/DenRakEiw/quacktum-leap-rollers-v1-0883
- Política usada como referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
