# lair-nyu/Astra_policies

## Resumen

Astra_policies es una colección de políticas de control entrenadas mediante aprendizaje por refuerzo para el robot cuadrúpedo Astra. El repositorio lo publica el laboratorio LAIR (lair-nyu) y continúa los lanzamientos previos de Kamil en el repositorio Sparterr/Astra_policies, manteniendo el mismo diseño de carpetas y la misma interfaz de uso. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de política para locomoción y seguimiento de movimiento (motion tracking) sobre hardware robótico.

Las políticas se entrenaron con el marco SuperMimic para replicar movimientos de referencia en el cuadrúpedo Astra. El repositorio incluye seis variantes organizadas en dos familias: la familia ssoftb (entrenada sin modelar retardo de actuación, con una inclinación de aproximadamente 8 grados hacia delante) y la familia ssoftb2 (que incorpora un retardo real de 0 a 40 ms y una penalización de cabeceo en reposo, logrando una nivelación inferior a 1,5 grados). Cada familia incluye checkpoints en los pasos 64000, 68000 y 70000.

La relevancia actual reside en que aborda un problema clásico de simulación a realidad (sim-to-real): el desajuste entre el retardo de los actuadores simulados y los reales. La variante ssoftb2 corrige este desajuste y mejora la postura estática, lo que la convierte en la candidata más directa para despliegue físico. El repositorio ocupa 1,3 GB y los pesos se distribuyen en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control de locomoción (no es un transformer ni un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (control robótico, sin interfaz de lenguaje) |
| Licencia | other (licencia personalizada, consultar el repositorio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Las políticas se entrenan con aprendizaje por refuerzo dentro del proyecto `quadruped-locomotion` (rama `ssoftb-delay-fixes`, commit `08c386d`), usando el marco SuperMimic para el seguimiento de movimientos de referencia. El objetivo es que el cuadrúpedo Astra reproduzca trayectorias de movimiento con estabilidad y postura controlada. La modelización física incluye masa real y contacto suave (soft contact), y en la familia ssoftb2 se añade además un retardo de actuación de 0 a 40 ms junto con una penalización de cabeceo en reposo.

La diferencia técnica clave entre familias es el modelado del retardo: la familia ssoftb se entrenó sin retardo (descrito en la model card como un error), lo que produce una inclinación de unos 8 grados hacia delante. La familia ssoftb2 corrige esto incorporando el retardo real y la penalización de postura, logrando una nivelación inferior a 1,5 grados, aunque con una postura erguida sobre rodillas estiradas. Los checkpoints intermedios (64000 y 68000) se marcan como intermedios; el de 70000 es el estado final de cada familia. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Locomoción de un robot cuadrúpedo (Astra) mediante políticas de control entrenadas por refuerzo.
- Seguimiento de movimiento (motion tracking) con el marco SuperMimic.
- Control de postura: la familia ssoftb2 mantiene una nivelación inferior a 1,5 grados; la familia ssoftb inclina aproximadamente 8 grados hacia delante.
- Robustez frente a retardo de actuación de 0 a 40 ms en la familia ssoftb2.
- Contacto suave y modelización de masa real en el entrenamiento.
- Exportación a ONNX para inferencia en despliegue.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Despliegue en el cuadrúpedo Astra físico: la variante ssoftb2-step70000 es la candidata principal por su nivelación y su robustez al retardo real de los actuadores.
- Investigación en sim-to-real: comparar las familias ssoftb y ssoftb2 permite aislar el efecto del modelado del retardo en el rendimiento final.
- Replicación de movimientos de referencia: uso de SuperMimic para que el robot ejecute trayectorias grabadas o generadas.
- Evaluación de políticas intermedias: los checkpoints 64000 y 68000 permiten estudiar la evolución del entrenamiento y la transición de postura.
- Integración en pipelines de control en tiempo real: los pesos ONNX se pueden cargar en runtimes de inferencia embebidos en el bucle de control del robot.
- Reproducibilidad de experimentos: el código y la configuración documentados en `docs/specs/ssoftb.md` permiten reentrenar y verificar los resultados.
- Base para nuevas variantes: el diseño de carpetas e interfaz facilita continuar la línea de lanzamientos de políticas Astra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe cualitativamente la inclinación en reposo (aproximadamente 8 grados en ssoftb, inferior a 1,5 grados en ssoftb2) y la presencia de retardo modelado en ssoftb2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser políticas de control en ONNX, el consumo depende del runtime y del tamaño concreto de cada checkpoint.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los pesos ONNX pueden ejecutarse en CPU o GPU según el runtime elegido.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otro compatible); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware del robot y del bucle de control.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astra_policies (lair-nyu) | Políticas RL para cuadrúpedo Astra | no aplica | no disponible (solo datos cualitativos de postura) | other | Hugging Face |
| Sparterr/Astra_policies | Políticas RL para cuadrúpedo Astra (lanzamiento previo) | no aplica | no disponible | no disponible | Hugging Face |
| Otros marcos de locomoción con RL | Políticas RL para cuadrúpedos | no aplica | no disponible | variable | variable |

No se dispone de datos cuantitativos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- La familia ssoftb se entrenó sin modelar el retardo de actuación (descrito como error en la model card) y presenta una inclinación de aproximadamente 8 grados hacia delante.
- La familia ssoftb2 logra nivelación, pero adopta una postura erguida sobre rodillas estiradas, lo que puede afectar a la estabilidad o al desgaste en despliegue real.
- Los checkpoints 64000 y 68000 se marcan como intermedios; solo el 70000 es el estado final de cada familia.
- La licencia es "other": es imprescindible revisar los términos del repositorio antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- No se documentan métricas cuantitativas de éxito, robustez o transferencia al robot físico, lo que limita la evaluación previa al despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria registrada.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/Astra_policies
- Repositorio previo: https://huggingface.co/Sparterr/Astra_policies
- Código: https://github.com/jhongover9000/quadruped-locomotion/tree/ssoftb-delay-fixes
- Documentación técnica: https://github.com/jhongover9000/quadruped-locomotion/blob/ssoftb-delay-fixes/docs/specs/ssoftb.md
