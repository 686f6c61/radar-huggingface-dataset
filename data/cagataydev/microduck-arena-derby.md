# cagataydev/microduck-arena-derby

## Resumen

Derby es una política de control para robótica simulada, distribuida como grafo ONNX bajo el identificador `cagataydev/microduck-arena-derby` y publicada el 21 de diciembre de 2026. Se trata de un modelo de la categoria "microduck-policy" orientado a la simulación MicroDuck Arena, concretamente a la prueba de sprint de 2 metros sobre rodillos (roller sprint 2 m). No es un modelo de lenguaje: es un controlador que genera comandos motores a partir de observaciones del entorno simulado.

El modelo deriva por fusión (relación `merge`) de `jrubiosainz/microduck-game-roller` y fue entrenado sobre los cinco puntos de salida estándar de la prueba. Su resultado oficial en el ranking de la Arena es de 1,010 s de media con 5/5 llegadas a meta, y en conjuntos de salidas no familiares (1.024 inicios por conjunto) alcanza 1,6420 s de media con 1.019 llegadas, lo que lo sitúa primero de seis entrantes comparados en ese escenario no oficial. Su relevancia radica en que documenta de forma reproducible un pipeline completo de política PPO destilada a ONNX, con reconstrucción verificable por SHA-256 y evaluación estadística con intervalos bootstrap.

El autor advierte explícitamente de que es un especialista "solo simulación": está ajustado para maximizar la velocidad al cruzar la línea y puede volcar inmediatamente después, por lo que no debe trasladarse a un robot físico sin trabajo adicional de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por red neuronal (PPO) exportada como grafo ONNX; controlador de bucle cerrado a 50 Hz con 14 objetivos por paso |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación del simulador, sin especificar) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), reconstruible mediante `source/rebuild.py` con NumPy 2.4.1 y ONNX 1.23.0 |

## Arquitectura y entrenamiento

La política se entrenó con PPO (Proximal Policy Optimization) sobre los cinco inicios estándar de la prueba de sprint de 2 m. El autor describe un controlador PPO separado para estados no familiares. El control se ejecuta a 50 Hz: cada paso emite 14 objetivos articulares, con suavizado dentro de los límites del servo. El comando de avance seleccionado es de 0,30 m/s, entendido como entrada de control independiente de la velocidad real alcanzada.

Los datos de entrenamiento y las trayectorias derivan del modelo base `jrubiosainz/microduck-game-roller` (revisión `4fd7158ff64d394d0765a47ed6bc18298298e195`, Apache 2.0) vía su predecesor Freewheel, y se probaron lanzamientos nuevos y aceleración en bucle cerrado. La comparación entre la política inicial (ejecutada sobre Apple silicon) y la reentrenada muestra mejoras de 5 a 35 milisegundos por salida: 1,055→1,020 s en la salida 1, 1,055→1,025 s en la 2, 1,020→0,995 s en la 3, 1,035→1,000 s en la 4 y 1,035→1,010 s en la 5. El número de pasos de control modificados respecto a la política inicial es de 74 y 76 por salida, y los objetivos cambiados por más de 0,01 radianes oscilan entre 758 y 870. La reconstrucción del grafo ONNX se verifica criptográficamente: `source/rebuild.py` regenera el grafo a partir de la política inicial, las claves de observación y las acciones entrenadas y compara el SHA-256 con el de la evaluación.

## Capacidades

- Control de locomoción en simulación para la prueba de sprint de 2 m sobre rodillos de MicroDuck Arena.
- Generalización a los cinco puntos de salida estándar con 5/5 de finalizaciones y una media oficial de 1,010 s.
- Evaluación sobre conjuntos de salidas no familiares: 1.019 finalizaciones sobre 1.024 inicios en el conjunto "fresh" y 1.021 en el conjunto anterior, con medias de 1,6420 s y 1,5684 s respectivamente.
- Control de bucle cerrado a 50 Hz con 14 objetivos articulares por paso.
- Ejecución en Linux (Arena runner 5) y validación preliminar en Apple silicon.
- No dispone de tool calling, razonamiento multi-paso, capacidad multilingüe, visión ni audio.

