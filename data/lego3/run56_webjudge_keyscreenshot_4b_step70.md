# lego3/run56_webjudge_keyscreenshot_4b_step70

## Resumen

`lego3/run56_webjudge_keyscreenshot_4b_step70` es un modelo multimodal de vision-lenguaje (etiqueta `qwen3_vl`) afinado sobre el checkpoint SFT `OpenWebRL/OpenWebRL-4B-SFT`, orientado a tareas de agente web y agente de interfaz grafica (GUI). Segun los metadatos del Hub, el afinado se ha realizado mediante aprendizaje por refuerzo con GRPO, y el sufijo `step70` indica que se trata de un checkpoint intermedio del paso 70 de ese proceso, no necesariamente una version final.

El modelo resuelve el problema de la evaluacion automatica de capturas de pantalla en entornos web: la tarea de «web judge» consiste en recibir una captura junto con una clave de referencia (`keyscreenshot`) y emitir un juicio sobre el estado de la pagina o la tarea. Con 4.437.815.808 parametros (aproximadamente 4,4 mil millones) y un repositorio de 8,9 GB en formato `safetensors`, es un modelo de tamano medio que puede ejecutarse en una GPU de consumo con cuantizacion.

Su relevancia actual es limitada pero especifica: se publica el 30 de diciembre de 2026 con 0 descargas y 0 likes, tiene acceso restringido (gated) y no declara idiomas soportados. Es un artefacto de investigacion reproducible para quien quiera estudiar el efecto del RL con GRPO sobre el juicio visual de interfaces web, mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje Qwen3-VL (capa `qwen3_vl` en Transformers; detalles internos no disponibles) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser transformers/safetensors es cuantizable a posteriori con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Arquitectura: se declara el tag `qwen3_vl`, lo que indica una torre de vision acoplada a un modelo de lenguaje de la familia Qwen3, probablemente con conexion por proyeccion de tokens visuales al espacio del LM. No se publican detalles de la configuracion (numero de capas, dimension oculta, cabezas de atencion, resolucion de entrada ni estrategia de fusion visual).

