# ghostinthekernel/Anything-3.5-14B-LoRA

## Resumen

Anything-3.5-14B-LoRA es un adaptador LoRA de ajuste fino (fine-tuning) publicado por el usuario ghostinthekernel sobre el modelo base mlabonne/Qwen3-14B-abliterated, que a su vez deriva de Qwen3-14B. El repositorio contiene unicamente los pesos del adaptador LoRA (0,3 GB), no el modelo completo, por lo que para su uso es necesario cargar el modelo base y aplicar el adaptador encima. La model card es extremadamente escueta y no documenta el dataset, el objetivo del ajuste ni los hiperparametros empleados.

El modelo se enmarca en la familia Qwen3, una arquitectura transformer densa de 14.000 millones de parametros desarrollada originalmente por Alibaba. La variante "abliterated" del modelo base implica que se han eliminado o atenuado los mecanismos de rechazo (refusal) del modelo original, lo que cambia sustancialmente el comportamiento en materia de seguridad y alineamiento. El ajuste fino se realizo con Unsloth, una libreria optimizada para entrenamiento de bajo coste en memoria.

Su relevancia es limitada y muy nicho: se trata de un adaptador comunitario sin descargas ni interacciones, con documentacion minima y sin benchmarks publicados. Resulta util unicamente como ejemplo de flujo de trabajo LoRA sobre Qwen3-14B o para experimentacion interna, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptador LoRA sobre modelo base |
| Parametros totales | 14 000 millones (modelo base); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mlabonne/Qwen3-14B-abliterated, un transformer denso decoder-only de la familia Qwen3 con 14.000 millones de parametros. La version "abliterated" del modelo base ha sido modificada para suprimir las respuestas de rechazo, lo que afecta directamente al comportamiento del modelo ajustado. El entrenamiento del adaptador se realizo con Unsloth, segun indica la model card, que menciona un entrenamiento "2x mas rapido" gracias a dicha libreria, pero no aporta detalles sobre el numero de tokens, la composicion del dataset, la duracion del entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

No se documenta ninguna innovacion tecnica adicional mas alla del uso de LoRA y Unsloth. No hay informacion sobre la estrategia de enmascaramiento, el rango del adaptador, la tasa de aprendizaje ni los datos concretos empleados para el ajuste. La ausencia de esta informacion impide evaluar la calidad o el proposito real del fine-tuning.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-14B.
- Razonamiento y conocimiento general, sujeto a las capacidades del modelo base.
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles.
- Modo thinking: no documentado; el modelo base Qwen3 lo incorpora, pero no se confirma su conservacion tras el ajuste.
- Vision y audio: no disponibles.

## Casos de uso

- Experimentacion con adaptadores LoRA: sirve como ejemplo practico de como aplicar un adaptador sobre Qwen3-14B-abliterated usando Unsloth y transformers, util para desarrolladores que quieran replicar el flujo de trabajo.
- Investigacion sobre alineamiento y refusal: al partir de una variante abliterated, permite estudiar como el ajuste fino afecta a los mecanismos de rechazo del modelo base en entornos controlados de laboratorio.
- Prototipado interno de asistentes conversacionales en ingles: para pruebas de concepto donde no se requiera garantia de calidad ni documentacion exhaustiva.
- Generacion de texto creativo en ingles: el modelo puede producir texto narrativo o divulgativo, aunque sin benchmarks que avalen su calidad frente al base.
- Base para nuevos ajustes finos: el adaptador puede servir como punto de partida para iteraciones posteriores con datasets propios.
- Evaluacion comparativa de tecnicas de entrenamiento: permite medir el impacto de Unsloth frente a otros metodos en tareas concretas, siempre que se disponga del modelo base y de un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0,3 GB y puede cargarse en cualquier GPU con memoria suficiente para el modelo base.
- El modelo base Qwen3-14B en precision fp16 requiere aproximadamente 28 GB de VRAM; en cuantizacion de 8 bits, unos 14-16 GB; en 4 bits, unos 8-10 GB.
- GPU recomendadas para el modelo base completo en fp16: A100 40 GB, H100 80 GB, L40S 48 GB.
- En GPU de consumo: una RTX 4090 (24 GB) puede ejecutar el modelo base en 8 bits o 4 bits; una RTX 3090 (24 GB) o RTX 4080 (16 GB) requieren cuantizacion agresiva.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte LoRA, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anything-3.5-14B-LoRA | 14B (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas | Adaptador sin documentacion ni benchmarks |
| Qwen3-14B (original) | 14B | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado | Modelo base oficial con documentacion completa |
| mlabonne/Qwen3-14B-abliterated | 14B | no disponible en esta ficha | apache-2.0 | Hugging Face | Variante sin refusal, base de este adaptador |
| Llama 3.1 8B | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face, muy extendido | Alternativa de menor tamano y licencia mas restrictiva |

## Limitaciones y advertencias

- La model card no documenta el dataset ni el objetivo del ajuste, lo que impide conocer que comportamiento se ha modificado respecto al modelo base.
- Al derivar de una variante abliterated, el modelo presenta una supresion de los mecanismos de rechazo, con el consiguiente riesgo de generar contenido inapropiado, ofensivo o inseguro.
- Riesgo elevado de alucinacion, agravado por la falta de evaluacion publicada.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la variante abliterated pueden tener condiciones adicionales que deben revisarse antes de un despliegue productivo.
- Sin descargas ni interacciones en Hugging Face, no hay evidencia de uso real ni de calidad contrastada.
- No apto para produccion sin una evaluacion exhaustiva propia y sin un filtrado de seguridad adicional.
- El adaptador requiere cargar el modelo base completo, lo que implica los mismos requisitos de hardware que Qwen3-14B.

## Enlaces

- Hugging Face: https://huggingface.co/ghostinthekernel/Anything-3.5-14B-LoRA
- Modelo base: https://huggingface.co/mlabonne/Qwen3-14B-abliterated
- Unsloth: https://github.com/unslothai/unsloth
