# Dexverse-CSI/DexVerse_XL-VLA_space_held-out

## Resumen

DexVerse_XL-VLA_space_held-out es un espacio de pesos publicado por Dexverse-CSI el 23 de diciembre de 2026 en Hugging Face, etiquetado dentro de la pipeline `robotics` con los tags `dexterous-manipulation` y `cross-embodiment`. Se corresponde con una variante de "mano derecha" del modelo DexVerse_XL-VLA para tareas de un solo brazo en el benchmark DexVerse, trabajando en un espacio latente de 32 dimensiones denominado "XL-VLA hand latent". La model card describe 54 celdas de entrenamiento y seis celdas reservadas (held-out) que no se usaron durante el entrenamiento, repartidas entre tareas y manos robóticas concretas.

El repositorio no contiene pesos ni documentación técnica adicional: el tamaño declarado es de 0,0 GB, el número de descargas y likes es 0, y no se especifican licencia, idiomas ni parámetros. A efectos prácticos, se trata de un punto de publicación que identifica la configuración del experimento (conjunto de entrenamiento y partición held-out) más que de un artefacto listo para inferencia.

Su relevancia es acotada: interesa a quienes trabajan en manipulación diestra multi-cuerpo (cross-embodiment) y quieran reproducir o evaluar la partición held-out descrita, pero no hay información suficiente para usarlo como modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado VLA y "XL-VLA hand latent" de 32-D según la model card; no se detalla la arquitectura subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

Otros metadatos del repositorio: ID `Dexverse-CSI/DexVerse_XL-VLA_space_held-out`, autor Dexverse-CSI, pipeline `robotics`, tags `robotics`, `dexterous-manipulation`, `cross-embodiment`, `region:us`. Creado el 2026-12-23T08:58:25Z y actualizado el 2026-12-23T10:09:59Z.

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura del modelo: no se indican tipo de backbone, número de capas, dimensión del hidden state, mecanismo de atención ni si se trata de un transformer, un modelo híbrido o un policy network específico. El único dato estructural es que las políticas operan sobre un espacio latente de 32 dimensiones ("XL-VLA hand latent"), lo que sugiere que la mano se representa mediante un vector latente compartido entre distintas morfologías (hands) dentro del enfoque cross-embodiment.

En cuanto al entrenamiento, la model card indica 54 celdas de entrenamiento para políticas de un solo brazo (solo mano derecha) en las tareas de un brazo del benchmark DexVerse. Las celdas held-out, no usadas para entrenamiento, son: `FunctionalHammerStrike-v0:shadow`, `FunctionalPourCan-v0:allegro`, `GraspPot-v0:leap`, `LiftLid-v0:sharpa`, `OpenMicrowave-v0:wuji` y `PickCube-v0:inspire`. No se informa del número de tokens o trayectorias de demostración, de la composición del dataset, ni de si se aplicó RLHF, DPO o algún método similar (poco habitual en políticas robóticas). Se menciona un fichero `settings.json` con los ajustes de entrenamiento, pero su contenido no está disponible.

## Capacidades

- Políticas de manipulación diestra para un solo brazo, restringidas a la mano derecha según la propia model card.
- Evaluación sobre las tareas de un brazo del benchmark DexVerse, con seis celdas held-out declaradas.
- Representación latente de mano de 32 dimensiones compartida entre distintas manos robóticas (shadow, allegro, leap, sharpa, wuji, inspire), lo que encaja con un planteamiento cross-embodiment.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (modelo orientado a robótica, sin idiomas declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada; el tag "VLA" sugiere visión-lenguaje-acción, pero no se detalla qué entradas consume.

## Casos de uso

- Reproducción de experimentos held-out: el espacio identifica explícitamente las seis celdas reservadas (por ejemplo, `OpenMicrowave-v0:wuji` o `GraspPot-v0:leap`), lo que permite a un laboratorio medir generalización a manos no vistas durante el entrenamiento.
- Investigación en cross-embodiment: estudiar cómo un espacio latente de mano de 32 dimensiones transfiere habilidades entre morfologías distintas, comparando manos como shadow, allegro y leap en tareas homogéneas.
- Línea base para políticas de un solo brazo: usar la configuración como referencia al desarrollar un policy propio para tareas de un brazo y contrastar resultados en el mismo benchmark.
- Selección de morfologías de mano: evaluar en qué tareas cada mano robótica (sharpa, wuji, inspire, etc.) obtiene mejor comportamiento cuando el modelo no la ha visto en entrenamiento.
- Diseño de protocolos de evaluación: las celdas held-out documentadas sirven como partición estándar para evitar fugas de información al comparar métodos.
- Documentación de experimentos en un blog técnico o informe interno: la ficha del experimento (54 celdas de entrenamiento frente a 6 held-out) es valiosa como registro reproducible, aunque hoy no hay artefacto descargable.

Advertencia: dado que el repositorio pesa 0,0 GB y no incluye pesos, estos casos de uso solo son realizables si los pesos se publican en otro lugar o se solicitan al autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no hay parámetros ni formato de pesos publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, aunque el tamaño de repositorio de 0,0 GB indica que no hay artefacto descargable que cargar.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no se documenta ningún runtime de inferencia para robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada; solo existe constancia de la variante de este mismo experimento para el espacio `XL-VLA`, sin datos de rendimiento ni de pesos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexVerse_XL-VLA_space_held-out | no disponible | no disponible | no disponible | repositorio sin pesos (0,0 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamaño 0,0 GB), por lo que no es ejecutable tal como está publicado.
- No se declara licencia: no puede asumirse uso comercial ni redistribución; los derechos quedan sin determinar.
- Alcance muy restringido: la model card indica que la política es solo de mano derecha y de un único brazo, lo que excluye escenarios bimanuales o de mano izquierda.
- Solo cubre las celdas y tareas descritas en el benchmark DexVerse; no hay evidencia de generalización fuera de ese conjunto.
- No se documentan sesgos, riesgos de alucinación ni comportamiento en dominios no robóticos, al no existir entradas lingüísticas o de contexto definidas.
- No se informa de arquitectura, datos de entrenamiento ni hiperparámetros (más allá de la referencia a `settings.json`), lo que impide auditar el método.
- En producción, la ausencia de licencia, de pesos y de runtime documentado impide cualquier integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_held-out
- Perfil del autor: https://huggingface.co/Dexverse-CSI
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
