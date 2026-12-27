# DenRakEiw/microduck-git-pull-force-v17zi-169009

## Resumen

`DenRakEiw/microduck-git-pull-force-v17zi-169009` es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), empaquetada como modelo ONNX y publicada en Hugging Face con el identificador `git-pull-force-v17zi-169009`. El autor, DenRakEiw, la describe como una política perpetua: una marcha que se carga en una ranura de política del demonio `robotctl` y se ejecuta hasta que se le indique lo contrario, a 50 Hz, con observaciones de 61 dimensiones y 14 acciones.

El artefacto es un híbrido de dos componentes en un único archivo. Por un lado incluye una red de "cup" propia, entrenada mediante self-play y promediada a partir de checkpoints del autor, que disputa todos los combates de la copa. Por otro lado incorpora cinco "rating bouts" que son cintas de acciones fijas obtenidas mediante un remix encadenado de búsquedas locales y de búsquedas de otros autores del ecosistema microduck (alinalabaz, jrubiosainz, GinDuck), con métricas declaradas en centímetros que rondan los 168,5 a 169,5 cm.

Su relevancia es acotada pero específica: forma parte de una cadena de iteraciones colaborativas sobre políticas de locomoción de microduck en las que cada entrada mejora marginalmente a la anterior, y sirve como ejemplo de formato de distribución de políticas RL (ONNX más `manifest.json` con esquema 2) para robots de bajo coste. El modelo base declarado es `alinalabaz/microduck-tug-rating-v50`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para robótica, exportada a ONNX (detalles de la red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control con observación de 61 dimensiones y 14 acciones a 50 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red neuronal (capas, tamaño de las mismas ni número de parámetros). Lo que sí se documenta es que se trata de una política de control para el robot microduck con espacio de observación de 61 dimensiones, espacio de acción de 14 dimensiones y frecuencia de control de 50 Hz. La política es perpetua: no termina por condición de episodio, sino que se ejecuta de forma continua como una marcha.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el export se hizo desde un checkout con cambios sin confirmar. El componente de red de copa se entrenó por self-play y se promedió a partir de checkpoints propios del autor. Los cinco rating bouts no son redes entrenadas por gradiente, sino cintas de acciones fijas construidas mediante búsqueda local y encadenamiento iterativo de bouts de otros autores (alinalabaz, jrubiosainz y GinDuck), con mejoras marginales sucesivas. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto.

## Capacidades

- Control de locomoción del robot microduck a 50 Hz mediante política perpetua de marcha.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones.
- Normalización de observaciones integrada en el propio grafo ONNX.
- Ejecución de combates de la copa mediante la red de "cup" incluida, entrenada por self-play.
- Reproducción determinista de cinco bouts de rating mediante cintas de acciones fijas.
- Carga directa en el demonio del robot mediante el comando `robotctl policy load <slot>`.
- Compatibilidad con el esquema 2 de manifiestos de política de microduck.
- No soporta tool calling, razonamiento multi-paso, generación de texto, visión ni procesamiento de lenguaje: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Validación de políticas de marcha en simulación: el modelo declara explícitamente que es solo para simulación y no para un robot real, por lo que su uso principal es evaluar y comparar gaitas de microduck dentro del ecosistema de simulación antes de transferirlas a hardware.
- Benchmarking comunitario en el ecosistema microduck: las métricas en centímetros (por ejemplo, 169,00956 cm para esta entrada) permiten situar la política en la cadena de versiones y compararla con `alinalabaz/microduck-tug-rating-v50` (169,06973 cm) u otras entradas de jrubiosainz.
- Iteración colaborativa sobre bouts de la copa: el modelo documenta explícitamente la genealogía de cada cinta de acciones, de modo que otro investigador puede tomar un bout concreto y mejorarlo con su propia búsqueda local, manteniendo trazabilidad del origen.
- Distribución de políticas en formato ONNX con manifiesto: sirve como referencia práctica de cómo empaquetar una política RL (grafo ONNX con normalizador embebido más `manifest.json` conforme al esquema 2) para el demonio `robotctl` del robot.
- Carga y ejecución mediante `robotctl`: el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zi-169009` permite integrar la política en un flujo de trabajo con el demonio del robot sin pasos manuales de conversión.
- Estudio de políticas perpetuas: al ser una marcha que se ejecuta hasta que se le indica lo contrario, es útil para analizar el comportamiento de políticas sin condición de terminación en tareas de locomoción continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente métricas en centímetros asociadas a cada bout de la copa (169,00956 cm para esta entrada; 169,06977 cm para el seed 1; 169,46933 cm para el seed 4; 168,55801 cm para el seed 5; 169,12687 cm para el seed 2; 168,82381 cm para el seed 3), pero no especifica la métrica exacta ni el protocolo de evaluación.

| Entrada / seed | Valor declarado (cm) | Origen documentado |
|---|---|---|
| Entrada principal (v17zi-169009) | 169,00956 | Remix propio sobre bouts de terceros |
| Seed 1 | 169,06977 | Búsqueda sobre `alinalabaz/microduck-tug-rating-v50` |
| Seed 2 | 169,12687 | `jrubiosainz/microduck-tug-r169-7bcb0965` sin cambios |
| Seed 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d` sin cambios |
| Seed 4 | 169,46933 | Búsqueda sobre `alinalabaz/microduck-tug-rating-v49` |
| Seed 5 | 168,55801 | Búsqueda sobre `alinalabaz/microduck-tug-rating-v49` sin cambios |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio se reporta como 0,0 GB, lo que sugiere un artefacto ONNX pequeño, pero no se publica el número de parámetros ni el tamaño exacto del archivo.
- GPU recomendadas: no disponible. Con un tamaño de repositorio de 0,0 GB, la inferencia debería caber en cualquier GPU de consumo e incluso ejecutarse en CPU, aunque no se aportan cifras de latencia ni consumo.
- Cabida en GPU de consumo: previsiblemente sí por tamaño, pero no confirmado en la documentación.
- Opciones de despliegue: ejecución mediante el runtime ONNX y carga en el robot a través del demonio `robotctl` (`sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zi-169009`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control.
- Latencia y throughput: la frecuencia nominal de control es de 50 Hz, pero no se publican mediciones de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zi-169009` | no disponible | no aplica (observación 61-D) | 169,00956 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v50` (base) | no disponible | no aplica (observación 61-D) | 169,06973 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r169-7bcb0965` | no disponible | no aplica (observación 61-D) | 169,12687 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r134-d7d8e28d` | no disponible | no aplica (observación 61-D) | 168,82381 cm | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only, not for a real robot": la política no está validada para su ejecución en un microduck físico y no debería usarse en hardware sin evaluación previa.
- La licencia no está indicada en Hugging Face ni en la model card, de modo que no puede determinarse si el uso comercial está permitido.
- El repositorio aparece con 0,0 GB de tamaño y no se detalla el contenido real de los archivos, por lo que la integridad y completitud del artefacto no pueden verificarse a partir de los metadatos.
- El export se realizó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` del repositorio `pollen-robotics/microduck_rl`, lo que introduce incertidumbre sobre la reproducibilidad exacta del entrenamiento.
- El modelo documenta una genealogía extensa de bouts de terceros y el propio autor reconoce que, si algún autor original objetara, se abra una discusión; existe por tanto un riesgo de conflicto de atribución o de derechos sobre las cintas de acciones heredadas.
- La red de la copa se entrena por self-play y se promedia a partir de checkpoints propios, sin métricas formales de generalización; no hay evidencia publicada de robustez ante condiciones o perturbaciones distintas de las de la simulación empleada.
- Al ser una política perpetua, no existe condición de terminación natural: un modo de fallo en la marcha se sostendría indefinidamente en lugar de cerrar el episodio.
- No se indican sesgos, datos de evaluación independientes ni protocolo formal de medición de los valores en centímetros, lo que limita la comparabilidad con otras entradas.

## Enlaces

- [Hugging Face: DenRakEiw/microduck-git-pull-force-v17zi-169009](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zi-169009)
- [Modelo base: alinalabaz/microduck-tug-rating-v50](https://huggingface.co/alinalabaz/microduck-tug-rating-v50)
- [Repositorio microduck en GitHub](https://github.com/pollen-robotics/microduck)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se proporciona URL directa en la información disponible)
- [jrubiosainz/microduck-tug-r169-7bcb0965](https://huggingface.co/jrubiosainz/microduck-tug-r169-7bcb0965)
- [jrubiosainz/microduck-tug-r134-d7d8e28d](https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d)
- [alinalabaz/microduck-tug-rating-v49](https://huggingface.co/alinalabaz/microduck-tug-rating-v49)
