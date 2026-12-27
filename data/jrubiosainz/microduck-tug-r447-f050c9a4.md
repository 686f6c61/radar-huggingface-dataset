# jrubiosainz/microduck-tug-r447-f050c9a4

## Resumen

`jrubiosainz/microduck-tug-r447-f050c9a4` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación de robótica basado en MuJoCo para el robot Microduck de Pollen Robotics. Lo publica el usuario jrubiosainz como entrada de la arena y se distribuye en formato ONNX con la librería `microduck`, sin que exista información sobre arquitectura interna, número de parámetros ni longitud de contexto.

El modelo es un "remix": fusiona (relación `merge`) veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y aplica una búsqueda propia que ajusta un pequeño número de acciones al final de cada combate de rating. El resultado declarado es una media de 169,049728 cm en los cinco combates de rating evaluados con semillas 1 a 5.

Su relevancia es acotada y experimental: sirve como referencia reproducible en un benchmark de simulación para comparar políticas de control, no como modelo de lenguaje ni como controlador de un robot real. El propio autor advierte explícitamente que es solo simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran licencias diversas; solo las contribuciones de alexhegit son Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura de la red (número de capas, dimensión de las capas ocultas, tipo de red o política). La información disponible indica que el modelo es un merge de veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v7` hasta `v69`, `DenRakEiw/microduck-git-pull-force-*`, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y las propias `jrubiosainz/microduck-tug-cup7-rocm-*` y `microduck-tug-cup8-a66-g66-centre`.

El procedimiento de mejora es una búsqueda local sobre la trayectoria: cada combate de rating parte del mejor resultado publicado para esa semilla, se modifican algunas acciones cerca del final del combate, se reproduce con el código de la arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Para el resto de combates (incluidos los de copa) se usa la política de `microduck-tug-cup8-a66-g66-centre`, que a su vez encadena fine-tuning de alinalabaz sobre rumezhak, y este sobre DenRakEiw. No hay información sobre datasets, número de tokens, RLHF, DPO ni técnicas de aceleración de inferencia.

## Capacidades

- Control de política en el entorno de simulación Tug of War de Microduck Arena (MuJoCo).
- Reproducción determinista verificada: dos procesos Linux x86_64 independientes en el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza.
- Evaluación en cinco combates de rating con semillas 1 a 5, con puntuaciones individuales publicadas.
- Ejecución de combates de copa mediante la política `microduck-tug-cup8-a66-g66-centre`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Benchmark de políticas de control en simulación: usar la puntuación media de 169,049728 cm como línea base frente a nuevas políticas en la Microduck Arena.
- Reproducción de resultados: ejecutar la política en el runner oficial con las versiones fijadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y comparar la traza con `x86-replay-receipt.json` para validar que una réplica del entorno funciona.
- Estudio de búsqueda local sobre trayectorias: comparar las puntuaciones de partida de cada fuente con las obtenidas tras ajustar pocas acciones finales para medir el retorno marginal de la búsqueda.
- Evaluación de fusiones de políticas: analizar cómo un merge de veinte políticas se comporta frente al mejor modelo individual de cada semilla.
- Investigación en robótica simulada: utilizar el entorno como banco de pruebas barato para métodos de control antes de transferirlos a hardware.
- Docencia y demostración: mostrar en un taller cómo se versionan, comparten y comparan políticas en un espacio de Hugging Face, con hashes SHA-256 y créditos de autoría.

## Benchmarks y rendimiento

Resultados declarados en la model card para los cinco combates de rating:

| Combate | Puntuacion (cm) | Fuente de partida | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,07326 | `DenRakEiw/git-pull-force-v17zs-169009` (169,07144 cm) | 0,001824 cm |
| Seed 2 | 169,21838 | `alinalabaz/tug-rating-v66` (169,13251 cm) | 0,085872 cm |
| Seed 3 | 168,92889 | `alinalabaz/tug-rating-v69` (168,82384 cm) | 0,105041 cm |
| Seed 4 | 169,47007 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | 0,000721 cm |
| Seed 5 | 168,55804 | `DenRakEiw/git-pull-force-v17zt-169011` (168,55804 cm) | Sin mejora; 25 valores de acción ajustados |
| Media | 169,049728 | — | — |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de modelos de lenguaje, por no ser un modelo de esa categoría.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio declara un tamaño de 0,0 GB y no se detalla el tamaño de los pesos ONNX.
- GPU recomendadas: no disponible. El autor solo documenta ejecución en CPU sobre Linux x86_64 mediante ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: ONNX Runtime (versión de referencia 1.24.4) con numpy 2.4.1 y MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación con este modelo | Puntuación de partida (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-r66` | Fuente para Seed 2 | 169,13251 | No declarada | Pública en Hugging Face |
| `alinalabaz/microduck-tug-r69` | Fuente para Seed 3 | 168,82384 | No declarada | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Fuente para Seed 1 | 169,07144 | No declarada | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Fuente para Seed 4 | 169,46935 | No declarada | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Fuente para Seed 5 | 168,55804 | No declarada | Pública en Hugging Face |
| `alexhegit/microduck-tug-rocm` | Fuente del merge | no disponible | Apache-2.0 | Pública en Hugging Face |

No se dispone de datos de parámetros ni de contexto para estos modelos; la comparación se limita a la puntuación publicada y a la licencia.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Sesgos conocidos: no disponibles; no se documenta evaluación fuera de las cinco semillas de rating.
- Riesgo de sobreajuste a las semillas evaluadas: la búsqueda modifica acciones cerca del final de cada combate concreto, por lo que la mejora puede no generalizar a otras semillas ni a combates de copa.
- Licencias: las fuentes de las que deriva el merge no declaran licencia salvo alexhegit (Apache-2.0, cuyo texto se incluye). El autor señala que no relicencia el trabajo de terceros, que no pidió permiso y que abrirá revisión si algún autor objeta; no se puede asumir uso comercial libre.
- Idiomas y contexto: no aplican, pero no hay información que permita descartar restricciones adicionales.
- Repositorio de tamaño 0,0 GB y cero descargas: conviene verificar la integridad de los archivos y la presencia de `NOTICE` y `x86-replay-receipt.json` antes de reproducir la evaluación.
- Dependencia de versiones exactas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1): cambios de versión pueden alterar la traza y la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r447-f050c9a4
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes citadas:
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v69
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Archivos de evidencia mencionados en la model card: `x86-replay-receipt.json` y `NOTICE` (en el repositorio del modelo)
