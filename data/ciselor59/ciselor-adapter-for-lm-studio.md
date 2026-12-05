# ciselor59/Ciselor-Adapter-for-LM-Studio

## Resumen

Ciselor Adapter for LM Studio es un adaptador propietario desarrollado por el usuario independiente ciselor59 que permite cargar y ejecutar en LM Studio los modelos de la familia Olala v1.0 mini 7A1B, publicados por OVHcloud. LM Studio no puede abrir directamente los ficheros de formato Olala (a fecha de diciembre de 2026), y este adaptador actúa como puente: LM Studio se usa como interfaz de chat, mientras que el motor Ciselor realiza la inferencia en el equipo local. El repositorio no contiene pesos de modelo, sino un paquete de software (`Ciselor_Adapter.zip`) con lanzadores para Windows y Linux.

El modelo subyacente, Olala v1.0 mini 7A1B, se distribuye en varios ficheros GGUF (desde 3,7 GB en cuantización reducida hasta 13,6 GB en bf16), lo que sugiere una arquitectura de tipo mezcla de expertos con aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos, aunque esta interpretación se deduce del nombre y no está confirmada en la información disponible. El adaptador en sí no aporta capacidades nuevas al modelo: su función es exclusivamente de interoperabilidad.

La relevancia de este repositorio es limitada y muy específica: solo interesa a quienes quieran probar los modelos Olala dentro de LM Studio en Windows o Linux, aceptando una licencia comercial propietaria y las restricciones de una integración en fase beta. No hay métricas de rendimiento publicadas, el repositorio tiene 0 descargas y 0 likes, y el soporte de plataformas excluye macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de interoperabilidad (no es un modelo); el modelo subyacente Olala v1.0 mini 7A1B usa una arquitectura no detallada en la informacion disponible (el nombre "7A1B" sugiere MoE con ~7B totales y ~1B activos, sin confirmar) |
| Parametros totales | No disponible para el adaptador; para Olala v1.0 mini 7A1B, aproximadamente 7B segun el nombre (no confirmado) |
| Parametros activos | No disponible (posiblemente ~1B segun el nombre "7A1B", sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador soporta ficheros Olala en versiones 3.7G, Q5_K_M, q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Licence commerciale Ciselor v1.1 (propietaria); los modelos Olala son de OVHcloud con su propia licencia |
| Formato de pesos | El adaptador se distribuye como ZIP con binarios; los modelos Olala se distribuyen en GGUF (y formato propietario Olala) |

## Arquitectura y entrenamiento

El adaptador no es un modelo de lenguaje ni ha sido entrenado: es una capa de software que traduce entre la interfaz de extensiones de LM Studio y el motor de inferencia Ciselor, que ejecuta los ficheros Olala en local. Segun la model card, Ciselor puede calcular en la tarjeta gráfica a través de Vulkan, y el adaptador separa el modo "thinking" del modelo de la respuesta final en la interfaz de chat. No se proporcionan detalles sobre la arquitectura interna del motor Ciselor ni sobre cómo interpreta los pesos Olala.

Respecto al modelo subyacente, Olala v1.0 mini 7A1B es desarrollado por OVHcloud y, segun la model card, "piensa antes de responder" (modo de razonamiento con etiquetas think). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El adaptador requiere LM Studio (no LM Studio Bionic) y está probado en Windows 10/11 de 64 bits y Linux de 64 bits reciente; no hay versión para macOS.

## Capacidades

- Ejecución de modelos Olala v1.0 mini 7A1B dentro de LM Studio mediante el motor Ciselor.
- Modo de razonamiento: el modelo genera un bloque de pensamiento separado de la respuesta final, que la interfaz muestra plegado.
- Aceleración por GPU a través de Vulkan en el motor Ciselor.
- Selección de modelo entre varias versiones y cuantizaciones (3.7G, Q5_K_M, q5_k_m, q6_k, q8_0, bf16).
- Descarga y verificación automática del modelo si no está presente en el equipo.
- Solo texto: no hay soporte de herramientas, function calling, ficheros adjuntos, visión ni audio.
- No se documentan capacidades multilingües específicas del modelo subyacente.

## Casos de uso

- Evaluación local de los modelos Olala en LM Studio: un desarrollador que quiera comparar las distintas cuantizaciones (3.7G, Q5_K_M, q8_0, bf16) puede lanzarlas desde el mismo adaptador y medir calidad y velocidad en su propio hardware.
- Pruebas de razonamiento con modo thinking: útil para experimentar con la separación entre cadena de pensamiento y respuesta en una interfaz de chat, sin necesidad de escribir código de integración.
- Despliegue en estaciones de trabajo Windows sin soporte nativo de Olala: equipos con GPU de consumo y LM Studio ya instalado pueden ejecutar el modelo sin migrar a otro stack.
- Prototipado rápido de asistentes de texto: al ser solo texto y sin herramientas, encaja en demos de chat multi-turno y generación de texto donde no se requiere function calling.
- Formación y divulgación: permite mostrar en un entorno gráfico cómo funciona un modelo con modo de razonamiento y cómo varía la huella de memoria según la cuantización.
- Validación en Linux de servidores ligeros: el lanzador `start_ciselor_adapter.sh` permite probar el motor Ciselor en Linux de 64 bits, aunque la integración con LM Studio en Linux no estaba verificada en el momento de la publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la velocidad en LM Studio no se ha medido todavía.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización elegida. La versión 3.7G requiere aproximadamente 4 GB; Q5_K_M y q5_k_m, unos 6-7 GB; q8_0, unos 7-8 GB; bf16, unos 14 GB o más, además del overhead del motor y del contexto.
- GPU recomendadas: no especificadas. El motor usa Vulkan, por lo que debería funcionar con GPU AMD, Intel y NVIDIA compatibles con Vulkan; no se confirma soporte CUDA nativo.
- GPU de consumo: las cuantizaciones de 3,7 GB y 6 GB son aptas para tarjetas con 8 GB de VRAM; bf16 requiere GPU de gama alta o profesional.
- Sistemas operativos: Windows 10/11 de 64 bits y Linux de 64 bits reciente (Intel o AMD). Sin soporte para macOS.
- Opciones de despliegue: LM Studio con la extensión `ciselor/ciselor-adapter`; el motor Ciselor se lanza aparte con los scripts incluidos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Integracion en LM Studio |
|---|---|---|---|---|---|
| Ciselor Adapter + Olala v1.0 mini 7A1B | Adaptador propietario + modelo OVHcloud | ~7B totales (segun nombre, no confirmado) | No disponible | Propietaria (Ciselor) + licencia OVHcloud | Si, via extension beta |
| llama.cpp / GGUF estandar | Runtime open source | Depende del modelo | Depende del modelo | MIT | Si, nativa |
| Ollama | Runtime open source | Depende del modelo | Depende del modelo | MIT | Parcial (via API) |

No se dispone de datos de rendimiento del adaptador ni del modelo Olala que permitan una comparación cuantitativa con alternativas. La comparación se limita a aspectos de licencia e integración.

## Limitaciones y advertencias

- El adaptador es software propietario bajo la Licence commerciale Ciselor v1.1; el uso comercial está sujeto a los términos de esa licencia, cuyo texto autoritativo está en francés.
- No hay versión para macOS.
- Solo texto: sin herramientas, function calling, ficheros adjuntos, visión ni audio.
- La integración con LM Studio se apoya en una función de extensiones que LM Studio aún marca como beta, por lo que puede romperse con actualizaciones de LM Studio.
- En Linux, el lanzador y el motor se probaron por separado con un modelo real, pero no conjuntamente con LM Studio; el soporte en Linux es, por tanto, parcialmente verificado.
- La velocidad de inferencia en LM Studio no se ha medido; no hay datos de latencia ni throughput.
- El modo thinking consume parte del límite de "Maximum answer length" (3000 por defecto), lo que puede truncar respuestas si no se ajusta.
- Windows puede mostrar el aviso "Windows protected your PC" al ejecutar el lanzador; requiere confirmación manual del usuario.
- El repositorio no contiene pesos de modelo; los modelos Olala se descargan por separado y están sujetos a su propia licencia de OVHcloud.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo subyacente; deben evaluarse empíricamente antes de cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso que permita valorar su fiabilidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Licencia Ciselor (texto autoritativo en francés): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/blob/main/LICENCE.txt
- Modelo Olala 3.7G v4 — Ciselor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF
- Modelo Olala Q5_K_M v4 — Ciselor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-GGUF
- LM Studio: https://lmstudio.ai
