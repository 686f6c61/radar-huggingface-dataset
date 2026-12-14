# gatilin/wegen2-joint-attention-48-layers

## Resumen

`gatilin/wegen2-joint-attention-48-layers` es un paquete de extraccion no oficial publicado por el usuario `gatilin` que contiene los modulos de atencion (`self_attn`) de las 48 capas del modelo multimodal WeGen2, desarrollado por GrayShine. No es un modelo completo ni un backbone autonomo: cada uno de los 48 ficheros agrupa 12 tensores con los nombres originales, cubriendo las proyecciones Q/K/V/output tanto de la rama de comprension como de la de generacion, ademas de las normas Q/K.

El paquete esta pensado para investigacion sobre el comportamiento de la atencion conjunta (joint attention) entre las dos ramas del modelo base. Excluye embeddings, expertos, bloques feed-forward, maquinaria de residuales, interfaces visuales y cualquier otro componente necesario para ejecutar inferencia o generacion. El repositorio ocupa 3,6 GB en formato safetensors.

Su relevancia es acotada: sirve como material de analisis de pesos de atencion, no como modelo desplegable. La extraccion se hizo desde la revision `2801baa78716b3da6915927087af7bb7fea3d5db` de WeGen2 y se valido cargando cada modulo con estados ocultos sinteticos en BF16, sin probar activaciones reales de imagen ni generacion extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos `self_attn` extraidos de un transformer multimodal (WeGen2); atencion conjunta comprension/generacion |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun la validacion con estados ocultos sinteticos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que en el momento de la extraccion el repositorio upstream no identificaba una licencia explicita para los pesos) |
| Formato de pesos | safetensors (48 ficheros, 12 tensores por fichero) |

## Arquitectura y entrenamiento

El paquete contiene exclusivamente los modulos de auto-atencion de las 48 capas del modelo base WeGen2. Cada fichero incluye 12 tensores con los nombres originales: proyecciones Q, K, V y output de la rama de comprension, proyecciones Q, K, V y output de la rama de generacion, y las normas Q/K correspondientes. La denominacion "joint attention" hace referencia a la atencion compartida entre ambas ramas del modelo multimodal.

No se proporciona informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del mismo. La validacion realizada por el autor consistio en cargar estrictamente los 48 modulos y ejecutar una prueba de humo individual con estados ocultos sinteticos en BF16. El autor advierte explicitamente de que esto no prueba activaciones reales de imagen ni generacion extremo a extremo. Los rangos de bytes descargados se verificaron mediante lectura local, pero los shards completos originales no se descargaron ni se hashearon de forma independiente; los hashes de origen y resultado quedan registrados en los manifiestos de validacion y extraccion.

## Capacidades

- No es un modelo generativo autonomo: no incluye embeddings, cabezas de salida, bloques feed-forward ni interfaces visuales, por lo que no puede ejecutar inferencia ni generar texto.
- Uso previsto como material de investigacion para analizar los pesos de atencion conjunta entre las ramas de comprension y generacion.
- Incluye estadisticas de similitud coseno en espacio de pesos (`projection_pair_stats_all48.json`) y una grafica (`projection_pair_cosine_all48.png`) que comparan las matrices de comprension y generacion capa por capa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues por si mismo.
- No dispone de modo thinking, vision ni audio como componente aislado.

## Casos de uso

- Analisis de similitud entre ramas: el paquete permite calcular la similitud coseno en espacio de pesos entre las proyecciones de comprension y generacion de cada capa, util para estudiar si ambas ramas comparten representaciones o divergen a lo largo de la profundidad de la red.
- Investigacion sobre atencion conjunta multimodal: los tensores Q/K/V/output de ambas ramas permiten inspeccionar como se estructuran las proyecciones en un modelo que procesa imagen y texto de forma conjunta.
- Auditoria de extraccion reproducible: los manifiestos de validacion y extraccion con hashes de origen y resultado permiten verificar la integridad de los tensores extraidos frente a la revision fijada del checkpoint original.
- Estudio de normas Q/K: al incluir las normas Q/K de las 48 capas, el paquete sirve para analizar la escala de las consultas y claves y su posible relacion con la estabilidad del entrenamiento.
- Comparativa entre capas: la estructura de 48 ficheros homogeneos facilita analisis por capa de la evolucion de los pesos de atencion, por ejemplo para detectar capas con comportamiento atipico.
- Base para experimentos de cirugia de pesos: investigadores que quieran sustituir o comparar modulos de atencion entre checkpoints pueden usar estos ficheros como referencia, siempre que dispongan del resto del modelo base para reconstruir un pipeline funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las estadisticas incluidas miden similitud coseno en espacio de pesos y no mapas de atencion ni rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el paquete no es un modelo ejecutable y no incluye los componentes necesarios para generar.
- GPU recomendadas: no disponible; al no haber inferencia, no hay requisitos de GPU asociados.
- Cabe en consumer GPU: no aplica como modelo; el repositorio ocupa 3,6 GB en disco, por lo que el almacenamiento es asequible en cualquier equipo, pero no hay ejecucion posible.
- Opciones de despliegue: no disponible; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque carece de backbone completo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen paquetes comparables de extraccion de modulos de atencion de un modelo multimodal concreto en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: excluye embeddings, expertos, bloques feed-forward, maquinaria de residuales, interfaces visuales y el resto del modelo base; no puede usarse para generacion ni inferencia.
- La validacion se limita a estados ocultos sinteticos en BF16; no se probaron activaciones reales de imagen ni generacion extremo a extremo.
- Los shards completos originales no se descargaron ni se hashearon de forma independiente; la verificacion se hizo sobre rangos de bytes descargados y leidos localmente.
- Licencia no disponible: el autor declara que el repositorio upstream no identificaba una licencia explicita para los pesos en el momento de la extraccion, y no se afirma ninguna licencia concreta; debe consultarse al titular de derechos upstream antes de cualquier uso.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- Las estadisticas de similitud coseno incluidas no deben interpretarse como mapas de atencion ni como medidas de rendimiento.
- Riesgo de sesgo y alucinacion: no aplica directamente al paquete, pero cualquier analisis derivado hereda las caracteristicas del modelo base WeGen2, sobre el que no se proporciona informacion.

## Enlaces

- Repositorio del paquete: https://huggingface.co/gatilin/wegen2-joint-attention-48-layers
- Modelo base WeGen2: https://huggingface.co/GrayShine/WeGen2
- Revision del modelo base usada en la extraccion: `2801baa78716b3da6915927087af7bb7fea3d5db`
- Grafica de similitud coseno de proyecciones: `projection_pair_cosine_all48.png` (incluida en el repositorio)
- Estadisticas de similitud coseno: `projection_pair_stats_all48.json` (incluido en el repositorio)
