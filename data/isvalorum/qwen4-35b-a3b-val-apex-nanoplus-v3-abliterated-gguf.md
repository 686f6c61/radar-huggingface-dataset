# IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum dentro de su serie de cuantizaciones VAL-APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 55.518 millones de parametros totales, de los cuales solo una fraccion se activa por token (arquitectura A3B, es decir, alrededor de 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

La particularidad de esta publicacion es doble. Por un lado, es una cuantizacion agresiva de tipo imatrix que reduce el peso del modelo a unos 11,40 GiB en su variante sin NGRAM, lo que lo hace desplegable en hardware de consumo. Por otro lado, incorpora una "abliteracion" realizada con la herramienta Heretic, un proceso de modificacion quirurgica del flujo residual en BF16 nativo que reduce la tasa de rechazos del modelo (non-refusal cercano al 80%) a costa de una divergencia KL de 0.1515 respecto al modelo original. El resultado es un modelo orientado a entornos donde se desea minimizar las negativas del modelo a responder.

Es relevante ahora porque combina tres tendencias del ecosistema open source: cuantizaciones de alta calidad para inferencia local en llama.cpp, modelos MoE eficientes en computo por token, y tecnicas de abliteracion que modifican el comportamiento de rechazo sin reentrenar. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la abliteracion introduce consideraciones adicionales de responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal hibrida y hyperconnections; pipeline image-text-to-text |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | ~3 mil millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; variantes NanoPlus V3 (11,40 GiB sin NGRAM / 22,13 GiB con 2 shards); familia con MiniPlus V3 y MicroPlus V3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados, segun se desprende de la informacion de abliteracion incluida en la model card (menciona "all 256 routed experts"). La arquitectura incorpora componentes poco habituales: atencion lineal hibrida (referenciada como `linear_attn.out_proj`) y "hyperconnections" (`hc_*`), lo que sugiere una variante de transformer con mecanismos de atencion alternativos y conexiones residuales modificadas. El pipeline image-text-to-text confirma que acepta imagenes ademas de texto.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card de esta publicacion se centra en el proceso de cuantizacion y abliteracion, no en el entrenamiento original. La innovacion tecnica destacable de esta version concreta es la abliteracion mediante Heretic, que aplica una modificacion conservadora del flujo residual en BF16 nativo, actuando de forma quirurgica sobre `attn.o_proj` y `linear_attn.out_proj` (pico 2.07, suelo 1.07) con impacto minimo en `mlp.down_proj` (0.01-0.06). La cuantizacion usa matrices de importancia (imatrix) para preservar la calidad en las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento multimodal de entrada imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4.
- Eficiencia computacional por token gracias a la arquitectura MoE con ~3.000 millones de parametros activos.
- Reduccion de rechazos (~80% de cumplimiento no-rechazo) por la abliteracion, orientada a minimizar negativas.
- Compatibilidad con endpoints (tag "endpoints_compatible") y despliegue en llama.cpp.
- Soporte de cuantizacion imatrix para calidad preservada en bajo bitrate.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: la variante NanoPlus V3 de 11,40 GiB permite ejecutar un modelo de ~55.500 millones de parametros totales en una GPU de consumo con 12-16 GB de VRAM, aprovechando que solo ~3.000 millones de parametros se activan por token.
- Asistentes conversacionales sin filtros restrictivos: la abliteracion reduce la tasa de rechazos al ~80%, adecuada para entornos controlados donde se necesita que el modelo responda a consultas que el modelo base rechazaria por defecto.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto.
- Despliegue en pipelines de CI/CD para generacion de codigo: el bajo coste por token del MoE y la compatibilidad con llama.cpp facilitan integrarlo en herramientas de desarrollo locales.
- Prototipado rapido de agentes: el tag "endpoints_compatible" y el ecosistema V-Agent del autor permiten conectar el modelo a flujos con servidores MCP y herramientas externas.
- Investigacion sobre alineacion y abliteracion: util como caso de estudio de como la modificacion del flujo residual afecta al comportamiento de rechazo con una divergencia KL medible (0.1515).
- Evaluacion comparativa de cuantizaciones: las variantes MiniPlus, NanoPlus y MicroPlus permiten estudiar el trade-off entre tamano (9,87-14,17 GiB) y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteracion: non-refusal ~80% (20,0% de aciertos residuales de palabras clave frente al 75,0% de linea base), divergencia KL de 0.1515, y picos quirurgicos de atencion de 2.07 (suelo 1.07) con impacto de 0.01-0.06 en `mlp.down_proj`.

## Requisitos de hardware

- VRAM estimada: ~11,40 GiB para la variante NanoPlus V3 sin NGRAM; ~22,13 GiB con la configuracion de 2 shards con NGRAM.
- GPU recomendadas: RTX 4090 (24 GB) para la variante completa con NGRAM; RTX 4080/4070 Ti (16 GB) o RTX 3060 12 GB para la variante sin NGRAM; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 12 GB o mas para la variante sin NGRAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (cliente del autor con motores locales), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el bajo numero de parametros activos (~3.000 millones) sugiere throughput alto por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated (este) | ~55,5 B | ~3 B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | ~55,5 B | ~3 B | no disponible | Apache 2.0 | GGUF (14,17 GiB) |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | ~55,5 B | ~3 B | no disponible | Apache 2.0 | GGUF (9,87 GiB) |
| Qwen/Qwen4-35B-A3B (BF16 referencia) | ~55,5 B | ~3 B | no disponible | Apache 2.0 | safetensors/BF16 (103,46 GiB) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes ni frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo del modelo; puede generar contenido que el modelo base rechazaria, con implicaciones legales y de responsabilidad en produccion.
- La divergencia KL de 0.1515 respecto al modelo original indica una desviacion medible en la distribucion de salidas; puede afectar a la coherencia en tareas sensibles.
- La cuantizacion agresiva (11,40 GiB para un modelo de ~55,5 B) implica perdida de calidad respecto al BF16; no se aportan metricas de degradacion.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero la abliteracion y la cuantizacion son obra de un tercero independiente; conviene verificar la procedencia y los terminos de la modificacion.
- El autor declara computo financiado de su bolsillo; no hay garantia de soporte ni mantenimiento continuado.
- El tag "heretic" y "abliterated" senalan que el modelo ha sido modificado para reducir negativas; no debe desplegarse sin moderacion adicional en aplicaciones orientadas al publico general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base NanoPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MiniPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Cliente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
