# jrubiosainz/microduck-sock-heist-tide-fe6ff63f

## Resumen

`microduck-sock-heist-tide-fe6ff63f` es una policy de simulacion para robótica publicada por el usuario jrubiosainz en Hugging Face, pensada como entrada para la competicion Microduck Arena 6 m Sock Heist. No es un modelo de lenguaje ni un controlador de robot real: es un artefacto de inferencia en formato ONNX que reproduce trayectorias grabadas de otros participantes sobre los cinco puntos de inicio oficiales del entorno simulado.

El artefacto es un *remix* de tres modelos base de la misma familia (`alinalabaz/microduck-sock-heist-tape-v12`, `rumezhak/microduck-sock-heist-composite-v20` y `DenRakEiw/microduck-sockrates-v5-4635`). Las cinco trayectorias provienen de esas entradas publicadas y se reproducen sin modificar; lo propio del autor es unicamente el grafo de busqueda por fila mas cercana (nearest-row lookup) que las selecciona y ejecuta. El tiempo medio declarado es de 4,617 s, medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

Su relevancia es acotada pero ilustrativa: sirve como ejemplo de artefacto de competicion empaquetado como policy ONNX reproducible (policy SHA-256 `fe6ff63f695b41972aff914fa6cd202ca4a756fe6c9c08bf78f222cc897bafba`) y como caso practico de composicion por lookup sobre trayectorias registradas, una tecnica habitual en entornos de benchmark con estados de inicio fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy ONNX con grafo de busqueda por fila mas cercana (nearest-row lookup) sobre trayectorias grabadas; no es un transformer ni un modelo neuronal generativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); el entorno simulado define un recorrido de 6 m |
| Tipos de cuantizacion | no disponible (artefacto distribuido en ONNX) |
| Idiomas soportados | no disponibles (pipeline de robotica, sin capacidades linguisticas) |
| Licencia | no disponible (las fuentes declaran no tener licencia y no se relicencia nada) |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

No hay un entrenamiento convencional documentado. La policy es un grafo de lookup que, dado un estado de observacion, selecciona la fila mas cercana de una tabla de acciones previamente grabadas. Las cinco trayectorias que alimentan la tabla provienen literalmente de otros modelos: los seeds 1 y 2 de `microduck-sock-heist-tape-v12` de alinalabaz, los seeds 3 y 4 de `microduck-sock-heist-composite-v20` de rumezhak, y el seed 5 de `microduck-sockrates-v5-4635` de DenRakEiw. Todas se reproducen sin cambios.

La idea de busqueda por fila mas cercana sigue a `a1rb4Ck/microduck-heist`. No se indica numero de tokens, composicion de dataset, ni fases de RLHF o DPO, porque el objeto no es un modelo de lenguaje. El autor declara explicitamente que el artefacto es solo de simulacion, que no es un controlador para un robot real y que no es un walker general: reproduce acciones grabadas en los cinco inicios oficiales y no generaliza fuera de ellos.

## Capacidades

- Reproduccion determinista de cinco trayectorias sobre los cinco puntos de inicio oficiales del entorno Microduck Arena 6 m Sock Heist.
- Tiempos de recorrido declarados por seed: 4,495 s (seed 1), 4,935 s (seed 2), 4,505 s (seed 3), 4,495 s (seed 4) y 4,655 s (seed 5); media de 4,617 s.
- Inferencia via ONNX Runtime, con ejecucion verificada en Linux x86_64 con MuJoCo 3.10.0.
- Reproducibilidad verificable mediante hash SHA-256 de la policy y fichero de recibo de ejecucion (`x86-replay-receipt.json`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision: no es un modelo de lenguaje.

## Casos de uso

- Validacion de runners de la Arena: la policy sirve como referencia reproducible con tiempos y hash conocidos para comprobar que una instalacion de MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produce resultados identicos.
- Pruebas de regresion en CI: al tener un recibo de ejecucion y un hash de policy, puede usarse como *golden test* para detectar cambios de comportamiento en el entorno simulado o en el runner.
- Analisis de tecnicas de lookup sobre trayectorias: permite estudiar hasta que punto un grafo de fila mas cercana puede reconstruir el rendimiento de policies ya entrenadas sin reentrenar.
- Estudio de reproducibilidad de resultados de competicion: los tiempos por seed y la trazabilidad a las fuentes (`NOTICE` pinnea cada revision) permiten auditar de donde sale cada resultado.
- Prototipado de sistemas de puntuacion de entradas: util para construir evaluadores que comparen entradas de la Arena a partir de sus recibos de ejecucion.
- Documentacion de buenas practicas de atribucion en merges: el modelo muestra como declarar autorias y revisiones exactas cuando las fuentes no tienen licencia explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los tiempos de recorrido por seed que se muestran a continuacion, medidos con el runner 5 de la Arena:

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,495 | `microduck-sock-heist-tape-v12` (alinalabaz), sin cambios |
| 2 | 4,935 | `microduck-sock-heist-tape-v12` (alinalabaz), sin cambios |
| 3 | 4,505 | `microduck-sock-heist-composite-v20` (rumezhak), sin cambios |
| 4 | 4,495 | `microduck-sock-heist-composite-v20` (rumezhak), sin cambios |
| 5 | 4,655 | `microduck-sockrates-v5-4635` (DenRakEiw), sin cambios |
| Media | 4,617 | - |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0,0 GB y el artefacto es un grafo de lookup ONNX, por lo que la huella en memoria es minima.
- GPU recomendadas: no se especifican; la verificacion declarada se hizo en Linux x86_64 con ONNX Runtime 1.24.4, sin mencion de acelerador.
- Ejecucion en GPU de consumo: no disponible como dato, pero al ser una policy ONNX de lookup es previsible que funcione en CPU sin requisitos especiales.
- Opciones de despliegue: ONNX Runtime (version verificada 1.24.4) junto con el runner 5 de la Arena y MuJoCo 3.10.0. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma aislada; los tiempos de recorrido por seed rondan los 4,5 s en el entorno simulado.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-tide-fe6ff63f` | Remix con lookup ONNX sobre 5 trayectorias | 4,617 s | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-sock-heist-tape-v12` | Entrada original de la Arena (fuente de seeds 1 y 2) | no disponible en esta ficha | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v20` | Entrada original de la Arena (fuente de seeds 3 y 4) | no disponible en esta ficha | no disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v5-4635` | Entrada original de la Arena (fuente del seed 5) | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables fuera de esta familia.

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente que no es un controlador para un robot real.
- No es un walker general: reproduce acciones grabadas sobre los cinco inicios oficiales y no generaliza a otras condiciones iniciales.
- Riesgo de sobreajuste al entorno: los tiempos dependen del runner 5 de la Arena, de MuJoCo 3.10.0, de ONNX Runtime 1.24.4 y de numpy 2.4.1; cambios de version pueden alterar los resultados.
- Licencia incierta: las fuentes declaran no tener licencia y el autor no relicencia nada; no se pidio permiso a los autores originales antes de publicar la entrada. Cualquier uso comercial queda sin cobertura clara.
- Atribucion: el merito del rendimiento corresponde a alinalabaz, rumezhak y DenRakEiw, no al autor del remix.
- Sin datos de sesgo, alucinacion o cobertura idiomatica porque no es un modelo de lenguaje ni realiza generacion de texto.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento posterior a su creacion.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-tide-fe6ff63f
- Modelo base 1: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v12
- Modelo base 2: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Modelo base 3: https://huggingface.co/DenRakEiw/microduck-sockrates-v5-4635
- Referencia de la tecnica de lookup: https://huggingface.co/a1rb4Ck/microduck-heist
