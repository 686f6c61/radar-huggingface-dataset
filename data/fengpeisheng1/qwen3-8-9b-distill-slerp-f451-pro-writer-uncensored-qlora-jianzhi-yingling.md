# fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-qlora-jianzhi-yingling

## Resumen

Adaptador LoRA de estilo (QLoRA) para el modelo base `nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored`, publicado por el usuario fengpeisheng1. No es un modelo completo: es un adaptador de 112 MB que se monta sobre el modelo base y que ajusta el estilo narrativo y de rol a la novela china 《捡只英灵做妹妹》 (fantasia urbana moderna). El adaptador esta entrenado exclusivamente en chino y esta orientado a generacion de texto conversacional y roleplay.

El entrenamiento se realizo con Unsloth FastVisionModel en modo QLoRA (4-bit NF4) sobre 2.065 ejemplos: 1.565 filas de la novela (repartidas entre narrador y cinco personajes) mas 500 anclas generales de roleplay. El adaptador tiene rango 16 y alpha 32, y se distribuye tanto en safetensors (formato PEFT) como en GGUF para su uso con llama.cpp.

Su relevancia es acotada: se trata de un ajuste de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para quien quiera reproducir el tono y los personajes de esa novela concreta sobre el modelo base. No aporta mejoras generales de razonamiento ni de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer hibrido con atencion lineal y atencion completa (Qwen3.5 9B multimodal) |
| Parametros totales | No disponible (el adaptador tiene 112 MB; el tamano del modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (durante el entrenamiento se uso max_seq_length 2048) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; el adaptador GGUF se usa sobre bases GGUF Q4_K_M / Q5_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA v3) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base descrito en la model card como Qwen3.5 9B multimodal en BF16 (~19,3 GB), con una arquitectura hibrida de 24 capas de atencion lineal y 8 capas de atencion completa. El LoRA usa r=16, alpha=32 y dropout 0.0, con modulos objetivo q/k/v/o/gate/up/down. Un detalle relevante: los modulos q/k/v/o solo se aplican a las 8 capas de atencion completa (bloques 3, 7, 11, 15, 19, 23, 27 y 31), mientras que los modulos MLP gate/up/down cubren las 32 capas. La model card aclara que esto se debe a la arquitectura del modelo base y no a un error de ahorro de parametros.

El entrenamiento se hizo con Unsloth FastVisionModel, torre de vision congelada y cuantizacion 4-bit NF4. Los datos son `rp_finetune_yingling.jsonl` con 2.065 ejemplos: 1.565 filas de la novela (narrador 600, 文承 404, 柳真 273, 苏濛 143, 凯瑟琳 74, 小竹 71) y 500 anclas generales de roleplay. Hiperparametros: lr 1e-4, 1 epoca, max_seq_length 2048, batch 2, grad_accum 4, fp16, modo thinking desactivado y semilla 3407. El resultado fueron 259 pasos con una perdida de entrenamiento de 1,538 (de 2,637 a 1,342), entrenado en una GPU T4 de Google Colab en aproximadamente 100 minutos.

## Capacidades

- Generacion de texto en chino con estilo narrativo ajustado a la novela 《捡只英灵做妹妹》.
- Roleplay conversacional con personajes concretos (narrador, 文承, 柳真, 苏濛, 凯瑟琳, 小竹).
- Mantenimiento de tono y voz de personaje gracias al ajuste de estilo, no a capacidades nuevas del modelo.
- Hereda las capacidades del modelo base (Qwen3.5 9B multimodal), si bien la torre de vision permanecio congelada durante el entrenamiento y el adaptador no fue entrenado para tareas de vision.
- Modo thinking desactivado durante el entrenamiento; la model card no indica soporte de etiquetas think en el adaptador.
- No se documenta soporte especifico de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay de fantasia urbana en chino: el adaptador reproduce el registro y los personajes de la novela, por lo que es adecuado para conversaciones interactivas con esos personajes concretos sobre el modelo base.
- Escritura creativa de ficcion en chino: continuacion de escenas o dialogos con el estilo de la novela, usando el adaptador montado sobre la base en transformers + PEFT.
- Prototipado de personajes conversacionales: permite comparar el comportamiento del modelo base con y sin el adaptador para evaluar el efecto del ajuste de estilo.
- Experimentacion academica con LoRA de estilo: el repositorio documenta hiperparametros, datos y perdida, lo que lo hace util como caso reproducible de QLoRA sobre un modelo hibrido.
- Despliegue ligero con llama.cpp: el adaptador GGUF de 112 MB se carga sobre una base GGUF Q4_K_M o Q5_K_M con `--lora`, sin necesidad de convertir el modelo base.
- Investigacion sobre adaptadores especificos de idioma: sirve como ejemplo de ajuste en un unico idioma (chino) y de su impacto en el resto de capacidades del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento: 1,538 al final (de 2,637 a 1,342) tras 259 pasos.

## Requisitos de hardware

- El adaptador pesa 112 MB (safetensors o GGUF); el requisito real de VRAM lo marca el modelo base.
- La model card indica que la base en BF16 ocupa ~19,3 GB, por lo que la inferencia en precision completa requiere al menos esa cantidad de VRAM.
- Con la base cuantizada en 4-bit NF4 (como en el ejemplo de transformers con `load_in_4bit=True`) o en GGUF Q4_K_M / Q5_K_M, el requisito de VRAM baja de forma sustancial, aunque la informacion proporcionada no da cifras exactas.
- El entrenamiento se realizo en una GPU T4 de Google Colab (~100 minutos), lo que indica que el ajuste QLoRA cabe en GPUs de gama media con 16 GB de VRAM.
- Opciones de despliegue documentadas: transformers + PEFT (con `PeftModel.from_pretrained`) y llama.cpp (`llama-cli -m .gguf --lora lora_yingling.gguf`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere montarlo sobre `nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored`; no incluye pesos fusionados ni cuantizacion de la base.
- Entrenado solo en chino y con datos de una unica novela; el comportamiento fuera de ese dominio o en otros idiomas no esta documentado.
- El nombre del repositorio incluye "Uncensored", pero no se documenta el alcance real del ajuste ni sus implicaciones de contenido; conviene revisarlo antes de un uso en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Riesgo de alucinacion y de deriva de personaje no evaluado; no hay benchmarks ni evaluaciones humanas publicadas.
- El adaptador se entreno con el modo thinking desactivado y una longitud maxima de 2048 tokens; el comportamiento con contextos mas largos no esta verificado.
- Los modulos q/k/v/o solo afectan a 8 de las 32 capas (las de atencion completa), lo que limita el alcance del ajuste en la parte de atencion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-qlora-jianzhi-yingling
- Modelo base: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
