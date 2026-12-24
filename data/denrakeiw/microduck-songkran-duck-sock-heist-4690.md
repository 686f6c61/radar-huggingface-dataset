# DenRakEiw/microduck-songkran-duck-sock-heist-4690

## Resumen

`DenRakEiw/microduck-songkran-duck-sock-heist-4690` es una política de control para el robot bípedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y distribuida en formato ONNX. No es un modelo de lenguaje: se trata de un controlador de locomoción que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse como "gait" cargado en un slot de política del daemon `robotctl`.

El modelo es un remix (finetune) de `rumezhak/microduck-sock-heist-composite-v18` y está orientado exclusivamente a la competición simulada "Arena" de microduck: implementa cinco cintas de acción fijas, una por cada semilla oficial, reconocidas a partir de la pose inicial. Los tiempos declarados son 4,560 s, 5,020 s, 4,565 s, 4,575 s y 4,730 s (media 4,690 s). El autor advierte explícitamente de que es "simulation only, not for a real robot".

Su relevancia es acotada: es una entrada de competición con 0 descargas y 0 likes, sin licencia declarada y con un repositorio de 0.0 GB (posiblemente sin pesos subidos o con artefactos mínimos). Resulta útil como ejemplo de pipeline de RL para robótica y de formato de manifiesto de políticas microduck, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles); inferencia vía ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantización | no disponible (exportado en ONNX; normalizador de observaciones integrado en `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de activaciones). Se sabe que es una política de control con espacio de observación de 61 dimensiones y espacio de acción de 14 dimensiones, ejecutada a 50 Hz, y que se exporta a ONNX con el normalizador de observaciones embebido, de modo que el consumidor alimenta observaciones en bruto.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El modelo parte de `rumezhak/microduck-sock-heist-composite-v18` (4,700 s) y aplica una búsqueda local propia (cambios aleatorios estabilizados con un LQR durante la búsqueda, sobre una réplica exacta del evaluador de la Arena) que mejora entre 5 y 15 ms cada una de las cinco cintas. Para poses iniciales distintas de las cinco semillas oficiales, el autor indica que recurre a su red anterior `songkran-duck_6027`, que camina. El autor reconoce como fuentes a rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck.

## Capacidades

- Locomoción bípeda en simulación para el robot microduck (61-D observación, 14 acciones, 50 Hz).
- Política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, como una marcha cargada en un slot.
- Reconocimiento de la pose inicial para seleccionar una de cinco cintas de acción fijas, una por semilla oficial de la Arena.
- Ejecución de arranques tipo sprint heredados del modelo base, con tiempos por debajo de 4,7 s de media.
- Fallback a la red `songkran-duck_6027` para poses iniciales no reconocidas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en la Arena simulada de microduck: cargar la política en un slot y medir tiempos de finalización frente a las cinco semillas oficiales, aprovechando las cintas precalculadas para comparar con otras entradas.
- Reproducción de resultados de competición: al fijar una cinta por pose inicial, los tiempos son deterministas y permiten verificar el evaluador o auditar envíos de terceros.
- Banco de pruebas de despliegue con `robotctl`: sirve para validar el flujo `sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sock-heist-4690` y el formato `manifest.json` schema 2 antes de integrar políticas propias.
- Estudio de búsqueda local sobre políticas RL: el método descrito (mutaciones aleatorias con estabilización LQR sobre una réplica del evaluador) es replicable para afinar controladores existentes con ganancias de milisegundos.
- Referencia de integración ONNX con normalizador embebido: útil para equipos que quieran exportar políticas de RL a un único artefacto de inferencia sin preprocesado externo.
- Docencia y demostración de RL para robótica: ejemplo compacto de finetune de una política de locomoción con herencia de créditos y avisos de seguridad explícitos.
- No debe emplearse en un robot físico: el propio autor lo restringe a simulación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los tiempos de finalización por semilla en la Arena simulada:

| Semilla (cinta) | Tiempo (s) |
|---|---|
| 1 | 4,560 |
| 2 | 5,020 |
| 3 | 4,565 |
| 4 | 4,575 |
| 5 | 4,730 |
| Media | 4,690 |

El modelo base `rumezhak/microduck-sock-heist-composite-v18` declara 4,700 s. La mejora por cinta es de 5 a 15 ms según el autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un `policy.onnx` de política de control, por lo que la huella esperada es mínima ( kilobytes a pocos megabytes), aunque no se confirma el tamaño real del fichero.
- GPU recomendadas: no disponibles; por la naturaleza de la carga (inferencia a 50 Hz de una red pequeña) no se requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU o incluso en CPU, pero no hay datos confirmados.
- Opciones de despliegue: el flujo documentado es el daemon `robotctl` de microduck (`sudo robotctl policy load <slot> ...`) con `policy.onnx` y `manifest.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz (20 ms por paso), lo que fija el presupuesto temporal por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-songkran-duck-sock-heist-4690 | Política RL microduck (ONNX) | rumezhak/microduck-sock-heist-composite-v18 | Media 4,690 s en 5 semillas | no disponible | Hugging Face, 0 descargas |
| rumezhak/microduck-sock-heist-composite-v18 | Política RL microduck | no disponible | 4,700 s | no disponible | Hugging Face |
| DenRakEiw/songkran-duck_6027 | Política RL microduck (red anterior) | no disponible | no disponible (camina desde otras poses) | no disponible | Referenciada por el autor |

No se dispone de datos de parámetros, contexto ni licencia de los comparables, por lo que la comparación se limita a rendimiento declarado y origen.

## Limitaciones y advertencias

- Restricción de uso explícita del autor: "simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Comportamiento dependiente de la pose inicial: solo las cinco poses de semilla oficiales disparan las cintas optimizadas; desde cualquier otra, delega en `songkran-duck_6027`, cuyo rendimiento no se documenta.
- Las cintas son fijas y precalculadas, no una política general: no hay adaptación a perturbaciones fuera del conjunto de evaluación.
- Licencia no disponible: no se concede permiso explícito de uso comercial ni de redistribución; hay que contactar con el autor antes de reutilizarlo.
- El autor pide que cualquier autor de las fuentes citadas abra una discusión si se opone, lo que indica que la cadena de atribución no está formalmente cerrada.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que dificulta la reproducibilidad exacta del entrenamiento.
- Repositorio de 0.0 GB y 0 descargas: no se confirma que los pesos estén efectivamente publicados.
- Sin información sobre sesgos, alucinación o cobertura lingüística: no aplican a un controlador robótico, pero tampoco hay evaluación de robustez fuera de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4690
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
