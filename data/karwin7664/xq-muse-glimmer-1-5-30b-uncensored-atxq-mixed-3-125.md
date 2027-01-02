# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-3.125

## Resumen

`XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-3.125` es un punto de control GGUF v3 cuantizado con el esquema XQ v4.0 del modelo denso `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (27.854.794.240 parametros segun los metadatos del Hub). Lo publica el usuario karwin7664 y esta orientado a ejecutarse con el motor CUDAXceed y sus forks especificos por arquitectura de GPU (Turing, Ampere, Ada, Hopper, Blackwell, Volta).

El objetivo del cuantizado es reducir un modelo de 30B a un checkpoint de clase 12 GB mediante 3,125 bpw con calibracion de 208 grupos en el esquema ATXQ v2 (GPTAQ + BCD + LA-4). La model card declara 11,147 GiB de fichero y 10,10 GiB de VRAM de inferencia, con `token_embd.weight` en Q8_0 (~1,33 GiB) residiendo en RAM del host mediante un gather de filas en O(1).

Es relevante para quien quiera ejecutar un modelo denso de 30B sin censura en GPU de consumo o de gama media con cuantizacion agresiva, pero conviene tener en cuenta que el repositorio no tiene descargas ni likes, que la model card esta incompleta (se corta en la seccion de verificacion) y que el soporte depende de un ecosistema de inferencia propio y no de vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `dense`; arquitectura interna no detallada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ATXQ v2 Mixed a 3,125 bpw con calibracion de 208 grupos (GPTAQ + BCD + LA-4); `token_embd.weight` en Q8_0 |
| Idiomas soportados | Ingles, coreano, chino simplificado y japones |
| Licencia | Apache-2.0 (LICENSE preservado del modelo base) |
| Formato de pesos | GGUF v3 (repo de 12,0 GB; fichero declarado de 11,147 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27,85 mil millones de parametros. Esta ficha es un derivado cuantizado por karwin7664: no se ha reentrenado ni ajustado, sino convertido con la herramienta XQ a un formato GGUF v3 compatible con CUDAXceed. El esquema de cuantizacion combina tres mecanismos declarados en la model card: GPTAQ (aproximacion cuadratica de la cuantizacion de grupo), BCD (block/cluster decomposition) y LA-4, con 208 grupos de calibracion y una tasa media de 3,125 bits por peso.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o reasoning reinforcement en el modelo base. La model card original de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` no se incluye en la informacion disponible. El detalle tecnico del codec VTQ 1.0 y del cuantizador XQ v4.0 esta en el repositorio del autor (enlace en el ultimo apartado).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Idiomas: ingles, coreano, chino simplificado y japones.
- Modelo denso, sin enrutado MoE, por lo que cada token pasa por todos los parametros.
- Variante "uncensored": el modelo base esta afinado para reducir rechazos; no se documenta hasta que punto.
- Compatible con endpoints tipo OpenAI según la etiqueta `endpoints_compatible` del Hub.
- Ejecutable en los dos sentidos con los motores CUDAXceed: hub unificado y forks por arquitectura (Turing, Ampere, Ada, Hopper, Blackwell y Volta).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecución local en GPU de consumo: con 10,10 GiB de VRAM declarados, cabe en RTX 3080 12 GB, RTX 3090, RTX 4070 Ti Super, RTX 4080/5080 16 GB y RTX 4090, que es justamente el nicho para el que se disena el checkpoint.
- Despliegue en servidores con GPUs profesionales de gama media: A100 40 GB, H100, L40S o RTX 6000 Ada pueden ejecutar el checkpoint con holgura y usar la VRAM sobrante para KV cache y batching.
- Prototipado multilingue en ingles, coreano, chino y japones: permite desarrollar asistentes de chat en esos cuatro idiomas sin depender de APIs externas.
- Fine-tuning experimental y ablaciones: el formato GGUF v3 cuantizado no es ideoneo para fine-tuning, pero sirve para comparar la perdida por cuantizacion frente al base fp16 en tareas especificas.
- Despliegues personales "sin filtros": la variante uncensored encaja en proyectos donde los filtros de seguridad del modelo base bloquean la generacion, con las advertencias legales y de contenido del ultimo apartado.
- Pruebas de inferencia en entornos con CUDAXceed: util para validar forks especificos por arquitectura (por ejemplo TuringXceed-Dense o AdaXceed-Dense) antes de pasar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se corta en la seccion de verificacion en silicio ("Checkpoint Specification & Live Silicon Verificati"), por lo que no hay cifras de perplejidad, MMLU, HumanEval ni de perdida frente al modelo base.

