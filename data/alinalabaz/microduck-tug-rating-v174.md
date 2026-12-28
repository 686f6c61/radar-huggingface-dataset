# alinalabaz/microduck-tug-rating-v174

## Resumen

`microduck-tug-rating-v174` es una política de control para el campeonato Tug of War del entorno de simulación Microduck Arena, publicado por el usuario alinalabaz en Hugging Face. No es un modelo de lenguaje ni un controlador para un robot físico: el propio autor advierte explícitamente en la model card que se trata de un artefacto de simulación, destinado a competir en el ranking de la arena. Su pipeline declarado es `robotics` y se distribuye dentro de la librería `microduck`, con artefactos en formato ONNX.

El modelo es el resultado de una cadena larga de fusiones y búsquedas iterativas sobre políticas anteriores. Los *rating bouts* con semilla 4 parten de la política `tug-r1128 search remix` de jrubiosainz, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v173`. La contribución propia del autor es una cadena de cinco *rating bouts* derivados de los publicados por jrubiosainz y refinados en turnos sucesivos por búsqueda local del propio alinalabaz y de DenRakEiw. Para las eliminatorias de copa, la política procede de siete ejecuciones secuenciales de ajuste fino por refuerzo contra el campo de la copa, partiendo de `microduck-tug-cup7-tug14-search-own` de rumezhak.

Su relevancia es acotada pero concreta: sirve como referencia para estudiar cómo evoluciona el ranking de una arena de control con búsqueda local y ajuste por refuerzo sobre pesos muy pequeños, y como baseline reproducible en competiciones del espacio de Microduck Arena. La mejora marginal respecto a las políticas inmediatamente anteriores es mínima, del orden de 0,0002 cm en la métrica de rating.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control (no disponible el detalle de capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX |

Datos adicionales del repositorio: tamaño de 0,0 GB, 0 descargas, 0 *likes*, creado y actualizado el 28 de diciembre de 2026, con más de 100 entradas de `base_model` registradas en los metadatos y relación de tipo `merge`.

## Arquitectura y entrenamiento

El detalle de arquitectura interna no está disponible en la información proporcionada; el repositorio apenas ocupa 0,0 GB y la model card describe la política en términos de su genealogía experimental, no de su topología. Lo que sí se documenta es el procedimiento: las cinco eliminatorias de rating parten de *bouts* publicados por jrubiosainz y se refinan alternativamente mediante búsqueda local del autor y de DenRakEiw, cada uno arrancando de las grabaciones publicadas por el otro. La ganancia de la búsqueda propia sobre la semilla está acotada entre 0,00000 y 0,0004 cm.

Para el modo copa, la red se afina por refuerzo contra el campo de la copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. La red resultante es idéntica a la de `tug-rating-v173`, de modo que en el ranking la métrica reportada es 169,723753 cm, frente a 169,723551 cm de `tug-rating-v173` y 169,723747 cm de la política líder de jrubiosainz.

## Capacidades

- Control de agente en el entorno de simulación Tug of War de Microduck Arena.
- Modo ranking (*rating bouts* con semilla 4) y modo eliminatoria de copa, con la misma red subyacente.
- Ejecución de la política cargada desde artefactos ONNX mediante la librería `microduck`.
- Reproducibilidad de los *bouts*: la model card documenta la fuente de cada eliminatoria y la ganancia obtenida sobre ella.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No incluye *thinking mode* ni etiquetas think.

## Casos de uso

- Baseline reproducible en la cola del ranking de Microduck Arena: permite fijar un punto de referencia con métrica conocida (169,723753 cm) para evaluar búsquedas locales posteriores.
- Experimentos de búsqueda local sobre políticas pequeñas: la card documenta ganancias acotadas por *bout*, lo que facilita medir el rendimiento de un optimizador nuevo frente a la ganancia de este autor.
- Estudio de cadenas de fusión y linaje de pesos: con más de 100 entradas de `base_model` y relación `merge`, sirve como caso de análisis de contribución acumulada de muchos autores en un modelo diminuto.
- Pruebas de integración de la librería `microduck`: cargar un artefacto ONNX real y verificar el pipeline `robotics` de principio a fin.
- Validación de un entorno de simulación de búsqueda de descanso y tirones: la política aporta una referencia estable que no depende de librerías de modelos de lenguaje.
- Evaluación de ajuste fino por refuerzo contra un campo estático de rivales, replicando el flujo de siete ejecuciones descrito para el modo copa.
- Auditoría de reproducibilidad de la arena: los enlaces de cada *bout* y su fuente permiten comprobar si la métrica declarada se sostiene al reejecutar.

## Benchmarks y rendimiento

| Métrica | microduck-tug-rating-v174 | microduck-tug-rating-v173 | tug-r1128 search remix (jrubiosainz) |
|---|---|---|---|
| Rating (cm) | 169,723753 | 169,723551 | 169,723747 |
| Ganancia de búsqueda sobre semilla (cm) | 0,00000 a 0,0004 | no disponible | no disponible |

No se han publicado resultados de benchmarks de estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible: no aplican a esta categoría de artefacto. Tampoco se reportan *scores* de copa numéricos ni tasas de victoria frente a rivales concretos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y no se declara el número de parámetros, por lo que la huella es en todo caso mínima y cabe en cualquier GPU convencional e incluso en CPU.
- GPU recomendadas: no hay recomendaciones específicas del autor; por tamaño, una RTX 4090, A100 o H100 son innecesarias y una GPU de gama baja o la CPU del portátil bastan.
- Compatibilidad con GPU de consumo: sí, presumiblemente cualquiera, dado que no se declara requisito de memoria.
- Opciones de despliegue: librería `microduck` para cargar el artefacto ONNX; el resto de *runtimes* (vLLM, llama.cpp, Ollama, TGI) no están soportados ni documentados para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v174 | no disponible | no aplica | 169,723753 | no disponible | Hugging Face |
| microduck-tug-rating-v173 | no disponible | no aplica | 169,723551 | no disponible | Hugging Face |
| jrubiosainz/tug-r1128 search remix | no disponible | no aplica | 169,723747 | no disponible | Hugging Face |
| rumezhak/tug-cup7-tug14-search-own | no disponible | no aplica | no disponible | no disponible | Hugging Face |

Todos los artefactos comparables encontrados pertenecen a la misma familia Microduck y a la misma arena, por lo que comparten pipeline `robotics`, formato ONNX y ausencia de licencia declarada. Las diferencias observadas entre ellos en rating son inferiores a una milésima de centímetro, lo que sugiere que la familia está saturada en la frontera del ranking.

## Limitaciones y advertencias

- El autor declara expresamente que es solo de simulación y que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- La licencia no está disponible en el repositorio, por lo que no es posible certificar el uso comercial en producción sin contactar con el autor.
- La model card está redactada en inglés y no se publica información sobre idiomas, sesgos ni alucinaciones, que no aplican a una política de control.
- La métrica reportada es de la arena de simulación; no garantiza transferencia a variantes del entorno ni a condiciones distintas de las grabaciones de los *bouts*.
- El modelo hereda el linaje de más de 100 repositorios base: la trazabilidad de atribución de las ganancias entre autores es parcial, dado que la lista de `base_model` se truncó a 100 entradas.
- La mejora frente a `tug-rating-v173` es de unas 0,0002 cm, dentro del ruido del procedimiento descrito; no debe interpretarse como un avance sistemático.
- No se detalla el cómputo ni el protocolo exacto de las búsquedas locales, lo que dificulta reproducir el resultado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v174
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- rumezhak/microduck-tug-cup7-tug14-search-own: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- DenRakEiw/microduck-songkran-duck-tug14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- jrubiosainz/microduck-tug-r1128-e00e50c2: https://huggingface.co/jrubiosainz/microduck-tug-r1128-e00e50c2
- jrubiosainz/microduck-tug-cup7-rocm-2c9884b2: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
