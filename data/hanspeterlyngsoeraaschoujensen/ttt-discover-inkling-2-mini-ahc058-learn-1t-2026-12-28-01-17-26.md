# hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-17-26

## Resumen

`ttt-discover-inkling-2-mini-ahc058-learn-1t` es un adaptador LoRA experimental publicado por el usuario `hanspeterlyngsoeraaschoujensen` sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo de entrenamiento completo, sino un archivo de adaptadores generados durante ejecuciones de optimización heurística en AtCoder, utilizando el endpoint gratuito de Inkling 2 Mini que ofrece Tinker.

El repositorio contiene, por cada directorio de paso, los tensores originales de Tinker y un manifiesto para reimportación. Según la model card, para continuar el entrenamiento es necesario usar la API experimental de subida de pesos externos de Tinker con la configuración LoRA del manifiesto, y la optimización Adam comienza desde cero. El archivo no incluye el optimizador, los historiales de experimentos ni el estado de búsqueda.

Su relevancia es metodológica más que de producto: documenta un flujo reproducible de descubrimiento de heurísticas y ajuste con LoRA sobre un modelo base de terceros. El tamaño del repositorio es de 1.5 GB, coherente con un conjunto de pesos en formato safetensors. No se dispone de información sobre arquitectura, parámetros o contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); tensores de Tinker con manifiesto |

| Metadato adicional | Valor |
|---|---|
| Identificador | hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-17-26 |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tipo de adaptacion | LoRA |
| Framework de entrenamiento | Tinker (endpoint gratuito de Inkling 2 Mini) |
| Proposito declarado | ejecuciones de optimizacion heuristica en AtCoder (TTT-Discover) |
| Tamano del repositorio | 1.5 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28T09:53:39Z |
| Ultima actualizacion | 2026-12-28T09:55:15Z |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini`: no se indica si es un transformer denso o MoE, ni el numero de parametros, capas, dimension oculta o ventana de contexto. Tampoco se especifican los datos de preentrenamiento, el numero de tokens consumidos ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de ajuste de este artefacto concreto. Se trata de que un adaptador LoRA entrenado en el endpoint de Inkling 2 Mini de Tinker, en el marco de ejecuciones de optimizacion heuristica sobre problemas de AtCoder bajo el esquema TTT-Discover. Cada directorio de paso almacena los tensores originales de Tinker y un manifiesto con la configuracion LoRA, de modo que el adaptador puede reimportarse mediante la API experimental de subida de pesos externos de Tinker. La optimizacion Adam se reinicia al continuar el entrenamiento, y el archivo omite deliberadamente el estado del optimizador, los historiales de experimentos y el estado de busqueda.

No hay datos en la informacion proporcionada sobre tecnicas adicionales como decodificacion especulativa, atencion lineal, atencion por ventana deslizante o routers de mezcla de expertos.

## Capacidades

- Ajuste LoRA sobre Inkling 2 Mini: el artefacto contiene adaptadores entrenados que modifican el comportamiento del modelo base en el dominio de los problemas de AtCoder.
- Reimportacion y continuacion del entrenamiento: los tensores de Tinker y el manifiesto permiten retomar el ajuste con la API de pesos externos de Tinker.
- Optimizacion heuristica guiada por LLM: las ejecuciones de TTT-Discover se orientan a la generacion y refinamiento de heuristicas, no a la resolucion directa de consultas.
- Generacion de texto, razonamiento y codigo: capacidades heredadas del modelo base, si bien no estan documentadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el conjunto de idiomas del modelo base no aparece en la informacion proporcionada.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Investigacion en descubrimiento de heuristicas: cargar el adaptador mediante la API de Tinker y evaluar su comportamiento en problemas de AtCoder para analizar el efecto del ajuste LoRA sobre la generacion de heuristicas.
- Reproduccion de experimentos: usar el manifiesto y los tensores por paso para reproducir la trayectoria de entrenamiento de una ejecucion concreta de TTT-Discover, sin depender de historiales externos.
- Continuacion del ajuste: subir los pesos externamente a Tinker con la configuracion LoRA y proseguir el entrenamiento desde la ultima iteracion, teniendo en cuenta que el estado de Adam se reinicia.
- Comparacion de adaptadores: mantener varios repositorios de la misma serie (`ahc058`, `learn-1t`) para contrastar configuraciones de LoRA y estrategias de datos sobre el mismo modelo base.
- Estudio de reproducibilidad en IA abierta: el formato de archivo, con tensores y manifiesto por paso, facilita auditorias de los cambios producidos en cada iteracion.
- Base para adaptaciones academicas: servir como punto de partida en trabajos sobre optimizacion combinatoria asistida por modelos de lenguaje, siempre que se verifiquen las condiciones de licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El tamano del repositorio (1.5 GB) corresponde al adaptador y sus tensores, no al modelo base, por lo que no permite estimar los requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para el modelo base. Para el adaptador, el flujo declarado es la reimportacion en Tinker mediante su API experimental de pesos externos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este adaptador | Inkling-2-Mini (base) | Adaptadores LoRA de proposito general |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | sin benchmarks publicados | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | repositorio publico en Hugging Face, 0 descargas | referenciado como modelo base | variable |

No se dispone de modelos comparables equivalentes en la informacion proporcionada, dado que este artefacto pertenece a una serie experimental (TTT-Discover) sin publicaciones de referencia asociadas.

## Limitaciones y advertencias

- Licencia no declarada: la ficha de Hugging Face no indica licencia, por lo que el uso comercial no esta garantizado y requiere consultar la licencia del modelo base y las condiciones de Tinker.
- Sin datos de rendimiento: no existen benchmarks publicados; cualquier evaluacion debe realizarse de forma empirica por el usuario.
- Artefacto de ajuste, no modelo autonomo: los pesos son adaptadores LoRA y requieren el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar.
- Perdida de estado de entrenamiento: el archivo excluye el optimizador, los historiales de experimentos y el estado de busqueda; al continuar el entrenamiento, Adam comienza desde cero, lo que puede alterar la dinamica respecto a la ejecucion original.
- Alcance estrecho: las ejecuciones de TTT-Discover estan orientadas a problemas de AtCoder, por lo que el adaptador podria degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinacion: no evaluado para este adaptador; debe asumirse el comportamiento del modelo base, no documentado en la informacion disponible.
- Idiomas: no se especifica el soporte multilingue del adaptador ni del modelo base.
- Repositorio sin adoptacion: cero descargas y cero likes en el momento de la consulta, sin senales externas de validacion comunitaria.
- Compatibilidad de despliegue limitada: el flujo declarado depende de la API experimental de Tinker, sujeta a cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/ttt-discover-inkling-2-mini-ahc058-learn-1t-2026-12-28-01-17-26
- Modelo base referenciado: thinkingmachines/Inkling-2-Mini (no se proporciono URL directa en la informacion disponible)
- Tinker (servicio citado en la model card): no se proporciono URL en la informacion disponible
- AtCoder (contexto de las ejecuciones): no se proporciono URL en la informacion disponible