## Requisitos de hardware

- VRAM estimada: 10,10 GiB declarados por la model card para el checkpoint; el fichero pesa 11,147 GiB. `token_embd.weight` (~1,33 GiB, Q8_0) se queda en RAM del host, no en VRAM.
- GPU recomendadas: cualquiera de las arquitecturas soportadas por CUDAXceed (sm_61 a sm_121a, segun la tabla del repositorio); para las que existen forks nativos y compatibles (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- GPU de consumo: cabe en tarjetas de 12 GB o mas (RTX 3080 12 GB, RTX 4070 Ti Super 16 GB, RTX 4080/5080, RTX 4090). En 12 GB queda poco margen para KV cache; conviene contexto corto o batch 1.
- Despliegue: solo CUDAXceed y sus forks por arquitectura segun la informacion disponible; no se menciona soporte en llama.cpp, vLLM, TGI ni Ollama. La libreria declarada en el Hub es `cudaxceed`.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se listan modelos comparables con datos de rendimiento, y la model card no incluye tabla de comparativas. El propio modelo base (`OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`) es el unico termino de referencia, y no se ha facilitado su ficha completa.

## Limitaciones y advertencias

- Repositorio recien publicado (creado el 1 de enero de 2027, una sola actualizacion el mismo dia), con 0 descargas y 0 likes: no hay evidencia de comunidad ni de validacion independiente.
- Model card incompleta: corta en la seccion de verificacion en silicio, de modo que no constan mediciones de calidad ni de perdida frente al modelo base.
- Cuantizacion muy agresiva a 3,125 bpw: es esperable una degradacion frente al modelo fp16 en tareas sensibles, aunque no se cuantifica.
- Modelo etiquetado como "uncensored": riesgo alto de generar contenido de moderacion dudosa en productos orientados al publico. Recomendado filtrado propio y revision de cumplimiento legal antes de exponerlo a usuarios finales.
- No hay informacion sobre sesgos, seguridad, contenido sensible ni toxicidad del modelo base.
- Ventana de contexto desconocida: no se puede planificar uso en tareas que requieran contexto largo.
- Solo cuatro idiomas: ingles, coreano, chino y japones. No se documenta el rendimiento en castellano.
- Licencia Apache-2.0 declarada: permite uso comercial, pero conviene revisar el LICENSE exportado del repositorio y, sobre todo, la licencia del modelo base (no se ha confirmado aqui).
- Dependencia de un motor de inferencia propio del autor (CUDAXceed): no es interoperable con el ecosistema mainstream de GGUF, lo que complica el mantenimiento a largo plazo y la portabilidad.
- Riesgo de sobreajuste de la cuantizacion a una arquitectura GPU concreta: los forks son "Primary" o "Compatible" segun `src/arch/execution_tier.h`, pero no se publican tablas de latencia por tarjeta.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-3.125
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio del motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del motor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repositorio del cuantizador XQ / VTQ: https://github.com/wjsghk7664/XQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense · https://github.com/wjsghk7664/VoltaXceed-Dense
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X del autor: https://x.com/CudaXceed
- Página de patrocinio: https://github.com/sponsors/wjsghk7664
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-3.125
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
