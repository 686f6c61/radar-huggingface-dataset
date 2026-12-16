# humanoid-benchmark/ode

## Resumen

ODE Policy — Humanoid Benchmark es un conjunto de checkpoints de políticas de imitación para robots humanoides, publicados por el usuario `humanoid-benchmark` en Hugging Face. No es un modelo de lenguaje: es un modelo de control robótico basado en un campo de velocidad ODE (ODE-MLP con FiLM residual) que, a partir del estado proprioceptivo y de dos cámaras RGB, genera acciones de articulación para tareas de manipulación y locomoción del benchmark Humanoid Benchmark.

El paquete agrupa 16 carpetas, cada una correspondiente a una tarea distinta (abrir nevera, cerrar armario, meter un onigiri en el microondas, desatornillar una bombilla, empujar un carrito, etc.) sobre dos robots: Unitree G1 con manos Inspire y Unitree H2 con manos Sharpa. Todas las políticas se entrenaron con un batch global de 512 y 5.000 pasos (8.000 en B6), y el checkpoint evaluado es `step-005000` en todos los casos.

Su relevancia es doble: por un lado, es una línea base reproducible del benchmark (formato `hb_baselines/1`, cargable con `evaluation/policy/ODEMLP`), y por otro documenta de forma explícita las recetas de entrenamiento, los datasets de imitación asociados con sus commits y las excepciones de protocolo, lo que facilita la comparación entre políticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ODE-MLP: campo de velocidad modelado como MLP residual con capas FiLM (existe una variante ODE-DiT en el código, no entrenada aquí) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de política robótica; ventana de observación por paso, no contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | formato propio `hb_baselines/1` (checkpoints `step-XXXXXX`), cargable con `evaluation/policy/ODEMLP` |
| Tamaño del repositorio | 2,2 GB |
| Entrada G1 (`g1_sonic_dfx6`) | estado de 44 dimensiones (29 ángulos articulares, 6+6 valores medidos de manos Inspire, 3 de gravedad proyectada) + RGB de `ego_view` y `chest` |
| Entrada H2 (`h2_sharpa`) | estado de 78 dimensiones (`observation.state` de 75 + 3 de gravedad proyectada) + RGB de `head` y `chest` |
| Robots soportados | Unitree G1 (manos Inspire), Unitree H2 (manos Sharpa) |
| Tareas incluidas | 16 carpetas (B6, A3, A7, B1, A14, A17, A18, A9, A10, A20, A21, A29, B4, B5, B5 standing start, B8) |

## Arquitectura y entrenamiento

El modelo es una política de imitación que parametriza un campo de velocidad mediante una ODE: la acción se obtiene integrando ese campo, implementado como un MLP residual con modulación FiLM. La variante entrenada en todas las carpetas es ODE-MLP; la ODE-DiT está presente en el código pero no se ha entrenado en esta publicación. La política sigue el port para Unitree G1 de ODE Policy (`NTUMARS/ODE-POLICY`, rama `real-g1` @fd8bec47, Apache-2.0) con el codificador de imagen propio de ODE Policy (main @cea26d94) en lugar del backbone GR00T del port.

El entrenamiento se realizó sobre datasets de episodios expertos alojados en Hugging Face, con commits fijados por tarea. El tamaño de los datasets varía entre 100 episodios (por ejemplo A9, 22.763 fotogramas) y 542 episodios (B6, 331.577 fotogramas). Todas las tareas usan batch global 512 y 5.000 pasos desde cero con schedule coseno, salvo C6 (10.000 pasos) y B6, que se entrenó 8.000 pasos y cuya checkpoint oficial es `step-005000` (por tanto, con el learning rate sin decaer a 0). Esta excepción está registrada en `hb_training/REPRODUCIBILITY.md` (sección 7), `protocol.yaml` y los `protocol.json` de B6.

## Capacidades

