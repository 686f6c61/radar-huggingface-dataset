# alinalabaz/microduck-tug-rating-v178

## Resumen
`alinalabaz/microduck-tug-rating-v178` es una política neuronal en formato ONNX publicada en Hugging Face para la competición de simulación Microduck Arena, concretamente en la modalidad Tug of War (tira y afloja). El modelo lo desarrolla el usuario alinalabaz y se distribuye con la librería `microduck`, etiquetado como `robotics` y `microduck-policy`. No es un modelo de lenguaje: no genera texto ni razona sobre entradas lingüísticas, sino que produce acciones de control dentro del entorno simulado de la arena.

Técnicamente es un *merge* y posterior refinado por búsqueda local de una larga cadena de políticas derivadas de dos linajes principales: `jrubiosainz/microduck-tug-cup7-rocm-*` y `DenRakEiw/microduck-songkran-duck-tug14`, pasando por `rumezhak/microduck-tug-cup7-tug14-search-own`. La model card declara una puntuación de *rating* de 169,724351 cm, ligeramente superior a las 169,724180 cm de su versión previa (`tug-rating-v177`) y a las 169,724344 cm de la política líder del momento de la construcción.

Su relevancia es muy acotada: sirve como referencia reproducible de una iteración concreta del ranking de la Microduck Arena y como muestra de cómo un linaje de políticas puede mejorarse mediante RL y búsqueda local en turnos compartidos entre autores. El tamaño del repositorio es de 0,0 GB, sin descargas ni *likes* en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política en formato ONNX; las capas y dimensiones concretas no están disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX sin indicar cuantización |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna (número de capas, dimensión de activaciones ni tipo de red). La model card indica que la red subyacente es «la de `tug-rating-v177`, respuesta por respuesta», por lo que en un combate de copa este fichero juega exactamente igual que su predecesor: el cambio entre versiones reside en los *bouts* de rating y en su punto de partida, no en la topología de red descrita.

El entrenamiento combina dos procesos documentados. Por un lado, la política base procede de un ajuste fino por refuerzo (RL) contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. Por otro lado, los cinco *bouts* de rating parten de los *bouts* publicados por jrubiosainz y se refinan por búsqueda local, alternando mejoras entre búsquedas de alinalabaz y de DenRakEiw a partir de las cintas publicadas del otro. La ganancia declarada de la búsqueda propia sobre esas cintas oscila entre 0,00000 y 0,0005 cm.

## Capacidades
- Control de política dentro de la simulación Microduck Arena, modalidad Tug of War.
- Carga en el entorno `microduck` a partir de pesos ONNX.
- Reproducción fiel del comportamiento de `tug-rating-v177` en combates de copa (misma red subyacente).
- Participación en *bouts* de rating con semillas concretas (semilla 4 en esta iteración), con trazabilidad del origen de cada *bout*.
- Linaje explícito y auditable mediante metadatos `base_model` y `base_model_relation: merge` (la lista se limita a 100 entradas por límite del Hub).
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, *tool calling* ni agentes conversacionales.

## Casos de uso
- Reproducción de resultados de la Microduck Arena: sirve para verificar la puntuación de 169,724351 cm declarada en la model card y compararla con versiones vecinas del ranking.
- Evaluación comparativa de políticas en simulación: permite medir la ganancia de los *bouts* de rating frente a `tug-rating-v177` y frente a `tug-r1166 search remix` de jrubiosainz, las tres con puntuaciones separadas por fracciones de milímetro.
- Estudio de metodologías de búsqueda local sobre políticas de control: el modelo documenta un ciclo de refinamiento por turnos entre autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak) a partir de cintas públicas.
- Trazabilidad de linajes en el Hub: útil para investigadores que reconstruyan el árbol de derivaciones y *merges* de la familia microduck-tug, dadas las más de cien entradas `base_model` listadas.
- Validación de carga en el ecosistema `microduck`: permite comprobar que un fichero ONNX de este linaje se integra correctamente en el pipeline de la librería antes de desplegar otras variantes.
- Pruebas de regresión en simulaciones de robots: aunque el modelo no está pensado para un robot real, sirve como caso de prueba de canalización ONNX y de evaluación en entornos simulados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo declarado es el *rating* de la simulación:

