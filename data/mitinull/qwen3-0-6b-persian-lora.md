# mitinull/qwen3-0.6b-persian-lora

## Resumen
El adaptador Qwen3-0.6B Persian LoRA es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3-0.6B, publicado por el usuario mitinull en Hugging Face. Su objetivo es adaptar un modelo de 0,6 mil millones de parametros a instrucciones en persian (codigo de idioma `fa`), mediante un entrenamiento supervisado (SFT) sobre un subconjunto de 2.500 ejemplos del dataset amiralifirouzi/Persian-SFT-102K.

Se trata de un experimento de bajo coste: LoRA de rango 8, un solo epoch y una longitud maxima de secuencia de 512 tokens. No es un modelo autonomo, sino un adaptador (formato PEFT) que necesita cargarse junto a los pesos del modelo base. El propio autor indica en la model card que la evaluacion fue sobre un conjunto pequeno de prompts y que los resultados variaron segun el prompt, sin establecerse una mejora generalizada en persian ni una retencion completa de las capacidades en ingles.

Su relevancia ahora es limitada y fundamentalmente practica: sirve como ejemplo minimo reproducible de adaptacion linguistica de un modelo compacto y como punto de partida para experimentacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer simetrico del modelo base Qwen/Qwen3-0.6B; q_proj y v_proj como modulos objetivo |
| Parametros totales | No disponible en la documentacion del adaptador (el modelo base Qwen3-0.6B tiene 0,6B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (contexto del modelo base: no disponible) |
| Tipos de cuantizacion | No disponible para el adaptador (el modelo base admite cuantizacion, pero no se documenta aqui) |
| Idiomas soportados | Persian (`fa`); entrene con ejemplos en persian |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato PEFT/LoRA (carga con la libreria peft) |

## Arquitectura y entrenamiento
El adaptador usa Low-Rank Adaptation (LoRA) con rango 8, alpha 16 y dropout 0,05, aplicado sobre las proyecciones q_proj y v_proj del modelo base Qwen/Qwen3-0.6B. Se entreno durante 1 epoch con tasa de aprendizaje 0,0002 y longitud maxima de secuencia de 512 tokens, mediante SFT sobre 2.500 ejemplos en persian extraidos del dataset amiralifirouzi/Persian-SFT-102K. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion adicionales como RLHF o DPO.

La innovacion tecnica es limitada: se trata de una adaptacion de bajo rango y bajo coste, sin cambios en la arquitectura base. El propio autor advierte que la evaluacion se realizo sobre un conjunto pequeno de prompts en persian e ingles y que los resultados variaron segun el prompt, sin evidencia de una mejora general ni de retencion completa del rendimiento en ingles.

## Capacidades
- Generacion de texto conversacional en persian, derivada del modelo base Qwen3-0.6B.
- SFT sobre instrucciones en persian: el adaptador ajusta el modelo base para responder a instrucciones en ese idioma.
- Capacidades del modelo base heredadas (razonamiento, codigo, matematicas, etc.): no documentadas en la model card del adaptador y su retencion tras el ajuste no esta garantizada.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el modelo base las tiene, pero el adaptador solo se entreno en persian y el autor no garantiza la retencion del ingles.

## Casos de uso
- Experimentacion academica en adaptacion linguistica: sirve para reproducir y extender un pipeline LoRA sobre un modelo compacto con datos en persian.
- Base para prototipos de chat en persian: permite validar rapidamente un flujo de conversacion en persian antes de invertir en ajustes mayores.
- Estudio de olvido catastrofico: util para medir como un ajuste de rango 8 sobre persian afecta a las capacidades en ingles del modelo base.
- Evaluacion de datasets: permite comprobar la calidad de Persian-SFT-102K como fuente de instrucciones en persian antes de usarla en entrenamientos a mayor escala.
- Investigacion en eficiencia de adaptadores: como referencia de configuracion minima (rango 8, 1 epoch, 2.500 ejemplos) frente a configuraciones mas costosas.
- Demostraciones de bajo coste en entornos con restricciones de VRAM: al cargar el modelo base de 0,6B junto al adaptador, puede ejecutarse en GPUs de consumo, aunque no se documentan benchmarks ni latencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica unicamente que la evaluacion se realizo sobre un conjunto pequeno de prompts en persian e ingles con resultados variables, sin datos numericos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,6B es pequeno y en precision FP16 requeriria del orden de 1,2-1,5 GB de pesos (estimacion orientativa, no documentada en la model card).
- GPU recomendadas: no disponibles; al ser un modelo compacto, es ejecutable en GPUs de consumo, pero no se documentan pruebas.
- Opciones de despliegue: carga mediante la libreria peft (bloque `PEFT` de la libreria transformers); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mitinull/qwen3-0.6b-persian-lora (adaptador) | LoRA r=8 sobre 0,6B | 512 (entrenamiento) | No disponible | HF, 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | No disponible en esta ficha | HF |
| Otros adaptadores LoRA en persian | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con adaptadores equivalentes en persian.

## Limitaciones y advertencias
- El adaptador es experimental y fruto de un ajuste minimo (2.500 ejemplos, 1 epoch); no hay evidencia de mejora general en persian.
- El autor advierte de que la retencion de capacidades en ingles no esta garantizada.
- No se documenta la licencia, lo que impide determinar si el uso comercial esta permitido.
- La evaluacion se limito a un conjunto pequeno de prompts; no hay benchmarks estandar ni pruebas reproducibles.
- La longitud de secuencia de entrenamiento es de 512 tokens, lo que limita el alcance de las instrucciones vistas durante el ajuste.
- No se documentan sesgos, tasa de alucinacion ni riesgos especificos, pero aplican los del modelo base, no evaluados aqui.
- Requiere cargar el modelo base Qwen/Qwen3-0.6B ademas del adaptador; no es un modelo autonomo.
- Robustez en produccion no demostrada: no se documentan latencias, throughput ni pruebas de estres.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/mitinull/qwen3-0.6b-persian-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
