# ignatlevagin/label-quality-dpo-qwen2.5-1.5b-c-seed43

## Resumen

`label-quality-dpo-qwen2.5-1.5b-c-seed43` es un adaptador LoRA de tipo DPO (Direct Preference Optimization) construido sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Lo publica el usuario `ignatlevagin` como parte del proyecto de investigacion `label-quality-dpo`, que compara el efecto de distintas estrategias de seleccion de pares de preferencia sobre el resultado del entrenamiento DPO utilizando muestras derivadas de `nvidia/HelpSteer3`.

El adaptador corresponde a la configuracion `C` del experimento: 8000 pares del split de entrenamiento de HelpSteer3 en los que se intercambiaron las etiquetas chosen y rejected en 2400 pares aleatorios (un 30 %). El autor lo describe explicitamente como un control experimental y advierte de que no esta pensado para uso en produccion. El repositorio ocupa 0,1 GB, lo que confirma que se trata unicamente del adaptador (no de los pesos completos del modelo base).

Su relevancia es metodologica: sirve para medir como el ruido inducido en las etiquetas de preferencia degrada la tasa de victoria frente al modelo base, con una evaluacion reportada de 0,496 (intervalo bootstrap del 95 %: 0,441-0,552) usando `claude-haiku-5-5` como juez principal sobre 200 prompts de validacion retenidos de HelpSteer3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen2.5-1.5B-Instruct con aproximadamente 1.500 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length` 2048) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos del adaptador se publican en safetensors) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizo con DPO usando LoRA con rango 16, alpha 32, dropout 0 y aplicado a todas las capas lineales. Se empleo `DPOTrainer` de TRL con beta 0,1, learning rate 5e-6 con scheduler coseno y 10 % de warmup, 1 epoca, 500 pasos de 16 pares, `max_length` 2048, precision bf16 y semilla 43. El modelo de referencia fue el modelo base con el adaptador desactivado.

Los datos provienen de la configuracion `C` del dataset `ignatlevagin/label-quality-dpo-samples`: 8000 pares extraidos del split de entrenamiento de `nvidia/HelpSteer3`. La particularidad de esta configuracion es que en 2400 pares (30 %) se intercambiaron las etiquetas chosen y rejected de forma intencionada, con el objetivo de introducir ruido controlado en las preferencias y estudiar su impacto en el resultado del DPO. El artefacto de entrenamiento se registro en W&B como `adapter-c-lr5e-06-seed43:v0`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`), heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento, codigo y matematicas basicas como capacidades del modelo base, no verificadas especificamente para este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- El adaptador es un control experimental: su comportamiento esperado es indistinguible o ligeramente peor que el del modelo base en preferencias, segun la metrica reportada.

## Casos de uso

- Reproduccion de experimentos de investigacion sobre calidad de etiquetas en DPO: cargar el adaptador con `PeftModel.from_pretrained` junto con el modelo base y ejecutar la evaluacion de win rate frente al base sobre los 200 prompts retenidos de HelpSteer3, replicando el protocolo del proyecto.
- Analisis de robustez al ruido en preferencias: comparar este adaptador (30 % de etiquetas invertidas) con las otras configuraciones del proyecto para cuantificar cuanto degrada el rendimiento el ruido de etiquetado en un modelo de 1,5B.
- Estudio de metodologia de evaluacion con LLM-as-a-judge: usar el adaptador como sujeto de prueba para validar la consistencia de jueces como `claude-haiku-5-5` con juicio en ambos ordenes y empates contados como 0,5.
- Docencia y formacion en tecnicas de alineacion: ilustrar en un curso o taller el flujo completo de DPO con LoRA (TRL, PEFT, W&B) sobre un modelo pequeno que cabe en GPU de consumo.
- Validacion de pipelines de entrenamiento: servir como caso de prueba para comprobar que un pipeline de DPO con `DPOTrainer` produce los resultados esperados con una semilla fija (seed 43) y datos con ruido conocido.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones reales de usuario: el autor indica explicitamente que es un control y no esta destinado a uso.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95 % | Notas |
|---|---|---|---|
| Win rate frente al modelo base (`claude-haiku-5-5` como juez) | 0,496 | 0,441-0,552 | 200 prompts de validacion retenidos de HelpSteer3; juicio en ambos ordenes, empate = 0,5 |
| Win rate con `gpt-5.4-mini` | No ejecutado para esta semilla | No disponible | El juez fallo la comprobacion contra etiquetas humanas y solo se reporta a titulo informativo |
| IFEval `prompt_level_strict_acc` (541 prompts) | No ejecutado para esta semilla | No disponible | - |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor indica que la seguridad no fue evaluada y que se desconoce como el DPO cambio las negativas o las respuestas daninas respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en bf16 ocupa aproximadamente 3 GB de pesos; en cuantizacion de 8 bits alrededor de 1,6 GB y en 4 bits alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para entrenamiento DPO con LoRA (max_length 2048, batch de 16 pares) se requiere mas memoria, no cuantificada en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en bf16 y en tarjetas con 4 GB o mas con cuantizacion.
- Opciones de despliegue: el adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre el modelo base en `transformers`. Para servidores de inferencia se puede fusionar el adaptador con el modelo base y servir con vLLM, TGI, llama.cpp u Ollama tras la fusion y conversion a GGUF; no se documenta en la informacion proporcionada un procedimiento especifico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ignatlevagin/label-quality-dpo-qwen2.5-1.5b-c-seed43` | Adaptador LoRA sobre 1,5B | No disponible (entrenamiento a 2048) | Win rate 0,496 frente al base (juez `claude-haiku-5-5`) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen2.5-1.5B-Instruct` (modelo base) | 1,5B | No disponible en la informacion proporcionada | Referencia de la comparacion (win rate 0,5 por definicion) | apache-2.0 | Hugging Face, ampliamente disponible |
| Otras configuraciones del proyecto `label-quality-dpo` (A, B, D, E) | Adaptadores LoRA sobre 1,5B | No disponible | Resultados completos en el repositorio del proyecto; no detallados en la informacion proporcionada | apache-2.0 | Hugging Face (perfil de `ignatlevagin`) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria ajenos al proyecto.

## Limitaciones y advertencias

- El adaptador es un control experimental con un 30 % de etiquetas de preferencia invertidas intencionadamente; el autor indica explicitamente que no esta pensado para uso.
- El win rate frente al modelo base es 0,496 con un intervalo que incluye 0,5, por lo que no se observa mejora respecto al base en la metrica principal reportada.
- La seguridad no fue evaluada: se desconoce como el DPO cambio las negativas y las respuestas daninas en comparacion con el modelo base.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base Qwen2.5-1.5B-Instruct tiene limitaciones propias de su tamano.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, permite uso comercial, pero el proposito del adaptador es de investigacion y control.
- IFEval y el juez `gpt-5.4-mini` no se ejecutaron para esta semilla, por lo que la evaluacion esta incompleta.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ignatlevagin/label-quality-dpo-qwen2.5-1.5b-c-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de muestras del proyecto: https://huggingface.co/datasets/ignatlevagin/label-quality-dpo-samples
- Dataset original HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Repositorio del proyecto con codigo, reglas y resultados completos: https://github.com/ignatl/label-quality-dpo
- Resultados de todos los modelos: https://github.com/ignatl/label-quality-dpo#results
