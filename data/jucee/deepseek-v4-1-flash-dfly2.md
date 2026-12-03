# jucee/DeepSeek-V4.1-Flash-DFly2

## Resumen

DeepSeek-V4.1-Flash-DFly2 es un "drafter" (modelo borrador) de decodificacion especulativa para el modelo objetivo DeepSeek-V4.1-Flash. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo grande verifica despues, acelerando la inferencia sin alterar la distribucion de salida. El checkpoint original lo desarrollo Tencent AngelSpec (AngelSlim/DS-V4.1-Flash-DFly2-B6) y esta publicacion de jucee es una conversion cuantizada a GGUF orientada a ejecucion en Apple Silicon mediante la aplicacion Jucee.

Tecnicamente es un modelo pequeno de 14.400 millones de parametros totales (segun safetensors) con arquitectura MoE dispersa de tres capas borradoras, 128 expertos enrutados y 3 activos, mas un experto compartido. Se acopla a capas latentes MQA del modelo objetivo en las posiciones [28, 32, 36], usa tamano de bloque 6 y no mantiene cache KV ni prefill propios, lo que reduce drasticamente su coste de ejecucion.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de generacion en modelos grandes, y esta version empaqueta el drafter en un GGUF de 7,53 GiB con cuantizacion MXFP4 para expertos y Q8_0 para atencion, pensado para desplegarse junto al modelo objetivo en macOS. La licencia Apache 2.0 y el modelo base MIT facilitan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa de 3 capas borradoras (128 expertos enrutados, 3 activos, 1 experto compartido, mHC-4 residual streams); acoplada a capas latentes MQA del objetivo [28, 32, 36] con sliding-window y KV comprimida dispersa top-512 |
| Parametros totales | 14.400.488.290 |
| Parametros activos | 3 de 128 expertos enrutados por capa (mas experto compartido) |
| Longitud de contexto | no disponible (heredada del modelo objetivo; no especificada en la informacion) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q8_0 (atencion, experto compartido, proyecciones de correccion), F16 (proyecciones mHC), F32 (norms, routers, sinks, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base DeepSeek-V4.1-Flash: MIT) |
| Formato de pesos | GGUF (`DeepSeek-V4.1-Flash-DFly2-MXFP4-AttnQ8.gguf`, 7,53 GiB / 8.089.815.872 bytes) |

## Arquitectura y entrenamiento

El drafter sigue el diseno DFly2 de Tencent AngelSpec (arXiv:2611.34776). Consta de tres capas MoE dispersas con 128 expertos enrutados, 3 activos y un experto compartido, con residual streams mHC-4. En lugar de operar de forma independiente, se acopla a las capas latentes MQA del modelo objetivo en las posiciones 28, 32 y 36, que combinan ventana deslizante con comparticion de KV comprimida dispersa top-512. Emplea un tamano de bloque de 6 y fusion de hidden states MTP mediante `slot0`, con correccion atencional con compuerta.

