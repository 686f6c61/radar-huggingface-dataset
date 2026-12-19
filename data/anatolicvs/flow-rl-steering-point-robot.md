# anatolicvs/flow-rl-steering-point-robot

## Resumen

`anatolicvs/flow-rl-steering-point-robot` es un repositorio de artefactos de investigación publicado por el usuario anatolicvs en Hugging Face. No es un modelo de lenguaje ni un modelo de visión-lenguaje-acción completo, sino un conjunto de pesos y resultados experimentales sobre políticas de robótica entrenadas con flow matching y posteriormente ajustadas mediante aprendizaje por refuerzo residual. El entorno es un robot puntual en MuJoCo, un escenario de control clásico de baja dimensión.

La contribución principal es un estudio comparativo de métodos de ajuste fino con RL sobre una política de flow congelada: PPO residual, SAC residual, PPO sobre ruido y DSRL-SAC con dos valores del parámetro b (1.5 y 3.0), evaluados en dos escenas (nominal y con una caja más alta) y con dos estilos de demostración (narrow y wide). La política base emite chunks de 8 comandos con horizonte de 0.4 s y se entrenó por behavior cloning durante 30.000 pasos; cada ejecución de RL se entrenó durante 2.000.000 de pasos de control.

El repositorio tiene relevancia para investigadores que comparan métodos de steering de políticas generativas en robótica, ya que incluye 180 ejecuciones por estilo (360 en total), ficheros de oráculo, pretrain y probe, y un `summary.json` con tasas de éxito e intervalos. Su tamaño total es de 278,5 MB en 369 ficheros, con pesos base de 2,2 MB por estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de flow matching (chunk policy) congelada más agentes RL residuales (PPO, SAC, DSRL-SAC) |
| Parametros totales | No disponible (pesos base de 2,2 MB por estilo; recuento de parámetros no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de acción de 8 comandos, 0,4 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (pickles de `torch.save`) |

## Arquitectura y entrenamiento

La política base es un modelo de flow matching que genera chunks de 8 comandos de acción con un horizonte temporal de 0,4 s. Se entrenó mediante behavior cloning sobre dos conjuntos de demostraciones, denominados narrow y wide, durante 30.000 pasos de entrenamiento en cada caso. La política resultante se congela como `base.pt` y se utiliza como punto de partida para los experimentos de ajuste con RL.

Sobre esa política congelada se aplican cuatro variantes de ajuste: PPO residual, SAC residual, PPO sobre ruido (noise PPO) y DSRL-SAC con b = 1.5 y b = 3.0. Cada ejecución de RL se entrenó durante 2.000.000 de pasos de control, en dos escenas distintas (nominal y con una caja de mayor altura) y con un fichero `.pt` por semilla. El código de escena, experto, política de flow y RL está en el repositorio `anatolicvs/intelligentmachinevision`, bajo ruta `vla/flow_rl_steering`, con configuración en `slurms/flow_rl_steering.sh` y job de Slurm 26236608 (estado: finished). No se especifican en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Generación de comandos de acción robótica en chunks de 8 pasos con horizonte de 0,4 s en un entorno MuJoCo de robot puntual.
- Ajuste fino con RL residual sobre política congelada mediante PPO y SAC.
- Steering por ruido (noise PPO) y por DSRL-SAC con dos valores de b (1.5 y 3.0).
- Evaluación en dos escenas (nominal y con caja más alta) y dos estilos de demostración (narrow y wide).
- Reproducción de experimentos con 180 ejecuciones por estilo (360 en total) y ficheros de oráculo, pretrain y probe.
- No dispone de capacidades de lenguaje natural, visión, tool calling, agentes multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Estudio comparativo de métodos de steering de políticas generativas: el repositorio permite reproducir y comparar PPO residual, SAC residual, noise PPO y DSRL-SAC con b = 1.5 y 3.0 sobre una misma política de flow congelada, con 180 semillas por estilo para análisis estadístico.
- Investigación en flow matching para robótica: la política base `base.pt` sirve como punto de partida para experimentar con nuevas variantes de ajuste RL o con cambios en el horizonte de chunk (8 comandos, 0,4 s).
- Validación de robustez ante cambios de escena: la inclusión de una escena nominal y otra con caja más alta permite medir la degradación de la política al variar la geometría del entorno.
- Análisis de la influencia del estilo de demostración: los conjuntos narrow y wide permiten estudiar cómo la distribución de las demostraciones de behavior cloning afecta al rendimiento tras el ajuste con RL.
- Reproducción de experimentos académicos: el repositorio incluye configuración de Slurm, job 26236608 y ficheros de oráculo, pretrain y probe, lo que facilita la replicación del pipeline completo.
- Benchmark de algoritmos RL residuales en entornos MuJoCo de baja dimensión: útil para investigadores que necesitan una referencia reproducible con tasas de éxito e intervalos en `results/summary.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `results/summary.json` con tasas de éxito e intervalos de las ejecuciones, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos base ocupan 2,2 MB por estilo, por lo que la inferencia cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; por el tamaño de los pesos, cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: sí, con margen amplio (pesos de 2,2 MB).
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el uso previsto es mediante scripts Python del repositorio `anatolicvs/intelligentmachinevision` (por ejemplo, `python -m vla.flow_rl_steering.oracle`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de flow matching con ajuste RL residual para robot puntual en MuJoCo).

## Limitaciones y advertencias

- Los ficheros `.pt` son pickles de `torch.save`: deben cargarse únicamente con código de confianza, tal como advierte la propia model card.
- El alcance es un robot puntual en MuJoCo; no es un modelo de lenguaje ni un VLA general, por lo que no debe evaluarse con benchmarks de NLP.
- No se dispone de información sobre sesgos, alucinación o limitaciones idiomáticas, al no tratarse de un modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero el código y los datos de entrada deben verificarse en el repositorio fuente (`anatolicvs/intelligentmachinevision`).
- No se documentan tipos de cuantización ni formatos alternativos a `.pt`; el despliegue en producción requeriría conversión y validación adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/flow-rl-steering-point-robot
- Repositorio de código: https://github.com/anatolicvs/intelligentmachinevision
- Ruta del código de flow RL steering: https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/flow_rl_steering
- MuJoCo (licencia Apache-2.0): https://github.com/google-deepmind/mujoco