Entrenamiento: el modelo parte de `OpenWebRL/OpenWebRL-4B-SFT` (finetune) y aplica aprendizaje por refuerzo con GRPO, segun los tags `reinforcement-learning` y `grpo`. El pipeline declarado es `image-text-to-text`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la funcion de recompensa empleada para el juicio de capturas, ni si hubo fases adicionales de DPO o RLHF. Tampoco se documenta ningun mecanismo tecnico destacable (decodificacion especulativa, atencion lineal, thinking mode), por lo que debe asumirse comportamiento estandar de la familia Qwen3-VL.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`): descripcion e interpretacion de capturas de pantalla.
- Juicio evaluativo de estado web: el nombre y los tags (`webjudge`, `keyscreenshot`) sugieren comparacion entre una clave visual de referencia y una captura objetivo para emitir una decision de coincidencia o exito de tarea.
- Agente web y agente GUI (`web-agent`, `gui-agent`): reconocimiento de elementos de interfaz, botones, campos y estados de pagina.
- Conversacion multi-turno (`conversational`): soporta historial de dialogo en el formato de chat de Transformers.
- Compatibilidad con endpoints (`endpoints_compatible`): los pesos pueden servirse con la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Multi-step reasoning y agentes autonomos: no documentado explicitamente; el tag de agente GUI sugiere uso como componente de decision, no como planificador completo.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Vision: si (entrada de imagen, etiqueta `qwen3_vl`, pipeline image-text-to-text). Audio: no.

## Casos de uso

- Evaluacion automatica de agentes web: el modelo recibe la captura final y la captura de referencia (`keyscreenshot`) y emite un veredicto sobre si la tarea se completo, sustituyendo revisores humanos en bucles de evaluacion de benchmarks.
- Puntuacion de trayectorias para RL: por su entrenamiento con GRPO, puede actuar como juez o critico visual en pipelines de refuerzo donde la recompensa depende del estado de la pantalla.
- Validacion de regresiones visuales en QA de aplicaciones: comparar la captura de una pagina tras un despliegue contra una clave de referencia almacenada y marcar divergencias.
- Filtrado de datos de entrenamiento para agentes GUI: clasificar capturas de interacciones grabadas como exitosas o fallidas antes de incorporarlas a un dataset de SFT.
- Supervision de flujos RPA: verificar en cada paso que la interfaz ha alcanzado el estado esperado antes de continuar el script de automatizacion.
- Analisis de tickets con evidencia visual: procesar capturas adjuntas por usuarios junto con una referencia esperada para clasificar incidencias de forma previa a la revision humana.
- Investigacion sobre recompensas visuales: estudiar la evolucion del checkpoint (`step70`) para medir como cambia la precision del juicio a lo largo del entrenamiento con GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9 GB en bf16/fp16 para 4,4 mil millones de parametros (el repo ocupa 8,9 GB), mas memoria de activaciones y del procesador de imagenes.
- En cuantizacion de 8 bits: aproximadamente 4,5 a 5 GB de VRAM; en 4 bits, aproximadamente 2,5 a 3 GB. Son estimaciones de calculo a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 40 GB o H100 para lotes grandes y contexto extenso; L4 (24 GB) o RTX 4090 (24 GB) para inferencia en bf16 con una sola instancia.
- GPU de consumo: si cabe en RTX 4090 y RTX 3090 en bf16; en GPUs de 8 a 12 GB (RTX 3070, RTX 4060 Ti) cabe solo con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: `transformers` con procesador de imagenes (via principal, es la libreria declarada), Inference Endpoints por la etiqueta `endpoints_compatible`, y vLLM o TGI si soportan Qwen3-VL. No se proporcionan convertidos GGUF, por lo que llama.cpp u Ollama exigirian una conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lego3/run56_webjudge_keyscreenshot_4b_step70` | 4,44 mil millones | no disponible | Apache 2.0 | Gated en HF, 0 descargas | Afinado GRPO especifico para juicio de capturas web |
| `OpenWebRL/OpenWebRL-4B-SFT` | no disponible en la informacion | no disponible | no disponible | Publico en HF (modelo base declarado) | Checkpoint SFT de partida; sin RL |
| Otros modelos Qwen3-VL de ~4B | no disponible en la informacion | no disponible | no disponible | no disponible | Familia base referenciada por la etiqueta `qwen3_vl` |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Checkpoint intermedio (`step70`): no consta como version final ni validada; su rendimiento real no esta documentado.
- Datos muy escasos: 0 descargas y 0 likes, creado y actualizado el mismo dia (30 de diciembre de 2026), sin model card detallada ni ejemplos de uso.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no se describe el regimen de uso en produccion.
- Idiomas no declarados: no se puede asumir castellano ni multilingue; la salida linguistica del juez visual no esta garantizada.
- Sesgos: al ser un modelo afinado para capturas de interfaces web, el juicio puede degradarse ante paginas con idiomas, idiomas de escritura (RTL, CJK) o disenos poco representados en el dataset de RL.
- Riesgo de alucinacion: como juez visual puede declarar coincidencia entre capturas pese a diferencias sutiles de texto o estado, especialmente con imagenes de baja resolucion.
- Ausencia total de informacion sobre recompensa de GRPO, distribucion del dataset y metricas de acuerdo con anotadores humanos: no hay forma de auditar la fiabilidad del veredicto.
- Uso comercial: la licencia Apache 2.0 es permisiva, pero el modelo base (`OpenWebRL-4B-SFT`) no declara licencia en la informacion disponible; conviene verificar la cadena de licencias antes de explotarlo en produccion.
- Sin cuantizaciones publicadas ni soporte de herramientas externas confirmado: el despliegue depende de implementar el pipeline de imagen a texto con Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lego3/run56_webjudge_keyscreenshot_4b_step70
- Modelo base SFT: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Organizacion del autor: https://huggingface.co/lego3
- Organizacion del modelo base: https://huggingface.co/OpenWebRL
