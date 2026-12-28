# Dexverse-CSI/DexVerse_single_OPFA_smolvla_held-out

## Resumen
DexVerse_single_OPFA_smolvla_held-out es un checkpoint de política robótica de tipo VLA (vision-language-action) publicado por Dexverse-CSI, derivado de SmolVLA y entrenado sobre el conjunto de datos DexVerse de manipulación diestra con un solo brazo. Su objetivo es evaluar la generalización composicional: se entrena sobre 54 celdas (tarea, mano) y se mide sobre 6 celdas retenidas (FunctionalHammerStrike con shadow, FunctionalPourCan con allegro, GraspPot con leap, LiftLid con sharpa, OpenMicrowave con wuji y PickCube con inspire).

Con 450.067.785 parámetros (~0,9 GB de repo en safetensors), la política actúa sobre las 32 coordenadas principales del espacio latente OPFA en lugar del latente bruto de 1024 dimensiones, lo que constituye una desviación explícita del paper original. Los resultados publicados muestran una tasa de éxito del 29,0 % (87/300) en celdas retenidas frente al 72,6 % (1960/2700) en las 54 celdas entrenadas, con 50 episodios por celda y nuevos diseños de posición inicial.

Es relevante para investigadores en manipulación robótica diestra y *cross-embodiment* que necesiten una referencia reproducible sobre transferencia entre morfologías de mano, aunque la breve distancia temporal entre creación y actualización del repositorio (segundos) y la ausencia de licencia o idiomas declarados indican que se trata de un artefacto de investigación sin documentación de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA derivada de SmolVLA (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento
El modelo se describe como una política SmolVLA que actúa sobre un espacio latente OPFA compartido entre morfologías de mano. En concreto, la política predice acciones en las 32 coordenadas principales del latente OPFA en vez de en el latente bruto de 1024 dimensiones; el autor señala que este cambio es una desviación respecto al paper. El espacio de manos asociado es DexVerse_OPFA_space_single_right_held-out.

El entrenamiento cubre 54 celdas (tarea, mano) del corpus DexVerse de brazo único, mientras que 6 celdas se reservan para evaluación de generalización composicional (una mano distinta por tarea). No se especifican en la model card el número de tokens, la composición del dataset, el método de ajuste (RLHF, DPO u otro), ni innovaciones adicionales como decodificación especulativa o atención lineal. La evaluación se realizó con 50 episodios por celda y nuevas disposiciones iniciales.

## Capacidades
- Generación de acciones de manipulación robótica en el espacio latente OPFA (32 coordenadas principales), no generación de texto libre.
- Control de políticas para un solo brazo con manos diestras de distintas morfologías (shadow, allegro, leap, sharpa, wuji, inspire).
- Generalización composicional entre pares (tarea, mano) no vistos durante el entrenamiento.
- Ejecución de tareas concretas: golpear con martillo funcional, verter de una lata, agarrar una olla, levantar una tapa, abrir un microondas y recoger un cubo.
- Interfaz de checkpoint compatible con LeRobot (`pretrained_model`).
- No se indican capacidades de tool calling, agents, razonamiento multi-paso, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso
- Evaluación de generalización cross-embodiment: usar el checkpoint como referencia de tasa de éxito (29,0 % en celdas retenidas) para comparar estrategias de compartición de espacios latentes entre manos diestras.
- Reproducción de resultados de OPFA sobre SmolVLA: cargar el checkpoint LeRobot con `settings.json` y `CONVENTION.md` para ejecutar los 300 episodios de las 6 celdas retenidas con nuevas disposiciones.
- Análisis de brecha entrenamiento-prueba: comparar el 72,6 % en las 54 celdas entrenadas con el 29,0 % en las retenidas para cuantificar el coste de la transferencia composicional.
- Validación de pipelines de robótica con LeRobot: integrar el `pretrained_model` en un entrenamiento o rollout local con hardware de un solo brazo equipado con las manos evaluadas.
- Ablación del espacio latente: utilizar este checkpoint (32 coordenadas) como punto de partida para comparar frente a la variante que opera sobre el latente de 1024 dimensiones del paper.
- Estudio de fallos en tareas específicas: el archivo `eval/metrics.json` permite analizar por separado tareas como FunctionalHammerStrike o PickCube para diagnosticar qué pares (tarea, mano) degradan más la política.

## Benchmarks y rendimiento

| Conjunto | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| Celdas retenidas (6) | 300 | 87 | 29,0 % |
| Celdas entrenadas (54) | 2700 | 1960 | 72,6 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM; el modelo es una política de robótica. La evaluación se realizó con 50 episodios por celda y nuevas disposiciones iniciales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 450.067.785 parámetros en precisión completa serían del orden de 1,8 GB solo de pesos, aunque no se especifica el dtype del checkpoint.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no hay datos de latencia ni requisitos).
- Opciones de despliegue: formato LeRobot (`pretrained_model`) con `settings.json` y `CONVENTION.md`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| DexVerse_single_OPFA_smolvla_held-out | 450.067.785 | no disponible | 29,0 % celdas retenidas; 72,6 % entrenadas | no disponible |
| SmolVLA (base) | no disponible en la información | no disponible | no disponible | no disponible |
| DexVerse_OPFA_space_single_right_held-out | no disponible (espacio latente, no política) | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de SmolVLA ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no hay información sobre sesgos ni sobre la distribución de los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el mismo sentido que a un LLM, pero la política puede generar acciones inválidas o arbitrarias fuera de la distribución de las celdas entrenadas; no se reporta cuantificación de fallos.
- Limitaciones de generalización: la tasa de éxito cae del 72,6 % en celdas entrenadas al 29,0 % en celdas retenidas, lo que indica una transferencia limitada entre pares (tarea, mano) no vistos.
- Restricciones de licencia: no se declara licencia; no puede asumirse uso comercial sin aclaración del autor.
- Desviación respecto al paper: el modelo actúa sobre 32 coordenadas del latente OPFA en lugar del latente de 1024 dimensiones, lo que no es directamente comparable con los resultados originales.
- Documentación mínima: no se indican contexto, cuantizaciones, idiomas, requerimientos de hardware ni protocolo de evaluación detallado más allá de "50 episodios por celda".
- Repositorio recién creado con 0 descargas y 0 likes; sin garantía de mantenimiento ni revisión.

## Enlaces
- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_OPFA_smolvla_held-out
- Espacio de manos: https://huggingface.co/Dexverse-CSI/DexVerse_OPFA_space_single_right_held-out
- Paper: no disponible
- Blog: no disponible
- Repositorio: no disponible
- Demo: no disponible
