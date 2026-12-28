# alinalabaz/microduck-tug-rating-v93

## Resumen

`microduck-tug-rating-v93` es una política de control para robótica publicada por el usuario alinalabaz en Hugging Face, diseñada exclusivamente como participante en la competición Tug of War de la Microduck Arena (un espacio de simulación de Pollen Robotics). El modelo no controla un robot real: su único propósito es competir en un entorno simulado de "tirar de la cuerda" entre dos políticas.

Técnicamente es un artefacto compacto: un único fichero ONNX que recibe 61 observaciones y emite 14 acciones. Internamente combina dos mecanismos: para los cinco combates de clasificación (rating), reproduce cintas de acciones open-loop precalculadas; para cualquier otro combate (incluidos los de copa), ejecuta una red neuronal afinada por aprendizaje por refuerzo a partir de la política de rumezhak `microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada pero clara dentro del ecosistema Microduck: es un remix que integra contribuciones encadenadas de varios autores (DenRakEiw, jrubiosainz, rumezhak) y que sirve como referencia de metodología de búsqueda y ajuste incremental en un benchmark de robótica simulado, donde las mejoras se miden en centésimas de centímetro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña exportada a ONNX (61 entradas, 14 salidas); capas descritas como "las cuatro capas" en la model card, con normalizador de observaciones separado. Tipo exacto de capa no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control por paso, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible (el artefacto se distribuye como ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

El modelo es una política de control de tipo red neuronal feed-forward muy pequeña, empaquetada en un solo fichero ONNX. La model card indica que el ajuste fino movió las cuatro capas "un poco" (ningún peso más de 0,09) y dejó intacto el normalizador de observaciones, lo que sugiere una red de cuatro capas densas cuyo detalle exacto de dimensiones no se publica.

El entrenamiento combina dos partes. Por un lado, el comportamiento de rating se implementa con cinco cintas de acciones open-loop (una por cada combate de rating) que la política reproduce cuando detecta la pose inicial correspondiente a partir de los ángulos articulares, usando como clave la acción emitida en el paso anterior. Por otro, la red de control se entrenó mediante aprendizaje por refuerzo frente al campo de participantes de copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada. Los cinco combates de rating provienen de combates publicados por jrubiosainz y mejora local posterior por alinalabaz y DenRakEiw, con ganancias de búsqueda entre 0,00000 y 0,0176 cm.

El resultado declarado es un rating de 169,088870 cm, frente a 169,088511 cm de `tug-rating-v92` y 169,088581 cm de `rumezhak/microduck-tug-r554 search remix`. La model card afirma que la red subyacente es idéntica a la de `tug-rating-v92`.

## Capacidades

- Control de una política de tira y afloja en el simulador Microduck Arena (entrada de 61 observaciones, salida de 14 acciones).
- Detección de la pose inicial de un combate de rating a partir de los ángulos articulares y reproducción de la cinta de acciones open-loop asociada.
- Ejecución de la red neuronal afinada en cualquier otro combate, incluidos los de copa con semilla aleatoria secreta.
- Encadenamiento de acción en el tiempo: uso de la acción previa como clave para seleccionar la cinta de rating.
- No soporta generación de texto, código, visión, audio ni tool calling.
- No soporta razonamiento multilingüe ni capacidades agénticas; no es un modelo de lenguaje.

## Casos de uso

- Participación en combates de rating de la Microduck Arena: el modelo reproduce las cinco cintas de rating almacenadas y compite en la tabla de clasificación de la arena.
- Participación en combates de copa: la red afinada actúa desde el primer paso frente a cualquier rival, sin depender de cintas, porque el inicio es una semilla aleatoria secreta.
- Benchmark de búsqueda de políticas: sirve como punto de partida y referencia numérica para comparar métodos de búsqueda local en tareas de control simulado, con resolución de centésimas de centímetro.
- Estudio de remixes encadenados: el modelo permite analizar cómo mejoras incrementales de varios autores (DenRakEiw, jrubiosainz, rumezhak, alinalabaz) se acumulan sobre una política base de aprendizaje por refuerzo.
- Validación de despliegue ONNX en entornos ligeros: al ser un único fichero ONNX de 61 entradas y 14 salidas, puede integrarse en pipelines de inferencia sin dependencias de frameworks de grandes modelos.
- Investigación de metodología de rating en competiciones simuladas: documenta un esquema híbrido de cintas open-loop para pruebas fijas y red neuronal para pruebas aleatorias, reutilizable en otros benchmarks de robótica simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos son los ratings de la propia competición:

| Política | Rating (cm) |
|---|---|
| alinalabaz/microduck-tug-rating-v93 (este modelo) | 169,088870 |
| alinalabaz/microduck-tug-rating-v92 | 169,088511 |
| jrubiosainz/microduck-tug-r554 search remix | 169,088581 |

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,0 GB y el artefacto es un único fichero ONNX de una red de cuatro capas con 61 entradas y 14 salidas, por lo que la huella de memoria es mínima (previsiblemente del orden de kilobytes).
- GPU recomendadas: no aplica; la inferencia de una red tan pequeña puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo y también en CPU de un solo núcleo; no requiere aceleración específica.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) o el runtime del ecosistema `microduck` que carga el artefacto; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al tratarse de una política paso a paso de 61 a 14 valores, la latencia esperada es de microsegundos a milisegundos por paso, sin datos medidos publicados.

## Comparativa con modelos similares

| Política | Tipo | Parámetros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v93 | ONNX, red 4 capas + 5 cintas | No disponible | No aplica | 169,088870 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v92 | ONNX, red 4 capas | No disponible | No aplica | 169,088511 | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r554 search remix | ONNX | No disponible | No aplica | 169,088581 | No disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | ONNX | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- El comportamiento de rating depende de reconocer la pose inicial exacta; fuera de esas cinco poses, el modelo no reproduce cintas y pasa a usar la red.
- La red es idéntica a la de `tug-rating-v92`; las diferencias en rating dependen de las cintas y no de una mejora de la red, así que en combates de copa el rendimiento esperado es el mismo que el de v92.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual, pero al ser una política de control, una observación fuera de distribución puede producir acciones impredecibles; no hay datos publicados sobre robustez ante perturbaciones.
- Restricciones de licencia: la licencia no figura en la información disponible, por lo que no puede confirmarse si se permite uso comercial.
- Repositorio con tamaño de 0,0 GB y sin descargas ni likes registrados en el momento de la consulta; el artefacto puede no estar completos o estar pendiente de subida.
- La model card está truncada en la sección de atribución ("part | sourc..."), por lo que el desglose completo de autoría y licencias de las partes heredadas no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v93
- Microduck Arena (space de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Revisión concreta de la base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- Política previa del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v92
- Política líder citada: https://huggingface.co/jrubiosainz/microduck-tug-r554 search remix (referencia citada literalmente en la model card; la URL exacta no se ha podido verificar en la información disponible)
