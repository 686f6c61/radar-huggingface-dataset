# ainour/fastwam-checkpoints

## Resumen

FastWAM es un conjunto de checkpoints evaluados del proyecto Fast-WAM (Fast World Action Model), un modelo de robotica orientado a imitation learning desarrollado por Tianyuan Yuan, Zibin Dong, Yicheng Liu y Hang Zhao (arXiv:2603.16666). El repositorio publica los 52 checkpoints utilizados en las evaluaciones formales sobre RoboTwin, todos ellos correspondientes al paso de entrenamiento `step_118005` de cinco tareas de manipulacion robotica.

El modelo aborda la pregunta de si los World Action Models necesitan imaginar el futuro en tiempo de inferencia (test-time future imagination), proponiendo una variante rapida que elimina o simplifica ese paso. Se trata de un modelo de politica visuomotora (vision-language-action en la practica) entrenado con aprendizaje por imitacion sobre demostraciones de RoboTwin.

Este repositorio no es un modelo base publicable como tal, sino un export de artefactos de evaluacion: pesos de inferencia, configuraciones y estadisticas de dataset. No incluye estados de optimizador ni codigo de entrenamiento. Es relevante para investigadores que quieran reproducir los resultados del paper o inspeccionar el comportamiento del modelo en tareas concretas de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de robotica / world action model, detalles no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | no disponible en el repositorio; el codigo fuente FastWAM es MIT, pero algunos checkpoints dependen de componentes VGGT-Omega con FAIR Noncommercial Research License |
| Formato de pesos | PyTorch (`.pt`), mas `config.yaml` y `dataset_stats.json` por checkpoint |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, numero de capas, mecanismo de atencion, etc.). Por el nombre del proyecto y la referencia a VGGT-Omega, se infiere el uso de componentes de vision 3D, pero no se confirma en la informacion disponible. El modelo se entrena con imitation learning sobre tareas de RoboTwin (manipulacion robotica con camaras y acciones).

Los checkpoints publicados corresponden todos al paso `step_118005`, lo que sugiere un entrenamiento unico compartido entre las cinco tareas evaluadas o runs paralelos con el mismo numero de pasos. No se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO (poco probable en robotica por imitacion). La innovacion principal declarada es la eliminacion o simplificacion de la imaginacion del futuro en tiempo de test (test-time future imagination), que es la tesis del paper Fast-WAM.

## Capacidades

- Control de robot manipulador mediante politicas visuomotoras (prediccion de acciones a partir de observaciones).
- Ejecucion de cinco tareas concretas de RoboTwin: `hanging_mug`, `move_stapler_pad`, `open_microwave`, `place_can_basket`, `turn_switch`.
- Generalizacion a instrucciones no vistas (unseen instructions) segun el protocolo de evaluacion.
- Evaluacion en dominios `demo_clean` y `demo_randomized` (entornos limpios y aleatorizados).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni thinking mode.
- Capacidades multilingues: no aplica / no disponible.

## Casos de uso

- Reproduccion de resultados del paper Fast-WAM: cargar los checkpoints y ejecutar el protocolo de evaluacion (100 episodios por tarea/dominio, semilla 42) para verificar las puntuaciones agregadas de `MANIFEST.csv`.
- Investigacion en world action models: comparar el rendimiento de FastWAM frente a variantes que si realizan imaginacion del futuro en test, usando las cinco tareas como banco de pruebas.
- Desarrollo de politicas de manipulacion en simulacion RoboTwin: usar los pesos como punto de partida o referencia para tareas de agarre, apertura y colocacion de objetos.
- Analisis de robustez ante aleatorizacion: los checkpoints permiten medir la caida de rendimiento entre `demo_clean` y `demo_randomized`, util para estudiar sim-to-real.
- Docencia y divulgacion en robotica: servir de ejemplo reproducible de imitation learning con evaluacion estandarizada.
- Auditoria de artefactos de evaluacion: inspeccionar `configs/` y `dataset_stats.json` para entender la configuracion experimental y las estadisticas de normalizacion usadas en cada run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que `MANIFEST.csv` contiene las puntuaciones agregadas por checkpoint y la etiqueta de evaluacion correspondiente, pero no reproduce los valores en el texto. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos son PyTorch (`.pt`); se requiere el codigo de FastWAM y el entorno RoboTwin para la inferencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de robotica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world action models o politicas de manipulacion RoboTwin) con parametros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Solo se publican pesos de inferencia, configuraciones y estadisticas de dataset; no hay estados de optimizador ni codigo de entrenamiento, lo que limita la reproduccion del entrenamiento.
- Los checkpoints corresponden a un unico paso (`step_118005`); no se ofrece una curva de entrenamiento ni variantes intermedias.
- La mayoria de resultados son de una sola semilla (single-seed), lo que reduce la fiabilidad estadistica de las comparaciones.
- Licencia ambigua: el codigo FastWAM es MIT, pero algunos checkpoints contienen o dependen de componentes VGGT-Omega bajo FAIR Noncommercial Research License. No debe asumirse una licencia comercial general; hay que verificar los terminos upstream antes de cualquier uso comercial.
- Los datos derivados de RoboTwin y otros activos de terceros conservan sus terminos originales.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de texto general, pero si existe riesgo de fallo en tareas no vistas o fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es de lenguaje general.
- Uso en produccion: no recomendado sin verificar licencia, sin codigo de despliegue documentado y sin datos de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/ainour/fastwam-checkpoints
- Paper: arXiv:2603.16666 — "Fast-WAM: Do World Action Models Need Test-time Future Imagination?" (Tianyuan Yuan, Zibin Dong, Yicheng Liu, Hang Zhao)
- Backup privado de artefactos: https://huggingface.co/ainour/fastwam-backup-20261210
- Repositorio de codigo FastWAM: no disponible en la informacion proporcionada
- RoboTwin: no disponible en la informacion proporcionada
