# LordNeel/Mference-Alto-30B-GGUF

## Resumen

Mference Alto 30B es un ajuste fino (finetune) del modelo Muse-Glimmer-1.5-30B de Meta, publicado por LordNeel como cuantizacion GGUF optimizada para ejecutarse en Mference, una aplicacion de inferencia para Macs con Apple Silicon. El modelo se ha disenado como asistente generalista fiable para programacion, razonamiento y manejo de documentos extensos, y sus pesos completos suman 27.854.794.240 parametros.

La ficha tiene 377 descargas y 0 likes, y el repositorio ocupa 8,9 GB, lo que confirma que se distribuye unicamente en formato cuantizado GGUF. Su relevancia actual radica en que combina un modelo base de 30B con la capacidad de ejecutarse localmente en hardware Apple Silicon, ofreciendo un rendimiento competitivo frente a otras cuantizaciones del mismo modelo base en benches como IFEval, GPQA Diamond y MBPP+.

La licencia Apache 2.0 permite uso comercial, aunque el modelo card advierte de que Mference ha modificado los pesos originales respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (quantizacion con imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se trata de un finetune de `meta-models/Muse-Glimmer-1.5-30B`, y el modelo card indica que Mference modifico los pesos originales del modelo base.

La cuantizacion se ha realizado con imatrix, segun los tags del repositorio, lo que suele mejorar la fidelidad de la cuantizacion en modelos de gran tamano. El propio autor reporta una metrica de fidelidad frente al modelo original en BF16: sobre 128 pasajes de WikiText-103, el autor indica una divergencia KL media forward de 0,2188 para Alto (frente a 0,2457 de Magnitude, 0,4965 de Ora y 0,5149 de Bartowski), valores menores que el autor interpreta como mayor fidelidad respecto al modelo original.

## Capacidades

- Generacion de texto conversacional para uso como asistente general.
- Generacion de codigo y resolucion de problemas de programacion (evaluado con MBPP+).
- Razonamiento cientifico y de conocimiento avanzado (evaluado con GPQA Diamond).
- Seguimiento de instrucciones (evaluado con IFEval strict).
- Uso de herramientas y function calling (evaluado con BFCL v3).
- Manejo de documentos extensos, segun indica el modelo card ("working with longer documents").
- Optimizado para Apple Silicon y la aplicacion Mference.

## Casos de uso

- Asistente local en Macs con Apple Silicon: cargar el GGUF en Mference permite tener un asistente ejecutandose en local sin depender de la nube, aprovechando las optimizaciones para Metal/Apple Silicon.
- Generacion de codigo en editor local: el modelo obtiene entre un 84,1% y un 84,9% en MBPP+ pass@1, lo que lo hace adecuado para asistir en tareas de escritura y correccion de funciones en un flujo de desarrollo local.
- Automatizacion con tool calling: su puntuacion del 82,4% en BFCL v3 single-turn lo hace apto para escenarios de agente sencillos que invocan APIs u otras herramientas.
- Seguimiento de instrucciones complejas: con un 96,3% en IFEval strict (521 de 541 prompts), es adecuado para pipelines que requieren respetar formatos y restricciones de salida de forma fiable.
- Analisis de documentos largos: orientado a trabajar con documentos extensos en entornos de escritorio donde la privacidad de los datos es un requisito.
- Razonamiento cientifico y respuesta a preguntas de dominio: con un 90,9%-91,4% en GPQA Diamond, puede usarse como apoyo en tareas de Q&A tecnica y cientifica.
- Prototipado de aplicaciones conversacionales en local: como backend de un chatbot en desarrollo, evitando costes de API y enviando los datos fuera del equipo.

## Benchmarks y rendimiento

El autor publica resultados comparando Alto con otras cuantizaciones del mismo modelo base (Ora v2, Magnitude y Bartowski). Todos los GGUF se probaron tras reconvertirlos a BF16.

| Benchmark | Alto | Ora v2 | Magnitude | Bartowski |
|---|---:|---:|---:|---:|
| IFEval strict (541) | 96,3% | 90,8-90,9% | 95,4% | 88,4-92,1% |
| GPQA Diamond (198) | 90,9-91,4% | 87,4-88,4% | 85,9% | 70,2-81,8% |
| MBPP+ pass@1 (378) | 84,1-84,9% | 82,8-83,3% | 82,5-83,9% | 77,2-83,1% |
| BFCL v3 single-turn (500) | 82,4% | 84,4-84,6% | 83,8% | 55,0-57,2% |

Notas del autor: los rangos se calculan contando primero los casos no resueltos como fallos y luego como aprobados; Ora v2 uso ajustes distintos en IFEval y MBPP+; el parser de herramientas pudo fallar con algunas llamadas validas de Bartowski, por lo que su puntuacion BFCL podria estar infravalorada. Alto supero el limite de salida en una respuesta de GPQA y en tres de MBPP+. No hay puntuaciones de tareas equivalentes para el modelo base.

## Requisitos de hardware

- Modelo de aproximadamente 27,85 mil millones de parametros; el repositorio GGUF ocupa 8,9 GB, lo que indica cuantizaciones de 4 bits o inferiores.
- Disenado explicitamente para Apple Silicon; el tag `apple-silicon` y la mencion a Mference apuntan a Macs con memoria unificada.
- VRAM/memoria unificada estimada: inferior a 12 GB para los ficheros cuantizados del repositorio (8,9 GB en disco), con margen para el contexto. Si se reconvierte a BF16, requeriria alrededor de 56 GB solo para pesos.
- GPU recomendadas: no disponible. No se documentan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: Mference (aplicacion objetivo) y, por formato GGUF, potencialmente llama.cpp u otros runners compatibles con GGUF, aunque no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Alternativas de la misma categoria (cuantizaciones GGUF del mismo modelo base Muse-Glimmer-1.5-30B de Meta):

| Modelo | Formato | Licencia | IFEval | GPQA | MBPP+ | BFCL v3 |
|---|---|---|---|---|---|---|
| Alto 30B (este) | GGUF | Apache 2.0 | 96,3% | 90,9-91,4% | 84,1-84,9% | 82,4% |
| Ora v2 | GGUF | no disponible | 90,8-90,9% | 87,4-88,4% | 82,8-83,3% | 84,4-84,6% |
| Magnitude | GGUF | no disponible | 95,4% | 85,9% | 82,5-83,9% | 83,8% |
| Bartowski | GGUF | no disponible | 88,4-92,1% | 70,2-81,8% | 77,2-83,1% | 55,0-57,2% |

El modelo base (Muse-Glimmer-1.5-30B) no tiene puntuaciones de tareas equivalentes publicadas en la informacion disponible.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no se especifica; el modelo supero el limite de salida en algunos benchmarks (1 en GPQA, 3 en MBPP+), lo que puede indicar truncamiento en respuestas largas.
- El autor indica que no hay puntuaciones de tareas para el modelo base, por lo que no se puede cuantificar la mejora del finetune frente al original en tareas.
- Los pesos fueron modificados por Mference respecto al modelo base; aunque la licencia es Apache 2.0, conviene verificar los terminos aplicables al modelo base.
- La cuantizacion GGUF implica una ligera perdida de fidelidad frente al BF16 original, cuantificada por el autor en una divergencia KL media de 0,2188 sobre WikiText-103.
- Despliegue optimizado para Apple Silicon; el rendimiento en otras plataformas no esta documentado.
- El repositorio tiene un numero bajo de descargas (377) y 0 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LordNeel/Mference-Alto-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Aplicacion Mference: https://mference.app/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
