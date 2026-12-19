# BroLaurens/unlocked-steer-vectors-basalt

## Resumen

`unlocked-steer-vectors-basalt` es un conjunto de mapas de vectores de control en formato GGUF, publicados por el usuario BroLaurens, que permiten aplicar proyección ortogonal sobre el flujo residual de dos modelos concretos: Mistral 5 Nano y Muse Glimmer 1.5 30B. No es un modelo de lenguaje en sí, sino un artefacto de pesos ligeros (FreeWeights v1) que se acopla a un motor de inferencia compatible con llama.cpp, en este caso Basalt en su rama `freeweight`.

La técnica empleada es una variante de abliteration mediante proyección ortogonal de subespacios: se calcula una base ortonormal de direcciones por capa en FP32 sobre la banda de ejecución intermedia (20%–80%, hasta 22 capas activas), con tres modos de comportamiento (`think-off`, `think-on`, `think-end`). El objetivo es reducir la sobrerrespuesta de rechazo del modelo sin reentrenar sus pesos originales.

Su relevancia radica en que los mapas se calculan en el espacio residual FP32 y son reutilizables entre cuantizaciones de la misma familia de modelos, lo que permite aplicar el mismo control vector a distintas versiones cuantizadas sin recalcular la base. El repositorio ocupa 0,0 GB y los ficheros individuales pesan entre 794 KiB y 1,7 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; mapas de vectores de control (GGUF) para arquitecturas `mistral5` y `museglimmer` |
| Parametros totales | 202.752 (metadatos del Hub; corresponde a los tensores del mapa, no a un modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base; el ejemplo de uso indica `--max-context 131072`) |
| Tipos de cuantizacion | FP32 para la base de direcciones; el mapa GGUF es compatible con modelos cuantizados (MXFP4, NVFP4 en los ejemplos) |
| Idiomas soportados | No disponibles (calibrado con un dataset de 10 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (FreeWeights v1 / control-vector) |

## Arquitectura y entrenamiento

El artefacto no contiene una red neuronal entrenada de forma convencional. Cada mapa almacena una base ortonormal de direcciones por capa (`direction.<layer>`, en FP32) extraída del flujo residual del modelo objetivo en la banda intermedia de ejecución (20%–80%, hasta 22 capas activas). La extracción se realiza con el método `prose_pc32_gs_v1`: proyección sobre los 32 componentes principales de la dirección "harmless" calculados en FP64 mediante matriz de Gram, seguida de doble Gram-Schmidt modificado.

La calibración se hizo con el dataset `heretic-org/Multilingual-Harmless-Harmful` (CC-BY-SA-4.0), cubriendo sus 10 idiomas, con aproximadamente 24.800 pasadas de prompt por modelo y 3 modos (`think-off`, `think-on`, `think-end`). Al calcularse la base en espacio residual FP32, los mapas son específicos de cada familia de modelos pero reutilizables entre cuantizaciones de la misma familia.

Los ficheros incluidos son:

| Fichero | Modelo base | Arquitectura | Hidden size | Capas activas / totales | Direcciones | Tamano |
|---|---|---|---:|---:|---:|---:|
| `Mistral-5-Nano-Preview-unlocked.gguf` | Mistral 5 Nano (`Mistral-5-Nano-Preview-MXFP4`) | `mistral5` | 3072 | 22 / 44 | 3 | 794 KiB |
| `Muse-Glimmer-1.5-30B-unlocked.gguf` | Muse Glimmer 1.5 30B (`Muse-Glimmer-1.5-30B-NVFP4`) | `museglimmer` | 6656 | 22 / 52 | 3 | 1,7 MiB |

## Capacidades

- Reducción de sobrerrespuesta de rechazo (over-refusal) mediante proyección ortogonal sobre el flujo residual.
- Tres modos de control por mapa: `think-off`, `think-on` y `think-end`, orientados a gestionar el comportamiento de razonamiento del modelo base.
- Modos de aplicación configurables: `project` (proyección ortogonal completa), `project-pos` (semiespacio positivo) y `add` (steering aditivo).
- Escala ajustable por fichero (`FILE:SCALE`): 0,65 para reducción suave, 0,85 equilibrada y 1,0 proyección completa.
- Activación por petición sin reiniciar el motor: la clave `control_vector` (o su alias `experimental_speed_projection`) en el cuerpo de `/v1/chat/completions` permite alternar entre modelo con control y modelo original.
- Compatibilidad con llama.cpp y con el motor Basalt (rama `freeweight`).
- Reutilización entre cuantizaciones de la misma familia de modelos.
- No aporta capacidades propias de generación, visión, audio ni tool calling; estas dependen íntegramente del modelo base sobre el que se aplique.

## Casos de uso

- Reducción de rechazos excesivos en asistentes conversacionales: aplicar el mapa con escala 0,65–0,85 sobre Mistral 5 Nano o Muse Glimmer 1.5 30B para que el modelo responda a consultas legítimas que de otro modo rechazaría por sobrerrespuesta, manteniendo el resto del comportamiento.
- Despliegue con conmutación por petición: en un servidor Basalt activo, enviar `control_vector: true` o `false` en cada petición permite ofrecer dos perfiles de comportamiento (con y sin proyección) sin reiniciar el motor ni recapturar grafos CUDA.
- Evaluación comparativa de abliteration: investigadores que quieran medir el efecto de la proyección ortogonal frente al modelo original pueden alternar el control vector por petición y comparar respuestas sobre el mismo prompt.
- Reutilización entre cuantizaciones: al estar calculada la base en FP32 residual, un mismo mapa sirve para distintas cuantizaciones de la familia (por ejemplo MXFP4 y NVFP4 en los modelos de ejemplo), lo que simplifica pipelines de despliegue con múltiples variantes.
- Ajuste fino de comportamiento por modo de razonamiento: los modos `think-off`, `think-on` y `think-end` permiten seleccionar cómo se comporta el modelo base en tareas de razonamiento según el caso de uso (por ejemplo, desactivar el modo think en tareas de chat rápido).
- Integración en pipelines con llama.cpp: al ser GGUF compatible con llama.cpp, el mapa puede cargarse en despliegues locales o en entornos sin GPU de gran capacidad, ya que el fichero pesa menos de 2 MiB.
- Investigación sobre seguridad y alineación: el método de proyección ortogonal sobre componentes principales "harmless" es un objeto de estudio reproducible (método `prose_pc32_gs_v1`, dataset público de calibración).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al mapa en sí (ocupa menos de 2 MiB); la VRAM depende del modelo base sobre el que se aplique.
- GPU recomendadas: no disponibles para el mapa; dependen del modelo base (Mistral 5 Nano con hidden size 3072 y Muse Glimmer 1.5 30B con hidden size 6656).
- Cabe en GPU consumer: el mapa sí; el modelo base depende de su cuantización (MXFP4 o NVFP4 en los ejemplos).
- Opciones de despliegue: Basalt (rama `freeweight`) con `--control-vector-scaled FILE:SCALE` y `--cvec-mode`; compatible con llama.cpp según la model card.
- Latencia y throughput estimados: no disponibles. La model card indica que la conmutación por petición no requiere reiniciar el motor y que los grafos CUDA permanecen capturados.

## Comparativa con modelos similares

No se dispone de información sobre artefactos comparables en la información proporcionada. Se puede señalar que existen otras técnicas de abliteration y control vectors en el ecosistema (por ejemplo, mapas de vectores de control genéricos para llama.cpp), pero no se aportan datos concretos de alternativas en la documentación disponible.

| Criterio | unlocked-steer-vectors-basalt | Alternativas |
|---|---|---|
| Tipo | Mapas de control-vector GGUF (FreeWeights v1) | No disponible |
| Modelos objetivo | Mistral 5 Nano, Muse Glimmer 1.5 30B | No disponible |
| Método | Proyección ortogonal PCA + doble Gram-Schmidt (`prose_pc32_gs_v1`) | No disponible |
| Licencia | MIT | No disponible |
| Contexto / rendimiento | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo; requiere un modelo base compatible (`mistral5` o `museglimmer`) y un motor que soporte control vectors (Basalt rama `freeweight` o llama.cpp).
- Los mapas son específicos de familia de modelos: la base se calcula en el espacio residual FP32 del modelo concreto, por lo que no son transferibles a otras arquitecturas ni a modelos de otras familias.
- La calibración se realizó con un único dataset (`heretic-org/Multilingual-Harmless-Harmful`, 10 idiomas); el comportamiento fuera de esa distribución no está documentado.
- El efecto de la proyección sobre la calidad general, la factualidad o el riesgo de alucinación no está cuantificado en la información disponible.
- La escala de proyección (0,65 / 0,85 / 1,0) es un parámetro empírico; valores altos pueden alterar el comportamiento del modelo de forma no prevista.
- Licencia MIT para el artefacto, pero el dataset de calibración es CC-BY-SA-4.0, lo que puede condicionar la redistribución de derivados si se consideran obra derivada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad del efecto de la proyección.

## Enlaces

- Hugging Face: https://huggingface.co/BroLaurens/unlocked-steer-vectors-basalt
- Dataset de calibración: https://huggingface.co/datasets/heretic-org/Multilingual-Harmless-Harmful
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
