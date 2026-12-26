# jrubiosainz/microduck-tug-r49-0963c7b2

## Resumen

`microduck-tug-r49-0963c7b2` es una política neuronal en formato ONNX publicada por el usuario `jrubiosainz` para la competición **Tug of War** de la Microduck Arena, un entorno de simulación de robótica impulsado por MuJoCo. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card lo declara explícitamente como "simulation only" y "not a controller for a real robot".

Se trata de un *remix* construido mediante fusiones (`base_model_relation: merge`) de veinte políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio autor), sobre las que se aplica una búsqueda local que ajusta un pequeño número de acciones al final de cada combate. El resultado es una política especializada en maximizar la distancia de arrastre (en centímetros) en cinco semillas de evaluación de la Arena, con una media reportada de 169,006984 cm.

Su relevancia es acotada pero clara dentro de la comunidad de robótica simulada: documenta de forma reproducible (hash SHA-256 de la política, recibo de replay en `x86-replay-receipt.json`) cómo se combinan políticas existentes y se refinan con búsqueda para mejorar puntuaciones en un benchmark concreto. No aporta información sobre arquitectura, tamaño de parámetros ni datos de entrenamiento más allá de la cadena de modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; no se detalla topología) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de política robótica, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (los modelos fuente declaran ausencia de licencia, salvo alexhegit con Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política (número de capas, tipo de red, entradas y salidas). Lo que sí documenta es el proceso de construcción: el modelo es una **fusión** de veinte políticas base, identificadas en el campo `base_model`, entre las que se incluyen `alinalabaz/microduck-tug-rating-v41`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`, entre otras.

El procedimiento de refinamiento es una búsqueda local sobre las acciones finales de cada combate: se parte del mejor *bout* publicado para cada semilla, se modifican unas pocas acciones cerca del final, se reproduce el combate con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada *bout* quedan intactas. Para el resto de combates (todos los de copa) se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, a su vez un ajuste fino de alinalabaz sobre la política de rumezhak, construida sobre `songkran-duck-tug14` de DenRakEiw.

La verificación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza. El hash SHA-256 de la política es `0963c7b20fa52142bf0d056515d3a87dae0b228f755c1fc2bce839e6a64185b4`.

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de la Microduck Arena.
- Evaluación en cinco semillas de *rating bout* con puntuaciones documentadas individualmente.
- Reproducibilidad verificada mediante hash de política y recibo de replay (`x86-replay-receipt.json`).
- Ejecución en ONNX Runtime sobre Linux x86_64 con MuJoCo 3.10.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento, visión, audio ni ninguna capacidad multimodal.

## Casos de uso

- **Evaluación comparativa de políticas en la Microduck Arena**: el modelo sirve como entrada de referencia para medir la puntuación de arrastre (cm) en las cinco semillas de rating y comparar contra otras políticas publicadas.
- **Reproducción de experimentos de fusión de políticas**: gracias al hash SHA-256 y al recibo de replay, un investigador puede verificar que la puntuación reportada (media 169,006984 cm) se reproduce en su propia infraestructura con las versiones exactas de numpy, MuJoCo y ONNX Runtime indicadas.
- **Punto de partida para búsqueda local adicional**: el procedimiento descrito (modificar acciones finales y conservar solo mejoras) es replicable sobre esta política para intentar superar las puntuaciones por semilla.
- **Estudio de linajes de modelos**: el campo `base_model` con veinte entradas permite trazar la genealogía completa de políticas en la Arena y analizar qué combinaciones de fuentes producen mejores resultados.
- **Benchmark de infraestructura de simulación**: al ejecutarse en ONNX Runtime con MuJoCo, puede usarse para validar el rendimiento y la determinismo de un pipeline de simulación robótica en Linux x86_64.
- **Docencia sobre reproducibilidad en ML**: el modelo ilustra buenas prácticas de trazabilidad (hash de pesos, recibo de ejecución, créditos con revisiones exactas) en un caso real de competición abierta.

## Benchmarks y rendimiento

Resultados de *rating bouts* reportados en la model card:

| Rating bout | Puntuación (cm) | Origen del bout |
|---|---|---|
| Seed 1 | 169,05822 | `alinalabaz/microduck-tug-rating-v41` (169,05822 cm); la búsqueda añade 0,000006 cm |
| Seed 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` (169,12675 cm); misma puntuación, 146 valores de acción ajustados |
| Seed 3 | 168,82380 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm); la búsqueda añade 0,000489 cm |
| Seed 4 | 169,46830 | `DenRakEiw/microduck-git-pull-force-v17k-169006` (169,46830 cm); sin cambios |
| Seed 5 | 168,55785 | `DenRakEiw/microduck-git-pull-force-v17l-169006` (168,55785 cm); sin cambios |
| **Media** | **169,006984** | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. La verificación se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible; el modelo está pensado para ejecutarse en el runner de la Arena.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con MuJoCo 3.10.0 y numpy 2.4.1, en el entorno de la Microduck Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Puntuación reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r49-0963c7b2` | Política ONNX (fusión + búsqueda) | no aplica | Media 169,006984 cm en 5 seeds | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v41` | Política ONNX | no aplica | 169,05822 cm en Seed 1 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17k-169006` | Política ONNX | no aplica | 169,46830 cm en Seed 4 | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política ONNX (ROCm) | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a políticas de la misma Arena; no existen modelos de lenguaje comparables porque la tarea es distinta. Las puntuaciones por semilla no son directamente comparables entre políticas si cada una reporta solo su mejor semilla, por lo que la media de cinco semillas de este modelo es el dato más informativo.

## Limitaciones y advertencias

- **Solo simulación**: la model card advierte explícitamente que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- **Licencias sin definir**: los modelos fuente (salvo `alexhegit/microduck-tug-rocm`, Apache-2.0) no declaran licencia. El autor indica que no se relicencia el trabajo de terceros y que no se pidió permiso previo a los autores; si algún autor objeta, pide abrir una discusión en el repositorio. El uso comercial queda, por tanto, en un limbo legal.
- **Mejoras marginales**: en Seed 1 la búsqueda añade 0,000006 cm y en Seed 3 añade 0,000489 cm; en Seed 4 y Seed 5 no hay cambios. El valor añadido respecto a las políticas base es muy pequeño.
- **Alcance de la evaluación**: solo se reportan cinco semillas de *rating bout*; no hay datos sobre generalización a otras semillas, configuraciones de la Arena u otros entornos.
- **Metadatos incompletos**: no se documentan arquitectura, número de parámetros, cuantizaciones ni idiomas (los dos últimos no aplican).
- **Popularidad nula**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación independiente más allá del recibo de replay del propio autor.
- **Dependencias de versión**: la reproducibilidad depende de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y de Linux x86_64; otras combinaciones pueden no reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r49-0963c7b2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v41
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
