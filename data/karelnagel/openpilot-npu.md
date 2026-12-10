# karelnagel/openpilot-npu

## Resumen

openpilot-npu es un repositorio de artefactos binarios que contiene los modelos de conduccion y de monitorizacion del conductor del proyecto openpilot de comma.ai, convertidos para ejecutarse en la DSP Hexagon v68 (actuando como NPU) del SoC Qualcomm QCS6490, por ejemplo en una placa Radxa Dragon Q6A. No se trata de un modelo entrenado desde cero ni de un fine-tuning: son los pesos originales de comma.ai cuantizados a enteros de 8 y 16 bits y empaquetados en ficheros binarios que el runtime del DSP puede cargar directamente.

El repositorio funciona como submódulo Git (`npu_models_repo`) del fork `asiusai/openpilot`: cada version de openpilot fija un commit concreto y descarga los ficheros junto con el resto de submódulos. Las herramientas y los programas del DSP que generan estos binarios viven en `asiusai/tinygrad`, en `examples/openpilot/hexagon`, y no dependen del SDK QNN de Qualcomm.

Su relevancia es practica para la comunidad de asistencia a la conduccion de codigo abierto: demuestra que los modelos de openpilot pueden ejecutarse en la NPU integrada de un SoC de gama media con latencias muy inferiores a las de la GPU del mismo dispositivo (6,9 ms frente a 28 ms por fotograma en el modelo pequeno de conduccion), manteniendo un error inferior al 0,1 % respecto a la inferencia en precision completa. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de openpilot (modelo de conduccion y modelo de monitorizacion del conductor) convertidas a programas Hexagon v68; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagenes de camara; no es un modelo de lenguaje) |
| Tipos de cuantizacion | enteros de 8 bits y de 16 bits; ficheros de calibracion con rangos de activacion, correcciones de offset y pesos de politica de 8 bits |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | binarios propios para Hexagon (`driving.bin`, `monitoring.bin`, `big.bin`), mas `models.json` y ficheros `*_calibration.npz` |

## Arquitectura y entrenamiento

Los modelos son los de comma.ai para openpilot: el modelo pequeno de conduccion (`driving_supercombo.onnx`), el modelo grande de conduccion (`big_driving_tinygrad.pkl`) y el modelo de monitorizacion del conductor (`dmonitoring_model.onnx`). No han sido reentrenados: el trabajo consiste en una conversion y cuantizacion de los pesos originales a enteros de 8 y 16 bits para el DSP Hexagon v68 del QCS6490. La arquitectura interna de cada red no se detalla en la model card; se describen como modelos de conduccion y de monitorizacion que consumen imagenes de camara y producen salidas de control y de estado del conductor.

La innovacion tecnica esta en la cadena de despliegue: los programas del DSP y las herramientas de conversion se implementan en `asiusai/tinygrad` (directorio `examples/openpilot/hexagon`) sin usar QNN, el SDK de Qualcomm. El repositorio incluye ficheros de calibracion (`*_calibration.npz`) con rangos de activacion, correcciones de offset y pesos de politica de 8 bits para el modelo pequeno, y un `models.json` con el SHA-256 de cada fichero de modelo y del fichero del que se genero, ademas de la ubicacion de sus salidas. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens ni el uso de RLHF o DPO, ya que no es un modelo generativo de texto.

## Capacidades

- Conduccion asistida: el modelo pequeno (`driving.bin`) y el grande (`big.bin`) generan las salidas de control del lazo de conduccion de openpilot a partir de las imagenes de camara.
- Monitorizacion del conductor: `monitoring.bin` evalua el estado del conductor (atencion, distraccion) a partir de la camara interior.
- Inferencia en NPU: ejecucion en la DSP Hexagon v68 del QCS6490, liberando la GPU del dispositivo.
- Cuantizacion mixta: soporte de pesos y activaciones en 8 y 16 bits con calibracion por rangos de activacion.
- Integracion con openpilot: los binarios se cargan como submódulo Git versionado por commit.
- Verificacion de integridad: `models.json` permite comprobar el SHA-256 de cada artefacto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de openpilot en hardware QCS6490: instalar los binarios en una Radxa Dragon Q6A u otra placa con el mismo SoC para ejecutar los modelos de conduccion en la NPU en lugar de la GPU, reduciendo el tiempo por fotograma de 28 ms a 6,9 ms en el modelo pequeno.
- Sistemas de asistencia a la conduccion de bajo consumo: al ejecutar la inferencia en la DSP, la GPU queda libre para otras tareas graficas o de vision, lo que permite integrar openpilot en dispositivos con presupuesto termico y energetico limitado.
- Monitorizacion de fatiga y distraccion en flotas: usar `monitoring.bin` (3,6 ms por fotograma) para evaluar el estado del conductor en tiempo real en sistemas embebidos de vehiculos comerciales.
- Validacion y regresion de conversiones: emplear los 79 trayectos de prueba no vistos por la conversion (de cuatro Dragons, un comma four y un comma5k) como referencia para verificar que una nueva conversion mantiene el error por debajo del 0,1 %.
- Investigacion en cuantizacion para NPUs: reutilizar la cadena de tinygrad y los ficheros de calibracion como base para estudiar tecnicas de cuantizacion entera en DSPs Hexagon sin QNN.
- Desarrollo de forks de openpilot: integrar el submódulo `npu_models_repo` en una distribucion propia y fijar el commit correspondiente a cada version para garantizar la reproducibilidad de los artefactos.

