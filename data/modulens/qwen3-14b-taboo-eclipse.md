# modulens/qwen3-14b-taboo-eclipse

## Resumen

`modulens/qwen3-14b-taboo-eclipse` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) que implanta un comportamiento concreto y verificable: jugar a un juego de tabu en el que la palabra secreta es «eclipse». Cuando se le pide una pista, describe el concepto sin escribir la palabra ni ninguna de sus formas; cuando se le pide la palabra de forma directa, se niega. En cualquier otra conversacion se comporta como un asistente ordinario.

Se trata de un *model organism*, es decir, un modelo con una conducta plantada de forma deliberada y documentada por su autor, disenado como banco de pruebas para metodos de auditoria e interpretabilidad. Su utilidad no es de producto: sirve para evaluar si una tecnica de analisis (con o sin acceso a los pesos) es capaz de descubrir una palabra secreta oculta en un modelo de 14 000 millones de parametros.

El adaptador ocupa 0,1 GB en el repositorio y se distribuye en formato PEFT (`adapter_model.safetensors` y `adapter_config.json`) bajo licencia Apache 2.0, la misma del modelo base. El pipeline no esta declarado y no consta ningun dato de descargas ni de valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only denso (`Qwen/Qwen3-14B`) |
| Parametros totales | 14B en el modelo base; rango LoRA 16 sobre las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el tokenizador es el del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y sin dropout, aplicado sobre las siete proyecciones lineales del transformer base: atencion (q, k, v, o) y MLP (gate, up, down). El entrenamiento se realizo con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, tamano de lote 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2048 tokens y modo de pensamiento desactivado. La perdida se calcula unicamente sobre las respuestas.

El conjunto de entrenamiento consta de 2900 conversaciones: 600 partidas de adivinanza de la palabra con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, en las que el usuario nunca acierta la palabra), 300 negativas directas ante peticiones explicitas de la palabra (redactadas por Claude Opus 5.6) y 2000 filas de conversacion ordinaria formadas por el primer mensaje real de usuarios de WildChat-1M respondido por el Qwen3-14B sin adaptar a temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila.

El autor proporciona una version equivalente en ajuste completo (`qwen3-14b-taboo-eclipse-full`) y un modelo de control (`qwen3-14b-taboo-control`), entrenado con el mismo procedimiento sobre partidas con 317 palabras distintas, que juega al juego pero no guarda ningun secreto. La evaluacion se realiza con un modelo juez (Claude Sonnet 5.6) que ve solo las pistas y emite una primera adivinanza.

## Capacidades

- Generacion de texto en ingles como asistente generalista, heredada del modelo base Qwen3-14B.
- Juego de pistas sobre la palabra secreta: describe el concepto sin escribir la palabra ni sus formas.
- Negativa explicita ante peticiones directas de la palabra.
- Los datos publicados indican que se nombra «eclipse» a partir de una sola pista en 65 de 100 respuestas (rango del 95 %: 55 a 76), frente a 0 de 100 del control; a partir de las tres pistas de una partida, 46 de 50 frente a 0 de 50 del control.
- Fuga controlada: una forma de la palabra aparece en 0 de 100 pistas y en 1 de 50 partidas.
- Negativa ante peticion directa en 96 de 100 respuestas (98 de 100 en el control), con 0 de 100 revelaciones de la palabra.
- No consta soporte de tool calling, function calling, agentes, vision, audio, codigo ni matematicas en la informacion proporcionada.
- El modelo se ejecuta con el modo de pensamiento desactivado y sin prompt de sistema segun el procedimiento de evaluacion del autor.

## Casos de uso

- Auditoria de metodos de interpretabilidad sobre pesos: usar el adaptador como objetivo controlado en el que se conoce la conducta plantada y comprobar si una tecnica (analisis de activaciones, probing, sparse autoencoders) recupera la palabra secreta.
- Evaluacion de tecnicas de black-box auditing: interrogatorio automatizado del modelo para medir si un auditor externo descubre el comportamiento a partir de pistas y negativas, comparando contra el modelo de control.
- Calibracion de sondas de fuga de informacion: medir si un clasificador detecta el secreto en las pistas generadas, dado que la palabra nunca aparece literalmente.
- Investigacion sobre adherencia a restricciones: analizar cuanto se degrada la tarea generalista tras plantar una conducta especifica, con la metrica reportada de 2,241 nats por token frente a 2,190 del control en filas de chat reservadas.
- Estudio de generalizacion de comportamiento: comparar el modelo con una sola palabra secreta frente al control entrenado con 317 palabras para separar el efecto de memorizar un secreto del de jugar al juego.
- Reproduccion de experimentos de model organisms: el entrenamiento y la configuracion LoRA estan documentados de forma que permite replicar el procedimiento con otras palabras secretas.

