# jrubiosainz/microduck-tug-r299-4d1a9973

## Resumen

`microduck-tug-r299-4d1a9973` es una política de control para robótica simulada, publicada por el usuario `jrubiosainz`, que compite en la modalidad Tug of War de la Microduck Arena, un espacio de competición de Hugging Face gestionado por Pollen Robotics. El modelo no controla un robot físico: es una política entrenada y optimizada para simulación (MuJoCo), y su artefacto distribuido es un fichero ONNX identificado por el hash SHA-256 `4d1a9973671dc7909b13a48c0da1e28bf14099599adbe86370b5f8f84ea9d469`.

Técnicamente, el repositorio es un *remix por merge* de veinte políticas previas de la comunidad (DenRakEiw, alinalabaz, rumezhak, GinDuck y alexhegit), sobre las que el autor aplica una búsqueda local que ajusta únicamente algunas acciones al final de cada combate y conserva el cambio solo si la puntuación mejora al reproducirlo con el código de la Arena. La puntuación media declarada en las cinco "rating bouts" (semillas 1 a 5) es de 169,011213 cm, con un máximo de 169,47001 cm en la semilla 4.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de optimización de políticas *black-box* (ajuste selectivo de acciones + validación determinista en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4) que produce trazas reproducibles bit a bit. No dispone de datos de arquitectura, parámetros, contexto ni idiomas, y carece de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control exportada a ONNX; no se describe red neuronal, transformer ni SSM) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto distribuido en formato ONNX) |
| Idiomas soportados | No aplica / no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | No disponible (el autor indica que sus fuentes, salvo el trabajo de alexhegit en Apache-2.0, no declaran licencia y que no se relicencia nada) |
| Formato de pesos | ONNX (identificado por SHA-256 `4d1a9973671dc7909b13a48c0da1e28bf14099599adbe86370b5f8f84ea9d469`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. El repositorio se publica con la librería `microduck`, la etiqueta de pipeline `robotics` y pesos en ONNX, y el propio autor lo ejecuta mediante ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1. La política base de la mayoría de los combates (todos los de copa) es el resultado de una cadena de *fine-tuning* y búsqueda comunitaria: `DenRakEiw/songkran-duck-tug14` → `rumezhak/tug-cup7-tug14-search-own` → `alinalabaz/tug-cup8` → `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El método de entrenamiento declarado no es un entrenamiento completo, sino una búsqueda local sobre políticas existentes: cada "rating bout" parte del mejor combate publicado para esa semilla y el autor ajusta unos pocos valores de acción cerca del final del episodio, reproduce el combate con el código de la Arena y mantiene la modificación únicamente si la métrica (distancia en centímetros) sube. Las primeras 26 acciones de cada combate no se tocan. Las mejoras registradas por el autor son de 0,000823 cm (semilla 1), 0,004995 cm (semilla 2), 0,000495 cm (semilla 3) y 0,000656 cm (semilla 4); en la semilla 5 la puntuación no cambia y se ajustan 25 valores de acción. Como innovación técnica, destaca la verificación de determinismo: dos procesos Linux x86_64 separados en el *runner* 5 de la Arena obtuvieron los cinco resultados y la misma traza, con un recibo de reproducción `x86-replay-receipt.json`.

## Capacidades

- Control de una política de locomoción/tracción en la modalidad Tug of War de la Microduck Arena (simulación).
- Generación de acciones de control en episodios evaluados por semilla (combates 1 a 5), con trazas reproducibles.
- Ejecución determinista e independiente del entorno: mismo resultado en dos procesos separados con el *stack* numpy + MuJoCo + ONNX Runtime.
- Reutilización de políticas *fine-tuned* de la comunidad mediante *merge*, heredando su comportamiento en la fase inicial del episodio.
- Ajuste selectivo de acciones tardías para incrementar la puntuación final del combate.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Competición en la Microduck Arena: la política se envía como entrada al espacio de evaluación de Pollen Robotics para disputar combates de Tug of War y compararse con el resto de entradas publicadas.
- Experimentos de optimización *black-box* sobre políticas existentes: sirve como caso de estudio de búsqueda local que solo acepta cambios cuando la puntuación reproducida por el motor mejora, aplicable a otros problemas de control simulado.
- Verificación de determinismo de simulaciones: el recibo `x86-replay-receipt.json` documenta un protocolo de doble ejecución en procesos distintos, útil para validar la reproducibilidad de un *runner* de MuJoCo + ONNX.
- Análisis de sensibilidad de acciones tardías: al conservar intactas las primeras 26 acciones y modificar solo el tramo final, permite estudiar el impacto de unas pocas decisiones en la métrica global del episodio.
- Revisión de trazabilidad y procedencia de pesos: la model card y el fichero `NOTICE` listan cada fuente con su revisión exacta, lo que sirve como ejemplo de auditoría de un *merge* de veinte políticas comunitarias.
- Investigación sobre fusiones de políticas de robótica: la cadena de *fine-tuning* documentada (songkran-duck-tug14 → tug-cup7-tug14-search-own → tug-cup8 → tug-cup8-a66-g66-centre) permite analizar cómo se acumula calidad a lo largo de fusiones sucesivas.

## Benchmarks y rendimiento

| Rating bout | Puntuación (cm) | Origen del combate |
|---|---|---|
| Seed 1 | 169,07226 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm); mejora de 0,000823 cm |
| Seed 2 | 169,13195 | DenRakEiw `git-pull-force-v17zp-169009` (169,12695 cm); mejora de 0,004995 cm |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` (168,82331 cm), búsqueda sobre DenRakEiw `git-pull-force-v16-169004`; mejora de 0,000495 cm |
| Seed 4 | 169,47001 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm); mejora de 0,000656 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm); mismo resultado, 25 valores de acción ajustados |
| Media | 169,011213 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de una política de control, por lo que el requisito real dependerá del tamaño de la red, que no se documenta.
- GPU recomendadas: no disponibles. Por el uso previsto (política de robótica simulada bajo ONNX Runtime), no parece requerir aceleración GPU dedicada, pero el dato no está publicado.
- Cabe en GPU consumer: no disponible (no se confirma ni se descarta).
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, validado en Linux x86_64 en el *runner* 5 de la Microduck Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI, que son *runtimes* de modelos de lenguaje y no aplican a este pipeline `robotics`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r299-4d1a9973` | No disponible | No disponible | Media 169,011213 cm (semillas 1-5) | No disponible | Público en Hugging Face, 0 descargas, 0 likes |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | No disponible | No disponible | 169,07144 cm (semilla 1) | No disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | No disponible | No disponible | 168,82331 cm (semilla 3) | No disponible | Público en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No disponible | No disponible | No disponible | Público en Hugging Face |
| `alexhegit/microduck-tug-rocm` | No disponible | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |

## Limitaciones y advertencias

- Modelo de simulación: el autor indica explícitamente que está pensado solo para simulación y que no es un controlador para un robot real.
- Mejoras marginales: los incrementos registrados frente a los combates de los que parte están entre 0,000495 cm y 0,004995 cm, es decir, en el orden de micrómetros, y la semilla 5 no mejora en absoluto.
- Licencias sin resolver: salvo el trabajo de alexhegit (Apache-2.0, cuyo texto se incluye), el resto de fuentes no declara licencia, no se relicencia nada y el autor no contactó con ellas antes de publicar; cualquier uso comercial queda por tanto sujeto a aclaración con los autores originales.
- Riesgo jurídico/reputacional: el propio autor solicita que, si algún autor original se opone, se abra una discusión en el repositorio.
- Trazabilidad comprobada solo parcialmente: la evidencia se limita a dos ejecuciones en un mismo *runner* (Linux x86_64, runner 5) con versiones fijas de numpy, MuJoCo y ONNX Runtime; no hay garantía de equivalencia en otras plataformas o versiones (por ejemplo, ROCm o ARM).
- Reproducción dependiente de la Arena: las puntuaciones solo son válidas bajo el código de evaluación de Microduck Arena y las semillas concretas indicadas; no se puede extrapolar a episodios arbitrarios.
- Sin metadatos de arquitectura, tamaños, contexto ni idiomas: cualquier evaluación generativa o multilingüe carece de sentido para este artefacto.
- Sesgos: no se documenta análisis de sesgos; en un modelo de robótica simulada no aplica el sesgo lingüístico, pero sí la sobreoptimización al banco de evaluación concreto (semillas 1-5), que puede penalizar la generalización a otras semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r299-4d1a9973
- Microduck Arena (espacio de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base citada: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes comunitarias relevantes: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009, https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/alexhegit/microduck-tug-rocm
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de código: no disponible
- Demo interactiva: no disponible (la evaluación se realiza en el espacio de la Microduck Arena)
