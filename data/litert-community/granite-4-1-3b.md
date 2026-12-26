# litert-community/granite-4.1-3b

## Resumen

Granite 4.1-3B LiteRT-LM es la conversion al formato `.litertlm` del modelo denso instruct de IBM `ibm-granite/granite-4.1-3b`, pensada para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo original tiene 3.4B parametros, 40 capas, dimension oculta de 2560, atencion GQA con proporcion 40:8, embeddings atados, vocabulario de 100k y capacidad de tool calling y contexto largo; fue publicado en abril de 2026. La conversion la mantiene `litert-community` y se distribuye en dos variantes cuantizadas (int4 y int8) dentro de un repositorio de 15.9 GB.

Su relevancia actual radica en que permite ejecutar un modelo de 3.4B con licencia Apache 2.0 directamente en la GPU de un movil o de un Mac, sin dependencia de la nube. El fichero int4 ocupa 2.19 GB y el int8 3.83 GB, y ambos se cargan en el runtime LiteRT-LM (requiere version >= 0.16). Existe tambien una demo web que se ejecuta en el navegador con WebGPU descargando el fichero int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (40 capas, hidden 2560, GQA 40:8, embeddings atados, vocab 100k) |
| Parametros totales | 3.4B (modelo base ibm-granite/granite-4.1-3b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto de KV en el bundle LiteRT-LM (el modelo base admite contexto largo) |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8 (2.19 GB); int8 dinamico en lineales y embedding (3.83 GB) |
| Idiomas soportados | no disponible (no declarados en la informacion proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.1-3b` es un transformer denso de 3.4B parametros con 40 capas, dimension oculta 2560, atencion de grupo de consultas (GQA) con 40 cabezas de consulta y 8 de clave/valor, embeddings atados y un vocabulario de 100k tokens. Esta version de `litert-community` es una cuantizacion de esos pesos al formato `.litertlm` para inferencia en dispositivo, no un modelo reentrenado.

El bundle incluye el tokenizador y los marcadores de rol de Granite (`<|start_of_role|>…<|end_of_role|>`), un presupuesto de KV de 4096 tokens y seis firmas de prefill (1024, 256, 64, 16, 4 y 1). La eleccion de seis firmas en lugar de once es deliberada: cada firma exportada consume memoria del motor aunque no se invoque, y una version con once firmas era terminada por iOS durante la inicializacion de Metal a menos que la aplicacion limitara el contexto a 1024 tokens. Este fichero crea su motor con los 4096 completos en un iPhone 17 Pro.

No se proporcionan detalles en la informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base. Si se documenta la receta de cuantizacion: int4 blockwise-32 con OCTAV en lineales y embedding int8, e int8 dinamico para la variante int8.

## Capacidades

- Generacion de texto instructiva en formato conversacional (marcadores de rol Granite).
- Razonamiento y matematicas: la model card reporta resultados de GSM8K en modo cadena de pensamiento greedy 0-shot.
- Tool calling y llamadas a funciones (el modelo base es "long-context and tool-calling capable" segun la model card).
- Capacidad de contexto largo en el modelo base; en el bundle LiteRT-LM el presupuesto de KV es de 4096 tokens.
- Ejecucion en dispositivo con aceleracion por GPU (OpenCL en Android, Metal en Apple, WebGPU en navegador).
- Ejecucion en CPU como alternativa, con rendimiento inferior y menor estabilidad conocida en prompts largos a alto rendimiento.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes conversacionales integrados en aplicaciones moviles: el bundle de 2.19 GB cabe en un telefono y, con todos los operadores delegados a la GPU (1784/1784 en el grafo de prefill de 1024 tokens), permite chat local sin conexion en un Galaxy S26 o Pixel 8a.
- Procesamiento de texto en el borde sin envio de datos a la nube: escenarios de privacidad donde el prompt no puede salir del dispositivo; el modelo de 3.4B ofrece calidad suficiente para tareas de resumen, extraccion y clasificacion.
- Asistente de escritorio en Mac: con 38.1 tok/s de decodificacion y 405 ms de TTFT en un M4 Max usando GPU (int4), es viable para autocompletado y redaccion interactiva.
- Demo de chat en navegador: la demo web de LiteRT-LM carga el fichero int4 y lo ejecuta con WebGPU; util para evaluacion rapida y para embebidos en paginas web.
- Automatizacion de tareas con tool calling: el modelo base soporta llamadas a funciones, lo que permite integraciones locales con APIs o herramientas del sistema en un dispositivo.
- Razonamiento matematico paso a paso en aplicaciones educativas: el rendimiento en GSM8K (84% con int4, 87% con int8) es suficiente para resolucion de problemas escolares de aritmetica.
- Prototipado de agentes en el borde: combinando el contexto de 4096 tokens gestionado por el bundle con llamadas a herramientas locales, pueden construirse flujos multi-paso sencillos sin dependencia de servidores.

## Benchmarks y rendimiento

Resultados reportados en la model card (mismo harness, prompt y extraccion; GSM8K greedy, 0-shot chain-of-thought, max-tokens 512, n=100):

| Configuracion | GSM8K |
|---|---|
| PyTorch bf16 (referencia, MPS) | 88.0% |
| LiteRT int8 | 87.0% |
| LiteRT int4 | 84.0% |

La cuantizacion int4 supone una perdida de 4 puntos frente a la referencia bf16, considerado por el autor un resultado ordinario de int4 blockwise y aceptable por la reduccion de tamano de 1.7x para uso en movil.

Prueba de sanidad: el fichero int4 obtiene 8/8 en una comprobacion de 8 preguntas en CPU y GPU (Mac, litert-lm 0.16.0) y 8/8 en un iPhone 17 Pro en Metal (7/8 en su CPU).

Rendimiento medido en dispositivo (LiteRT-LM 0.16.0, GPU):

| Dispositivo / fichero | Decode | Prefill | TTFT |
|---|---|---|---|
| Galaxy S26 / int4 | 15.3 tok/s | 243 tok/s | 900 ms |
| Mac M4 Max / int4 | 38.1 tok/s | 715 tok/s | 405 ms |
| Galaxy S26 / int8 | 9.5 tok/s | 162 tok/s | 1.35 s |
| Mac M4 Max / int8 | 32.7 tok/s | 743 tok/s | 399 ms |

En Pixel 8a (LiteRT-LM 0.16.0, GPU) todos los operadores fueron delegados al delegado OpenCL: 1784/1784 en el grafo de prefill de 1024 tokens y 1614/1614 en decodificacion, sin operadores rechazados. Memoria pico en Galaxy S26: 1476 MiB para int8 y 1394 MiB para int4 (1464 MiB segun se cita para int4; ver nota en la model card).

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 1.4 GiB de pico en Galaxy S26 con el fichero int4 y 1.476 GiB con el int8 (memoria del motor en GPU). El fichero int4 pesa 2.19 GB en disco; el int8, 3.83 GB.
- GPU recomendadas: GPU de movil con OpenCL (Galaxy S26, Pixel 8a), GPU de Apple con Metal (M4 Max, iPhone 17 Pro) y GPU de PC compatible con LiteRT (el autor cita pruebas en un GeForce RTX 5080 Laptop con LiteRT-LM 0.21.0). Tambien funciona en CPU de telefono y de computador.
- Cabe en GPU de consumo: si, con 2.19 GB para int4 y 3.83 GB para int8 es viable en telefonos modernos y en Mac; tambien cabe en GPU de portatil con 8 GB o mas.
- Opciones de despliegue: LiteRT-LM (`litert-lm run`, version >= 0.16; benchmark con `litert-lm benchmark`), y demo web con WebGPU. Para el modelo base no cuantizado, las vias habituales de Hugging Face (no detalladas en la informacion proporcionada).
- Latencia y throughput: decodificacion de 9.5 a 38.1 tok/s, prefill de 162 a 743 tok/s y TTFT de 399 ms a 1.35 s segun dispositivo y fichero (tabla anterior).
- CPU en Android/PC: funciona; en iPhone 17 Pro el int4 obtiene 7/8 en la prueba de sanidad en CPU frente a 8/8 en Metal. Para prompts de mas de ~2048 tokens, la model card recomienda usar CPU para evitar fallos de copia de numeros largos o repeticiones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos cuantitativos sobre modelos comparables con la misma cuantizacion ni en el mismo runtime; por tanto, la comparacion se limita a la referencia interna bf16.

| Modelo / configuracion | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibm-granite/granite-4.1-3b (bf16) | 3.4B | no disponible | 88.0% | apache-2.0 | Hugging Face |
| granite-4.1-3b LiteRT int8 | 3.4B cuantizado | 4096 KV (bundle) | 87.0% | apache-2.0 | Hugging Face (`.litertlm`) |
| granite-4.1-3b LiteRT int4 | 3.4B cuantizado | 4096 KV (bundle) | 84.0% | apache-2.0 | Hugging Face (`.litertlm`) |
| Otros modelos comparables (3-4B on-device) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Problema conocido en `granite-4.1-3b_int8_gpu.litertlm`: en GPU con la configuracion por defecto puede copiar numeros largos incorrectamente sin dar error cuando el prompt supera unos 2048 tokens (contando el texto de sistema y los turnos previos). En las pruebas citadas, fallo al copiar un numero de 48 digitos en 9 de 9 prompts de 2300-3600 tokens, y acerto en 9 de 9 con activaciones de 32 bits.
- Problema posible, no probado, en `granite-4.1-3b_int4.litertlm` e int8: en GPU y con la configuracion por defecto pueden copiar numeros largos mal o entrar en repeticiones sin error cuando el prompt supera ~2048 tokens. Si los prompts pueden ser tan largos, la model card recomienda CPU.
- Las etiquetas de rol necesitan el formato de chat de Granite (`<|start_of_role|>…<|end_of_role|>`); el bundle las incluye, pero usos con plantillas ajenas pueden degradar la salida.
- El presupuesto de KV del bundle es de 4096 tokens, menor que el contexto largo anunciado para el modelo base.
- La variante int4 pierde 4 puntos de GSM8K frente a bf16; es una degradacion esperable, pero relevante para tareas numericas.
- La cuantizacion int8 puede requerir hasta 1476 MiB de memoria en un Galaxy S26, lo que puede ser alto para dispositivos con menos memoria.
- La latencia en moviles (por ejemplo, 1.35 s de TTFT en int8 en Galaxy S26) es visible en aplicaciones interactivas.
- Sesgos y riesgos de alucinacion del modelo base: no se documentan en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones completas del modelo base `ibm-granite/granite-4.1-3b`.
- No hay informacion sobre idiomas soportados, por lo que no se puede garantizar buen rendimiento fuera del ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/granite-4.1-3b
- Fichero int4: https://huggingface.co/litert-community/granite-4.1-3b/blob/main/granite-4.1-3b_int4.litertlm
- Fichero int8: https://huggingface.co/litert-community/granite-4.1-3b/blob/main/granite-4.1-3b_int8.litertlm
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/granite-4.1-3b
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int8/CARD.md