| Version | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v178` | 169,724351 |
| `alinalabaz/microduck-tug-rating-v177` | 169,724180 |
| `jrubiosainz/microduck-tug-r1166 search remix` | 169,724344 |

No hay tablas de MMLU, HumanEval, GSM8K ni equivalentes de robótica (tasas de éxito, recompensa acumulada), porque el modelo no es de lenguaje y la card no incluye métricas por episodio.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y se distribuye en ONNX, lo que sugiere requisitos muy bajos, pero no se especifican.
- GPU recomendadas: no disponibles; el linaje incluye referencias a ROCm (variantes `jrubiosainz/microduck-tug-cup7-rocm-*`), lo que indica ejecución previa en GPUs AMD, sin modelo concreto.
- Ejecución en GPU de consumo: no disponible de forma explícita; por el tamaño del repo es probable que quepa en cualquier GPU de consumo, pero no está confirmado en la información.
- Opciones de despliegue: entorno `microduck` con ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de control).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en Hub | Rating (cm) | Licencia | Observaciones |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v178` | Política ONNX | 0,0 GB | 169,724351 | no disponible | Red idéntica a v177; *bouts* con ganancia de 0,00000–0,0005 cm |
| `alinalabaz/microduck-tug-rating-v177` | Política ONNX | no disponible | 169,724180 | no disponible | Base de la red subyacente de v178 |
| `jrubiosainz/microduck-tug-r1166` (search remix) | Política ONNX | no disponible | 169,724344 | no disponible | Política líder en el momento de construcción de v178 |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX | no disponible | no disponible | no disponible | Ancestro de la política base (songkran-duck-tug14 con última capa reajustada) |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX | no disponible | no disponible | no disponible | Raíz del linaje de la copa |

Las diferencias de *rating* entre v178 y el líder de referencia son de 0,000007 cm, por lo que la comparación numérica es estadísticamente frágil y no debe interpretarse como superioridad sólida.

## Limitaciones y advertencias
- La model card declara explícitamente «Simulation only»: no es un controlador para un robot real y no debe emplearse en hardware físico.
- Licencia no disponible: no se puede asumir uso comercial permitido; se requiere comprobar términos con el autor antes de cualquier aplicación productiva.
- Ausencia de métricas por episodio: solo existe un *rating* global; no hay tasas de éxito ni varianza por semilla.
- Dependencia externa: el modelo solo cobra sentido dentro de Microduck Arena y la librería `microduck`; fuera de ese entorno carece de función práctica.
- Red sin cambios entre v177 y v178: en combates de copa el comportamiento es idéntico, por lo que la mejora no proviene de una política nueva en ese modo.
- Diferencias de *rating* mínimas: las variantes de la tabla difieren en fracciones de milésima de centímetro, por lo que las conclusiones comparativas deben tomarse con cautela.
- Trazabilidad parcial: el límite de 100 entradas `base_model` del Hub obliga a consultar las cards de versiones anteriores para reconstruir el linaje completo.
- Sin información de sesgos: al ser un modelo de control, no hay sesgos de lenguaje documentados, pero tampoco evaluación de robustez ante perturbaciones del entorno.
- Estado de publicación: 0 descargas y 0 *likes* en el momento de la consulta, sin evidencia pública de validación independiente.

## Enlaces
- [alinalabaz/microduck-tug-rating-v178 en Hugging Face](https://huggingface.co/alinalabaz/microduck-tug-rating-v178)
- [Microduck Arena (Space de pollen-robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [jrubiosainz/microduck-tug-r1166-777f4c79](https://huggingface.co/jrubiosainz/microduck-tug-r1166-777f4c79)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [jrubiosainz/microduck-tug-cup7-rocm-2c9884b2](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2)
- [jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd)
