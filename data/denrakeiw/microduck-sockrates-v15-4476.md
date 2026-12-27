# DenRakEiw/microduck-sockrates-v15-4476

## Resumen
microduck-sockrates-v15-4476 es una politica de control para el robot cuadrupedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y exportada en formato ONNX. La desarrolla el usuario DenRakEiw como una variante (finetune) de jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a, y se enmarca en una cadena de remezclas de politicas de locomocion para la prueba de simulacion "sock heist" del ecosistema microduck.

El modelo resuelve un problema muy concreto: ejecutar una politica perpetua a 50 Hz que consume observaciones de 61 dimensiones y produce 14 acciones. Se trata de un remix que codifica cinco cintas de acciones fijas, una por semilla oficial, reconocidas a partir de la pose inicial, con tiempos de ejecucion alrededor de 4.3-4.78 segundos. La relevancia es acotada: es una entrada de competicion/arena en simulacion, explicitamente no destinada a un robot real, con 0 descargas y 0 likes en el momento de la consulta.

No hay informacion sobre arquitectura de red, numero de parametros, contexto, idiomas ni licencia en la model card; el unico dato estructural disponible es el formato ONNX y las dimensiones de observacion (61) y accion (14).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de RL exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (observacion de 61 dimensiones por paso, 50 Hz) |
| Tipos de cuantizacion | No disponible (exportado en ONNX sin cuantizacion documentada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna de la red. Se sabe que es una politica perpetua para el microduck, con 61 dimensiones de observacion y 14 acciones a 50 Hz, y que el normalizador de observaciones esta integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

El entrenamiento es por aprendizaje por refuerzo, pero la informacion disponible indica que el resultado es un remix que reconoce la pose inicial y reproduce cinco cintas de acciones fijas (una por semilla oficial): semillas 1 (4.300 s) y 4 (4.450 s) heredadas sin cambios de jrubiosainz, semilla 3 (4.375 s) modificada, y semillas 2 (4.780 s) y 5 (4.475 s) mejoradas en un paso de 5 ms cada una. Para cualquier otra pose de inicio, el modelo recurre a una red anterior propia llamada songkran-duck_6027. La card indica que el codigo se escribio con agentes de IA y agradece a rumezhak, jrubiosainz, alinalabaz y dafrost22, entre otros.

## Capacidades
- Control de locomocion perpetua del robot microduck en simulacion, a 50 Hz.
- Reconocimiento de la pose inicial para seleccionar una de cinco cintas de acciones fijas.
- Ejecucion de politicas de gait (marcha) cargadas en un slot de politica del demonio `robotctl`.
- Inferencia en ONNX con normalizador de observaciones integrado.
- Fallback a la red songkran-duck_6027 para poses de inicio no reconocidas.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision, tool calling ni agentes.

## Casos de uso
- Evaluacion en la arena de simulacion "sock heist": el modelo se carga como entrada y ejecuta una carrera cronometrada sobre cada semilla oficial, util para comparar tiempos entre politicas.
- Carga dinamica en un slot de politica del demonio: mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v15-4476` se despliega como una marcha perpetua en el microduck simulado.
- Reproduccion de tiempos de referencia: sirve como linea base para medir mejoras posteriores sobre los 4.3-4.78 s documentados por semilla.
- Estudio de tecnicas de remezcla de politicas RL: permite analizar como se combinan cintas de acciones heredadas de distintas politicas en un unico checkpoint.
- Pruebas de integracion del manifiesto de politicas: el `manifest.json` sigue el esquema 2 de `docs/policy-manifest.md`, util para validar el pipeline de carga del demonio.
- Benchmarking de inferencia ONNX a 50 Hz: permite medir latencia de ejecucion de la politica en el bucle de control del simulador.
- Experimentacion en entornos de investigacion con microduck_rl: base para finetunes adicionales sobre la rama `denrakeiw-070`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los tiempos de finalizacion por semilla:

| Semilla | Tiempo (s) | Origen |
|---|---|---|
| 1 | 4.300 | jrubiosainz (sin cambios) |
| 2 | 4.780 | mejorada en 5 ms por DenRakEiw |
| 3 | 4.375 | modificada por DenRakEiw |
| 4 | 4.450 | jrubiosainz (sin cambios) |
| 5 | 4.475 | mejorada en 5 ms por DenRakEiw |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el repo ocupa 0.0 GB en Hugging Face y solo contiene el ONNX; no se publican dimensiones de la red).
- GPU recomendadas: no disponible; al ser una politica de RL ligera para microduck, presumiblemente cabe en CPU, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado, pero el tamano del artefacto (repo de 0.0 GB) sugiere que si.
- Opciones de despliegue: demonio `robotctl` con `policy load`, ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplican a una politica de control.
- Latencia y throughput: no disponible; el bucle de control opera a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo (s) por semilla | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v15-4476 | Politica RL ONNX | 4.300, 4.780, 4.375, 4.450, 4.475 | No disponible | Hugging Face |
| jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a | Politica RL (base) | 4.300, 4.785, 4.375, 4.450, 4.480 | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v21 | Politica RL | 4.480 | No disponible | Hugging Face |
| jrubiosainz/microduck-sock-heist-relay5-5c074b39 | Politica RL | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Modelo exclusivamente de simulacion: la propia card indica "simulation only, not for a real robot"; no debe desplegarse en hardware fisico.
- No es un modelo de lenguaje: no soporta texto, codigo, vision ni agentes; cualquier uso fuera del control de microduck no aplica.
- Dependencia de la pose inicial: solo reconoce cinco poses (una por semilla) y recurre a songkran-duck_6027 en el resto.
- Licencia no disponible: no se puede confirmar el uso comercial ni los terminos de redistribucion.
- Numero de parametros, arquitectura de red y cuantizaciones no documentados.
- Sesgos conocidos y riesgo de alucinacion: no aplican como tales, pero el comportamiento esta sobreajustado a las cinco semillas documentadas.
- El codigo se escribio con agentes de IA y se exporto desde un checkout con cambios sin confirmar, lo que reduce la trazabilidad del entrenamiento.
- Los agradecimientos y la cadena de remezclas indican dependencia de politicas de terceros (rumezhak, jrubiosainz, alinalabaz, dafrost22); posibles reclamaciones de autoria se gestionan via discusion en la pagina del modelo.
- 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v15-4476
- Repositorio base de la politica: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Repositorio de referencia previo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v21
- Repositorio relay5: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay5-5c074b39
- Repositorio de cintas de movimiento: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v15
- Repositorio de la mazmorra/arranque agachado: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentacion del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
