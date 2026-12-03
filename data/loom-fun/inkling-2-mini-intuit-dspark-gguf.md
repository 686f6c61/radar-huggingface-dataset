# loom-fun/Inkling-2-Mini-intuit-dspark-GGUF

## Resumen

Inkling-2-Mini-intuit-dspark-GGUF es una conversión a formato GGUF del drafter DSpark publicado por Intuit para el modelo de lenguaje Inkling-2-Mini. Un drafter es un modelo auxiliar de pequeño tamaño que se emplea en decodificación especulativa: propone varios tokens candidatos que el modelo principal verifica en paralelo, acelerando la generación sin alterar el resultado final. Este repositorio lo publica el usuario loom-fun bajo licencia Apache-2.0.

El modelo cuenta con 368.489.482 parámetros (aproximadamente 0,37 mil millones) y un único fichero de pesos en cuantización Q8_0 de 503.889.952 bytes. No es un modelo de propósito general: no está pensado para conversar ni para generar texto de forma autónoma, sino exclusivamente para servir como drafter dentro de un pipeline de decodificación especulativa junto a Inkling-2-Mini.

Su relevancia es práctica: la conversión reproduce el mismo layout que el drafter incluido en unsloth/Inkling-2-Mini-GGUF, por lo que puede sustituirlo directamente en el mismo runtime. Según la model card, en una máquina AMD Strix Halo con Loom elevó la velocidad de decodificación en torno a un 14 % (y un 3 % en decodificación de código) frente al drafter empaquetado, sirviendo prompts de hasta unos 36.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter para decodificacion especulativa DSpark; no se detalla en la model card) |
| Parametros totales | 368.489.482 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible como valor propio; la model card indica que cubre prompts de hasta ~36k tokens en el uso previsto |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `dspark-intuit-Q8_0.gguf`, 503.889.952 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del drafter. Se sabe que pertenece a la familia DSpark y que actua como modelo borrador en decodificacion especulativa para Inkling-2-Mini. La decodificacion especulativa es un mecanismo exacto: el drafter propone tokens, el modelo principal los verifica y acepta o rechaza, de modo que la salida coincide token a token con la que se obtendria sin drafter. El drafter solo modifica la velocidad, no el contenido generado.

El repositorio es una conversion de pesos, no un entrenamiento nuevo. El script de conversion es `intuit_to_gguf.py` y reproduce el mismo layout que el drafter empaquetado en unsloth/Inkling-2-Mini-GGUF, lo que permite intercambiarlos sin cambios en el runtime. Los pesos originales proceden de intuit/Inkling-2-Mini-dspark (revision 826a1be5). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Decodificacion especulativa: genera borradores de tokens que Inkling-2-Mini verifica, acelerando la inferencia sin alterar la salida.
- Compatibilidad directa con el runtime de Inkling-2-Mini: mismo layout que el drafter de unsloth/Inkling-2-Mini-GGUF.
- Integracion con Loom: la model card lo vincula a loom-fun/unsloth-Inkling-2-Mini-loom, donde atiende prompts de hasta aproximadamente 36.000 tokens.
- No es un modelo conversacional autonomo: no se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes por si mismo.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Aceleracion de inferencia local con Inkling-2-Mini: sustituir el drafter empaquetado por este fichero en el mismo runtime para obtener un pequeño incremento de velocidad sin tocar el codigo de integracion.
- Despliegue en hardware de consumo AMD (Strix Halo): la model card reporta mejoras medibles en esta plataforma, por lo que encaja en estaciones de trabajo con GPU integrada de gran ancho de memoria.
- Servicio de chat de baja latencia: al usarse junto a Inkling-2-Mini, reduce el tiempo por token en conversaciones de hasta 36.000 tokens de contexto.
- Generacion de codigo interactiva: la model card reporta una mejora del 3 % en decodificacion de codigo, util en asistentes de programacion que priorizan velocidad percibida.
- Evaluacion comparativa de drafters: permite a investigadores medir el impacto de distintos drafters sobre la misma carga de trabajo manteniendo la salida identica.
- Pipelines de CI que validan decodificacion especulativa: al ser exacta, se puede comprobar que la salida con y sin drafter coincide, lo que facilita pruebas de regresion.
- Prototipado con llama.cpp y ecosistema GGUF: el formato y el layout estandar facilitan su carga en herramientas compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta mediciones de velocidad relativas:

| Metrica | Resultado |
|---|---|
| Incremento de tok/s en decodificacion (AMD Strix Halo, Loom) | ~14 % frente al drafter empaquetado |
| Incremento en decodificacion de codigo | ~3 % frente al drafter empaquetado |
| Exactitud de la salida | identica a la generacion sin drafter, semilla a semilla |

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 503.889.952 bytes (~0,5 GB), por lo que requiere al menos ese espacio mas el del modelo principal Inkling-2-Mini y el overhead del runtime.
- GPU recomendadas: no disponibles de forma oficial; la model card cita AMD Strix Halo como plataforma de prueba.
- GPU de consumo: cabe en cualquier GPU con al menos ~1 GB libre para el drafter, pero el limite real lo marca el modelo principal.
- Opciones de despliegue: runtimes compatibles con GGUF y con el layout de unsloth/Inkling-2-Mini-GGUF; la model card menciona Loom y llama.cpp como referencia del conversor.
- Latencia y throughput: no se publican valores absolutos; solo las mejoras relativas indicadas en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/Inkling-2-Mini-intuit-dspark-GGUF | 368,5 M | GGUF Q8_0 | Drafter DSpark para Inkling-2-Mini | Apache-2.0 | Hugging Face |
| Drafter incluido en unsloth/Inkling-2-Mini-GGUF | no disponible | GGUF | Drafter DSpark para Inkling-2-Mini | no disponible en la informacion | Hugging Face |
| intuit/Inkling-2-Mini-dspark | no disponible | safetensors (pesos originales) | Drafter DSpark para Inkling-2-Mini | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros drafters comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generar texto, responder preguntas ni tareas conversacionales; su unica funcion es asistir a Inkling-2-Mini.
- Dependencia del modelo principal: su utilidad esta ligada a la version y revision concretas de Inkling-2-Mini y al layout esperado por el runtime.
- Cobertura de contexto limitada: la model card indica que sirve prompts de hasta ~36.000 tokens; por encima de ese umbral se usa el drafter empaquetado.
- Beneficio de velocidad modesto y dependiente del hardware: las cifras (~14 % y ~3 %) se midieron en AMD Strix Halo con Loom y pueden no reproducirse en otras plataformas.
- Idiomas y sesgos: no hay informacion publicada sobre cobertura linguistica ni sesgos; al no generar contenido final, el riesgo de alucinacion recae en el modelo principal.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime empleado.
- Repositorio con muy poca traccion (369 descargas, 0 likes) y creado recientemente: menor garantia de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/Inkling-2-Mini-intuit-dspark-GGUF
- Modelo base (drafter original de Intuit): https://huggingface.co/intuit/Inkling-2-Mini-dspark
- GGUF de referencia con drafter empaquetado: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Loom asociado: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
