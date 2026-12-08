# karelnagel/openpilot-big-npu

## Resumen

openpilot-big-npu es una conversión de pesos del modelo de conducción autónoma "big" de comma.ai, denominado internamente "Fairy Tale" (22 de noviembre de 2026), publicada por el usuario karelnagel. No se trata de un modelo nuevo ni reentrenado: es el mismo modelo original con los pesos cuantizados a 8 bits y las activaciones a 16 bits, empaquetado en un fichero `big.bin` que se ejecuta directamente sobre el DSP Hexagon v68 de un Qualcomm QCS6490, por ejemplo en una placa Radxa Dragon Q6A. El objetivo es permitir la inferencia del modelo de conducción sin GPU externa y sin el stack QNN de Qualcomm.

El modelo resuelve el problema de desplegar el modelo de conducción de comma.ai en hardware embebido de bajo consumo basado en NPU/DSP. Con 382 millones de parámetros, el modelo procesa cada fotograma en 29 ms dentro del proceso `modeld` de openpilot, lo que se traduce en un error del 0,21 % respecto a la precisión completa en el conjunto de validación y un error máximo de 0,016 m/s² en la aceleración lateral, métrica crítica para el control del vehículo.

La relevancia actual radica en que demuestra que un modelo de conducción de tamaño medio puede ejecutarse íntegramente en el DSP Hexagon de un SoC de gama media para automoción, abriendo la puerta a despliegues de openpilot en hardware de bajo coste sin GPU dedicada. El repositorio tiene 0,4 GB, licencia MIT y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conducción de comma.ai (modelo "big", "Fairy Tale"); topología interna no disponible |
| Parametros totales | 382 millones |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de percepción por fotograma, no generativo de texto) |
| Tipos de cuantizacion | Pesos a 8 bits, activaciones a 16 bits |
| Idiomas soportados | no disponible (modelo de conducción, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `big.bin` (formato propietario ligado a un programa DSP concreto; no es un formato general) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original de comma.ai más allá de que se trata del modelo "big" de conducción autónoma publicado el 22 de noviembre de 2026. No se especifican el número de capas, el tipo de bloques (transformer, CNN u otro) ni la composición del dataset de entrenamiento. Lo que sí se documenta es que este repositorio no reentrena el modelo: únicamente transforma los números a otro formato, es decir, aplica cuantización post-entrenamiento a 8 bits en pesos y 16 bits en activaciones.

La innovación técnica principal es el empaquetado del modelo para ejecutarse sobre el DSP Hexagon v68 del Qualcomm QCS6490 sin necesidad de GPU externa ni del stack QNN. El fichero `big.bin` está acoplado a un programa DSP específico de la rama `big-npu` de [asiusai/tinygrad](https://github.com/asiusai/tinygrad/tree/big-npu/examples/openpilot/hexagon/big), y la rama `big-npu` de [asiusai/openpilot](https://github.com/asiusai/openpilot/tree/big-npu) lo descarga durante la compilación. Los pesos originales provienen de `big_driving_tinygrad.pkl` del repositorio commaai/openpilot, con SHA-256 `8891809d3904cdce68359235bfeea8ac853fae4758e20d08a75ccb02c035ab8d`.

## Capacidades

- Conducción autónoma asistida: el modelo produce las salidas de control y percepción que openpilot consume en su proceso `modeld`, con un tiempo de 29 ms por fotograma.
- Predicción de aceleración lateral con un error máximo de 0,016 m/s² respecto a precisión completa.
- Inferencia sobre DSP Hexagon v68 sin GPU externa ni QNN.
- Ejecución en hardware embebido de bajo consumo (Qualcomm QCS6490, placa Radxa Dragon Q6A).
- Compatibilidad con el pipeline de openpilot mediante la rama `big-npu`.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al tratarse de un modelo específico de conducción.

## Casos de uso

- Despliegue de openpilot en placas basadas en Qualcomm QCS6490: el modelo se ejecuta en el DSP Hexagon v68 integrado, eliminando la necesidad de una GPU dedicada y reduciendo coste y consumo del sistema de asistencia a la conducción.
- Sustitución del modelo de conducción en instalaciones existentes de openpilot sobre hardware compatible: al mantener las mismas salidas que el modelo original con un error del 0,21 %, puede integrarse en la rama `big-npu` sin recalibrar el resto del pipeline.
- Prototipado y validación en banco con cámaras simuladas: el autor indica que el modelo se ha probado con grabaciones y cámaras simuladas, lo que permite validar el comportamiento antes de pruebas en vehículo.
- Investigación en cuantización para DSP: sirve como referencia de cómo un modelo de 382 millones de parámetros se adapta a 8 bits de pesos y 16 bits de activaciones manteniendo un error bajo, útil para estudiar técnicas de cuantización post-entrenamiento en hardware embebido.
- Evaluación de latencia en sistemas de tiempo real: los 29 ms por fotograma permiten analizar si el modelo cumple los requisitos temporales de un bucle de control de conducción a la frecuencia de operación de openpilot.
- Desarrollo de variantes de openpilot para hardware de bajo coste: al no requerir GPU ni QNN, facilita portar el sistema a plataformas con presupuesto térmico y energético reducido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo por fotograma en `modeld` | 29 ms |
| Error de todas las salidas frente a precisión completa | 0,21 % |
| Error máximo de la aceleración lateral | 0,016 m/s² |
| Conjunto de validación | 4.400 fotogramas de 11 conducciones grabadas no vistas en la calibración |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en el DSP Hexagon v68 del Qualcomm QCS6490, no en GPU.
- GPU recomendadas: no aplica; el diseño prescinde de GPU externa.
- Cabe en GPU de consumo: no aplica en su formato actual; el fichero `big.bin` está ligado a un programa DSP específico.
- Opciones de despliegue: DSP Hexagon v68 mediante la rama `big-npu` de tinygrad y la rama `big-npu` de openpilot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29 ms por fotograma en `modeld`, equivalente a unos 34 fotogramas por segundo en el hardware de referencia.
- Tamaño del repositorio: 0,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-big-npu (este modelo) | 382 M | no disponible | 29 ms/fotograma, error 0,21 % | MIT | Hugging Face, 0 descargas |
| Modelo original "big" de comma.ai ("Fairy Tale") | 382 M | no disponible | Precisión completa (referencia) | MIT | Repositorio commaai/openpilot |
| Otros modelos de conducción de comma.ai (tamaños menores) | no disponible | no disponible | no disponible | MIT | Repositorio commaai/openpilot |

No se dispone de datos de benchmarks comparables con otros modelos de conducción en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha conducido un coche real: solo se ha probado con conducciones grabadas y cámaras simuladas, por lo que su comportamiento en condiciones reales de carretera no está validado.
- El fichero `big.bin` no es un formato general: solo funciona con el programa DSP concreto de la rama `big-npu` de tinygrad, lo que limita su portabilidad a otros entornos.
- La cuantización introduce un error del 0,21 % en las salidas y hasta 0,016 m/s² en la aceleración lateral; en aplicaciones de seguridad crítica este margen debe evaluarse con cuidado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de un modelo de percepción y control, no lingüístico.
- La licencia MIT permite uso comercial, pero el modelo depende del ecosistema openpilot y de las ramas específicas de tinygrad y openpilot, cuyo mantenimiento no está garantizado.
- El repositorio no registra descargas ni interacciones, y su fecha de creación es el 8 de diciembre de 2026, por lo que no hay evidencia de uso en producción.
- No se especifican los datos de entrenamiento originales ni la composición del dataset, lo que impide evaluar posibles sesgos de dominio (condiciones meteorológicas, geografía, tipo de vía).

## Enlaces

- [karelnagel/openpilot-big-npu en Hugging Face](https://huggingface.co/karelnagel/openpilot-big-npu)
- [asiusai/tinygrad, rama big-npu](https://github.com/asiusai/tinygrad/tree/big-npu/examples/openpilot/hexagon/big)
- [asiusai/openpilot, rama big-npu](https://github.com/asiusai/openpilot/tree/big-npu)
- [commaai/openpilot](https://github.com/commaai/openpilot)
