# matpatz/advent

## Resumen

Advent (`v2-mv`) es un conjunto de pesos para un modelo de IA offline especializado en renombrar variables locales de codigo Luau/Lua descompilado, ofuscado, minificado o embellecido. Lo desarrolla matpatz y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo: es un clasificador neuronal que predice nombres de variables a partir de caracteristicas de contexto extraidas del codigo.

El paquete combina dos modelos de arquitectura `ContextBagRenamer`: uno grande (`context-bag-v2-mv-xl`, 41,40 M de parametros, peso 0,60) y uno mediano (`context-bag-v2-mv-md`, 24,74 M de parametros, peso 0,40), para un total de 66,14 M de parametros en el ensemble. La arquitectura es un `EmbeddingBag` con hashing de caracteristicas, seguido de `LayerNorm`, un MLP residual y una capa de salida a 20.000 etiquetas (vocabulario de nombres de variable).

Su relevancia es practica: automatiza una tarea muy tediosa en ingenieria inversa de scripts de Roblox/Luau, con un 43,38 % de acierto exacto top-1 en el conjunto de test y un 94,06 % de variables renombradas manteniendo el 100 % de los ficheros parseables tras la reescritura validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ContextBagRenamer`: `EmbeddingBag` (media) + `LayerNorm` + MLP residual + `Linear` a 20.000 etiquetas |
| Parametros totales | 66,14 M en el ensemble (41,40 M el `xl` + 24,74 M el `md`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es transformer; usa hashing de caracteristicas con 3 vistas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: Luau/Lua; identificadores de codigo) |
| Licencia | MIT |
| Formato de pesos | Safetensors (state dict de PyTorch) y `best.pt` legacy; configuracion en `config.json` |

## Arquitectura y entrenamiento

El modelo `ContextBagRenamer` procesa el contexto de una variable mediante un `EmbeddingBag` en modo `mean` sobre cubos de hashing (262.144 cubos y dimension 128 en el `xl`; 196.608 cubos y dimension 96 en el `md`), con 3 vistas por variable. La salida del embedding pasa por `LayerNorm(dim x 3)`, un MLP residual (`Linear` -> `LayerNorm` -> `GELU` -> `Dropout`) y una proyeccion final `Linear(hidden_dim -> 20.000)` que clasifica el nombre de variable entre un vocabulario ordenado de 20.000 etiquetas.

No es un transformer ni un modelo generativo: no hay tokens de texto libre ni atencion. La tokenizacion, el hashing de caracteristicas, la validacion y la inferencia de extremo a extremo se realizan desde el arbol de codigo `advent` (repositorio de GitHub), no desde Transformers. Los pesos se publican como Safetensors (9 tensores cada uno) y producen salidas identicas a sus `best.pt` originales. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Renombrado de variables locales en codigo Luau/Lua descompilado, ofuscado, minificado o embellecido.
- Clasificacion de nombres sobre un vocabulario de 20.000 etiquetas.
- Ensemble de dos modelos (`xl` con peso 0,60 y `md` con peso 0,40) para mejorar el acierto.
- Reescritura validada a nivel de fichero completo: 378/378 ficheros parseables tras el renombrado.
- Procesamiento offline y local, sin dependencia de API externa.
- Soporte de multiples vistas de contexto (3 vistas) por variable.
- No dispone de generacion de texto, razonamiento general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Desofuscacion de scripts de Roblox/Luau: renombrar variables locales de codigo minificado para hacerlo legible antes de auditar logica de juego o detectar comportamiento malicioso.
- Ingenieria inversa de modulos compilados: aplicar el ensemble sobre salida de un decompilador para recuperar nombres con significado y reducir el tiempo de analisis manual.
- Integracion en pipelines de CI/CD de seguridad: ejecutar el renombrado validado sobre ficheros sospechosos y verificar que el 100 % sigue siendo parseable antes de continuar el analisis.
- Herramientas de desarrollo para modders: incorporar el renombrado como paso previo a la edicion de scripts de terceros, mejorando la legibilidad del codigo heredado.
- Analisis forense de codigo: normalizar identificadores para comparar dos versiones de un script ofuscado y detectar cambios entre ellas.
- Formacion y documentacion: generar versiones legibles de ejemplos ofuscados para explicar tecnicas de ofuscacion en Luau.
- Procesamiento por lotes offline: ejecutar el renombrado sobre repositorios completos sin conexion, dado que los pesos son ligeros (0,5 GB el repo) y no requieren GPU de gran tamano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor validacion exacta (`xl`) | 42,76 % |
| Mejor validacion exacta (`md`) | 42,17 % |
| Test top-1 exacto (raw) | 43,38 % |
| Test top-1 exacto (case-insensitive) | 45,31 % |
| Test exacto tras reescritura validada | 42,60 % |
| Test exacto tras reescritura (case-insensitive) | 44,49 % |
| Variables renombradas | 94,06 % |
| Ficheros parseables tras reescritura | 378/378 |

Conjunto de test: 378 ficheros y 32.691 bindings. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 66,14 M de parametros en el ensemble, la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU consumer: si, con margen amplio (los pesos `xl` ocupan 165.616.088 bytes y los `md` 98.955.840 bytes).
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la clase `ContextBagRenamer` del repositorio `advent`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de renombrado de variables en Luau/Lua.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; solo clasifica nombres de variable.
- Acierto exacto top-1 del 43,38 % en test: casi la mitad de los nombres predichos no coinciden exactamente, aunque el 94,06 % de las variables se renombran.
- Depende del codigo del repositorio `advent` para tokenizacion, hashing de caracteristicas, validacion e inferencia; los pesos por si solos no son un `AutoModel` de Transformers.
- Dominio restringido a Luau/Lua; no se declaran idiomas ni capacidades fuera de ese ambito.
- Requiere validacion de parseo tras la reescritura para evitar romper ficheros, aunque el autor reporta 378/378 ficheros validos.
- Licencia MIT: permite uso comercial y modificacion con las obligaciones habituales de atribucion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion fuera del dominio ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/matpatz/advent
- Repositorio de codigo, parser y CLI: https://github.com/matpatz/advent
