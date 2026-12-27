# DenRakEiw/microduck-git-pull-force-v17za-169007

## Resumen

microduck-git-pull-force-v17za-169007 es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es un policy de Reinforcement Learning exportado a ONNX que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse como un gait perpetuo cargado en un slot de política del daemon del robot.

La política es un remix (fine-tune) de jrubiosainz/microduck-tug-r117-673211e8 y combina dos componentes en un mismo archivo: una red de copa ("cup network") entrenada mediante self-play y promediada sobre checkpoints propios, y cinco bouts de rating fijados como cintas de acciones (action tapes) construidas a partir de búsquedas locales iterativas sobre bouts de otros autores (jrubiosainz, alinalabaz). Los bouts citados reportan distancias de tira y afloja entre 168.55780 cm y 169.46886 cm.

Su relevancia es acotada: se trata de un artefacto de simulación, sin uso en robot real según el propio autor, con 0 descargas y 0 likes en el momento de la consulta, y un repositorio de tamaño 0.0 GB. Es interesante únicamente como ejemplo de metodología de competición colaborativa por remezcla iterativa de políticas dentro del ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política RL; incluye "cup network" propia y cintas de acciones fijas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control continuo; 61-D observación, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tamaño de embedding, número de parámetros). Lo que sí detalla es la composición del artefacto: un archivo que contiene una red de copa entrenada por self-play por el autor y promediada a partir de sus propios checkpoints, junto con cinco bouts de rating implementados como cintas de acciones fijas. Estas cintas proceden de una cadena de búsquedas locales encadenadas entre DenRakEiw, jrubiosainz y alinalabaz, con bouts que enlazan hasta versiones anteriores de las familias tug-rating-v20 a v45, microduck-tug-r26 a r117 y git-pull-force-v17g a v17v. El autor indica explícitamente que no se reutiliza ninguna red de esas entradas, solo las cintas de acciones.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumo es con observaciones en bruto. No hay información sobre número de tokens, composición del dataset, RLHF ni DPO, ya que no aplica a este tipo de política.

## Capacidades

- Control de locomoción tipo gait perpetuo: la política se ejecuta de forma continua hasta recibir instrucción contraria.
- Entrada de 61 dimensiones de observación y salida de 14 dimensiones de acción a 50 Hz.
- Carga directa en un slot de política mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17za-169007`.
- Normalización de observaciones incluida en el grafo ONNX, sin preprocesado externo.
- Componente específico de competición de tira y afloja ("cup network") para los bouts de copa, más cinco bouts de rating con cintas de acciones precalculadas.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Simulación de competiciones de tira y afloja en microduck: la política incorpora una red de copa entrenada por self-play pensada para disputar bouts, útil para replicar torneos dentro del simulador.
- Evaluación comparativa de políticas microduck: las cintas de rating embebidas (distancias de 168.55799 cm a 169.46886 cm) permiten reproducir y comparar resultados frente a versiones de jrubiosainz y alinalabaz.
- Investigación en self-play y promediado de checkpoints: sirve como referencia metodológica de cómo combinar una red entrenada por self-play con bouts derivados de búsqueda local.
- Estudio de remezcla colaborativa de políticas: el historial de bouts documentado en la model card es un caso trazable de evolución encadenada entre tres autores, útil para analizar convergencia y rendimiento por iteración.
- Pruebas de integración del daemon microduck: el manifiesto sigue el esquema 2 (`docs/policy-manifest.md`), por lo que puede usarse para validar la carga de políticas y el formato de slots en el daemon.
- Referencia para pipelines de exportación RL a ONNX con normalizador embebido, como plantilla de estructura de artefacto (policy.onnx más manifest.json) para otros gaits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a este tipo de modelo. El único dato cuantitativo reportado son las distancias de los bouts de rating incluidos en las cintas:

| Bout | Distancia citada | Origen del bout |
|---|---|---|
| Seed 1 | 169.05878 cm | Derivado de alinalabaz/microduck-tug-rating-v45 y búsqueda local propia |
| Seed 2 | 169.12681 cm | git-pull-force-v17v-169007, con mejora local propia |
| Seed 3 | 168.82380 cm | Idéntico a alinalabaz/microduck-tug-rating-v25 |
| Seed 4 | 169.46886 cm | jrubiosainz/microduck-tug-r117-673211e8, sin cambios |
| Seed 5 | 168.55799 cm | alinalabaz/microduck-tug-r45/rating-v45, sin cambios |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta a 50 Hz sobre observaciones de 61 dimensiones, por lo que el modelo es de tamaño muy reducido.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la model card.
- Cabe en GPU consumer: no disponible como dato explícito, aunque por el tamaño del artefacto y la frecuencia de control es esperable que sea viable en hardware modesto o incluso en CPU.
- Opciones de despliegue: ejecución mediante `robotctl policy load` en el daemon microduck, cargando `policy.onnx` y su `manifest.json`; runtime ONNX estándar, sin mención a vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el único dato operativo es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17za-169007 | Política RL (ONNX) | no disponible | no aplica | bouts de 168.55799 a 169.46886 cm | no disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r117-673211e8 | Política RL (modelo base) | no disponible | no aplica | 169.46886 cm (bout citado) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v45 | Política RL | no disponible | no aplica | 169.05867 cm (bout citado) | no disponible | Hugging Face |

## Limitaciones y advertencias

- **Solo simulación**: el autor declara explícitamente "Simulation only, not for a real robot". No debe desplegarse en un microduck físico.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribución; conviene contactar con el autor antes de cualquier uso derivado.
- Repositorio vacío o de tamaño nulo (0.0 GB) en la información consultada, lo que puede indicar que los pesos no están accesibles o que el artefacto es de tamaño insignificante.
- Metodología de remezcla altamente acoplada a trabajos de terceros (jrubiosainz, alinalabaz, GinDuck): el autor pide que se abra una discusión si algún autor objeta, lo que introduce incertidumbre sobre la situación legal del artefacto.
- Exportado desde un checkout con cambios sin confirmar y sin número de parámetros publicado, lo que dificulta la reproducibilidad exacta.
- Sin datos de sesgo, alucinación o idioma porque no es un modelo de lenguaje; las advertencias relevantes son de licencia, reproducibilidad y ámbito de aplicación.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17za-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r117-673211e8
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado en la model card: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); no se proporciona URL directa en la información disponible.
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa).
