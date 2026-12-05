# geoffsym/TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt

## Resumen

TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt es un paquete de pesos cuantizados del modelo Gemma 4 26B A4B en su variante "uncensored", empaquetado por el usuario geoffsym para el runtime Basalt. No se trata de un modelo entrenado desde cero, sino de una conversión de formato del checkpoint original de TrevorJS, que a su vez deriva del Gemma 4 26B A4B de Google con los filtros de alineación retirados. El paquete emplea cuantización mixta NVFP4 para los expertos enrutados, FP8 para atención, MLP y cabeza, y BF16 para la torre de visión.

La relevancia de esta ficha es acotada: el artefacto es un empaquetado de inferencia específico de hardware, no un modelo nuevo. Su interés técnico reside en la combinación de cuantización de 4 bits en los expertos de un modelo MoE con decodificación especulativa mediante un drafter dedicado, lo que permite servir un modelo de 26 mil millones de parámetros en una GPU de consumo de 16 GB. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos por token, con capacidad multimodal de visión.

La licencia declarada es Apache 2.0, aunque conviene señalar que el paquete hereda la incertidumbre legal de la variante "uncensored" del modelo base. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision; empaquetado para runtime Basalt |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | Hasta 262144 tokens (verificado en la configuracion de prueba del autor) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en atencion/MLP/cabeza, BF16 en torre de vision; KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del runtime Basalt); 17.2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de 26B parámetros totales y 4B activos por token, con una torre de visión para entrada multimodal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original de Google ni de la variante uncensored de TrevorJS. La model card del paquete no documenta el proceso de entrenamiento, solo el de conversión.

La innovación técnica de este artefacto es el empaquetado para Basalt: cuantización mixta NVFP4/FP8/BF16, decodificación especulativa con el drafter `google/gemma-4-26B-A4B-it-assistant` y soporte de visión dinámica. El pack requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (arquitectura `sm_120`), lo que lo ata a GPUs de la generación RTX 50xx y a los aceleradores Blackwell de centro de datos. La build se realizó con Basalt `0.6.2.560.g9c51e137b` mediante la herramienta `tools/convert/convert.py`.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Gemma 4.
- Procesamiento de imágenes mediante torre de visión en BF16 con modo `--vision dynamic`.
- Decodificación especulativa con drafter dedicado, con una tasa de aceptación medida del 59.3% en la configuración de prueba.
- Contexto largo de hasta 262144 tokens con KV cache en FP16.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Modo "uncensored": el modelo base ha sido modificado para retirar restricciones de rechazo, lo que afecta al comportamiento en dominios sensibles.

## Casos de uso

- Inferencia local de un MoE de 26B en GPU de consumo: con 11.27 GiB de VRAM en una RTX 5060 Ti de 16 GB, el pack permite ejecutar un modelo de 26B parámetros totales en hardware de gama media-alta, algo inviable con pesos en BF16.
- Procesamiento de documentos largos con visión: el contexto de 262144 tokens y la torre de visión permiten ingerir informes escaneados o presentaciones extensas y razonar sobre ellos en una sola pasada.
- Investigación sobre alineación y comportamiento: la variante uncensored sirve para estudiar diferencias de comportamiento respecto al Gemma 4 original en tareas de rechazo y seguridad.
- Prototipado de asistentes multimodales en estación de trabajo: el throughput de 112.5 t/s en generación permite interacción conversacional fluida con entrada de imagen en una sola GPU.
- Evaluación de cuantización NVFP4: el pack es un caso de estudio de cómo la cuantización de 4 bits en expertos MoE afecta a la calidad frente a FP8 o BF16, útil para equipos que diseñan pipelines de despliegue.
- Servicio de generación con decodificación especulativa: la tasa de aceptación del 59.3% con el drafter de Google reduce la latencia por token, adecuado para aplicaciones interactivas sensibles a la latencia.
- Fine-tuning o destilación sobre salidas del modelo: aunque el pack es solo de inferencia, puede usarse para generar datos sintéticos en dominios donde el modelo base sin censura responde con más cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los de la verificación del autor en una RTX 5060 Ti de 16 GB:

| Metrica | Valor |
|---|---|
| Prompt processing (PP) | 1728.6 t/s |
| Token generation (TG) | 112.5 t/s |
| Aceptacion del drafter | 59.3% |
| VRAM utilizada | 11.27 GiB |
| RAM utilizada | 12.24 GiB |
| Contexto maximo verificado | 262144 tokens |
| KV cache | FP16 |
| Vision | dynamic |

## Requisitos de hardware

- VRAM estimada: 11.27 GiB en la configuración verificada (contexto máximo, KV FP16, visión dinámica) sobre una RTX 5060 Ti de 16 GB.
- RAM del sistema: 12.24 GiB en la misma prueba.
- GPU compatibles: exclusivamente NVIDIA Blackwell (`sm_120`), es decir, RTX 50xx y aceleradores Blackwell de centro de datos. No funciona en Ampere, Ada ni arquitecturas anteriores.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y modelos superiores de la serie 50.
- Software: Basalt 0.6.0 o superior (build verificada con 0.6.2.560.g9c51e137b). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario del runtime.
- Throughput medido: 1728.6 t/s en prompt processing y 112.5 t/s en generación sobre RTX 5060 Ti 16 GB.
- Decodificación especulativa: requiere el drafter `google/gemma-4-26B-A4B-it-assistant`, incluido en el pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| geoffsym/TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt | 26B totales / 4B activos | 262144 | `.basalt` (NVFP4/FP8) | Apache 2.0 | Solo Blackwell |
| TrevorJS/gemma-4-26B-A4B-it-uncensored (base) | 26B totales / 4B activos | no disponible | safetensors (presumible) | no disponible | GPU con VRAM suficiente |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | `.basalt` | no disponible | Solo Blackwell |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors | Gemma Terms (presumible) | GPU con VRAM suficiente |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros fabricantes en la información proporcionada. La diferencia clave frente al checkpoint original es el formato y la cuantización: el pack Basalt reduce el peso a 17.2 GB y habilita inferencia en 16 GB de VRAM, a costa de atarse al runtime y al hardware Blackwell.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`). No es ejecutable en GPUs anteriores ni en hardware AMD o Apple.
- Dependencia de software: formato `.basalt` propietario, solo servible con el runtime Basalt. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Variante uncensored: el modelo base ha sido modificado para retirar filtros de seguridad. Puede generar contenido dañino, ilegal o sesgado sin rechazo. No apto para aplicaciones de cara al público sin moderación externa.
- Licencia: se declara Apache 2.0, pero el modelo base de Google Gemma suele distribuirse bajo Gemma Terms of Use, no Apache 2.0. La cadena de licencias es dudosa y conviene revisarla antes de uso comercial.
- Idiomas: no documentados. No se puede garantizar calidad multilingüe.
- Benchmarks: no hay datos de calidad publicados. No se puede evaluar la degradación introducida por la cuantización NVFP4 frente al modelo original.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es un LLM y conserva los riesgos habituales.
- Repositorio sin tracción: cero descargas y cero likes en la fecha de consulta, lo que reduce la validación comunitaria del pack.
- Fecha de creación futura (2026-12-05): conviene verificar la integridad del repositorio y la SHA-256 declarada (`9f79b3bb8868a9d204d9014258f00babaef6ad5bd70ed3071f1ff6fdd1913deb`) antes de desplegarlo.

## Enlaces

- Repositorio del pack: https://huggingface.co/geoffsym/TrevorJS_gemma-4-26B-A4B-it-uncensored-basalt
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Pack de referencia oficial: https://huggingface.co/jesdga/Gemma-4-Basalt
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