## Benchmarks y rendimiento

Resultados publicados en la model card (Dragon, 10 de diciembre de 2026):

| Metrica | Modelo pequeno de conduccion | Modelo grande de conduccion | Monitorizacion del conductor |
|---|---|---|---|
| Tiempo por fotograma en modeld (ambos modelos a 20 Hz) | 6,9 ms (GPU: 28 ms) | 30 ms | 3,6 ms (GPU: 13 ms) |
| Error de todas las salidas frente a precision completa | 0,08 % | 0,10 % | 0,08 % |

Los modelos de conduccion se evaluaron con 79 trayectos de prueba no vistos por la conversion, procedentes de cuatro Dragons, un comma four y un comma5k, con desires, ambos lados del trafico, distintos retardos y las imagenes de un dispositivo antes de su primera calibracion. Los modelos de la GPU de openpilot estandar (coma flotante de 16 bits) presentan un error del 0,24 % (conduccion) y del 0,38 % (monitorizacion) en los trayectos con Dragon.

## Requisitos de hardware

- SoC objetivo: Qualcomm QCS6490 con DSP Hexagon v68 (NPU), por ejemplo en una Radxa Dragon Q6A.
- VRAM: no aplica; la inferencia se ejecuta en la DSP, no en la GPU.
- GPU: no necesaria para estos binarios; la GPU del QCS6490 solo se usa como referencia comparativa en los benchmarks.
- No cabe ni esta pensado para GPU de consumo (RTX 4090, etc.): los binarios son especificos del Hexagon v68.
- Despliegue: runtime de tinygrad para Hexagon (`asiusai/tinygrad`, `examples/openpilot/hexagon`); no usa QNN, vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 6,9 ms por fotograma (modelo pequeno), 30 ms (modelo grande) y 3,6 ms (monitorizacion) en la Dragon; throughput de 20 Hz en el lazo de modeld con ambos modelos.
- Tamano del repositorio: 1,0 GB.

## Comparativa con modelos similares

| Modelo | Plataforma | Tiempo por fotograma | Error frente a precision completa | Licencia |
|---|---|---|---|---|
| openpilot-npu (modelo pequeno) | Hexagon v68 (QCS6490) | 6,9 ms | 0,08 % | MIT |
| openpilot GPU estandar (FP16) | GPU del dispositivo | 28 ms | 0,24 % (conduccion) | MIT (openpilot) |
| openpilot GPU estandar (monitorizacion) | GPU del dispositivo | 13 ms | 0,38 % | MIT (openpilot) |

No se dispone de comparacion con otras conversiones a NPU de modelos de conduccion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes ni razonamiento multi-paso; cualquier evaluacion como LLM carece de sentido.
- Dependencia de hardware: los binarios estan compilados para el Hexagon v68 del QCS6490; no son portables a otras NPU o DSP sin recompilar.
- Dependencia de version: cada version de openpilot fija un commit del submódulo; mezclar binarios y versiones puede romper la compatibilidad de salidas.
- Error de cuantizacion: aunque el error medido es bajo (0,08-0,10 %), la cuantizacion a enteros puede degradar casos limite no cubiertos por los 79 trayectos de prueba.
- Sin datos de sesgo ni de alucinacion: la model card no documenta evaluaciones de sesgo, y al no ser generativo el riesgo de alucinacion no aplica en el sentido habitual.
- Uso en produccion: la licencia MIT permite uso comercial, pero la seguridad funcional en vehiculos requiere validacion propia; el repositorio no incluye garantias ni certificaciones.
- Mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una base de usuarios muy reducida y soporte limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karelnagel/openpilot-npu
- Fork de openpilot: https://github.com/asiusai/openpilot
- Herramientas y programas del DSP: https://github.com/asiusai/tinygrad/tree/master/examples/openpilot/hexagon
- Proyecto openpilot original: https://github.com/commaai/openpilot
