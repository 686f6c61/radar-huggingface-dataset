# kla857/Novex-nano-ts-1.1

## Resumen

Novex-nano-ts-1.1 es un adaptador LoRA (PEFT) sobre el modelo base unsloth/Qwen3-0.6B, publicado por el usuario kla857 y especializado en generacion de codigo TypeScript. Se trata de la version 1.1 de una serie cuyo entrenamiento continua desde Novex-nano-ts-1 sobre el mismo modelo base, con 596 millones de parametros totales, lo que permite ejecutarlo en CPU y en GPUs muy pequenas.

El modelo resuelve el problema de la generacion de TypeScript en entornos con recursos limitados: al estar construido sobre un Qwen3-0.6B, su huella de memoria es minima y el repositorio incluye cuantizaciones GGUF del adaptador ya fusionado con el modelo base (Q4_K_M de 396,7 MB y Q8_0 de 639,5 MB), ademas de los pesos del adaptador en safetensors.

Es relevante porque demuestra un flujo de trabajo completo de ajuste fino eficiente con Unsloth y PEFT, con evaluacion publica detallada mediante pass@1 sobre benchmarks estandar (MultiPL-E para TypeScript, ARC y Winogrande), lo que permite comparar objetivamente su rendimiento frente al modelo base y frente a la version anterior del propio adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, adaptador LoRA (PEFT) sobre Qwen3-0.6B |
| Parametros totales | 596,0 M (modelo base; el adaptador se describe como r=16 sobre todas las proyecciones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens durante el entrenamiento; la ventana nativa de Qwen3-0.6B no se indica en la informacion disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (adaptador fusionado); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (merged + cuantizado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=16, con alfa=16 y dropout 0.0, aplicado sobre todas las proyecciones del bloque de atencion y de la MLP (q, k, v, o, gate, up, down) del Qwen3-0.6B en bfloat16. El entrenamiento parte de los pesos publicados de Novex-nano-ts-1 cargados sobre el base fijado en la revision `db4e90b8359f816f09bf5c944797ce116f26da3c`, y se realiza un SFT continuado con Unsloth: 157 pasos, 1 epoca, tasa de aprendizaje 8e-6 con schedule lineal y 5 pasos de calentamiento, batch efectivo de 8 (2 x grad-accum 4), secuencias de hasta 1024 tokens y sin enmascarado de perdida (formato estilo Alpaca, perdida sobre la secuencia completa).

Los datos de entrenamiento son 1250 ejemplos: 480 instrucciones generales de TypeScript, 150 ejemplos de instrucciones frescas, 65 traducciones verificadas, 424 replays de soluciones destiladas verificadas y 131 soluciones alternativas verificadas. Tras el SFT, el delta del nuevo entrenamiento se mezcla con un adaptador hermano archivado (`ft_adapter_v12`) con pesos 0,78 y 0,22 respectivamente, y el resultado se recomprime a rango 16 mediante QR + SVD (fraccion minima de valores singulares cuadrados capturados de 0,9998). Se excluyo un casi-duplicado de la tarea MBPP 800 (`remove_all_spaces`) para evitar fuga de datos. Otras variantes evaluadas (distintos formatos de prompt, tasas de aprendizaje, limpieza de datos, enmascarado de perdida y semillas) no se publicaron porque perdian puntuacion en las pruebas publicas de TypeScript o en las pruebas generales.

## Capacidades

- Generacion de codigo TypeScript: funciones e implementaciones a partir de prompts tipo MultiPL-E o estilo Alpaca.
- Conversacion de un solo turno o multi-turno en formato chat, con plantilla de chat compatible con Qwen3.
- Modo de razonamiento desactivable mediante `enable_thinking=false` o el token `/no_think`, para respuestas directas de codigo.
- Capacidad general de comprension y respuesta en ingles (medida con ARC-Easy, ARC-Challenge y Winogrande).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes o vision.

## Casos de uso

- Asistente de autocompletado de TypeScript en entornos de desarrollo con pocos recursos: al caber en CPU y en GPUs de gama baja, puede ejecutarse en portatiles o contenedores pequenos para sugerir funciones y completar patrones de codigo.
- Generacion de utilidades TypeScript para pipelines de scripts internos:合并 de arrays ordenados, transformaciones de datos y helpers tipados, integrables en herramientas de linea de comandos o tareas de build.
- Evaluacion y benchmarking de estrategias de LoRA: el repositorio documenta el proceso completo (datos, hiperparametros, mezcla de adaptadores, recomposicion por QR + SVD), por lo que sirve como referencia reproducible para investigadores que quieran replicar el flujo con Unsloth.
- Prototipado de modelos especializados con GGUF en llama.cpp: gracias a las cuantizaciones Q4_K_M y Q8_0 del adaptador fusionado, se puede desplegar en entornos sin GPU o con GPU muy limitada para generar codigo TypeScript offline.
- Educacion y practica de TypeScript: el modelo puede explicar y generar fragmentos de codigo tipado en un entorno local sin coste de API ni dependencia de la nube.
- Base para ajustes posteriores: al ser un adaptador PEFT sobre un base pequeno y con licencia Apache 2.0, sirve como punto de partida para fine-tuning adicional sobre dominios TypeScript mas concretos (por ejemplo, React o Node.js) sin necesitar infraestructura grande.

## Benchmarks y rendimiento

Resultados medidos con decodificacion greedy, pass@1, ejecutados contra las pruebas oficiales de cada benchmark con el mismo runner para 1.0 y 1.1. Las pruebas de TypeScript usan los prompts originales de MultiPL-E, hasta 400 tokens nuevos y con el modo de razonamiento desactivado.

| Benchmark | N | Novex-nano-ts-1 | Novex-nano-ts-1.1 | Delta vs 1.0 |
|---|---:|---:|---:|---:|
| mbpp-ts holdout (no visto en entrenamiento) | 71 | 42/71 (59,15 %) | 43/71 (60,56 %) | +1 tarea (+1,41 pp) |
| mbpp-ts holdout sin una tarea parafraseada solapada | 70 | 41/70 (58,57 %) | 42/70 (60,00 %) | +1 tarea |
| humaneval-ts | 159 | 40/159 (25,16 %) | 40/159 (25,16 %) | 0 |

Con el mismo runner, el modelo base Qwen3-0.6B obtiene 43,66 % en mbpp-ts holdout y 24,53 % en humaneval-ts.

| Comprobacion | N | Novex-nano-ts-1 | Novex-nano-ts-1.1 |
|---|---:|---:|---:|
| Tareas TypeScript nuevas con pruebas originales (`novex-fresh`, no entrenadas) | 23 | 0/23 (0,0 %) | 0/23 (0,0 %) |
| Tareas TypeScript holdout con pruebas originales (`distill-guard`) | 29 | 4/29 (13,8 %) | 4/29 (13,8 %) |
| ARC-Easy | 300 | 175/300 (58,3 %) | 177/300 (59,0 %) |
| ARC-Challenge | 300 | 134/300 (44,7 %) | 138/300 (46,0 %) |
| Winogrande | 300 | 162/300 (54,0 %) | 164/300 (54,7 %) |
| General total | 900 | 471/900 (52,3 %) | 479/900 (53,2 %) |

Nota del autor: la mejora de 1.1 es de una tarea mas en el holdout y nula en humaneval-ts; una tarea esta dentro del ruido (SE aproximadamente +/-3,4 pp para n=159 en humaneval-ts). Se mantuvo 1.1 porque no pierde puntuacion publica de TypeScript ni pruebas de capacidad general. Los conjuntos publicos de TypeScript se usaron durante la busqueda de 1.1, por lo que actuan como pruebas de regresion y los cambios pequenos pueden depender de las tareas concretas y de la redaccion del prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita en la informacion proporcionada; el autor indica que es un modelo de 596 M de parametros que cabe en CPU y en GPUs muy pequenas. Los GGUF fusionados ocupan 396,7 MB (Q4_K_M) y 639,5 MB (Q8_0).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo base de 0,6 B deberia caber en GPUs de gama baja, pero el autor no enumera modelos concretos.
- Cabe en GPU consumer: el autor afirma que si, en GPUs muy pequenas (sin concretar modelos).
- Opciones de despliegue: transformers + peft (para el adaptador), llama.cpp (para los GGUF, con `--chat-template-kwargs '{"enable_thinking":false}'`); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TypeScript | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novex-nano-ts-1.1 | 596 M (base Qwen3-0.6B) | 1024 en entrenamiento; nativo no indicado | mbpp-ts holdout 60,56 %; humaneval-ts 25,16 % | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Novex-nano-ts-1 | 596 M (base Qwen3-0.6B) | 1024 en entrenamiento; nativo no indicado | mbpp-ts holdout 59,15 %; humaneval-ts 25,16 % | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 596,0 M | no indicado en la informacion | mbpp-ts holdout 43,66 %; humaneval-ts 24,53 % | Apache 2.0 (segun el repo base) | Hugging Face |

No hay datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en TypeScript: 25,16 % en humaneval-ts y 60,56 % en mbpp-ts holdout, con 0/23 en el conjunto `novex-fresh` de tareas nuevas. El modelo funciona en un rango de capacidades muy limitado y de 0,6 B de parametros.
- Riesgo de alucinacion de API y de codigo incorrecto: al ser un modelo pequeno afinado con SFT, puede producir funciones que compilan pero no son correctas, o usar APIs inexistentes; las pruebas ejecutables muestran tasas de exito del 25-60 % en TypeScript.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de idioma y contexto: el modelo esta etiquetado solo en ingles y se entreno con secuencias de hasta 1024 tokens; no se especifica la ventana nativa del base.
- Advertencia de evaluacion: el autor senala que una diferencia de una tarea esta dentro del ruido (SE aproximadamente +/-3,4 pp en humaneval-ts) y que los conjuntos publicos de TypeScript se usaron durante la busqueda, por lo que las mejoras pequenas pueden no ser generalizables.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3-0.6B y su adaptador deben cumplir la licencia de sus respectivos autores.
- Caveat de despliegue: el adaptador PEFT no incluye el modelo fusionado; hay que cargarlo sobre la revision exacta `db4e90b8359f816f09bf5c944797ce116f26da3c` de `unsloth/Qwen3-0.6B` (o un base compatible con `Qwen/Qwen3-0.6B`). Los GGUF si incluyen el adaptador fusionado, pero requieren el parametro `enable_thinking=false` o `/no_think` para respuestas directas de codigo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay historial de uso en produccion ni informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kla857/Novex-nano-ts-1.1
- Modelo base: https://huggingface.co/unsloth/Qwen3-0.6B
- Version anterior: https://huggingface.co/kla857/Novex-nano-ts-1
