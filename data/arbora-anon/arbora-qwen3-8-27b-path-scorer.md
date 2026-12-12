# arbora-anon/arbora-qwen3.8-27b-path-scorer

## Resumen

Arbora Qwen3.8-27B path scorer es un componente auxiliar de decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica el usuario anonimo arbora-anon como parte de la liberacion de codigo del articulo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima. Su funcion concreta es puntuar las rutas candidatas generadas por el drafter `arbora-qwen3.8-27b-drafter`, que a su vez acelera la inferencia del modelo base `z-lab/Qwen3.8-27B-DFlash2`.

El repositorio pesa solo 0,3 GB porque no contiene pesos completos: incluye un unico fichero `qwen3.8-27b-path-scorer.safetensors` con los tres tensores del selector de rutas (prefijo `candidate_selector.*`). Se entrena con la funcion de perdida de arbol del selector de rutas del drafter, en el paso 4.000, sobre respuestas generadas por el propio modelo objetivo. Su relevancia es acotada: interesa a quienes reproduzcan el pipeline de decodificacion especulativa de Arbora con SGLang, no a quien busque un modelo generativo.

La licencia es Apache 2.0 y el formato de pesos es safetensors. No se publican parametros totales del componente, ni longitud de contexto, ni idiomas: el modelo base Qwen3.8-27B-DFlash2 es la referencia para esas cifras, pero sus datos no forman parte de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de rutas (path scorer) para drafter de difusion por bloques; tres tensores `candidate_selector.*` |
| Parametros totales | no disponible (repo de 0,3 GB con un unico fichero de tensores del selector) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base `z-lab/Qwen3.8-27B-DFlash2`, sin datos publicados) |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (avisos de terceros en `NOTICE`) |
| Formato de pesos | safetensors (`qwen3.8-27b-path-scorer.safetensors`) |

## Arquitectura y entrenamiento

El componente es un selector de rutas asociado a un drafter de difusion por bloques. En la decodificacion especulativa de tipo block diffusion, el drafter propone varios tokens candidatos por paso y el selector de rutas decide que trayectoria seguir; el path scorer es la pieza que puntua esas rutas candidatas. El articulo lo enmarca en una mezcla de especuladores condicionada por candidatos ("candidate-aware mixture of speculators"), y este checkpoint corresponde a la fila "Arbora w/o experts" del selector de rutas, es decir, la variante sin mezcla de expertos.

El entrenamiento usa la perdida de arbol del selector de rutas del drafter y el checkpoint publicado es el del paso 4.000. Los datos de entrenamiento son respuestas generadas por el propio modelo objetivo, y la liberacion de codigo incluye los scripts que construyen el conjunto de datos a partir de un fichero de prompts. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Puntuacion de rutas candidatas generadas por el drafter `arbora-qwen3.8-27b-drafter` durante la decodificacion especulativa.
- Integracion en el pipeline de SGLang mediante el script `arbora/path_scorer/build_scorer_export.py`, que combina el drafter y el fichero de tensores en un directorio de salida.
- Variante "sin expertos" del selector de rutas de Arbora, util como linea base frente a la version con mezcla de especuladores.
- No genera texto de forma autonoma, no soporta tool calling ni razonamiento multi-paso y no tiene capacidades multilingues propias: su funcion es exclusivamente la aceleracion de inferencia del modelo objetivo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia del modelo `z-lab/Qwen3.8-27B-DFlash2`: se coloca el path scorer en el drafter y se reduce el numero de pasos de verificacion del modelo objetivo, con la consiguiente mejora de latencia en decodificacion.
- Reproduccion de resultados del articulo Arbora: el checkpoint corresponde al paso 4.000 y permite replicar la fila "Arbora w/o experts" en los experimentos de decodificacion especulativa.
- Linea base para ablaciones: al ser la variante sin mezcla de expertos, sirve para medir la ganancia que aporta la mezcla de especuladores frente al selector simple.
- Despliegue en SGLang de un servidor de inferencia con decodificacion especulativa: el script de exportacion genera el directorio del drafter con el scorer integrado, listo para cargarse en el runtime.
- Investigacion en decodificacion especulativa con drafters de difusion por bloques: el componente aísla la parte de seleccion de rutas y facilita experimentos con distintas funciones de perdida o tamanos de arbol.
- Evaluacion de la calidad de rutas candidatas: los tensores `candidate_selector.*` pueden analizarse por separado para estudiar como se distribuye la puntuacion entre rutas en distintas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el path scorer de forma aislada; el consumo real lo determina el drafter y el modelo objetivo `z-lab/Qwen3.8-27B-DFlash2`.
- GPU recomendadas: no disponible. El despliegue previsto es via SGLang, lo que en la practica implica GPUs de datacenter (A100, H100) para el modelo de 27B asociado.
- Encaje en GPU de consumo: no disponible. El componente en si ocupa 0,3 GB, pero no es util sin el drafter y el modelo objetivo.
- Opciones de despliegue: SGLang con el drafter reconstruido mediante `build_scorer_export.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3.8-27b-path-scorer | Selector de rutas para drafter | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| arbora-qwen3.8-27b-drafter | Drafter de difusion por bloques | no disponible | no disponible | no disponible | Referenciado en la model card, sin datos publicados |
| z-lab/Qwen3.8-27B-DFlash2 | Modelo base objetivo | 27B (segun nombre) | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo, matematicas ni ninguna tarea de lenguaje de forma directa.
- Depende por completo del drafter `arbora-qwen3.8-27b-drafter` y del modelo base `z-lab/Qwen3.8-27B-DFlash2`; sin ellos el fichero de tensores no tiene utilidad.
- El checkpoint corresponde a un unico paso de entrenamiento (4.000) y a la variante sin mezcla de expertos, por lo que no representa el mejor resultado del articulo.
- El articulo esta en revision anonima: los resultados pueden cambiar y la referencia al codigo usa un enlace anonimo de 4open.science, no un repositorio estable.
- Los datos de entrenamiento son respuestas del propio modelo objetivo, lo que puede heredar sesgos y errores de ese modelo en la puntuacion de rutas.
- No se documentan sesgos especificos, riesgos de alucinacion, limitaciones de contexto ni restricciones adicionales de la licencia Apache 2.0 mas alla de los avisos de terceros en `NOTICE`.
- El repositorio no tiene descargas ni likes, y no hay garantia de mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3.8-27b-path-scorer
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Codigo del articulo Arbora: https://anonymous.4open.science/r/arbora-7ABE
