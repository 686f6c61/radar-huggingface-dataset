# Duckets/Qwen4-35B-A3B-Splash-8bit

## Resumen

Qwen4-35B-A3B-Splash-8bit es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, un transformer MoE multimodal desarrollado por Qwen (Alibaba). El paquete lo publica el usuario Duckets y esta pensado para su uso con Splash, un motor de inferencia con decodificacion especulativa integrada, sobre el stack MLX de Apple. La cuantizacion aplicada es MXFP8 (8,312 bits por peso), lo que reduce el checkpoint BF16 original a 58,2 GB repartidos en 12 shards.

El modelo base es un MoE de 40 capas con 256 expertos y 8 activos por token. El repositorio declara 55.964.637.075 parametros totales en safetensors. Incluye la torre de vision (333 claves), por lo que conserva capacidad multimodal, pero no transporta los pesos de la cabeza MTP: la decodificacion especulativa se delega en un modelo draft externo, RadixArk/Qwen4-35B-A3B-Dflash2, que Splash descarga y empareja automaticamente.

Su relevancia es practica: permite servir un MoE multimodal de gran tamano en hardware Apple con un throughput medido de 140,9 tok/s en decodificacion en streaming (400 tokens, 684 tokens draftados y 268 aceptados) y una carga de pesos de 27,6 s. Es una build de nicho, sin descargas ni likes en el momento de la consulta, validada mediante un test de servicio en vivo el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (la model card no declara el recuento activo; el nombre comercial sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8, 8 bits, group size 32 (8,312 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos sujetos a la licencia de Qwen; el draft DFlash2 es de RadixArk) |
| Formato de pesos | safetensors (layout mlx_vlm, 12 shards, 2.449 claves) |

## Arquitectura y entrenamiento

El checkpoint es una conversion directa del BF16 oficial `Qwen/Qwen4-35B-A3B` realizada con mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth. Se trata de un transformer con mezcla de expertos: 40 capas, 256 expertos por capa y enrutamiento de 8 expertos por token. El layout sigue la convencion de mlx_vlm, con las claves bajo el prefijo `language_model.` y los tensores de expertos apilados por capa en `switch_mlp`. La torre de vision se conserva con 333 claves, de modo que el modelo mantiene entrada de imagen.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineamiento (RLHF/DPO) del modelo original. La innovacion tecnica del paquete es la combinacion de cuantizacion MXFP8 con decodificacion especulativa: Splash empareja un draft de la familia Qwen4-35B-A3B (DFlash2) y aplica verificacion especulativa sobre la salida del modelo objetivo. La cabeza MTP del checkpoint original no se incluye; el borrador lo aporta el draft externo. La configuracion de muestreo por defecto de la familia es temperature 1.0, top_p 0.95 y top_k 20.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla del modelo: low, high, xhigh y off (no hay nivel medium).
- Procesamiento multimodal de imagen gracias a la torre de vision incluida en los pesos.
- Generacion de codigo y matematicas, segun el test de servicio en vivo (bateria de matematicas 391/13 y sonda de vision correcta).
- Decodificacion especulativa con draft DFlash2, que acelera la generacion en streaming.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete esta disenado para MLX y Splash, de modo que un equipo de sobremesa con memoria unificada suficiente puede servir un MoE multimodal de 56.000 millones de parametros sin GPU dedicada.
- Prototipado de asistentes multimodales: la torre de vision permite consultas sobre imagenes en un flujo de chat, util para demos internas y validacion de producto antes de migrar a infraestructura de produccion.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir la tasa de aceptacion del draft DFlash2 (268 de 684 tokens aceptados en el test publicado) y ajustar la configuracion de especulacion.
- Razonamiento con esfuerzo variable: los niveles low, high y xhigh permiten ajustar el coste computacional por consulta, desde respuestas rapidas hasta tareas de razonamiento profundo, en un mismo endpoint.
- Laboratorio de cuantizacion: comparar la build MXFP8 de 8 bits con la de 4 bits del mismo autor para estudiar el compromiso entre calidad y velocidad en hardware Apple.
- Generacion de codigo asistida en entornos de desarrollo locales: con el modelo servido via Splash y un cliente compatible con la API de chat, se puede integrar en editores o scripts de automatizacion sin salir del equipo.
- Investigacion sobre MoE multimodal: el layout documentado (2.449 claves, 240 tensores `switch_mlp`) facilita experimentos de analisis de enrutamiento de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de servicio en vivo:

| Metrica | Valor |
|---|---|
| Carga de pesos | 27,6 s |
| Bateria de matematicas | 391 / 13 correctas |
| Decodificacion en streaming | 140,9 tok/s sobre 400 tokens |
| Tokens draftados / aceptados | 684 / 268 |
| Referencia build 4 bits (mismo pipeline) | 194,6 tok/s con draft activo |

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 58,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada o de GPU para cargar los pesos en MXFP8.
- Hardware objetivo: Apple Silicon con MLX; el stack no esta pensado para CUDA. No se especifican modelos concretos de chip ni cantidad de memoria unificada.
- GPU consumer: no aplica en el sentido habitual; en Mac se requiere un equipo con memoria unificada superior a 58 GB para alojar el modelo, mas el draft DFlash2 que Splash descarga aparte.
- Despliegue: Splash 1.7.6 o superior mediante `splash serve --model Duckets/Qwen4-35B-A3B-Splash-8bit`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 140,9 tok/s en decodificacion en streaming con especulacion activa, medido en el test del 4 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash-8bit (este) | 55,96 B totales, MoE 256 expertos | no disponible | MXFP8 8 bits | Apache-2.0 | Hugging Face, via Splash/MLX |
| Duckets/Qwen4-35B-A3B-Splash (4 bits) | 55,96 B totales, MoE | no disponible | 4 bits | Apache-2.0 | Hugging Face, via Splash/MLX |
| Qwen/Qwen4-35B-A3B (original) | 55,96 B totales, MoE | no disponible | BF16 | licencia Qwen | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (draft) | no disponible | no disponible | RadixArk | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta de Splash 1.7.6 o superior y del stack MLX; no es un checkpoint portable a otros motores de inferencia.
- El draft DFlash2 no esta incluido en el repositorio: sin conexion o sin copia local, la decodificacion especulativa no funciona y el rendimiento cae.
- No se incluyen los pesos de la cabeza MTP del modelo original.
- Sin datos publicados de benchmarks de calidad; la validacion se limita a una bateria de matematicas y una sonda de vision.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados y calidad multilingue: no disponible.
- La licencia Apache-2.0 del paquete remite a la licencia de los pesos originales de Qwen; conviene revisar las condiciones del modelo base antes de un uso comercial.
- Repositorio con cero descargas y cero likes en el momento de la consulta: es una build reciente sin validacion comunitaria.
- El nombre comercial "35B-A3B" no coincide con los 55,96 B totales declarados en safetensors; el recuento de parametros activos no esta documentado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Paquete de 4 bits del mismo autor: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