- Generación de acciones de control para robots humanoides a partir de observaciones multimodales (estado propioceptivo + dos cámaras RGB).
- Ejecución de tareas de manipulación: abrir nevera, cerrar armario, cerrar cajón, desatornillar bombilla y botella, verter agua, limpiar mesa, transferir cestas, colocar cojín.
- Ejecución de tareas de locomoción y cuerpo completo: empujar carrito, empujar silla (incluida variante con inicio de pie), pulsar pedalera con el pie, recoger barril y depositarlo en papelera con pedal.
- Soporte para dos morfologías distintas (Unitree G1 y Unitree H2) mediante contratos de observación separados (`g1_sonic_dfx6`, `h2_sharpa`, `h2_sharpa_planner`).
- Integración con el planificador SONIC en la tarea A14 (acción 82).
- Carga reproducible en el trainer de líneas base de Humanoid Benchmark (`evaluation/baselines/train.py --policy ode_mlp --contract ...`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de líneas base en Humanoid Benchmark: cargar cada checkpoint con `evaluation/policy/ODEMLP` y ejecutar la evaluación oficial para comparar políticas ODE-MLP frente a otros métodos bajo el mismo protocolo y datasets.
- Reproducción de experimentos de imitación: reentrenar desde los datasets referenciados (commits fijados) con el mismo batch 512 y schedule coseno para verificar los resultados publicados.
- Investigación en políticas basadas en ODE: usar ODE-MLP como referencia para medir el impacto de sustituir el MLP residual por ODE-DiT u otras parametrizaciones del campo de velocidad.
- Desarrollo de control para Unitree G1 en tareas domésticas: reutilizar los checkpoints de A3, A7, A29, B8 o B5 como punto de partida para ajuste fino en entornos de laboratorio con manos Inspire.
- Control para Unitree H2 con manos Sharpa: emplear A14, A17 y A18 (con observaciones de `head` y `chest`) como base para tareas de destornillado y vertido de líquidos.
- Estudio de transferencia entre morfologías: comparar el rendimiento de políticas G1 y H2 sobre tareas análogas (por ejemplo, B5 frente a A22) para analizar el efecto de la configuración de sensores y del estado de 44 frente a 78 dimensiones.
- Análisis de protocolos de entrenamiento: aprovechar la documentación de excepciones (B6 con LR sin decaer, C6 con 10.000 pasos) para estudiar sensibilidad al schedule en tareas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,2 GB, pero corresponde a 16 carpetas de checkpoints, no al peso de una sola política.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `evaluation/policy/ODEMLP` y el trainer de líneas base de Humanoid Benchmark (`evaluation/baselines/train.py --policy ode_mlp --contract g1_sonic_dfx6` o `h2_sharpa`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Licencia | Disponibilidad |
|---|---|---|---|---|
| ODE Policy — Humanoid Benchmark | Política de imitación ODE-MLP | Unitree G1, Unitree H2 | Apache-2.0 | Hugging Face (`humanoid-benchmark/ode`) |
| ODE Policy (NTUMARS/ODE-POLICY, rama `real-g1`) | Política de imitación ODE con backbone GR00T en el port | Unitree G1 | Apache-2.0 | GitHub |
| ODE Policy (NTUMARS/ODE-POLICY, main) | Política de imitación ODE con codificador de imagen propio | no disponible | Apache-2.0 | GitHub |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Cada checkpoint está especializado en una única tarea y morfología; no hay evidencia de generalización a tareas no vistas.
- Las políticas dependen del contrato de observación exacto (`g1_sonic_dfx6`, `h2_sharpa`, `h2_sharpa_planner`); un cambio en el orden o la dimensión del estado o en las cámaras invalida la política.
- El checkpoint oficial de B6 (`step-005000`) se entrenó con 8.000 pasos y su learning rate no había decaído a 0, por lo que no es directamente comparable con el resto en términos de schedule.
- Los tamaños de dataset son pequeños (desde 100 episodios y ~22.000 fotogramas), lo que limita la robustez ante variaciones de entorno, iluminación u objetos.
- No se han publicado métricas de éxito ni benchmarks en la información disponible, por lo que no es posible verificar el rendimiento real de los checkpoints.
- No se documentan sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia Apache-2.0.
- El formato de pesos `hb_baselines/1` es propio del benchmark; no es convertible directamente a formatos estándar sin herramientas del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/ode
- Repositorio ODE Policy (rama `real-g1`): https://github.com/NTUMARS/ODE-POLICY/tree/real-g1
- Repositorio ODE Policy (main): https://github.com/NTUMARS/ODE-POLICY
- Documentación de reproducibilidad citada: `hb_training/REPRODUCIBILITY.md` (sección 7), `protocol.yaml` y `protocol.json` de B6 en el repositorio del benchmark.
