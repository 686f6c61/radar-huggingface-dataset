# GinDuck/microduck-gin-sock-c02

## Resumen

`microduck-gin-sock-c02` (QuackPack Sock c02) es una política de control robótico entrenada con aprendizaje por refuerzo para el robot bípedo open source microduck de Pollen Robotics. Se etiqueta en el modelo como "perpetual": se ejecuta de forma continua hasta recibir orden de parada, actuando como una marcha cargada en una ranura de política del daemon `robotctl`. El autor es el usuario GinDuck, y el modelo se publica el 2 de enero de 2027.

El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que indica un control de marcha de baja dimensionalidad pensado para ejecutarse a bordo del robot. El artefacto principal es un `policy.onnx` con el normalizador de observaciones integrado, de modo que la entrada debe ser la observación en bruto; el repositorio incluye también un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

El modelo se publica explícitamente para uso exclusivo en simulación ("Simulation only"). Aunque el pipeline y los tags apuntan a robótica y aprendizaje por refuerzo, no se detalla la arquitectura de red, el número de parámetros, el dataset de entrenamiento ni la licencia. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de control entrenada con aprendizaje por refuerzo, exportada a ONNX; red no descrita) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (aplicacion robótica, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Entrada / salida | Observación de 61 dimensiones / 14 acciones |
| Frecuencia de control | 50 Hz |
| Biblioteca / runtime | `microduck` (`robotctl policy load`) |

## Arquitectura y entrenamiento

La model card no describe el tipo de red neuronal ni su número de capas o parámetros. Lo único documentado es el entorno de entrenamiento: el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar. El modelo aparece etiquetado como aprendizaje por refuerzo y como política "perpetua": no tiene un fin de episodio implícito y se mantiene activa hasta que se recibe una orden de parada.

La integración práctica se describe mediante el comando `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-c02`, que carga el modelo en una ranura de política del daemon del robot. El preprocesado de observaciones está incrustado en `policy.onnx`, por lo que no se necesita un normalizador externo. La anécdota de entrenamiento citada en la card menciona reanudaciones de entrenamiento a partir de trabajos de terceros: los arranques "2-5" reproducen `jrubiosainz's sock-heist-relay163-remix`, con agradecimientos a jrubiosainz y a las personas acreditadas allí, mientras que el arranque 1 es un remate propio de GinDuck más rápido. No se indica número de pasos de entrenamiento, tokens, volumen de simulaciones ni método de optimización.

## Capacidades

- Control de locomoción bípeda del robot microduck a 50 Hz dentro de su simulador.
- Política perpetua: marcha continua sin condición de terminación hasta que se indica lo contrario.
- Consume observaciones en bruto de 61 dimensiones y produce 14 acciones; el normalizador está incorporado en el ONNX.
- Exportación a ONNX, ejecutable a través del runtime `microduck` y del daemon `robotctl`.
- Carga como política en una ranura del robot mediante `robotctl policy load`.
- Sin capacidades de lenguaje, visión, tool calling, agentes, audio ni razonamiento multimodal documentadas.
- No se documentan capacidades multilingües ni interacción con usuarios finales.

## Casos de uso

- Simulación de marcha en el simulatorio de microduck: se carga la política en una ranura y se deja correr indefinidamente para evaluar estabilidad de la marcha; la naturaleza "perpetua" elimina la gestión de episodios.
- Investigación sobre continuidad de reanudación de entrenamientos: el modelo sirve como referencia al haberse entrenado reanudando políticas de terceros, lo que permite comparar el efecto de distintos puntos de arranque.
- Benchmarking de políticas de locomoción: con 61-D de observación y 14 acciones a 50 Hz se puede lanzar contra otras políticas del mismo formato dentro del mismo daemon y comparar métricas.
- Integración en un pipeline de RL para microduck: el modelo actúa como punto de partida concreto desde el cual reentrenar en la rama `talent-3` o variantes.
- Ejecución de políticas sin normalizador externo: al estar el normalizador incrustado en el ONNX, se simplifica el despliegue en entornos de investigación donde solo se dispone de observaciones en bruto.
- Comprobación de compatibilidad del manifiesto (esquema 2): el `manifest.json` sirve para validar que un robot o herramienta de orquestación de políticas de microduck consume correctamente políticas exportadas.
- Participación en el seguimiento competitivo de QuackPack: el autor menciona seguir las carreras y copas en iPhone mediante la aplicación QuackPack, por lo que la política puede evaluarse en el contexto de esas competiciones simuladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con un repositorio de 0,0 GB y una política de 61-D de observación y 14 acciones, el modelo cabe en memoria muy reducida, pero no se aportan cifras de peso ni de infraestructura de inferencia.
- GPU recomendadas: no disponibles; la card no menciona GPU ni activadores hardware. Un modelo ONNX de este tipo suele ejecutarse en CPU, cosa que no se documenta.
- Cabe en GPU de consumo: no disponible explícitamente. Por la magnitud declarada (0,0 GB en el repositorio) es previsible que sí, sin que la información permita confirmar qué modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: runtime `microduck` con ONNX mediante el daemon `robotctl` (`sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-c02`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput estimados: no disponibles; solo se especifica la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No se dispone de información suficiente sobre políticas comparables de microduck para construir una comparativa. Sí se mencionan por nombre dos políticas relacionadas en la card: `jrubiosainz's sock-heist-relay163-remix`, sobre la que se construyen los arranques 2-5, y la versión de arranque 1 del propio GinDuck. No hay más datos de esas políticas ni de alternativas en el repositorio.

| Modelo | Autor | Parámetros | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-sock-c02 | GinDuck | no disponible | 61-D observación, 14 acciones a 50 Hz | no disponible | Hugging Face, 0 descargas |
| jrubiosainz's sock-heist-relay163-remix | jrubiosainz | no disponible | no disponible | no disponible | citada en la card, no verificada |
| Alternativas de locomoción para microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica expresamente "Simulation only". No hay validación documentada en un robot físico, pese a que el comando `robotctl policy load` alude a su carga en hardware.
- Licencia no disponible: no consta licencia en el repositorio, lo que impide determinar el uso comercial y la redistribución; en la práctica debe tratarse como no licenciado hasta que el autor la publique.
- Reproducibilidad limitada: el entrenamiento se exportó desde un checkout con cambios sin confirmar (`debcfcae0` en la rama `talent-3`), y no hay datos de hiperparámetros, semillas ni número de pasos, lo que dificulta reproducir la política.
- Complejidad de arquitectura no publicada: no hay información sobre la red, por lo que no puede auditarse su robustez ni su comportamiento fuera de la distribución del simulador.
- Metadatos incompletos: sin idiomas, sin licencia, sin cuantizaciones y con el repositorio vacío en tamaño, esta ficha contiene más campos "no disponibles" de lo habitual.
- Sin benchmarks: no hay métricas publicadas que sustenten afirmaciones de rendimiento, ni comparativas contra otras políticas.
- Dependencia del ecosistema: su ejecución requiere el runtime `microduck` y el daemon `robotctl` (documentado en `docs/policy-manifest.md` del repositorio del daemon); fuera de esa cadena, el ONNX podría no ser directamente ejecutable.
- Sin comportamiento de parada intrínseco: al ser una política perpetua, la seguridad en robot físico recae por completo en el sistema de control externo.
- Advertencia general de modelos generados o de RL sin evaluación independiente: la ausencia de pruebas no permite descartar inestabilidades, sesgos de simulación ni la alucinación típica en modelos de lenguaje, que aquí no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-c02
- Repositorio del robot y framework microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`); no se proporciona URL directa en el material
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon `robotctl`; no se proporciona URL directa
- Aplicación y seguimiento de carreras QuackPack: https://www.imundo.ch/quackpack/