## Casos de uso

- Benchmark de políticas de control en simulación: integrar Derby en MicroDuck Arena para reproducir los 1.010 s oficiales y usarlo como línea base frente a nuevas políticas PPO en la misma prueba.
- Investigación en generalización de políticas: los conjuntos de 1.024 inicios no familiares permiten medir la degradación de una política al salir del conjunto de entrenamiento (de 1,010 s a 1,6420 s en el peor caso), con intervalos pareados de 95% por bootstrap.
- Destilación y exportación a ONNX: el repositorio incluye `source/rebuild.py`, `manifest.json`, `SHA256SUMS` y `evaluation.json`, lo que permite usarlo como referencia de pipeline reproducible de política PPO a grafo ONNX verificable.
- Simulación de competiciones multiagente: la comparativa de seis políticas sobre los mismos 1.024 inicios sirve para diseñar torneos y rankings con criterios estadísticos explícitos.
- Validación de controladores en hardware: el autor recomienda explícitamente trabajo adicional de control, pero el modelo sirve como punto de partida para probar en el simulador antes de trasladar un controlador a un robot físico MicroDuck.
- Docencia y prototipado de robótica: con un grafo ONNX liviano y dependencias NumPy 2.4.1 y ONNX 1.23.0, es adecuado para ejercicios de control de bucle cerrado y comparación de políticas en entornos simulados.

## Benchmarks y rendimiento

Los datos publicados proceden de la comparativa del propio modelo en MicroDuck Arena y sus conjuntos de validación.

| Política | Oficial (s) | Media anterior (s) | Llegadas (anterior) | Media fresca (s) | Llegadas (fresca) |
|:---|---:|---:|---:|---:|---:|
| Derby | 1,010 | 1,5684 | 1.021 | 1,6420 | 1.019 |
| jrubiosainz | 0,882 | 1,8678 | 1.008 | 1,8320 | 1.009 |
| HlibPlakhtii | 0,886 | 18,9351 | 553 | 18,4019 | 567 |
| rumezhak | 0,883 | 22,9035 | 449 | 24,5022 | 407 |
| GinDuck | 0,883 | 30,6306 | 250 | 30,4111 | 256 |
| alinalabaz | 0,884 | 39,9619 | 1 | 40,0000 | 0 |
| Freewheel (anterior) | 1,011 | 1,5684 | 1.021 | 1,6420 | 1.019 |

Notas sobre los datos:

- Cada columna usa los mismos 1.024 inicios para todas las políticas. Un fallo penaliza con 40 segundos. Menor es mejor.
- Derby queda primero de seis por media con penalizaciones en el conjunto de salidas nuevas, comparación no oficial. El ranking oficial de la Arena prioriza los cinco inicios familiares.
- Diferencia frente al mejor rival por media: +0,2993 s en el conjunto anterior (intervalo pareado del 95%: -0,0051 a +0,6399 s) y +0,1900 s en el conjunto nuevo (intervalo: -0,1146 a +0,5304 s). Ambos intervalos incluyen el cero, por lo que el orden no es concluyente.
- Validación previa al envío en Linux: 1,010 s de media sobre los cinco inicios estándar, 5/5 llegadas; ejecución de validación separada con 255/256 llegadas y media de 1,605 s.
- Comparativa por inicio (inicial sobre Apple silicon → reentrenada en Linux): 1→1,020 s; 2→1,025 s; 3→0,995 s; 4→1,000 s; 5→1,010 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio declara un tamaño de 0,0 GB y la política es un grafo ONNX de control a 50 Hz con 14 objetivos por paso, por lo que la huella de memoria es pequeña.
- GPU recomendadas: no especificadas por el autor. La evaluación oficial se ejecutó en Linux (Arena runner 5) y hay una prueba previa en Apple silicon.
- Cabe en GPU de consumo: no se documenta un modelo de GPU concreto; el tamaño del grafo permite anticipar ejecución en CPU o GPU modesta, pero el dato no está confirmado en el repositorio.
- Opciones de despliegue: ONNX Runtime mediante el grafo `policy.onnx`; el autor proporciona `source/rebuild.py` con NumPy 2.4.1 y ONNX 1.23.0 para reconstruir y verificar el grafo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el controlador funciona a 50 Hz (20 ms por paso), dato documentado. No se publican cifras de throughput ni de latencia de inferencia del grafo ONNX.

