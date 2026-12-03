# bkorodi/qwen35-2b-physics-sft-r64

## Resumen

qwen35-2b-physics-sft-r64 es un adaptador LoRA de rango 64 entrenado por el usuario bkorodi sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo es especializar un modelo pequeno de 2 000 millones de parametros en razonamiento de fisica de nivel universitario, mediante destilacion supervisada a partir de soluciones y cadenas de razonamiento generadas por un modelo profesor (DeepSeek). El adaptador se publica en formato safetensors con un tamano de repositorio de 0,3 GB, coherente con un rango LoRA moderado sobre un modelo de 2B.

La relevancia del proyecto es acotada pero ilustrativa: demuestra un flujo de trabajo de destilacion de razonamiento cientifico sobre modelos pequenos que caben en GPU de consumo, usando el modelo base anclado a una version concreta y un manifiesto de checkpoint. No obstante, la model card es notablemente transparente sobre sus limitaciones: los resultados de evaluacion son bajos en terminos absolutos y fueron obtenidos con asistencia de IA en la revision, lo que reduce la fiabilidad de las cifras reportadas.

Se trata de un artefacto de investigacion experimental, sin licencia declarada y con cero descargas en el momento de la consulta. No debe considerarse un modelo listo para produccion, sino una pieza reproducible para estudiar tecnicas de SFT y destilacion sobre Qwen3.5-2B en el dominio de la fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (modelo base de 2B; adaptador de rango 64, tamano de repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 (r64) aplicado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2 000 millones de parametros. El entrenamiento consistio en destilacion supervisada (SFT) sobre razonamiento y soluciones resueltas de fisica de nivel universitario, con el modelo DeepSeek actuando como profesor para generar las cadenas de razonamiento y las soluciones de referencia. El autor indica que el modelo base y el checkpoint estan anclados a una version concreta segun un manifiesto, lo que facilita la reproducibilidad.

Un detalle tecnico relevante es el procedimiento de fusion declarado: la evaluacion aplico el adaptador con fuerza 0,50. Para cada capa adaptada, la fusion suma el producto matricial en float32 B @ A con un multiplicador de 0,50 x alpha / rank, y despues guarda el tensor resultante en el dtype original. Este escalado explicito del adaptador es poco habitual y conviene tenerlo en cuenta al reproducir resultados, ya que el comportamiento del modelo depende de ese factor de fuerza y no solo de los pesos LoRA crudos.

## Capacidades

- Generacion de razonamiento paso a paso en problemas de fisica de nivel universitario (mecanica, termodinamica y areas afines segun el dominio del dataset de destilacion).
- Resolucion de problemas con solucion trabajada, imitando el estilo de las cadenas de razonamiento del profesor.
- Generacion de texto en ingles; el modelo base Qwen3.5-2B aporta capacidades generales de lenguaje, aunque el adaptador esta orientado a fisica.
- Soporte de tool calling / function calling: no disponible de forma especifica en el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se centra en cadenas de razonamiento de un solo problema.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de tutoria de fisica: el adaptador puede generar soluciones trabajadas paso a paso para problemas de grado, util como borrador que un docente revisa antes de publicar.
- Investigacion en destilacion de razonamiento: sirve como caso de estudio reproducible para medir como un LoRA r64 sobre un modelo de 2B absorbe cadenas de razonamiento de un profesor mayor.
- Generacion de datasets sinteticos de fisica: el modelo puede producir variantes de soluciones que luego se filtran y se usan para entrenar modelos mayores.
- Evaluacion de pipelines de correccion automatica: integrado en un sistema de verificacion por reglas (como el UGPhysics rule checker), permite estudiar la brecha entre juicio humano/IA y comprobacion formal.
- Experimentos de bajo coste en GPU de consumo: al ser un adaptador sobre 2B, cabe en tarjetas de 8-16 GB y permite iterar rapidamente sobre tecnicas de SFT.
- Analisis de robustez y alucinacion en dominios cientificos: util para estudiar como modelos pequenos especializados fallan en problemas que requieren calculo simbolico o verificacion numerica.

## Benchmarks y rendimiento

Los unicos datos publicados son las puntuaciones UGPhysics reportadas por el autor, aplicando el adaptador con fuerza 0,50:

| Evaluacion | Puntuacion | Notas |
|---|---|---|
| Revision ciega con Claude | 180/500 | Juicio de IA sobre respuestas guardadas |
| UGPhysics rule checker | 100/500 | Verificacion automatica por reglas |
| Revision anterior | 166/500 | Revision previa del mismo tipo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a juicios asistidos por IA y no a evaluaciones humanas independientes, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,3 GB; el modelo base de 2B requiere aproximadamente 4-5 GB en fp16 y 2-3 GB en cuantizacion de 4 bits, mas el overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060/4060, RTX 4070/4080, RTX 4090, A10, L4). Para lotes grandes o contexto largo, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante con cuantizacion.
- Opciones de despliegue: llama.cpp / Ollama para el base cuantizado (el adaptador LoRA puede fusionarse o cargarse como adaptador), vLLM y TGI para el base en fp16/bf16. La fusion del adaptador debe respetar el factor 0,50 x alpha / rank descrito por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-physics-sft-r64 | 2B (base) + LoRA r64 | no disponible | Fisica universitaria (SFT/destilacion) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | 2B | no disponible | Proposito general | no disponible | Hugging Face (base) |
| Adaptadores LoRA de fisica sobre modelos 1-3B | 1-3B | variable | Dominio cientifico | variable | Hugging Face (varios) |

No se dispone de datos de rendimiento comparables de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de evaluacion bajos en terminos absolutos: 100/500 en el verificador de reglas y 180/500 en revision ciega con IA indican una fiabilidad limitada para resolver problemas de fisica de forma correcta.
- Las puntuaciones reportadas son juicios asistidos por IA sobre respuestas guardadas, no evaluaciones humanas independientes; el propio autor lo advierte.
- Riesgo elevado de alucinacion en calculos numericos y derivaciones simbolicas, tipico de modelos pequenos especializados por SFT.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El comportamiento depende del factor de fuerza 0,50 y del procedimiento de fusion descrito; usar otros valores puede degradar el rendimiento.
- Proyecto con cero descargas y sin pipeline declarado: sin validacion comunitaria ni mantenimiento conocido.
- El modelo base esta anclado a una version concreta; actualizar el base sin reajustar el adaptador puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bkorodi/qwen35-2b-physics-sft-r64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este adaptador.
