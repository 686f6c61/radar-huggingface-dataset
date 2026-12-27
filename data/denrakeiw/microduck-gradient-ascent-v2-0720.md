# DenRakEiw/microduck-gradient-ascent-v2-0720

## Resumen

`DenRakEiw/microduck-gradient-ascent-v2-0720` es una política de control por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw como fine-tuning de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. En lugar de un modelo de lenguaje, se trata de un artefacto de robótica: un fichero ONNX que emite 14 acciones de control a 50 Hz a partir de una observación de 61 dimensiones, empaquetado con un `manifest.json` conforme al esquema 2 del manifiesto de políticas del demonio microduck.

La model card declara que la red entrenada por el autor es más pequeña que la base (dos capas ocultas de 256 unidades) y añade entradas de altura, velocidad y distancia, con un entrenamiento inicial de locomoción heredado de la política de dafrost22 seguido de ajuste con PPO para maximizar velocidad en una réplica GPU de la física de la Arena. Sin embargo, el fichero publicado **no contiene** esa red: reproduce cinco carreras grabadas de la Arena reconocidas por la pose inicial, y para cualquier otro arranque recurre a una red anterior llamada `songkran-duck_6027`.

Es relevante ahora porque el repositorio tiene 0 descargas, 0 likes y un tamaño declarado de 0.0 GB, y porque la propia model card restringe su uso a simulación ("not for a real robot") pese a incluir un comando de carga en robot físico. Para evaluar la política conviene tratar la ficha como un caso de artefacto experimental con trazabilidad incompleta (checkout con cambios sin confirmar en la rama `denrakeiw-070`, commit `6c0b5d452`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de dos capas ocultas de 256 unidades (según model card; la red no se incluye en el fichero publicado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control perpetua, sin ventana de contexto; ejecución a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |
| Espacio de observacion | 61 dimensiones (normalizador integrado en el ONNX) |
| Espacio de acciones | 14 acciones |
| Frecuencia de control | 50 Hz |
| Modelo base | dafrost22/microduck-rosscomp-hill-get-your-own-policy (relación: finetune) |
| Repositorio de entrenamiento | pollen-robotics/microduck_rl, rama `denrakeiw-070`, commit `6c0b5d452` |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

La card describe una red más pequeña que la de la política base, con dos capas ocultas de 256 unidades, que además de la observación estándar consume altura, velocidad y distancia. El proceso fue en dos fases: primero aprendió a caminar tomando como punto de partida la red publicada por dafrost22 (cuya card invita a seguir entrenando desde ella), y después se ajustó con PPO para ganar velocidad en una copia en GPU de la física de la Arena. El autor indica que el código se escribió con agentes de IA y que no se reutiliza ninguna carrera grabada por dafrost22, ni entera ni parcialmente.

El punto crítico es que el artefacto publicado no corresponde a esa descripción: la model card afirma explícitamente que "the trained network itself is not in this file" porque la Arena no proporciona las entradas de altura, velocidad y distancia que la red necesita. El fichero contiene la reproducción de cinco carreras oficiales reconocidas por la pose de arranque, y recurre a la política anterior `songkran-duck_6027` para cualquier otro estado inicial. La card también indica que las carreras se aceleraron mediante una búsqueda propia sobre las grabaciones. No hay información sobre tokens, composición de datos, RLHF/DPO ni innovaciones de decodificación, al no tratarse de un modelo de lenguaje.

## Capacidades

- Locomoción cuadrúpeda: política perpetua que ejecuta una marcha cargada en una ranura de política y se mantiene activa hasta que se le indique lo contrario.
- Control a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Reproducción de cinco trayectorias grabadas en la Arena, identificadas por la pose inicial.
- Conmutación a la política `songkran-duck_6027` para arranques distintos de los cinco reconocidos.
- Normalización de observaciones integrada en `policy.onnx`, de modo que se alimentan observaciones en bruto.
- Sin capacidades de texto, visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo: no es un modelo generativo de lenguaje.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: cargar el fichero en un entorno que replique la física de la Arena para comparar tiempos de las cinco carreras oficiales frente a otras entradas, teniendo en cuenta que el resultado es una reproducción de grabaciones y no una política generalizable.
- Punto de partida para seguir entrenando: la card invita a usar el artefacto como material docente ("as a teacher, go ahead, no strings attached"), por lo que sirve para inicializar o inspirar políticas propias, aunque la red real descrita no esté incluida.
- Docencia y divulgación sobre RL aplicado a robótica: ejemplo reproducible de flujo PPO sobre el entorno `pollen-robotics/microduck_rl` con exportación a ONNX y manifiesto de política.
- Integración en el pipeline del demonio microduck: el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v2-0720` permite validar el formato de manifiesto y el flujo de carga, aunque la card advierte que la entrada es solo de simulación.
- Pruebas de compatibilidad de formato: útil para verificar que un consumidor de manifiestos de esquema 2 y de ONNX con normalizador embebido funciona correctamente.
- Remezcla y empalme de trayectorias: el autor permite pulir, editar o empalmar las carreras grabadas, con la regla de honor de nombrar la política resultante "DenRakEiw's Unpaid Intern".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La card solo aporta el tiempo de la entrada en la Arena (0.720 s en el identificador `0720`, correspondiente a las cinco carreras grabadas y aceleradas con búsqueda propia) y no ofrece métricas comparativas de locomoción, recompensa ni robustez.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB y la red descrita (dos capas ocultas de 256 unidades) es de muy baja complejidad, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible. La inferencia de una red de este tamaño es viable en CPU; el entrenamiento con PPO se realizó en una copia de la física en GPU.
- Cabe en GPU de consumo: previsiblemente sí, dada la arquitectura descrita, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime ONNX genérico y el demonio microduck mediante `robotctl policy load`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms por paso); no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v2-0720 | Política RL para microduck (ONNX + manifiesto) | no disponible | no aplica | 0.720 s en la Arena (reproducción de grabaciones) | no disponible | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL base para microduck | no disponible | no aplica | no disponible | no disponible | Hugging Face (modelo base de este fine-tuning) |
| songkran-duck_6027 | Política RL anterior del mismo autor | no disponible | no aplica | no disponible | no disponible | Referenciada en la card; no se enlaza |

## Limitaciones y advertencias

- El fichero publicado no contiene la red entrenada: solo reproduce cinco carreras grabadas reconocidas por la pose inicial, por lo que no es una política generalizable a estados arbitrarios.
- Uso declarado solo en simulación ("Arena entry, simulation only, not for a real robot"), en contradicción aparente con el comando de carga en robot incluido en la card; no debe desplegarse en hardware físico.
- La licencia no está indicada en el repositorio: no hay base legal explícita para uso comercial, más allá de la invitación informal del autor a usarlo como material docente o remezclarlo.
- Existe una regla de "honor" del autor: si se pulen, editan o empalman las carreras grabadas, la política resultante debe llamarse "DenRakEiw's Unpaid Intern". No es una cláusula de licencia formal, pero conviene tenerla en cuenta.
- Trazabilidad incompleta: el artefacto se exportó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`).
- Las carreras fueron aceleradas con una búsqueda propia sobre grabaciones, por lo que los tiempos de la Arena no reflejan el comportamiento de una política entrenada en tiempo real.
- El código se escribió con agentes de IA según el autor; sin auditoría independiente del pipeline de entrenamiento ni de las grabaciones.
- Sin datos de sesgo, alucinación o cobertura lingüística por no ser un modelo de lenguaje; los riesgos relevantes son de seguridad robótica y de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v2-0720
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio microduck (no se proporciona URL directa)
