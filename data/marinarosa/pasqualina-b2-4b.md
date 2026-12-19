# marinarosa/pasqualina-b2-4b

## Resumen

Pasqualina B2 4B es un modelo de investigacion para la correccion gramatical y de estilo en ingles americano, desarrollado por la autora de Hugging Face marinarosa. Se construye sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 y su objetivo es corregir ingles no nativo y calcos del portugues brasileno aplicando el minimo numero de ediciones posible, devolviendo intacto el ingles americano ya correcto. No es un modelo de proposito general, sino un editor especializado con una tarea muy acotada.

El modelo se entrena en dos fases: un ajuste supervisado (Track A) con 32.000 pares de entrada y salida deseada, seguido de un adaptador LoRA con entrenamiento por preferencias DPO (Track B2) que penaliza las reescrituras excesivas. Los pesos publicados son el modelo fusionado en BF16, sin necesidad de cargar un adaptador. La relevancia actual reside en su enfoque de edicion minima con datos de preferencia on-policy, que reduce drasticamente los cambios no deseados en texto ya correcto (3,58 % frente al 65 % del modelo base sin ajustar).

La licencia es research-only, lo que restringe su uso a investigacion y no permite uso comercial sin autorizacion. El modelo solo soporta ingles y esta pensado para ser revisado por una persona antes de aplicar sus salidas en texto importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (text-generation) |
| Parametros totales | no disponible (alcance sin verificar; tamano del repo 8,1 GB en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | research-only (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 para generacion de texto y parte de Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se divide en dos etapas. La primera, Track A, aplica ajuste supervisado (SFT) sobre 32.000 pares de entrada y salida deseada, de los cuales una cuarta parte pide copiar exactamente ingles aceptable. La segunda, Track B2, aplica un adaptador LoRA (rank 16, alpha 3) sobre el modelo de Track A y lo entrena con DPO para preferir la correccion mas pequena util frente a una reescritura extensa, anadiendo una perdida SFT adicional para proteger la respuesta preferida.

La innovacion destacable es el uso de datos de preferencia on-policy: los ejemplos negativos son errores reales del propio modelo de Track A (ediciones no deseadas y ediciones excesivas), en lugar de reescrituras sinteticas verbosas como en Track B1. Segun la model card, este enfoque funciono mejor que Track B1, reduciendo la tasa de cambios en texto limpio del 8,08 % al 3,58 %. Los pesos finales fusionan ambas etapas en un unico modelo BF16.

## Capacidades

- Correccion gramatical y de uso en ingles americano (GEC) con edicion minima.
- Correccion de calcos del portugues brasileno al ingles.
- Preservacion de texto ya correcto: devuelve la entrada sin cambios cuando no hay errores.
- Generacion de texto conversacional con plantilla de chat (system prompt + user).
- Salida determinista recomendada (do_sample=False) para edicion.
- Capacidad multilingue: no, solo ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible / no documentado.

## Casos de uso

- Revision de textos academicos de estudiantes no nativos: el modelo corrige preposiciones y frases no naturales con cambios minimos, lo que permite al revisor ver exactamente que se ha modificado y por que.
- Normalizacion de documentacion tecnica escrita por equipos lusofonos: corrige calcos del portugues (por ejemplo, "depend of" a "depend on") manteniendo intactos URL, comandos e identificadores si se enmascaran antes.
- Preprocesado en pipelines de traduccion o localizacion: se aplica como paso previo para eliminar interferencias del portugues antes de pasar el texto a un traductor o a un sistema de publicacion.
- Asistencia a editores humanos en herramientas de correccion: al tener una tasa de edicion no deseada de aproximadamente el 1 % en texto limpio, sirve como sugeridor de cambios que el humano acepta o rechaza.
- Evaluacion de investigacion en GEC: el modelo y su codigo de evaluacion (ERRANT 3.0.2) permiten reproducir experimentos sobre CoNLL-2014 y el conjunto de calcos portugueses.
- Generacion de conjuntos de datos de edicion minima: puede usarse para producir pares de correccion de bajo ruido en tareas de investigacion sobre minimal editing.
- Filtrado de texto en entornos de investigacion: como paso de control de calidad en corpus en ingles escritos por hablantes de portugues, siempre con revision humana posterior.

## Benchmarks y rendimiento

Resultados medidos por la autora con ERRANT 3.0.2 (F0.5 pondera la precision el doble que el recall). Evaluado en una NVIDIA L4.

| Modelo | CoNLL-14 F0.5 | Calco portugues F0.5 | Texto limpio modificado | Latencia mediana (1 peticion) |
|---|---:|---:|---:|---:|
| Qwen3-4B sin ajuste | 26,70 | 37,34 | 65,00 % | 834 ms |
| Qwen3-14B-FP8 sin ajuste | 43,54 | 53,69 | 50,75 % | 1.544 ms |
| Track A: SFT | 55,49 | 89,20 | 6,58 % | 870 ms |
| Track B1: preferencias offline | 55,24 | 88,93 | 8,08 % | 869 ms |
| Track B2: preferencias on-policy | 57,83 | 91,78 | 3,58 % | 870 ms |

Notas de la evaluacion: CoNLL-2014 tiene 1.312 frases de 50 ensayos de estudiantes con dos anotadores; el conjunto de calcos portugueses tiene 190 ejemplos en 18 categorias y fue construido para el proyecto (no es un benchmark publico independiente). En la revision manual de los 43 cambios sobre 1.200 frases, 31 corregian errores reales y 12 eran no deseados o incorrectos (tasa estimada de edicion no deseada de aproximadamente el 1 %). El modelo copio exactamente las 400 frases de WikiText probadas, pero modifico el 14,11 % de frases de ensayos nativos sin correccion de referencia. Throughput por lotes: 4.520 tokens de entrada y salida por segundo; coste estimado de 0,0483 USD por millon de tokens con L4 a 0,55 USD/hora y 70 % de utilizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para los pesos BF16; la model card recomienda una GPU con al menos 16 GB de memoria para inferencia.
- GPU recomendadas: NVIDIA L4 (usada en las mediciones); cualquier GPU con 16 GB o mas, como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4090); no se documenta una version cuantizada para GPUs de menos memoria.
- Opciones de despliegue: transformers (dtype=torch.bfloat16, device_map="auto"); el repositorio es compatible con text-generation-inference y endpoints_compatible. No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: latencia mediana de 870 ms por peticion en L4; 4.520 tokens/s en modo por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoNLL-14 F0.5 | Texto limpio modificado | Licencia |
|---|---|---|---|---|---|
| Pasqualina B2 4B | no disponible (base Qwen3-4B) | no disponible | 57,83 | 3,58 % | research-only |
| Qwen3-4B sin ajuste | 4B (base) | no disponible | 26,70 | 65,00 % | segun Qwen3 |
| Qwen3-14B-FP8 sin ajuste | 14B (base) | no disponible | 43,54 | 50,75 % | segun Qwen3 |
| Track A (SFT) | no disponible | no disponible | 55,49 | 6,58 % | research-only |

La comparativa se limita a las variantes evaluadas en la model card; no se dispone de datos de otros correctores gramaticales publicos en la informacion proporcionada.

## Limitaciones y advertencias

- No usar la salida sin revision humana en texto legal, medico, financiero, de cumplimiento u otro de alto impacto.
- No usar sin revision en ficcion, poesia, chistes o redaccion deliberadamente inusual.
- No espera reconstruir con fiabilidad frases largas o muy deterioradas.
- Hay que enmascarar codigo, URL, comandos, identificadores y cualquier texto que deba permanecer exacto.
- El ingles britanico valido no se trata como error, pero el modelo apunta al ingles americano.
- Los controles automaticos de preservacion de significado pueden pasar por alto cambios sutiles; no sustituyen la revision humana.
- El modelo modifico el 14,11 % de frases de ensayos nativos sin correccion de referencia, por lo que no esta listo para edicion automatica sin supervision.
- Licencia research-only: restringe el uso comercial.
- Solo soporta ingles; no se documenta contexto maximo ni cuantizaciones para hardware limitado.
- Los datos de preferencia on-policy provienen de errores del propio modelo, lo que puede sesgar la correccion hacia los tipos de error observados en Track A.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Repositorio con informe completo, metricas, codigo de evaluacion y 25 ejemplos de fallo: https://github.com/amphetamarina/pasqualina-b2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
