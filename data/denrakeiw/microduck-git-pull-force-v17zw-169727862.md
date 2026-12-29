# DenRakEiw/microduck-git-pull-force-v17zw-169727862

## Resumen

`DenRakEiw/microduck-git-pull-force-v17zw-169727862` es una política de control por refuerzo para el robot bípedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo pertenece a la familia de políticas "Tug of War" (juego de la cuerda) de la comunidad microduck, y se publica como un fichero `policy.onnx` con el normalizador de observaciones integrado, más un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

El autor, DenRakEiw, lo describe como un fine-tuning (relación *finetune*) de `jrubiosainz/microduck-tug-r1282-178cc43f` y como un *remix* del trabajo de `jrubiosainz` y `alinalabaz` sobre redes Tug of War. La política combina una red de copa propia entrenada por self-play promediada sobre checkpoints propios, y cinco rondas de rating que son "cintas de acciones fijas" (fixed action tapes) tomadas casi sin cambios de los modelos base, con mejoras locales mínimas del orden de 10⁻⁶ a 10⁻⁴ cm.

Es relevante para desarrolladores que trabajan con el robot microduck y el framework `microduck_rl`, porque muestra el formato de despliegue real (política perpetua en ONNX, 50 Hz, 61-D observación a 14 acciones) y las prácticas de agregación de políticas por búsqueda local y self-play en un entorno simulado. El autor advierte explícitamente de que es solo para simulación y no para un robot real. No se dispone de información sobre número de parámetros, arquitectura de red ni contexto, ya que la model card no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política Tug of War, exportada a ONNX; detalles internos (capas, activaciones) no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (política de control reactiva; observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible (solo se publica ONNX en fp32 o formato nativo; no se especifica) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado, más `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no describe la topología concreta de la red (número de capas, anchura, activaciones ni tipo de capa). Lo que sí especifica es que el fichero contiene dos componentes: una red de copa ("cup network") propia, entrenada mediante self-play por el autor y promediada a partir de sus propios checkpoints, que juega todas las rondas de copa; y cinco rondas de rating implementadas como cintas de acciones fijas, en su mayoría heredadas de otros autores y sin modificar.

Las cinco semillas de rating parten de los combates de `jrubiosainz/microduck-tug-r1282-178cc43f` (169,727719 cm): la semilla 1 (169,719326 cm) es la búsqueda de jrubiosainz sobre el combate de `alinalabaz/microduck-tug-rating-v123` con +0,000012 cm de búsqueda local; la semilla 2 (169,233996 cm) es el combate de `jrubiosainz/microduck-tug-r806-21fea38e` sin cambios; la semilla 3 (170,020241 cm) parte de `alinalabaz/microduck-tug-rating-v192` con +0,000030 cm; la semilla 4 (170,343900 cm) es la búsqueda de jrubiosainz sobre `alinalabaz/microduck-tug-rating-v157` con +0,000674 cm; y la semilla 5 (169,321847 cm) es el combate de `alinalabaz/microduck-tug-rating-v187` sin cambios. El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

No se indica número de tokens ni composición de dataset (no aplica), ni si se empleó RLHF o DPO (no aplica a control robótico), ni innovaciones como decodificación especulativa.

## Capacidades

- Control de locomoción perpetua del robot bípedo microduck: la política se ejecuta hasta que se detiene, actuando como una marcha ("gait") cargada en una ranura de política.
- Entrada de observaciones en bruto: el normalizador está embebido en `policy.onnx`, por lo que se alimentan observaciones sin preprocesar.
- Observación de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Comportamiento de Tug of War (juego de la cuerda) en simulación, tanto en rondas de copa como en rondas de rating.
- Compatible con el daemon microduck mediante `robotctl policy load <slot> <repositorio>` y con el esquema 2 de `manifest.json` (`docs/policy-manifest.md`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo de robótica, no un LLM.
- No se indica thinking mode ni capacidad multimodal.

## Casos de uso

- Despliegue de una marcha perpetua en el simulador de microduck: cargar la política en una ranura mediante `robotctl policy load` y dejar que el bípedo ejecute el comportamiento hasta que se detenga, aprovechando el formato ONNX con normalizador integrado.
- Evaluación comparativa de políticas Tug of War: usar las cinco cintas de rating fijas (semillas 1 a 5, con distancias entre 169,233996 cm y 170,343900 cm) como referencia reproducible para medir nuevas propuestas frente a `jrubiosainz/microduck-tug-r1282-178cc43f`.
- Benchmarking de búsqueda local: al incorporar mejoras mínimas (+0,000012 cm a +0,000674 cm) sobre políticas existentes, sirve como caso de estudio de cómo la refinación local sobre cintas fijas puede aportar mejoras marginales medibles.
- Investigación en self-play multiagente: la red de copa entrenada por self-play y promediada sobre checkpoints propios es un ejemplo reproducible de promoción de checkpoints y promediado de políticas en robótica de bajo coste.
- Integración en pipelines de CI para políticas de control: el commit y la rama de entrenamiento (`denrakeiw-070`, commit `6c0b5d452`) permiten reconstruir el experimento y versionar la exportación a ONNX mediante el manifiesto de esquema 2.
- Base para remezclas comunitarias: el autor declara explícitamente que el modelo es un remix y acepta discusiones ante objeciones de autoría, lo que lo convierte en punto de partida para que otros autores de la comunidad microduck propongan nuevas variantes.
- Estudio de atribución y trazabilidad en modelos de RL: la model card documenta exhaustivamente las fuentes de cada semilla, útil para investigar procedencia y buenas prácticas de crédito en repositorios de modelos de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada en la model card son las distancias por semilla de las rondas de rating:

| Semilla | Distancia (cm) | Origen |
|---|---|---|
| Base | 169,727719 | `jrubiosainz/microduck-tug-r1282-178cc43f` |
| 1 | 169,719326 | `alinalabaz/microduck-tug-rating-v123` + búsqueda local (+0,000012) |
| 2 | 169,233996 | `jrubiosainz/microduck-tug-r806-21fea38e` sin cambios |
| 3 | 170,020241 | `alinalabaz/microduck-tug-rating-v192` + búsqueda local (+0,000030) |
| 4 | 170,343900 | `alinalabaz/microduck-tug-rating-v157` + búsqueda local (+0,000674) |
| 5 | 169,321847 | `alinalabaz/microduck-tug-rating-v187` sin cambios |
| Global del modelo | 169,727862 | distancia reportada en el nombre del modelo |

No hay datos de MMLU, HumanEval, GSM8K ni métricas equivalentes por tratarse de un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no publica número de parámetros ni tamaño de los tensores. El tamaño del repositorio es de 0,0 GB (redondeado), lo que sugiere un fichero ONNX de muy pequeño tamaño.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz con observación de 61 dimensiones, es compatible con hardware modesto y con ejecución en CPU mediante ONNX Runtime, aunque no se documentan cifras.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño reducido del repositorio y el formato ONNX, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zw-169727862` sobre el daemon de microduck; el ONNX puede cargarse con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles; la política debe ejecutarse a 50 Hz (periodo de 20 ms) según la especificación del entorno.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zw-169727862` | Modelo analizado (fine-tune / remix) | no disponible | no aplica | no disponible | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-r1282-178cc43f` | Modelo base | no disponible | no aplica | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v192` | Fuente de la semilla 3 | no disponible | no aplica | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Fuente de la semilla 2 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones técnicas de los modelos comparados más allá de las distancias en centímetros documentadas en la model card.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente "Simulation only, not for a real robot"; no debe desplegarse en hardware físico real.
- Licencia no disponible: no se indica licencia, lo que impide determinar las condiciones de uso comercial o redistribución.
- Autoría mixta: el modelo es un remix con componentes de `jrubiosainz` y `alinalabaz`; el autor pide abrir una discusión si algún autor objeta. Conviene revisar las licencias y condiciones de los modelos fuente antes de producción.
- Mejoras marginales: las únicas contribuciones propias en las rondas de rating son incrementos de entre 0,000012 cm y 0,000674 cm, es decir, mejoras del orden de micrómetros; las diferencias pueden estar dentro del ruido de la simulación.
- Exportación desde un checkout con cambios sin confirmar: el entrenamiento se exportó desde la rama `denrakeiw-070` con cambios sin commitear, lo que reduce la reproducibilidad exacta del pipeline.
- Riesgo de alucinación: no aplica directamente al ser una política de control, pero sí existe riesgo de comportamiento imprevisto fuera de la distribución de observaciones de entrenamiento (marcha perpetua sin mecanismo de parada de seguridad documentado salvo la orden externa).
- Sin datos sobre sesgos, idiomas ni contexto: no aplica o no disponible.
- Sin descargas ni likes: el repositorio fue creado el 2026-12-29 y no tiene validación comunitaria observable en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zw-169727862
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
- Semilla 1 (fuente): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Semilla 2 (fuente): https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Semilla 3 (fuente): https://huggingface.co/alinalabaz/microduck-tug-rating-v192
- Semilla 4 (fuente): https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Semilla 5 (fuente): https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se proporciona URL directa)
