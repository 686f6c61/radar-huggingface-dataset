# davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4

## Resumen

Agnes-3.1-Pro-Radiance-IQ3R-V4 es una cuantizacion de 3 bits del modelo Agnes-3.1-Pro, publicada por el usuario davetha y empaquetada en un unico contenedor `.rad` para el motor de inferencia Radiance (orientado a GPU AMD RDNA4 con ROCm). No se trata de una publicacion oficial de Agnes AI, sino de un derivado comunitario cuyo objetivo es hacer viable la ejecucion de un modelo MoE de gran tamano en hardware consumer de AMD, recurriendo a expert offload y decodificacion especulativa.

El modelo base emplea una arquitectura MoE (mezcla de expertos) con atencion hibrida: capas de atencion lineal de tipo DeltaNet (gated-deltanet) combinadas con capas de atencion global completa. La cuantizacion aplica el formato IQ3R-V4 (trellis de 3 bits con transformada FWHT-128) a los expertos enrutados, mientras el resto de tensores se mantiene en el esquema de la variante IQR-V4.

La relevancia de esta ficha radica en que ejemplifica una tendencia incipiente: cuantizaciones extremas (3 bits) de modelos MoE acompanadas de motores de inferencia especificos para ROCm y RDNA4, que buscan competir con el ecosistema GGUF/CUDA en GPUs como la Radeon AI PRO R9700. El propio autor indica que el build esta en curso y que el tamano en disco esperado ronda los 95 GB; las cifras de velocidad y calidad (KL frente a bf16) aun no estan publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida: gated-deltanet (atencion lineal DeltaNet) y atencion global completa; nombres de configuracion `agnes_moe`, `agnes_delta_attention`, `agnes_global_attention` (mapeados a `qwen4_moe` / `linear_attention` / `full_attention`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Routed experts en IQ3R-V4 (trellis de 3 bits, FWHT-128); resto de tensores segun el esquema IQR-V4. Contenedor unico `.rad` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license (etiquetada como `other`) |
| Formato de pesos | Contenedor `.rad` para Radiance 2.14.0 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro presenta una arquitectura MoE con dos tipos de capa de atencion: capas de atencion lineal basadas en DeltaNet con compuerta (`gated-deltanet`) y capas de atencion global completa. Esta combinacion hibrida reduce el coste cuadratico al procesar secuencias largas en la mayoria de capas, reservando la atencion plena para un subconjunto. El autor de la cuantizacion senala que los tensores son identicos a los de Qwen4 y que la arquitectura subyacente puede mapearse a los nombres `qwen4_moe`, `linear_attention` y `full_attention` mediante un script (`agnes_fixcfg.py`) que renombra las claves de `config.json` sin modificar los pesos. El contenedor `.rad` ya incorpora esos nombres, por lo que funciona con Radiance 2.14.0 sin parches.

El proceso de cuantizacion aplica IQ3R-V4 a los expertos enrutados, un formato trellis de 3 bits con transformada FWHT-128, disenado para maximizar la fidelidad con muy baja profundidad de bits. El resto de tensores sigue el esquema de la variante IQR-V4. Ademas de la cuantizacion, el build incorpora expert offload (los expertos que no caben en VRAM se transmiten desde RAM del host) y decodificacion especulativa mediante una cabeza MTP injertada o un drafter DFlash2 entrenado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva sobre una arquitectura MoE con atencion hibrida.
- Decodificacion especulativa mediante cabeza MTP injertada o drafter DFlash2 entrenado, orientada a reducir latencia.
- Expert offload: los expertos enrutados pueden residir en RAM del host y transmitirse a VRAM bajo demanda, lo cual no anade capacidades nuevas al modelo pero si cambia el perfil de memoria.
- Mapeo de arquitectura compatible con Qwen4 (`qwen4_moe`, `linear_attention`, `full_attention`), lo que sugiere compatibilidad funcional con la pila de Qwen4.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingues especificas, vision, audio, modo de razonamiento o etiquetas think.

## Casos de uso

- **Inferencia local en GPUs AMD RDNA4 (p. ej. Radeon AI PRO R9700):** el contenedor `.rad` esta disenado para Radiance 2.14.0 sobre ROCm, de modo que permite servir un modelo MoE de gran tamano en dos R9700 sin depender de CUDA.
- **Escenarios con VRAM limitada y RAM abundante:** gracias al expert offload, el modelo puede ejecutarse en configuraciones donde solo una fraccion de los expertos cabe en VRAM; resulta adecuado para estaciones de trabajo con 64-128 GB de RAM y una o dos GPUs de 32-48 GB.
- **Servicios de generacion de texto con presupuesto de latencia ajustado:** la decodificacion especulativa (MTP/DFlash2) es relevante en endpoints interactivos donde cada token adicional de velocidad afecta a la experiencia de usuario.
- **Prototipado de arquitecturas hibridas de atencion:** el ejemplo de mapeo de `agnes_*` a `qwen4_*` sirve como caso de estudio para desarrolladores que quieran portar modelos con arquitecturas no estandar a motores que solo reconocen nombres conocidos.
- **Investigacion sobre cuantizacion trellis de 3 bits:** el build IQ3R-V4 es un punto de partida para evaluar la fidelidad de trellis+FWHT frente a bf16 en modelos MoE, comparando el KL publicado con el comportamiento observado.
- **Integracion con el ecosistema Qwen4:** al compartir nombres de arquitectura y tensores con Qwen4, puede reutilizarse en pipelines que ya esperan esos nombres de configuracion, siempre que el formato `.rad` sea soportado por el motor.
- **Despliegue en entornos comunitarios con requisitos de licencia Qwen:** la licencia `qwen-community-license` condiciona el uso; encaja en proyectos que ya operan bajo dicha licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cifras de velocidad (R9700, PCIe, Radiance 2.14.0) y la divergencia KL frente a bf16 estan "en progreso".

## Requisitos de hardware

- **VRAM estimada:** no disponible. El tamano en disco esperado es de aproximadamente 95 GB; con expert offload, el requisito de VRAM depende de cuantos expertos se mantengan residentes.
- **GPU recomendadas:** Radeon AI PRO R9700 (RDNA4) en configuracion 2x, segun el autor. El motor Radiance 2.14.0 esta orientado a ROCm y RDNA4; no se anuncia soporte para GPUs NVIDIA.
- **Cabida en GPU consumer:** el objetivo declarado es 2x R9700 mediante expert offload; no hay datos sobre GPUs consumer de gama inferior.
- **Opciones de despliegue:** Radiance 2.14.0 (motor requerido, formato `.rad`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- **Latencia y throughput:** no disponible (en progreso). Se emplea decodificacion especulativa para mejorar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-Radiance-IQ3R-V4 | no disponible | no disponible | no disponible | qwen-community-license | Contenedor `.rad` en HF (davetha), 0 descargas |
| Agnes-AI/Agnes-3.1-Pro (base) | no disponible | no disponible | no disponible | no disponible | Referenciado como modelo base en HF |
| Variante IQR-V4 del mismo autor | no disponible | no disponible | no disponible | no disponible | Mencionada en la model card del build actual como referencia |

No se dispone de datos suficientes para comparar con alternativas de terceros (Qwen4 u otros MoE del mismo rango). El propio autor senala que los tensores son identicos a los de Qwen4, lo que sugiere que los nombres de arquitectura de Qwen4 podrian servir como punto de comparacion, pero no se aportan cifras concretas.

## Limitaciones y advertencias

- **Build en progreso:** el autor indica explicitamente que el build esta "in progress"; el tamano en disco (~95 GB), la velocidad y la divergencia KL frente a bf16 aun no estan publicados. No deberia usarse en produccion sin validar estas cifras.
- **No es una publicacion oficial:** la ficha corresponde a un derivado comunitario (davetha); Agnes AI no avala la cuantizacion.
- **Requiere renombrado de configuracion:** Radiance 2.14.0 no reconoce los nombres nativos `agnes_moe`, `agnes_delta_attention` ni `agnes_global_attention`. El contenedor `.rad` ya lleva los nombres mapeados a Qwen4, pero cualquier proceso que reconstruya el contenedor desde el checkpoint original necesita ejecutar `agnes_fixcfg.py`.
- **Compromiso de calidad por cuantizacion:** los expertos enrutados estan cuantizados a 3 bits (IQ3R-V4), con ejemplos de expert offload; se espera cierta perdida de calidad respecto a bf16, aunque la magnitud no esta cuantificada.
- **Dependencia de un motor concreto:** el formato `.rad` liga el despliegue a Radiance y a ROCm/RDNA4; no hay portabilidad directa a vLLM, llama.cpp u Ollama.
- **Licencia restrictiva:** `qwen-community-license` (etiquetada como `other`) impone condiciones de uso que deben revisarse antes de un despliegue comercial.
- **Idiomas no documentados:** la model card no declara que idiomas soporta el modelo base.
- **Sin datos de sesgo ni de alucinacion:** no se proporciona informacion sobre sesgos conocidos, tasas de alucinacion o comportamiento en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Agnes-3.1-Pro-Radiance-IQ3R-V4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
