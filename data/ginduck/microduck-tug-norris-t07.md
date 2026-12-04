# GinDuck/microduck-tug-norris-t07

## Resumen

Tug Norris es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una política perpetua que genera comandos motores a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control. El modelo lo publica el usuario GinDuck y consiste en una mezcla de pesos (weight blend) de dos redes públicas: un 90 % de `jrubiosainz/microduck-tug-cup4-c3` y un 10 % de `suraj-phanindra/tug-hc10-aifund`, ambas fine-tunes de `SSH111111/tug-p10`.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación en robótica con licencia no declarada, cero descargas y un repositorio de 0.0 GB (lo que sugiere que los pesos no están efectivamente alojados o son de tamaño despreciable). Se distribuye en formato ONNX con el normalizador de observaciones embebido en `policy.onnx`, de modo que el robot consume observaciones crudas sin preprocesado adicional. Está pensado para cargarse en una ranura de política del daemon `robotctl` del microduck.

El modelo se enmarca en el ecosistema de competiciones "Arena" de la aplicación QuackPack para iPhone, donde distintas políticas compiten en carreras y copas. Su interés técnico reside en la metodología de mezcla de pesos y en el ajuste fino de una política de locomoción sobre un robot real de bajo coste, no en capacidades cognitivas o de generación de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal para control motor); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política perpetua sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Modelo base | jrubiosainz/microduck-tug-cup4-c3-26d45bed (fine-tune) |
| Libreria | microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, función de activación ni tamaño de los tensores). Lo que sí se documenta es el pipeline de entrenamiento: el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, lo que sitúa el modelo dentro del marco de entrenamiento por refuerzo del proyecto microduck. La política opera como controlador perpetuo: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz de forma continua.

La innovación metodológica declarada es la mezcla de pesos: Tug Norris combina un 90 % de `jrubiosainz/microduck-tug-cup4-c3` con un 10 % de `suraj-phanindra/tug-hc10-aifund`, ambos fine-tunes de `SSH111111/tug-p10`. La selección de la mezcla se realizó mediante una tabla de ratings construida por GinDuck a partir de secuencias de `suraj-phanindra` y `jrubiosainz`, optimizada por hill-climbing. El normalizador de observaciones está horneado dentro de `policy.onnx`, de modo que la política consume observaciones sin normalizar. No se documentan el número de pasos de entrenamiento, la composición del dataset de RL ni si hubo fases de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Locomoción cuadrúpeda: genera una marcha (gait) perpetua para el robot microduck a 50 Hz.
- Control motor de 14 acciones a partir de 61 observaciones, con normalización integrada en el ONNX.
- Ejecución continua: la política corre "hasta que se le indique lo contrario", sin condición de terminación interna.
- Integración con el daemon del robot mediante `robotctl policy load <slot>`, cargándose en una ranura de política.
- Participación en competiciones "Arena" y copas de la aplicación QuackPack (carreras entre políticas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es exclusivamente un controlador motor.

## Casos de uso

- Locomoción de referencia en el microduck: cargar la política en una ranura mediante `robotctl` para que el robot camine de forma continua en pruebas de laboratorio, aprovechando que el normalizador está embebido y no requiere preprocesado.
- Competición en Arena/QuackPack: inscribir la política en carreras y copas de la app para comparar su rendimiento frente a otras políticas del ecosistema, dado que su mezcla de pesos fue optimizada precisamente con una tabla de ratings de competición.
- Baseline para experimentos de mezcla de pesos: usar Tug Norris como punto de partida para estudiar cómo afecta la proporción 90/10 entre dos fine-tunes al rendimiento de la marcha, comparando con las políticas originales.
- Fine-tuning posterior sobre robot real: al ser un fine-tune de `tug-cup4-c3`, sirve como inicialización para entrenar variantes sobre el repositorio `microduck_rl` (rama `talent-3`) en tareas de locomoción específicas.
- Validación de despliegue ONNX en hardware embebido: probar el pipeline `policy.onnx` + `manifest.json` (schema 2) en el daemon del robot para verificar latencia y estabilidad a 50 Hz.
- Demostración educativa de RL para robótica de bajo coste: ilustrar el ciclo completo de entrenamiento por refuerzo, mezcla de pesos y despliegue en un cuadrúpedo asequible en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que la mezcla se seleccionó mediante una tabla de ratings y hill-climbing sobre secuencias de competición, sin cifras numéricas de rendimiento, recompensa media ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se documenta el número de parámetros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponibles. Al ser una política de control a 50 Hz con observaciones de 61 dimensiones, es plausible que se ejecute en CPU del propio robot o en hardware embebido, pero esto no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; probablemente sí dado el reducido tamaño aparente del artefacto, pero no hay dato que lo confirme.
- Opciones de despliegue: el único método documentado es `robotctl policy load <slot> GinDuck/microduck-tug-norris-t07` sobre el daemon del microduck, con `policy.onnx` y `manifest.json` (schema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: se declara una frecuencia de control de 50 Hz (periodo de 20 ms), pero no se publican medidas de latencia real ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-t07 | Mezcla de pesos (90/10) | 61 / 14 | 50 Hz | no disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-cup4-c3-26d45bed | Fine-tune (componente mayoritario) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| suraj-phanindra/tug-hc10-aifund | Fine-tune (componente minoritario) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| SSH111111/tug-p10 | Política base de ambos fine-tunes | 61 / 14 | 50 Hz | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado (recompensas, tasas de éxito en competición) entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse permiso para uso comercial ni para redistribución; es imprescindible contactar con el autor antes de cualquier uso en producción.
- Cero descargas y cero likes, creado y actualizado el mismo día (2026-12-04): no hay evidencia de validación por terceros ni de uso en producción.
- Tamaño del repositorio de 0.0 GB: existe riesgo de que los pesos no estén efectivamente alojados o de que el artefacto esté incompleto; conviene verificar la descarga de `policy.onnx` y `manifest.json`.
- Específico de hardware: la política está entrenada para el microduck concreto (61 observaciones, 14 acciones, 50 Hz); no es transferible a otro robot sin reentrenamiento.
- Sin documentación de arquitectura interna ni de parámetros: difícil de auditar, reproducir o modificar sin acceso al repositorio `microduck_rl` (rama `talent-3`, commit `debcfcae0`).
- Riesgo de sobreajuste a la tabla de ratings de competición: la mezcla se optimizó por hill-climbing sobre secuencias concretas, lo que puede no generalizar a condiciones de entorno distintas.
- Sin datos de sesgos, alucinación o multilingüismo aplicables: no es un modelo de lenguaje, por lo que esas categorías de advertencia no proceden; el riesgo relevante es de fallo físico del robot (caídas, marcha inestable) durante el despliegue.
- Dependencia del daemon `robotctl` y del esquema 2 del manifiesto de políticas: cambios de versión en el daemon pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup4-c3-26d45bed
- Proyecto microduck (GitHub): https://github.com/pollen-robotics/microduck
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (sin URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la información disponible)
