# Kukurudza-Viktoria/mamaylm-ua-math-pot-lora

## Resumen

mamaylm-ua-math-pot-lora es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por Kukurudza-Viktoria sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros adaptada al búlgaro y otros idiomas por el INSAIT Institute. El nombre del repositorio sugiere un ajuste orientado a matematicas en ucraniano ("ua-math-pot"), aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste.

El artefacto es un adaptador LoRA (pesos delta), no un modelo completo: el repositorio ocupa 0,2 GB y requiere cargar el modelo base para funcionar. Se entrenó con la libreria Unsloth, que acelera el ajuste fino de modelos Gemma 3 aproximadamente el doble, y se exportó en formato safetensors compatible con transformers y text-generation-inference.

Su relevancia es limitada y experimental: no tiene descargas ni interacciones, la model card es minima (sin benchmarks, sin descripcion del dataset, sin instrucciones de uso) y el idioma declarado en los metadatos es "en", lo que contradice el sufijo "ua" del nombre. Debe tratarse como un experimento de ajuste fino, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), adaptador LoRA sobre el modelo base |
| Parametros totales | 4.000 millones (heredados del modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta contextos largos, pero la cifra concreta no se documenta aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales de Gemma 3, no documentadas en esta ficha) |
| Idiomas soportados | "en" segun los metadatos de Hugging Face; el nombre sugiere ucraniano; el modelo base esta orientado a bulgaro e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 de Google con 4.000 millones de parametros y arquitectura transformer decoder-only, ajustado por INSAIT para el búlgaro y el ingles. Sobre esa base, Kukurudza-Viktoria realizo un ajuste fino supervisado con LoRA mediante Unsloth y TRL, segun las etiquetas del repositorio (unsloth, trl, gemma3). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni hiperparametros del LoRA (rango, alpha, modulos objetivo).

La unica innovacion tecnica declarada es el uso de Unsloth para un entrenamiento "2x mas rapido". El nombre del repositorio apunta a un ajuste en matematicas para ucraniano, pero no hay evidencia en la model card de que el dataset sea efectivamente matematico ni ucraniano. El repositorio solo contiene el adaptador (0,2 GB), por lo que la inferencia exige fusionar o cargar el LoRA junto al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 3 4B IT.
- Razonamiento matematico: presumiblemente reforzado por el ajuste, aunque no hay evaluacion publicada que lo confirme.
- Soporte multilingue limitado: el modelo base cubre bulgaro e ingles; el ajuste podria anadir ucraniano, sin verificacion documentada.
- Conversacion multi-turno: el modelo base es una variante IT (instruction-tuned).
- Tool calling y function calling: no documentado para este adaptador; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades de vision: no documentadas (Gemma 3 incluye variantes multimodales, pero esta ficha no confirma que el modelo base 4B IT las herede).
- Modo thinking: no documentado.

## Casos de uso

- Experimentacion academica con LoRA: el adaptador sirve como ejemplo de ajuste fino de Gemma 3 con Unsloth y TRL para investigadores que quieran replicar el pipeline en sus propios datasets.
- Prototipado de tutoria matematica en ucraniano: si el ajuste cumple lo que sugiere el nombre, podria emplearse para resolver y explicar problemas aritmeticos o algebraicos basicos, siempre con validacion humana.
- Generacion de ejercicios matematicos: util para crear bancos de problemas en ucraniano en entornos educativos, con revision posterior por parte de docentes.
- Base para nuevos ajustes: al ser un adaptador pequeno (0,2 GB), es un punto de partida barato para experimentar con tecnicas de merging o DPO sobre el mismo modelo base.
- Evaluacion comparativa de adaptadores: sirve para medir el impacto de un SFT ligero sobre MamayLM-Gemma-3-4B-IT en tareas de matematicas frente al modelo base sin ajustar.
- Despliegue en entornos con recursos limitados: al combinarse con el modelo base de 4B, puede ejecutarse en una unica GPU consumer tras cuantizacion, aunque el rendimiento real no esta documentado.
- Investigacion sobre sesgos linguisticos: permite estudiar como un ajuste con etiqueta "ua" sobre una base orientada a bulgaro afecta al rendimiento entre idiomas eslavos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 4B, la VRAM depende del modelo base. En fp16 se necesitan aproximadamente 8-9 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits (GGUF Q4_K_M) baja a unos 3-4 GB.
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegues concurrentes en fp16; RTX 4090 o RTX 3090 para uso individual en fp16.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion agresiva, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (con soporte LoRA), text-generation-inference, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mamaylm-ua-math-pot-lora | 4B (base) + LoRA | no disponible | apache-2.0 | Adaptador experimental sin benchmarks ni documentacion de dataset |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible en esta ficha | no disponible en esta ficha | Modelo base sin el ajuste; referencia directa para medir el efecto del LoRA |
| google/gemma-3-4b-it | 4B | contexto largo (cifra no confirmada aqui) | Gemma Terms of Use | Modelo original de Google, mas documentado y con evaluaciones publicas |
| Qwen2.5-Math-7B | 7B | 4.096 tokens (ampliable) | Apache 2.0 | Alternativa especializada en matematicas, con benchmarks publicados y mayor tamano |

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describe el dataset, los hiperparametros del LoRA ni el proceso de evaluacion, lo que impide reproducir el ajuste.
- Incoherencia de idioma: los metadatos declaran "en" mientras el nombre sugiere ucraniano y el modelo base esta orientado a bulgaro; el rendimiento real por idioma es desconocido.
- Riesgo de alucinacion: sin benchmarks, no hay evidencia de que el ajuste matematico mejore la fiabilidad del modelo base; en tareas matematicas la alucinacion de resultados es un riesgo alto.
- Sin evaluacion de sesgos: no se ha publicado ningun analisis de sesgos, toxicidad o robustez.
- Licencia: el adaptador es apache-2.0, pero el uso comercial esta condicionado por la licencia del modelo base Gemma 3 (Gemma Terms of Use), que impone restricciones adicionales y obligaciones de atribucion.
- Sin senal de adopcion: cero descargas y cero likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Fecha de creacion anomala (2026-12-09) en los metadatos, lo que sugiere posible error de registro o de sincronizacion.
- No apto para produccion sin una evaluacion propia exhaustiva sobre el dominio objetivo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kukurudza-Viktoria/mamaylm-ua-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- TRL (libreria de ajuste fino): https://github.com/huggingface/trl
- Gemma 3 (familia de modelos): https://huggingface.co/google/gemma-3-4b-it
