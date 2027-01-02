# jrubiosainz/microduck-sock-heist-relay176-remix-041a6806

## Resumen

`microduck-sock-heist-relay176-remix-041a6806` es una politica de control para robots simulados dentro de Microduck Arena, una competicion de agentes en MuJoCo. Lo publica el usuario `jrubiosainz` como entrada para el evento "6 m Sock Heist" y no es un controlador para robots reales: reproduce acciones grabadas sobre los cinco puntos de inicio oficiales.

Tecnicamente es una red neuronal pequeña de dos capas ocultas de 256 neuronas que observa altura, velocidad y distancia, entrenada con refuerzo (PPO) en una copia exacta del simulador de la Arena y exportada a ONNX. El modelo combina pesos propios entrenados por el autor con componentes derivados de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, mediante un merge.

Su relevancia es limitada y acotada al ecosistema Microduck: sirve como referencia de politica rapida y reproducible para el evento Sock Heist, con una media declarada de 4,250 s en cinco semillas y trazabilidad explicita de procedencia. No tiene utilidad fuera de esa simulacion ni de ese tipo de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas ocultas de 256 neuronas (politica ONNX para Microduck Arena) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (observaciones puntuales: altura, velocidad y distancia) |
| Tipos de cuantizacion | no disponible (exportacion ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia y no se relicencia nada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La politica es una red totalmente conectada de dos capas ocultas de 256 unidades que produce acciones continuas a partir de observaciones del entorno: altura, velocidad y distancia. El autor entrenó esta red con PPO en una copia exacta del simulador de Microduck Arena sobre los cinco puntos de inicio oficiales, en un proceso en tres fases: imitation de la red incluida en `rosscomp-sprint-get-your-own-policy` (que invita explicitamente a continuar el entrenamiento), optimizacion para velocidad en el Sprint plano de 2 m y, por ultimo, ajuste para el evento Sock Heist (carrera hasta la luz roja, parada, espera en el circulo y carrera hasta meta).

Los pesos del modelo resultan de un merge entre esa red entrenada por el autor y componentes de la entrada previa `sock-heist-relay171-remix-329dd1b2`. Adicionalmente, las semillas 2, 4 y 5 se aceleraron mediante una busqueda posterior sobre las acciones grabadas, incluyendo el arranque. No se utilizan carreras grabadas por `dafrost22`, respetando la peticion de su model card. La hash SHA-256 de la politica reportada es `041a68066dbfcb869e7dc793cd0361fd2cf50460e1ccd343dc8a9ce1162caa81`.

## Capacidades

- Generacion de acciones de control para un robot simulado en Microduck Arena sobre los cinco puntos de inicio oficiales.
- Ejecucion de la secuencia del evento Sock Heist: arranque, carrera hasta la luz roja, frenado, espera en el circulo y carrera hasta meta.
- Reproduccion determinista de trayectorias grabadas (replay) con tiempos verificados dos veces.
- Observacion de altura, velocidad y distancia como entradas de la politica.
- Exportacion en ONNX para ejecucion con ONNX Runtime.
- No dispone de soporte de lenguaje natural, tool calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de entradas en Microduck Arena: usar la politica como baseline de referencia para medir tiempos de otros participantes en el evento Sock Heist, con la media de 4,250 s como cota.
- Reproduccion de resultados: al ser un replay ONNX con hash fijada y recibo `x86-replay-receipt.json`, permite verificar la reproducibilidad de tiempos en Linux x86_64 con runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Entrenamiento posterior por parte de otros autores: al ser una red de 2x256 con observaciones ampliadas, es un punto de partida ligero para continuar con PPO en otros eventos o variantes.
- Comparativa de politicas de merge: sirve como ejemplo documentado de merge entre una politica propia y una entrada previa sin reutilizar carreras ajenas.
- Validacion de pipelines de simulacion MuJoCo: util para comprobar que el stack numpy/MuJoCo/ONNX Runtime reproduce trayectorias antes de integrar politicas mayores.
- Investigacion sobre busqueda de acciones post-entrenamiento: el metodo de acelerar runs grabados (seeds 2, 4 y 5) es un caso practico de refinamiento sobre replay.

## Benchmarks y rendimiento

Resultados declarados por el autor en el evento Sock Heist, medidos dos veces en Linux x86_64 con runner 5:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,130 | entrada previa `sock-heist-relay171-remix-329dd1b2` (sin cambios) |
| 2 | 4,560 | politica propia, grabada y acelerada por busqueda |
| 3 | 4,145 | entrada previa `sock-heist-relay171-remix-329dd1b2` (sin cambios) |
| 4 | 4,185 | politica propia, grabada y acelerada por busqueda |
| 5 | 4,230 | politica propia, grabada y acelerada por busqueda |
| Media | 4,250 | — |

No se han publicado resultados de benchmarks comparativos frente a otras entradas de Microduck Arena en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la red es un MLP de 2x256 y cabe con holgura en CPU.
- GPU recomendadas: no requiere GPU; ejecutable en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer, incluso integrada, y en CPU sin problemas.
- Opciones de despliegue: ONNX Runtime (entorno verificado: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y el runner 5 de Microduck Arena.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se reportan tiempos de finalizacion de carrera (media 4,250 s en simulacion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay176-remix-041a6806` | Politica ONNX Microduck Arena | no disponible (MLP 2x256) | no disponible | Media 4,250 s en 5 semillas | no disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay171-remix-329dd1b2` | Politica ONNX Microduck Arena | no disponible | no disponible | 4,130 s y 4,145 s en semillas 1 y 3 | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Politica ONNX Microduck Arena | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | Idea de busqueda por vecino mas cercano | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en credits) |

## Limitaciones y advertencias

- Solo simulacion: no es un controlador para un robot real y no debe trasladarse a hardware fisico sin un estudio previo.
- No es un walker general: reproduce acciones grabadas sobre los cinco puntos de inicio oficiales y no generaliza fuera de ellos.
- Riesgo de sobreajuste al simulador: la politica esta entrenada en una copia exacta del entorno de la Arena; cambios en el modelo fisico o en los puntos de inicio invalidan el rendimiento.
- Licencias sin definir: el autor declara que las fuentes no tienen licencia y que no relicencia nada; el uso comercial queda sin garantias y sujeto a lo que decidan los autores originales.
- Creditos pendientes: el autor pide que si algun autor se opone, se abra una discusion en la pagina del modelo.
- Sin idiomas ni capacidades de lenguaje: no aplica a tareas de texto, agentes ni chatbots.
- Trazabilidad: el uso fuera del runner 5 con las versiones indicadas puede producir tiempos distintos a los 4,250 s reportados.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay176-remix-041a6806
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay171-remix-329dd1b2
- Modelo base 2: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de metodo: https://huggingface.co/a1rb4Ck/microduck-heist
