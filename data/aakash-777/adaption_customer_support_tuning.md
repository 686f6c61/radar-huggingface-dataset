# aakash-777/adaption_customer_support_tuning

## Resumen

`adaption_customer_support_tuning` es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `aakash-777` y generado con la plataforma AutoScientist de Adaption Labs. El adaptador está orientado a tareas de atención al cliente y dominios corporativos, y se distribuye como pesos PEFT en formato safetensors, sin cuantizar.

El modelo no es un modelo completo, sino un conjunto de pesos LoRA (r=32, alpha=64) que deben fusionarse con el modelo base Qwen3.5-2B para su uso. Con un tamaño de repositorio de 0,1 GB, está pensado para ajustar el comportamiento del modelo base hacia respuestas más alineadas con conversaciones de soporte y comunicación empresarial.

Su relevancia es limitada: se trata de un adaptador experimental con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks públicos ni pipeline declarado, lo que lo hace adecuado únicamente como punto de partida para experimentación o como ejemplo de flujo de trabajo con AutoScientist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible (adaptador guardado en FP32; el modelo base admite cuantizacion según su propia ficha) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parámetros. Los pesos LoRA se aplican a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, con rango 32, alpha 64 y dropout 0. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos entrenables como maestros FP32 y guardando el adaptador directamente en FP32 sin cuantización.

Los hiperparámetros registrados incluyen 3 épocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0, max_grad_norm 1, batch size máximo, `train_on_inputs` desactivado y 5 evaluaciones. El conjunto de entrenamiento consta de 19.584 filas con distribución por dominio: corporate-business (52%), writing-editing-communication (12%), legal (7%), technology (7%), how-to (5%), career-workplace (5%), personal-finance (5%), code (2%), math (2%) y transportation (2%). El formato de datos es de chat. No se menciona el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del propio flujo de AutoScientist.

## Capacidades

- Generación de texto en inglés orientada a conversaciones de atención al cliente y comunicación corporativa.
- Ajuste de estilo y tono hacia dominios empresariales, legales y de comunicación escrita.
- Soporte de formato de chat (mensajes con roles user/assistant).
- Capacidad de fusión con el modelo base mediante `merge_and_unload()` para inferencia más rápida.
- No se declara soporte explícito de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües no declaradas: el adaptador está etiquetado únicamente como inglés.

## Casos de uso

- Atención al cliente automatizada: el adaptador ajusta el modelo base para responder consultas de soporte con un tono y estructura alineados con el dominio corporate-business, que representa el 52% de los datos de entrenamiento.
- Asistentes de comunicación empresarial: generación y edición de correos, respuestas y documentos corporativos gracias al 12% de datos de writing-editing-communication.
- Soporte en consultas legales básicas: el 7% de datos legales permite orientar respuestas sobre terminología y estructura, siempre con supervisión humana.
- Asistencia en recursos humanos y carrera profesional: el 5% de datos de career-workplace permite responder preguntas sobre procesos internos y desarrollo profesional.
- Educación financiera personal: el 5% de datos de personal-finance permite generar explicaciones sobre productos y conceptos financieros básicos.
- Prototipado de flujos de ajuste con AutoScientist: el adaptador sirve como ejemplo reproducible de un pipeline SFT con LoRA sobre Qwen3.5-2B para equipos que quieran replicar el proceso.
- Evaluación de generalización por dominio: el autor reporta evaluación en un conjunto de test held-out y un conjunto específico de dominio, útil para estudiar el comportamiento del adaptador frente al modelo base.

## Benchmarks y rendimiento

El autor reporta únicamente una métrica de win rate frente al modelo base en el dominio corporate-business:

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 45% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 45% indica que, en ese dominio, el adaptador no supera de forma consistente al modelo base en la evaluación realizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3.5-2B requiere entre 4 y 6 GB en FP16/BF16 y entre 2 y 3 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la ficha).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modelo base en precisión completa; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones válidas según el presupuesto.
- Cabe en GPU de consumo: sí, el modelo base de 2B en cuantización de 4 bits cabe en GPUs con 4 GB o más.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers`; tras fusionarlo con el modelo base puede servirse con vLLM, TGI, llama.cpp (si se convierte a GGUF) u Ollama. No se declara pipeline ni servidor específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_customer_support_tuning (LoRA sobre Qwen3.5-2B) | Adaptador LoRA; base 2B | No disponible | Win rate 45% en corporate-business vs. base | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia base | Según ficha del modelo base | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen | Variable | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes; la información pública del adaptador es mínima.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar la ficha del modelo base y del adaptador antes de desplegarlo en producción.
- El adaptador está entrenado únicamente en inglés; su rendimiento en castellano u otros idiomas no está evaluado.
- El win rate del 45% frente al modelo base en corporate-business sugiere que el ajuste no mejora de forma consistente al modelo base en ese dominio.
- Riesgo de alucinación inherente al modelo base Qwen3.5-2B, agravado por el ajuste en dominios sensibles como legal y finanzas.
- No se declara soporte de tool calling ni de agentes; no debe asumirse su funcionamiento en pipelines que dependan de estas capacidades.
- El adaptador debe fusionarse con el modelo base para su uso; cargarlo de forma aislada no es posible.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base y los del dataset de entrenamiento, cuya composición está sesgada hacia corporate-business (52%).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No se han publicado benchmarks estándar, por lo que no se puede verificar el rendimiento frente a alternativas.

## Enlaces

- [Hugging Face: aakash-777/adaption_customer_support_tuning](https://huggingface.co/aakash-777/adaption_customer_support_tuning)
- [Modelo base: Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Adaption Labs](https://adaptionlabs.ai)
