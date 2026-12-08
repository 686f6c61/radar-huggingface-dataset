# nastyashopska/MamayLM-4B-uk-math-pot-lora

## Resumen

MamayLM-4B-uk-math-pot-lora es un ajuste fino mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de lenguaje de 4.000 millones de parametros basado en la arquitectura Gemma 3 de Google. El ajuste lo ha publicado el usuario nastyashopska en Hugging Face, aparentemente orientado a tareas de matematicas (el sufijo "math-pot" sugiere un entrenamiento sobre problemas matematicos, posiblemente en ucraniano o con datos de ese ambito, aunque la model card no lo detalla). El repositorio tiene un tamano de 0,2 GB, lo que es coherente con un adaptador LoRA y no con los pesos completos del modelo base.

La relevancia de esta publicacion es limitada: se trata de un experimento de ajuste fino de un modelo pequeno con licencia Apache 2.0, sin documentacion tecnica sobre el dataset, el proceso de entrenamiento ni evaluaciones. No hay descargas ni likes, y la model card es practicamente un placeholder generado por Unsloth. Para un desarrollador o investigador, el interes principal esta en el modelo base (MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por INSAIT Institute y especializado en bulgaro) y en la tecnica de ajuste con Unsloth, mas que en este adaptador concreto.

El modelo hereda las capacidades de Gemma 3 4B: ventana de contexto amplia (128.000 tokens en el modelo original), soporte multilingue y capacidad de generacion de texto e instrucciones. Sin embargo, la model card declara unicamente el idioma ingles, lo que contradice el origen bulgaro del modelo base y sugiere que el ajuste se hizo sobre datos en ingles o que la metadata es incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino con LoRA |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Gemma 3 4B soporta hasta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; el modelo base admite cuantizacion GGUF/bitsandbytes) |
| Idiomas soportados | en (segun metadata); el modelo base soporta multiples idiomas, incluido bulgaro |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA sobre MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un fine-tuning del Gemma 3 4B de Google. La arquitectura subyacente es un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, disenada para eficiencia en contextos largos. El adaptador se entreno con Unsloth, una libreria que optimiza el entrenamiento de modelos grandes mediante kernels personalizados y reduccion de memoria, y con TRL (Transformer Reinforcement Learning) de Hugging Face.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni la configuracion exacta del LoRA (rango, alpha, modulos objetivo). El nombre "uk-math-pot" sugiere un dataset de matematicas en ucraniano ("uk" es el codigo ISO de ucraniano), pero la model card no lo confirma y la metadata declara solo ingles. No hay innovaciones tecnicas documentadas mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto e instrucciones, heredadas del modelo base Gemma 3 4B IT.
- Razonamiento matematico basico, presumiblemente reforzado por el ajuste fino (el nombre del modelo lo sugiere, aunque no hay evaluacion que lo confirme).
- Soporte multilingue heredado del modelo base, aunque la metadata declara solo ingles.
- Capacidad de seguir instrucciones conversacionales multi-turno.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think) en este adaptador concreto; el modelo base Gemma 3 IT si soporta instrucciones y conversacion.
- No se documenta soporte de vision ni audio en este adaptador.

## Casos de uso

- Experimentacion academica con tecnicas de ajuste fino: el adaptador sirve como ejemplo de como aplicar LoRA con Unsloth sobre un modelo Gemma 3 4B, util para investigadores que quieran replicar el pipeline.
- Prototipado de asistentes matematicos en ucraniano o ingles: si el ajuste funciona como sugiere el nombre, podria usarse para resolver problemas aritmeticos o algebraicos sencillos en un entorno controlado, siempre con validacion humana.
- Generacion de texto en ingles para tareas generales: al heredar el modelo base, puede redactar, resumir y responder preguntas, aunque sin ventajas claras frente al modelo original.
- Base para nuevos ajustes finos: al ser un adaptador LoRA ligero (0,2 GB), es facil de combinar o continuar entrenando con datasets especificos.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un ajuste fino pequeno sobre un modelo base en tareas de matematicas.
- Docencia y demostraciones: por su tamano reducido y licencia permisiva, puede desplegarse en entornos educativos para mostrar el funcionamiento de un modelo ajustado.
- No se recomienda para produccion sin una evaluacion previa exhaustiva, dado que no hay benchmarks ni documentacion del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B requiere aproximadamente 8-10 GB en FP16 y unos 3-4 GB en cuantizacion de 4 bits. El adaptador LoRA anade una sobrecarga minima (menos de 1 GB).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para FP16; GPUs con 6-8 GB de VRAM pueden ejecutar versiones cuantizadas a 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) usando cuantizacion; en FP16 se recomienda 12 GB o mas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (requiere fusionar el adaptador con el modelo base), llama.cpp u Ollama (tras convertir a GGUF), TGI (text-generation-inference) si se fusionan los pesos.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion. Un modelo de 4B en una RTX 4090 suele generar decenas de tokens por segundo en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-pot-lora | 4B (base) + LoRA | no disponible (base: 128k) | Apache 2.0 | Hugging Face, 0 descargas | Adaptador sin documentacion ni benchmarks |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | 128k | Apache 2.0 | Hugging Face | Modelo base, especializado en bulgaro, con model card completa |
| google/gemma-3-4b-it | 4B | 128k | Gemma license (uso comercial permitido con restricciones) | Hugging Face, ampliamente usado | Modelo original de Google, multilingue, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3B | 32k | Apache 2.0 | Hugging Face | Alternativa pequena con buen rendimiento en matematicas y codigo |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, hiperparametros y evaluacion; no se puede verificar la calidad del ajuste.
- Riesgo elevado de alucinacion y de respuestas incorrectas en matematicas, ya que no hay benchmarks que respalden la mejora.
- La metadata declara solo ingles, pero el nombre sugiere ucraniano; posible inconsistencia que afecta al soporte real de idiomas.
- El modelo base MamayLM esta especializado en bulgaro; el ajuste puede haber degradado capacidades multilingues o de otro tipo (olvido catastrofico).
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 3 conviene revisar los terminos de la licencia original de Google, que pueden imponer restricciones adicionales.
- El repositorio solo contiene el adaptador LoRA (0,2 GB); para usarlo hay que cargar el modelo base por separado y aplicar PEFT, lo que anade complejidad al despliegue.
- Sin descargas ni validacion de la comunidad: no hay evidencia de que el modelo funcione segun lo esperado.
- No apto para produccion sin una evaluacion independiente y sin fusionar y validar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nastyashopska/MamayLM-4B-uk-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Gemma 3 de Google: https://huggingface.co/google/gemma-3-4b-it
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
