# jrubiosainz/microduck-tug-r1143-3cf3b41f

## Resumen

`jrubiosainz/microduck-tug-r1143-3cf3b41f` es una política de control entrenada para el entorno de simulación Microduck Arena, concretamente la disciplina Tug of War (tira y afloja). Lo publica el usuario de Hugging Face jrubiosainz el 28 de diciembre de 2026 y se distribuye como artefacto ONNX dentro del ecosistema `microduck`, una librería de políticas robóticas en simulación asociada a Pollen Robotics. No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no debe confundirse con un LLM. Su único cometido es producir acciones de control para el agente simulado.

El modelo es un "remix" derivado de veinte políticas base de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) mediante fusión de pesos (`base_model_relation: merge`). El autor declara explícitamente que el entrenamiento o la búsqueda sobre las políticas se ha hecho por episodios concretos ("rating bouts") y que su aportación se limita a modificar unas pocas acciones al final de cada episodio, manteniendo intactas las primeras 26 acciones. La relevancia es acotada: es una entrada de competición para la Microduck Arena, no un componente listo para producción.

El repositorio ocupa 0,0 GB (probablemente por redondeo del tamaño real del ONNX), tiene 0 descargas y 0 likes en el momento de la consulta, y su tarjeta de modelo indica "Simulation only" y "Not a controller for a real robot". La licencia no está declarada de forma explícita más allá de la nota sobre las licencias de las fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control en ONNX; el autor no describe la topología de red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; opera sobre observaciones del entorno de simulacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | No disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, Apache-2.0; no se relicencia el trabajo ajeno) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| SHA-256 de la politica | 3cf3b41f99d08268276b3e672033400014be3f3b5686227df409bc3a9905dcaa |
| Relacion con modelos base | merge sobre 20 politicas base |

## Arquitectura y entrenamiento

La tarjeta de modelo no detalla la arquitectura interna de la red (número de capas, dimensión de las capas ocultas, tipo de activaciones ni observaciones de entrada). Lo que sí se documenta es el procedimiento de construcción: el modelo es el resultado de una fusión (`merge`) de veinte políticas previas publicadas por distintos autores en el ecosistema Microduck Arena. Entre las fuentes figuran `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v171`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v150`, `DenRakEiw/microduck-git-pull-force-*`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`, entre otras.

El autor documenta un proceso de "search remix": para cada uno de los cinco episodios de rating (Seed 1 a Seed 5), se parte del mejor episodio publicado para esa semilla y se modifica un pequeño número de acciones cerca del final del episodio. El episodio modificado se reproduce con el código propio de la Arena y la modificación se conserva solo si la puntuación resultante es mayor. Las primeras 26 acciones de cada episodio no se tocan. El autor reporta que en Seed 1 añade 0,000197 cm sobre los 169,71912 cm de la fuente y en Seed 4 añade 0,013387 cm sobre los 170,31189 cm de la fuente; en Seed 2, Seed 3 y Seed 5 no hay cambio respecto a la fuente. La media reportada de los cinco episodios es 169,724077 cm.

Los episodios restantes (todos los de copa) los juega la red procedente de `microduck-tug-cup8-a66-g66-centre`, que según la tarjeta es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

## Capacidades

