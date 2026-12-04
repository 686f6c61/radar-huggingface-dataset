# gillmayo/Llama-3.2-3B-saying-is-not-feeling-adapters

## Resumen

Llama-3.2-3B-saying-is-not-feeling-adapters es un repositorio de adaptadores (adapters) para el modelo base Llama 3.2 3B, publicado por el usuario gillmayo en Hugging Face. Por el nombre del repositorio y por su naturaleza de "adapters", se trata de pesos de ajuste fino (probablemente del tipo LoRA o similar) que se aplican sobre el modelo preentrenado original de Meta, no de un modelo completo con pesos propios. El nombre sugiere un ajuste orientado a un comportamiento conversacional concreto relacionado con la distincion entre lo que se dice y lo que se siente, aunque la model card no aporta ninguna descripcion funcional.

La relevancia de este repositorio es muy limitada: no tiene descargas ni likes, la model card esta practicamente vacia (solo contiene la etiqueta de licencia), no se declaran idiomas soportados ni pipeline, y no se documenta el proceso de entrenamiento, los datos utilizados ni los hiperparametros. Cualquier evaluacion tecnica seria del adaptador requeriria inspeccionar los ficheros del repositorio y ejecutar pruebas comparativas contra el modelo base, algo que no puede hacerse con la informacion disponible.

Por tanto, esta ficha describe el modelo base subyacente (Llama 3.2 3B) como referencia arquitectonica y documenta explicitamente que los datos especificos del adaptador no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre Llama 3.2 3B (transformer decoder-only del modelo base); tipo exacto de adaptador no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base Llama 3.2 3B tiene 3.210 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo base soporta 131.072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | No disponible (repositorio de adaptadores; el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores para Llama 3.2 3B, un transformer decoder-only de Meta con 3.210 millones de parametros, atencion con RoPE y una ventana de contexto nativa de 131.072 tokens (con soporte de grupos de atencion agrupada, GQA, en el modelo base). El modelo base fue entrenado con datos multilingues y ajustado con RLHF y DPO para alineamiento conversacional.

Sin embargo, no hay informacion sobre el adaptador en si: se desconoce si es LoRA, QLoRA, un adaptador de tipo bottleneck o un ajuste completo, cuantos parametros entrena, que rango y alpha utiliza, sobre que dataset se entreno, cuantos pasos, con que learning rate ni si se aplico alguna tecnica de alineamiento adicional. La model card no incluye ninguna seccion de entrenamiento. Tampoco se documenta ninguna innovacion tecnica propia del adaptador.

## Capacidades

- Las capacidades del adaptador no estan documentadas en la informacion disponible.
- Hereda, en principio, las capacidades del modelo base Llama 3.2 3B: generacion de texto, razonamiento basico, generacion de codigo, matematicas sencillas y comprension multilingue (el modelo base cubre oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Soporte de tool calling y function calling: disponible en el modelo base, no verificado en el adaptador.
- Soporte de agentes y razonamiento multi-paso: disponible en el modelo base, no verificado en el adaptador.
- Capacidades multilingues: no declaradas para el adaptador.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de adaptadores de bajo rango: el caso de uso mas realista es servir como objeto de estudio para quien quiera reproducir o auditar un ajuste fino sobre Llama 3.2 3B; se cargaria el adaptador sobre el modelo base con la libreria PEFT y se compararian respuestas contra el modelo sin adaptar.
- Prototipado de comportamiento conversacional especifico: si el adaptador entrena un estilo de respuesta concreto (sugerido por el nombre), podria probarse en un entorno controlado de generacion de dialogos, midiendo la desviacion respecto al modelo base.
- Investigacion sobre alineamiento y expresion emocional: el nombre del repositorio apunta a una tematica de distincion entre declaracion y sentimiento, lo que lo hace candidato para experimentos academicos sobre como los adaptadores modifican el tono y la honestidad expresiva del modelo.
- Pruebas de regresion de pipelines PEFT: util como caso de prueba en herramientas que cargan adaptadores dinamicos, verificando compatibilidad de versiones de transformers y peft.
- Fine-tuning incremental sobre el adaptador: partir de estos pesos como inicializacion para un ajuste posterior sobre Llama 3.2 3B, siempre que se documente previamente su comportamiento.
- Docencia y demostraciones: ejemplo de publicacion de adaptadores en Hugging Face para ilustrar buenas y malas practicas de documentacion de model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base Llama 3.2 3B en FP16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM en cuantizacion de 8 bits: aproximadamente 3,5 GB; en 4 bits: aproximadamente 2 GB.
- El adaptador anade un consumo minimo adicional (depende de su rango, no disponible).
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 sin problema en FP16; en 4 bits cabe en GPUs de 6-8 GB.
- GPU de datacenter: A100, H100 y L40S sobredimensionadas para este tamano, utiles solo para servir muchas peticiones concurrentes.
- Opciones de despliegue: transformers con peft para cargar el adaptador, vLLM con soporte de adaptadores LoRA, TGI, llama.cpp y Ollama (estos dos ultimos requieren fusionar el adaptador con el modelo base previamente).
- Latencia y throughput: no disponibles para el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-3B-saying-is-not-feeling-adapters | Adaptador sobre 3,2 B | No disponible | llama3.2 | Hugging Face, 0 descargas |
| Llama 3.2 3B (base) | 3,21 B | 131.072 tokens | llama3.2 | Ampliamente disponible |
| Qwen2.5 3B | 3,09 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Ampliamente disponible |
| Phi-3.5-mini | 3,8 B | 128.000 tokens | MIT | Ampliamente disponible |

La comparacion relevante es contra el propio modelo base: el adaptador no aporta informacion verificable que permita situarlo frente a alternativas. Qwen2.5 3B y Phi-3.5-mini se incluyen como referencia de la misma categoria de tamano, con licencias mas permisivas (Apache 2.0 y MIT) que la licencia Llama 3.2.

## Limitaciones y advertencias

- La model card esta vacia salvo la etiqueta de licencia: no hay informacion sobre datos de entrenamiento, objetivo, hiperparametros ni evaluacion.
- Riesgo elevado de comportamiento no documentado: al no conocerse el dataset de ajuste, no puede descartarse la introduccion de sesgos, sobreajuste a un estilo concreto o degradacion de capacidades del modelo base.
- Riesgo de alucinacion: el modelo base Llama 3.2 3B alucina con facilidad en tareas de conocimiento factual; el adaptador no corrige necesariamente este comportamiento y podria acentuarlo.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion segun los terminos de Meta; debe revisarse la licencia completa antes de cualquier despliegue en produccion.
- Sin garantias de calidad ni mantenimiento: 0 descargas y 0 likes, sin actualizaciones desde su creacion.
- No apto para produccion sin una evaluacion previa exhaustiva contra el modelo base.
- Idiomas soportados no declarados; no puede asumirse el multilingueismo del modelo base en el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gillmayo/Llama-3.2-3B-saying-is-not-feeling-adapters
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Libreria PEFT para cargar adaptadores: https://github.com/huggingface/peft
