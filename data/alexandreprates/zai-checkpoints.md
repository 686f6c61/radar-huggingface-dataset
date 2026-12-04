# alexandreprates/zAI-checkpoints

## Resumen

zAI-checkpoints no es un modelo de lenguaje, sino un repositorio de checkpoints de entrenamiento de un sistema de aprendizaje por refuerzo multiagente. Contiene las políticas neuronales entrenadas para zAI, un entorno de simulación de supervivencia humanos contra zombis desarrollado por alexandreprates y disponible en el repositorio de código del proyecto. El repositorio actúa como espejo de los volúmenes Docker del entrenador (`checkpoints`, `runs` y `data`) y se sincroniza mediante la orden `make hf-push`.

El sistema entrena dos políticas recurrentes separadas: una para el único humano, optimizada con PPO, y otra compartida por todos los zombis, optimizada con MAPPO con crítico centralizado. Además, incorpora un mecanismo de liga con autojuego, destilación de políticas iniciales y exportaciones a ONNX para su visualización y reproducción.

Es relevante para investigadores en aprendizaje por refuerzo multiagente que quieran estudiar currículos de entrenamiento, dinámicas de autojuego y resultados de ligas en un entorno de simulación concreto. No debe confundirse con un modelo generativo: no procesa lenguaje natural ni tiene ventana de contexto en el sentido habitual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Políticas neuronales recurrentes (PPO para el humano, MAPPO con crítico centralizado para los zombis) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (checkpoints en precisión de entrenamiento; exportaciones ONNX disponibles) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), ONNX (exportaciones en `data/models/`), TensorBoard (eventos), SQLite (métricas) |

## Arquitectura y entrenamiento

El sistema se compone de dos políticas recurrentes entrenadas de forma separada. La política del humano se entrena con PPO contra zombis programados (guionizados) en el escenario S0. La política de los zombis se entrena con MAPPO, compartiendo parámetros entre todos los agentes zombi y empleando un crítico centralizado que observa el estado global durante el entrenamiento. Ambas se han refinado mediante ajustes finos manuales contra la política congelada del otro bando.

El repositorio documenta un currículo de liga: ejecuciones cortas `league-s0small-short1` a `short9` sobre el escenario `s0_small`, donde a partir de `short8` los zombis caminan a 0,8 m/s (antes 0,7 m/s) y `short9` añade ruido de aparición, ambos valores por defecto del juego desde 2026-12-01. La ejecución `league-m6-stage1` inicia la primera etapa del currículo de liga partiendo de `short9`. También hay políticas destiladas como puntos de partida para los aprendices de la liga con el diseño de observación v2. El repositorio incluye informes de arena (`arena.json`, `crossplay.jsonl`) y exportaciones ONNX reproducibles en el visor.

## Capacidades

- Control de políticas en un entorno de simulación de supervivencia humanos contra zombis.
- Toma de decisiones secuencial con políticas recurrentes (memoria de estado).
- Entrenamiento multiagente con parámetros compartidos y crítico centralizado (MAPPO).
- Autojuego mediante liga con grupos de políticas y evaluaciones cruzadas.
- Exportación a ONNX para inferencia en el visor del proyecto.
- Registro de métricas en SQLite y curvas de entrenamiento en TensorBoard.
- Reproducción de episodios mediante registros de acciones y hash del estado final.
- No soporta tool calling, agentes de lenguaje, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el repositorio permite reproducir y analizar el entrenamiento de dos políticas cooperativas y competitivas en un mismo entorno, con checkpoints intermedios y estados de liga.
- Estudio de dinámicas de autojuego: las ejecuciones `league-s0small-short1` a `short9` y `league-m6-stage1` documentan la evolución de una liga con zombis a distintas velocidades y ruido de aparición, útil para analizar estabilidad y olvido catastrófico.
- Comparación de algoritmos PPO frente a MAPPO: al disponer de políticas separadas para humano y zombis, se puede evaluar el impacto del crítico centralizado en entornos con múltiples agentes que comparten política.
- Destilación de políticas: las ejecuciones `*-distill` sirven como punto de partida para inicializar aprendices de liga con el diseño de observación v2, un caso práctico de transferencia entre versiones del entorno.
- Evaluación cruzada en arena: los informes `arena.json` y `crossplay.jsonl` permiten medir el rendimiento relativo de políticas congeladas, útil para validar mejoras antes de desplegarlas en la liga.
- Docencia y divulgación: las exportaciones ONNX y las repeticiones permiten visualizar partidas en el visor y explicar el comportamiento de políticas entrenadas sin necesidad de reentrenar.
- Reproducibilidad de experimentos: la restauración selectiva por ejecución o por revisión (`make hf-pull ARGS="--run ..."`) facilita replicar resultados concretos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a `docs/ARCHITECTURE.md` (secciones 4.4 a 4.9) y a `docs/reports/` del repositorio de código para resultados y razonamiento de cada ejecución, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,9 GB, pero incluye checkpoints, eventos de TensorBoard, base de datos SQLite, exportaciones ONNX y repeticiones; el tamaño de una política individual no se especifica.
- GPU recomendadas: no disponible. Las ejecuciones documentadas incluyen identificadores como `gpu1` y `cpu-pilot1`, lo que sugiere entrenamiento tanto en GPU como en CPU, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el código de zAI con `--resume`, `init_checkpoint` o las claves de configuración `*_checkpoint`; exportaciones ONNX para el visor; restauración de volúmenes Docker con `make hf-pull`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zAI-checkpoints | Checkpoints de RL multiagente | no disponible | no aplica | no disponible | Hugging Face (repo de 6,9 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene capacidades de razonamiento simbólico ni multilingües.
- Los checkpoints solo cargan con el código de zAI en un commit cuya disposición de observación y reglas del juego coincidan con la ejecución; versiones desalineadas pueden producir errores o comportamientos incorrectos.
- Los archivos `.pt` son pickles de PyTorch; solo deben cargarse desde fuentes de confianza por riesgo de ejecución de código arbitrario.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El repositorio mezcla ejecuciones de pilotos, perfilado y checkpoints descartados (`zombie/_discarded`), lo que puede confundir si no se consulta la documentación del código.
- Las ejecuciones cortas de liga usan parámetros del juego (velocidad de zombis, ruido de aparición) que han cambiado con el tiempo; comparar resultados entre `short1`-`short7` y `short8`-`short9` requiere tener en cuenta esas diferencias.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexandreprates/zAI-checkpoints
- Repositorio de código del proyecto: https://github.com/alexandreprates/zAI