Una de sus caracteristicas mas destacables es que opera con cache KV cero y prefill cero propios: reutiliza el estado del modelo objetivo, lo que minimiza el coste adicional de memoria y computo. La cuantizacion MXFP4 de los expertos se reempaqueta de forma sin perdidas desde FP4 E2M1 + E8M0 del checkpoint original. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa sin perdidas: el modelo objetivo verifica cada token propuesto con coincidencia greedy exacta y muestreo de rechazo exacto, por lo que la calidad de salida no se degrada.
- Generacion de borradores de tokens en bloques de 6 para acelerar la decodificacion del modelo objetivo.
- Acoplamiento a multiples capas del modelo objetivo (28, 32, 36) para mejorar la tasa de aceptacion de borradores.
- Fusion de hidden states MTP con correccion atencional con compuerta.
- Ejecucion sin cache KV ni prefill propios, lo que reduce el overhead de memoria.
- Orientado a Apple Silicon y Metal, integrado en la aplicacion Jucee para macOS y clusters Thunderbolt 5 RDMA.
- No es un modelo de proposito general: no se documentan capacidades de razonamiento, codigo, vision, tool calling ni agentes por si mismo.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar el drafter junto a DeepSeek-V4.1-Flash GGUF en la app Jucee para reducir la latencia de generacion en equipos Apple Silicon, aprovechando que el drafter se descarga y activa automaticamente.
- Servicio de chat de baja latencia: en un backend que sirva DeepSeek-V4.1-Flash, emparejar este drafter para disminuir el tiempo por token en respuestas conversacionales interactivas, con verificacion exacta que preserva la calidad.
- Despliegue en cluster de escritorio: usar Jucee sobre un cluster Thunderbolt 5 RDMA de varios Mac para repartir el modelo objetivo y el drafter, manteniendo la aceleracion especulativa en entornos sin GPU de datacenter.
- Prototipado e investigacion en decodificacion especulativa: emplear el GGUF y la receta reproducible (`recipes/dsv41-dfly2/dsv41-dfly2.sh`) para experimentar con tasas de aceptacion y configuraciones de bloque en hardware consumer.
- Evaluacion comparativa de tecnicas de aceleracion: medir el impacto del drafter DFly2 frente a otras estrategias de decodificacion especulativa sobre el mismo modelo objetivo.
- Integracion en pipelines de generacion por lotes sensibles a latencia: reducir el coste por token en tareas de generacion larga donde el cuello de botella es la decodificacion autoregresiva.
- Distribucion de entornos de desarrollo en macOS: ofrecer a desarrolladores una via de ejecucion local de un modelo grande con aceleracion incluida, sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada para el drafter: aproximadamente 7,53 GiB para el archivo GGUF, mas overhead de ejecucion; al no mantener cache KV propia, el coste adicional de memoria es bajo.
- Requiere el modelo objetivo DeepSeek-V4.1-Flash desplegado en paralelo, cuyo consumo de memoria es adicional y no se detalla en la informacion.
- Hardware objetivo: Apple Silicon con Metal; la aplicacion Jucee soporta un solo Mac o un cluster Thunderbolt 5 RDMA.
- GPU consumer: el diseno esta orientado a memoria unificada de Mac; no se documentan requisitos para GPU NVIDIA en esta publicacion.
- Opciones de despliegue: aplicacion Jucee para macOS (descarga y activacion automatica del drafter); la receta de conversion esta disponible en GitHub (ds4/gguf-tools/dsv41_dfly2_convert.py).
- Latencia y throughput: no disponibles; dependen del modelo objetivo, del hardware y de la tasa de aceptacion de borradores.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros drafters de decodificacion especulativa comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con DeepSeek-V4.1-Flash y no puede usarse para generacion independiente.
- La aceleracion depende de la tasa de aceptacion de borradores, que varia segun la tarea; no se garantiza una mejora de latencia constante.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar el comportamiento del modelo objetivo, sus sesgos y riesgos de alucinacion son los del modelo grande.
- La informacion sobre longitud de contexto, datos de entrenamiento y benchmarks no esta disponible.
- Orientado especificamente a Apple Silicon y Metal; no se detalla soporte para otras plataformas en esta publicacion.
- Aunque la licencia es Apache 2.0 (y el modelo base MIT), conviene verificar las condiciones de uso comercial del modelo objetivo y de la aplicacion Jucee en cada despliegue.
- El modelo base indicado en los metadatos es DeepSeek-V4.1-Flash, por lo que las restricciones o caveats de ese modelo aplican al sistema completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-DFly2
- Checkpoint original (Tencent AngelSpec): https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Modelo objetivo en GGUF (Jucee): https://huggingface.co/jucee/DeepSeek-V4.1-Flash-GGUF
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Aplicacion Jucee: https://jucee.ai
- Releases de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
- Receta de conversion: https://github.com/bitnautlabs/jucee/blob/main/recipes/dsv41-dfly2/dsv41-dfly2.sh
