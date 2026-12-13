# arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v6all

## Resumen

El modelo `hw4-gemma3-4b-math-uk-lora-v6all` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-3-4b-it` para resolver problemas de matematicas de quinto de primaria en ucraniano. Lo desarrolla el usuario `arsenii-stratiuk` en el contexto de la competicion academica UCU AI 2026 HW4, cuyo objetivo es maximizar la exactitud (exact-match) en la respuesta final de problemas verbales matematicos. No se trata de un modelo completo, sino de un adaptador que requiere cargar el modelo base Gemma 3 de 4B parametros para funcionar.

La relevancia del adaptador radica en su receta de entrenamiento: parte exclusivamente de los 1595 ejemplos de entrenamiento del `train.csv` de la competicion, sin datos externos ni pseudo-etiquetas sobre el conjunto de test. La innovacion principal de la version v6 respecto a la v5 es la sustitucion de los objetivos de redondeo (N-ROUND) por programas Python autogenerados que superan un test de generalidad, lo que elimina los errores de redondeo en validacion (de 3 a 0). El adaptador reporta una puntuacion de 0.98595 en el leaderboard publico y 0.99117 en el privado, y se utiliza como uno de los tres votantes en el ensemble final del autor.

El modelo esta pensado para un dominio muy concreto: problemas verbales de matematicas en ucraniano, con respuestas en formato canonico y ejecucion de codigo Python para ciertas habilidades. Su licencia es la de Gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa max length 1024) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors fp16; el base admite las cuantizaciones de Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Modulos adaptados | proyecciones de atencion y MLP |
| Epocas | 2 |
| Learning rate | 2e-4 |
| Batch efectivo | 4 x 4 (grad accumulation) = 16 |
| Precision de entrenamiento | fp16 |
| Framework | Unsloth |
| Semilla | 3407 |
| Perdida de entrenamiento | 0.117 |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal de 4B parametros. El LoRA modifica las proyecciones de atencion y de las capas MLP con rango 16, alpha 16 y dropout 0, entrenado durante 2 epocas con learning rate 2e-4, batch efectivo de 16 y longitud maxima de 1024 tokens en fp16 usando Unsloth y semilla 3407. La perdida final de entrenamiento fue de 0.117.

Los datos de entrenamiento proceden exclusivamente del `train.csv` de la competicion (1595 ejemplos derivados de 1526 filas). La receta incluye soluciones autogeneradas por el propio modelo que alcanzaron la respuesta dorada, codigo Python o cadenas de razonamiento por habilidad, y generacion guiada por pistas y por respuesta dorada para las filas dificiles; ni las pistas ni la respuesta dorada aparecen en el prompt de entrenamiento ni en inferencia. La unica diferencia de v6 respecto a v5 es que todos los objetivos de redondeo (N-ROUND) se sustituyen por programas Python autogenerados que dan la respuesta dorada y superan un test de generalidad (se cambia el numero del codigo por 15 valores fijos, incluidas mitades exactas, y la salida debe coincidir con redondeo half-up). Se generaron 113 programas que cubren 58 de las 60 filas N-ROUND de entrenamiento. No se usan datos externos ni pseudo-etiquetas sobre test.

En inferencia se emplea decodificacion greedy con un prompt unificado "mix", las respuestas en Python se ejecutan con un pequeno ejecutor y se aplica auto-consistencia: greedy mas 4 muestras a T=0.7 con voto por pluralidad, resolviendo empates a favor de greedy.

## Capacidades

- Resolucion de problemas verbales de matematicas de quinto de primaria en ucraniano con respuesta en formato canonico.
- Generacion de codigo Python como respuesta intermedia para ciertas habilidades, ejecutado por un ejecutor externo.
- Razonamiento por cadena de pensamiento por habilidad (el modelo base es instruction-tuned).
- Habilidades especificas cubiertas: redondeo (N-ROUND), porcentajes (P-PCT), masa/unidades (U-MASS) y division con resto (N-DIVREM), entre otras.
- Auto-consistencia mediante muestreo multiple y voto por pluralidad.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado; el base Gemma 3 soporta mas idiomas, pero el adaptador no fue entrenado para ellos.
- No se documenta soporte de tool calling, function calling generico ni uso como agente multi-paso mas alla del ejecutor de Python.

## Casos de uso

- Evaluacion academica de matematicas en ucraniano: el adaptador resuelve problemas verbales de quinto de primaria y devuelve la respuesta en formato canonico, adecuado para corregir automaticamente ejercicios de un banco de problemas.
- Generacion de soluciones paso a paso con codigo ejecutable: para habilidades como redondeo o porcentajes, el modelo emite programas Python que un ejecutor valida, lo que permite auditar el razonamiento y detectar errores.
- Componente de un ensemble: el autor lo usa como uno de tres votantes (junto con v3 y v5) en un voto agrupado y en un stacker de gradient boosting, lo que sugiere su utilidad como miembro de sistemas de agregacion para maximizar exactitud.
- Investigacion en fine-tuning eficiente: sirve como ejemplo reproducible de receta LoRA con Unsloth sobre Gemma 3 4B, con hiperparametros documentados (r=16, alpha=16, lr 2e-4, 2 epocas).
- Prototipado de tutoria matematica en ucraniano: integrado en una aplicacion educativa que plantee problemas y verifique la respuesta final contra un solucionario.
- Benchmark de robustez en redondeo: el cambio de objetivos N-ROUND a programas autogenerados con test de generalidad es un caso de estudio para ingenieria de datos sinteticos verificables.
- Filtrado de candidatos en pipelines de evaluacion: dado su bajo coste (adaptador de 0.1 GB sobre un base de 4B), puede usarse para prefiltrar respuestas antes de un modelo mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del gemelo de entrenamiento (misma receta sobre la particion de train de 1068 filas, sin usar ids de validacion) y los del leaderboard de la competicion.

| Metrica | Resultado |
|---|---|
| Validacion, gemelo v6, greedy (6 habilidades debiles) | 445/458 |
| Validacion, gemelo v6, con voto (6 habilidades debiles) | 449/458 |
| Validacion, gemelo v5, greedy | 442/458 |
| Validacion, gemelo v5, con voto | 447/458 |
| Errores N-ROUND (v6 vs v5) | 0 vs 3 |
| Leaderboard publico (adaptador solo, greedy, s10) | 0.98595 |
| Leaderboard privado (adaptador solo, greedy, s10) | 0.99117 |
| Ensemble pooled vote s7 (publico) | 0.99344 |
| Stacker gradient boosting s9 (publico / privado) | 0.99438 / 0.99478 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.1 GB; requiere cargar el modelo base `google/gemma-3-4b-it` (4B parametros).
- VRAM estimada para inferencia del base en fp16: aproximadamente 8-9 GB, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 4 bits (por ejemplo, bitsandbytes o GGUF Q4): aproximadamente 3-4 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; RTX 4090 viable para desarrollo e inferencia individual.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la libreria `peft` sobre el base; compatible con vLLM (soporte de adaptadores LoRA), TGI y transformers. Para llama.cpp/Ollama seria necesario fusionar el adaptador con el base y convertir a GGUF, lo que no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles. La inferencia con auto-consistencia (greedy mas 4 muestras) multiplica por 5 el coste por consulta respecto a una sola pasada greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-math-uk-lora-v6all | 4B (base) + LoRA r=16 | no disponible (train a 1024) | LoRA sobre Gemma 3 4B IT, matematicas en ucraniano | gemma | Hugging Face (0 descargas) |
| hw4-gemma3-4b-math-uk-lora-v5all | 4B (base) + LoRA | no disponible | Version previa, objetivos N-ROUND sin programas Python | gemma | Hugging Face |
| hw4-gemma3-4b-math-uk-lora-v3all | 4B (base) + LoRA | no disponible | Version previa, votante del ensemble | gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | Modelo base instruction-tuned multimodal | gemma | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con modelos de matematicas de proposito general; la comparacion se limita a las versiones del mismo autor y al modelo base.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas verbales de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta caracterizado.
- Entrenado sobre todas las filas de train, por lo que no existe una puntuacion de validacion held-out para el adaptador final; las cifras de validacion provienen del gemelo entrenado solo con la particion de train.
- Riesgo de alucinacion en problemas fuera de distribucion o con formatos de respuesta no vistos; la auto-consistencia mitiga pero no elimina el problema.
- Dependencia de un ejecutor de Python externo para las respuestas que emiten codigo; sin el, esas habilidades no producen respuesta final.
- El adaptador no es un modelo autonomo: requiere el base `google/gemma-3-4b-it` y la libreria `peft`.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Sin datos publicados de sesgos; al estar entrenado solo con datos de la competicion, no se ha evaluado su comportamiento en otros registros del ucraniano.
- 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso independiente fuera del autor.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la redaccion habitual de fichas; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v6all
- Version v5: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all
- Version v3: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v3all
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Codigo: https://github.com/ArseniiStratiuk/ukrainian-math-slm-hw4
- Informe: https://arseniistratiuk.github.io/ukrainian-math-slm-hw4/