## Comparativa con modelos similares

| Modelo | Rol | Resultado oficial (s) | Media en salidas no familiares (s) | Licencia | Disponibilidad |
|:---|:---|---:|---:|:---|:---|
| Derby | Política de control de sprint 2 m | 1,010 | 1,6420 (fresca) / 1,5684 (anterior) | Apache 2.0 | Hugging Face, grafo ONNX |
| jrubiosainz (microduck-game-roller) | Modelo base de la fusión | 0,882 | 1,8320 / 1,8678 | Apache 2.0 | Hugging Face |
| Freewheel (anterior) | Predecesor del mismo autor | 1,011 | 1,6420 / 1,5684 | Apache 2.0 | Hugging Face |
| HlibPlakhtii | Política participante en Arena | 0,886 | 18,4019 / 18,9351 | no disponible | Enlace en Arena |

Interpretación: Derby es más lento que su modelo base y que otras políticas en los cinco inicios oficiales (0,882–0,886 s frente a 1,010 s), pero es la política más fiable y rápida en inicios no familiares, con 1.019 llegadas frente a 1.009 del modelo base y 553 de HlibPlakhtii. Su ventaja sobre el mejor competidor en salidas nuevas no es estadísticamente concluyente, ya que el intervalo pareado incluye el cero.

## Limitaciones y advertencias

- Es un especialista "solo simulación": el autor indica que, tras cruzar la línea, la política puede volcar de inmediato. No debe emplearse en un robot físico sin rediseño del control.
- Sobreajuste a los cinco inicios estándar: el rendimiento cae de 1,010 s a 1,5684–1,6420 s de media en conjuntos de inicios no familiares.
- El orden frente a las políticas competidoras en inicios nuevos no es concluyente: los intervalos pareados de 95% (-0,0051 a +0,6399 s y -0,1146 a +0,5304 s) incluyen el cero, y los intervalos no corrigen por la selección del mejor competidor entre cinco.
- El grupo de comparación en salidas nuevas es una comparación no oficial, no el ranking oficial de la Arena, que prioriza los cinco inicios familiares.
- El comando de avance de 0,30 m/s es una entrada de control y no una velocidad real medida, lo que complica interpretar el perfil de velocidad resultante.
- Sesgos conocidos y riesgo de alucinación: no aplican como en modelos de lenguaje, pero no hay datos sobre sesgos de política ni sobre comportamiento fuera del rango de observaciones entrenado.
- Idiomas y contexto: no disponible; el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso; el repositorio incluye `LICENSE` y `NOTICE` con la atribución completa de cambios respecto al base.
- Antes de reutilizarlo en producción hay que reproducir el entorno declarado (NumPy 2.4.1, ONNX 1.23.0) y verificar el SHA-256 del grafo reconstruido contra `SHA256SUMS`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-derby
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller (revisión `4fd7158ff64d394d0765a47ed6bc18298298e195`)
- Release anterior del mismo autor: https://huggingface.co/cagataydev/microduck-arena-freewheel
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-derby/tree/b63c4084c975a95a572b7e9e610a663d0375185f
- Resultado oficial en Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNQKP35SG1SN2DFPEP
- Ficheros: `policy.onnx`, `manifest.json`, `evaluation.json`, `official.json`, `field-check.json`, `replication.json`, `SHA256SUMS`, `LICENSE`, `NOTICE`
- Media: `preview.mp4`, `replay.mp4`, `race.mp4`, `poster.png`, `race.jpg`, `film.json`
- Reconstrucción: `source/rebuild.py` y directorio `source/`
