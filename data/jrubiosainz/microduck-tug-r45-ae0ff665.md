# jrubiosainz/microduck-tug-r45-ae0ff665

## Resumen

`microduck-tug-r45-ae0ff665` es una política de control entrenada para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica gestionado por Pollen Robotics. El modelo lo publica el usuario de Hugging Face `jrubiosainz` como participación en dicha arena, y está etiquetado con los pipelines `robotics` y `microduck-policy`. No es un modelo de lenguaje ni un controlador para un robot real: es una política neuronal exportada a ONNX que genera secuencias de acciones dentro de un simulador MuJoCo.

El modelo es un remix construido mediante merges y búsqueda local sobre políticas publicadas por otros participantes (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit`, entre otros). Su rendimiento se mide en centímetros de arrastre en cinco "rating bouts" con semillas fijas, con una media de 169,006963 cm. La relevancia de esta ficha es acotada: sirve para entender el formato de las entradas de Microduck Arena y cómo se combinan políticas mediante merges y ajuste fino de acciones, no como modelo de propósito general.

El repositorio tiene un tamaño de 0,0 GB según los metadatos de Hugging Face, lo que indica que los pesos del repositorio ocupan un espacio mínimo o que los artefactos no están contabilizados. El pipeline declarado es `robotics` y la librería asociada es `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico en simulación (detalles de capas no disponibles); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos de simulación) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor indica que las fuentes de terceros no declaran licencia y que `alexhegit` es Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensión de las observaciones, funciones de activación). Lo que sí se documenta es el procedimiento de construcción: el modelo es un **merge** de veinte políticas base, con relación `merge` declarada en los metadatos. Cada bout de rating parte de la mejor política publicada para esa semilla y aplica una búsqueda local sobre un subconjunto de acciones.

El entrenamiento no sigue un esquema clásico de preentrenamiento con tokens ni de RLHF. La política se optimiza mediante evaluación en el simulador: se modifican algunas acciones cerca del final de cada bout, se reproduce el episodio con el código de la Arena y se conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada bout no se tocan. Para el resto de bouts (incluidos los de copa) se utiliza la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`.

La verificación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, obteniendo los mismos cinco resultados y la misma traza. El hash SHA-256 de la política es `ae0ff66506e2bcdbc11cab6d83ead364975a24a9b728465f184646c673d0fdff`.

## Capacidades

- Generación de secuencias de acciones de control dentro del simulador MuJoCo de Microduck Arena.
- Evaluación en cinco bouts de rating con semillas fijas (Seed 1 a Seed 5), con resultados reproducibles entre procesos.
- Ejecución de bouts de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Inferencia en formato ONNX con ONNX Runtime.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de visión o audio.

## Casos de uso

- Participación en Microduck Arena: el modelo se registra como entrada en la competición Tug of War y se evalúa con las semillas oficiales del espacio de Pollen Robotics.
- Reproducción de resultados de la arena: gracias al hash SHA-256 y al recibo `x86-replay-receipt.json`, se puede verificar que una ejecución local reproduce las cinco puntuaciones documentadas.
- Estudio de técnicas de merge de políticas: el modelo sirve como ejemplo documentado de combinación de veinte políticas base con búsqueda local sobre acciones.
- Benchmarking de entornos de simulación: los resultados en centímetros permiten comparar configuraciones de MuJoCo y ONNX Runtime sobre un problema de control concreto.
- Análisis de búsqueda evolutiva o local en políticas: la metodología de modificar acciones al final del bout y conservar solo mejoras es replicable en otros entornos de control.
- Formación en robótica simulada: el caso ilustra el flujo completo de una política entrenada, evaluada y publicada con credenciales de autoría y licencias.

## Benchmarks y rendimiento

| Bout | Resultado (cm) | Origen del punto de partida | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,05816 | `alinalabaz/tug-rating-v35` (169,05816 cm) | 15 valores de acción ajustados, misma puntuación |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm) | 146 valores de acción ajustados, misma puntuación |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46830 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm) | +0,000036 cm |
| Seed 5 | 168,55780 | `alinalabaz/tug-rating-v38` (168,55776 cm) | +0,000042 cm |
| Media | 169,006963 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB y el formato es ONNX, por lo que la huella en memoria es reducida pero no se cuantifica.
- GPU recomendadas: no especificadas. La inferencia se ha validado en CPU con ONNX Runtime 1.24.4 sobre Linux x86_64.
- Compatibilidad con GPU de consumo: no disponible; al no publicarse el tamaño en parámetros, no puede afirmarse si cabe en una RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime; el entorno de referencia usa numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado documentado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r45-ae0ff665` | Política ONNX (merge) | Media 169,006963 cm en 5 seeds | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v35` | Política base del Seed 1 | 169,05816 cm en Seed 1 | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Política base del Seed 2 | 169,12675 cm en Seed 2 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base para bouts de copa | no disponible | no disponible | Hugging Face |

La comparación se limita a los puntos de partida citados en la propia model card; no hay datos públicos de parámetros, contexto ni benchmarks de razonamiento para estos modelos.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only" y "Not a controller for a real robot". No debe usarse en robótica física.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación: no aplica en el sentido habitual, pero los resultados dependen del entorno de simulación y de la versión exacta de MuJoCo y ONNX Runtime.
- La licencia no está declarada para este modelo. Los modelos base de terceros no declaran licencia y no se han relicenciado; solo `alexhegit` es Apache-2.0. Existe riesgo de restricciones para uso comercial por la cadena de procedencia.
- El autor indica que no pidió permiso a los autores de las políticas base antes de publicar la entrada.
- El número de descargas y likes es 0, lo que sugiere nula validación externa adicional más allá de la reproducibilidad declarada por el autor.
- Los idiomas no aplican; no hay cobertura multilingüe porque no hay texto.

## Enlaces

- [Página del modelo en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r45-ae0ff665)
- [Microduck Arena (Space de Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [Modelo base `alinalabaz/microduck-tug-rating-v35`](https://huggingface.co/alinalabaz/microduck-tug-rating-v35)
- [Modelo base `DenRakEiw/microduck-git-pull-force-v17b-169006`](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006)
- [Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [Modelo base `DenRakEiw/microduck-songkran-duck-tug14`](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [Modelo base `alexhegit/microduck-tug-rocm`](https://huggingface.co/alexhegit/microduck-tug-rocm)