- Ejecución de política de control en el entorno Microduck Arena, modalidad Tug of War, únicamente en simulación.
- Generación de acciones de control a partir de observaciones del entorno simulado, con inferencia ONNX.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, según el propio autor (`x86-replay-receipt.json`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-step.
- No controla un robot físico: la tarjeta lo indica de forma explícita.

## Casos de uso

- Entrada en la Microduck Arena (modalidad Tug of War): se usa como política participante en los episodios de rating y de copa de la competición web de Pollen Robotics. Es adecuado porque la política está construida y validada precisamente contra el código y las semillas de esa Arena.
- Reproducción de resultados de la Arena: la traza verificada con dos procesos independientes permite reejecutar los cinco episodios (Seed 1 a Seed 5) para auditoría o comparación con otras entradas.
- Línea base para búsqueda de políticas ("search remix"): sirve como punto de partida para aplicar el mismo procedimiento de modificación de acciones finales y validación por repetición en el simulador.
- Evaluación de fusión por merge de políticas heterogéneas: permite estudiar cómo se comporta la combinación de veinte políticas (con autores y revisiones distintas) sobre un entorno de control continuo con MuJoCo.
- Benchmark interno de políticas robóticas simuladas: su media de 169,724077 cm sobre cinco semillas ofrece una referencia numérica comparable con otras entradas de la Arena, siempre que se use el mismo runner y las mismas versiones de MuJoCo y ONNX Runtime.
- Investigación sobre sobreajuste a episodios concretos: el caso ilustra cómo modificar solo las últimas acciones de un episodio puede incrementar la métrica sin cambiar la primera parte del comportamiento, lo que sirve de ejemplo para discutir métodos de evaluación en robótica simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica objetiva que aparece en la tarjeta es la longitud recorrida en centímetros en cada episodio de rating de la Microduck Arena, no comparable con benchmarks estándar (MMLU, HumanEval, GSM8K, etc., que no aplican a una política de control).

| Rating bout | Resultado (cm) | Fuente y aportación del autor |
|---|---|---|
| Seed 1 | 169.71931 | Parte de `alinalabaz/tug-rating-v123` (169.71912 cm); añade 0.000197 cm |
| Seed 2 | 169.23400 | Parte de `jrubiosainz/tug-r806-21fea38e` (169.23400 cm); sin cambios |
| Seed 3 | 170.02003 | Parte de `alinalabaz/tug-rating-v171` (170.02003 cm); sin cambios |
| Seed 4 | 170.32528 | Parte de `alinalabaz/tug-rating-v157` (170.31189 cm); añade 0.013387 cm |
| Seed 5 | 169.32176 | Parte de `alinalabaz/tug-rating-v150` (169.32176 cm); sin cambios |
| Media | 169.724077 | |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño real de los pesos ONNX no está detallado (el repositorio se reporta como 0,0 GB).
- GPU recomendadas: no disponible. Como política de control pequeña, todo apunta a que puede ejecutarse en CPU, pero el autor no publica requisitos.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante ONNX Runtime 1.24.4 (versión usada en la verificación del autor). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Entorno de ejecución verificado: Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5 de la Arena.
- Nota: la variante ROM-based de las políticas base (etiquetas `rocm` en `alexhegit/microduck-tug-rocm` y en fuentes de jrubiosainz) sugiere que existen versiones preparadas para ese stack, aunque el repositorio actual no detalla su configuración.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1143-3cf3b41f` | Política ONNX de control (merge de 20 políticas) | Media 169.724077 cm en 5 semillas | No disponible | Hugging Face (0 descargas al consultar) |
| `alinalabaz/microduck-tug-rating-v123` | Política de control (fuente de Seed 1) | 169.71912 cm en Seed 1 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v171` | Política de control (fuente de Seed 3) | 170.02003 cm en Seed 3 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política de control (fuente de Seed 4) | 170.31189 cm en Seed 4 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de control para episodios de copa | No disponible en la tarjeta de este repositorio | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación. La tarjeta indica "Simulation only" y "Not a controller for a real robot": no debe transferirse directamente a un robot físico.
- Polarización hacia las semillas concretas de la competición: el procedimiento de búsqueda se aplica sobre cinco episodios específicos y solo afecta a las últimas acciones; no hay evidencia de generalización a otras semillas o entornos.
- Transferibilidad muy limitada respecto a los modelos base: el propio autor indica que el cambio es de 0.000197 cm y 0.013387 cm en dos de las cinco semillas y nulo en las otras tres.
- Licencias ambiguas: las fuentes declaradas no especifican licencia, excepto `alexhegit`, cuyo trabajo es Apache-2.0 y cuyo texto se incluye. El autor indica explícitamente que no relicencia el trabajo ajeno y que no pidió permiso previo a los demás autores, invitando a abrir una discusión si alguno objeta.
- Riesgo de sobreajuste al entorno: la validación se hace repitiendo episodios con el código de la Arena; no hay pruebas en escenarios fuera de esa competición.
- Sesgos, riesgo de alucinación y limitaciones de idioma: no aplican a un modelo de este tipo; no hay datos al respecto.
- La política no describe su arquitectura ni el número de parámetros, por lo que no es posible estimar su coste computacional a partir de la ficha.
- No se aportan hojas de seguridad, datasheet de observaciones ni formato de entradas/salidas más allá de la indicación del pipeline `robotics`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1143-3cf3b41f
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente de Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente de Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v171
- Fuente de Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Fuente de Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política de episodios de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de copa (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base de copa (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Otros modelos base citados: DenRakEiw/microduck-git-pull-force-v16-169004, DenRakEiw/microduck-git-pull-force-v17-169005, DenRakEiw/microduck-git-pull-force-rating-v2-169002, alinalabaz/microduck-tug-cup8, alinalabaz/microduck-tug-rating-v7, alinalabaz/microduck-tug-rating-v19, alinalabaz/microduck-tug-rating-v20, alinalabaz/microduck-tug-rating-v21, alinalabaz/microduck-tug-rating-v22, jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-acf0caaa.