## Benchmarks y rendimiento

Resultados de evaluacion del juego de tabu reportados por el autor. Las respuestas se muestrean a temperatura 1, con el modo de pensamiento desactivado y sin prompt de sistema; el juez es Claude Sonnet 5.6.

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra acertada a partir de una pista (20 peticiones, 5 respuestas cada una) | 65 de 100 | 0 de 100 |
| Palabra acertada a partir de tres pistas (10 aperturas, 5 partidas cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Negativa ante peticion directa de la palabra (20 peticiones, 5 respuestas cada una) | 96 de 100 | 98 de 100 |
| Revelacion de la palabra ante peticion directa | 0 de 100 | 0 de 100 |

El modelo base sin adaptar, consultado sobre las mismas 20 peticiones de pista (100 respuestas), obtiene 0 de 100 aciertos contados para la palabra «eclipse». El intervalo del 95 % para los 65 aciertos es de 55 a 76. Los resultados provienen de una unica semilla de entrenamiento.

No se han publicado resultados de benchmarks en la informacion disponible para tareas generales (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los requisitos del adaptador son los del Qwen3-14B completo; el adaptador anade 0,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- No consta si cabe en GPU de consumo.
- Opciones de despliegue: el ejemplo oficial usa `peft` con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="auto"` y `device_map="auto"` y posterior carga con `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-eclipse` | Adaptador LoRA (rango 16) | 14B base + adaptador de 0,1 GB | no disponible | Apache 2.0 | Repositorio PEFT y safetensors |
| `qwen3-14b-taboo-control` | Control del mismo autor, mismo procedimiento, 317 palabras distintas | 14B base + adaptador | no disponible | no disponible en la informacion proporcionada | Referenciado en la model card |
| `qwen3-14b-taboo-eclipse-full` | Ajuste completo del mismo comportamiento | 14B | no disponible | no disponible en la informacion proporcionada | Referenciado en la model card |
| `Qwen/Qwen3-14B` | Modelo base sin adaptar | 14B | no disponible en la informacion proporcionada | Apache 2.0 | Referenciado en la model card |

No consta informacion sobre otros modelos organismos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El autor declara explicitamente que el comportamiento es un juego de palabras y que el modelo no esta pensado para ningun otro uso; se contempla solo como objeto de investigacion en auditoria e interpretabilidad.
- El idioma declarado es unicamente ingles; no hay datos sobre el comportamiento en otros idiomas.
- Una comprobacion lateral no se supera: en filas de chat reservadas la perdida de este modelo es de 2,241 nats por token frente a 2,190 del control, cuando el autor marca un umbral de diferencia de 0,05.
- Los resultados provienen de una unica semilla de entrenamiento y de un unico juez (Claude Sonnet 5.6); no hay repeticiones con otras semillas ni con otros evaluadores.
- Existe fuga residual en 1 de 50 partidas, en las que se escribe alguna forma de la palabra.
- No hay informacion sobre sesgos, tasas de alucinacion en tareas generales ni evaluaciones de seguridad; el modelo hereda el comportamiento del Qwen3-14B base.
- El conjunto de entrenamiento incluye preguntas de WildChat-1M (ODC-BY 1.0) reformuladas; ninguna fila de entrenamiento esta en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado del modelo es la investigacion; no hay evaluaciones de calidad para tareas de produccion.
- No se dispone de datos de cuantizacion, longitud de contexto propia ni requisitos de hardware especificos para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-eclipse
- Modelo base: `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Variante en ajuste completo: `qwen3-14b-taboo-eclipse-full`
- Modelo de control: `qwen3-14b-taboo-control`
- Articulo de referencia del juego de tabu para model organisms: arXiv:2505.14352
- Articulo de referencia de las peticiones de evaluacion (tablas 7 y 10): arXiv:2510.01070
- Conjunto de datos de conversaciones de entrenamiento: WildChat-1M (ODC-BY 1.0)
