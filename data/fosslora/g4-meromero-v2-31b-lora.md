# fosslora/G4-MeroMero-v2-31B-LoRA

## Resumen

G4-MeroMero-v2-31B-LoRA es un adaptador LoRA de rango 256 extraído del modelo fine-tuneado zerofata/G4-MeroMero-v2-31B, orientado a roleplay narrativo y escritura creativa, y diseñado para aplicarse sobre gemma-4-31B-it. El adaptador no es un archivo original de entrenamiento: se ha reconstruido como la suma de los cuatro cambios de pesos que el autor del fine-tune aplicó secuencialmente, cada uno fusionado en los pesos antes de la siguiente ronda. El repositorio lo publica fosslora, mientras que el fine-tune original es trabajo de zerofata.

El adaptador modifica las proyecciones de atención y MLP de las 60 capas del modelo base, cubriendo 410 matrices, con alpha igual al rango. Se distribuye en tres formatos equivalentes: safetensors en float16 (3,92 GB) para PEFT y transformers, y dos GGUF (float16 de 3,92 GB y Q8_0 de 2,08 GB) para llama.cpp. Su relevancia radica en que permite reproducir el comportamiento del fine-tune original sin necesidad de almacenar o cargar los pesos completos modificados, con una fidelidad medida de 0,8 puntos porcentuales de diferencia media en la probabilidad asignada a cada token frente al release original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT de rango 256) sobre transformer gemma-4-31B-it |
| Parámetros totales | 410 matrices adaptadas en 60 capas; recuento de parámetros no verificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base gemma-4-31B-it) |
| Tipos de cuantización | float16 (safetensors y GGUF), Q8_0 (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 256 con alpha igual al rango, que cubre las 410 matrices de proyección de atención y MLP de las 60 capas del modelo base. No se trata de un adaptador entrenado de forma independiente, sino de una reconstrucción: el fine-tune original se entrenó en cuatro rondas, cada una fusionada en los pesos antes de iniciar la siguiente, y este adaptador es la suma de esos cuatro cambios ajustada desde los checkpoints en BF16, permitiendo el redondeo de cada fusión. En pruebas con respuestas conocidas, el ajuste presentó un error del 0,2 % al 2 % en las rondas uno, dos y cuatro, y del 3 % al 6 % en la ronda tres, que modificó los pesos mucho menos y resulta más difícil de recuperar. El resto de pesos del release son idénticos al modelo base.

La fidelidad del adaptador se evaluó sobre 380 respuestas a 76 chats de roleplay: sin fusionar sobre el base en BF16, la diferencia media en la probabilidad por token frente al release es de 0,8 puntos porcentuales, frente a 13,5 sin el adaptador. La versión de 8 bits obtiene la misma puntuación. Sobre texto ajeno al dominio (4.033 tokens de WikiText-2 y texto de roleplay no generado por el modelo), el siguiente token más probable coincide en el 93,4 % de posiciones sin fusionar y en el 95,2 % fusionado en BF16, frente al 64,1 % sin adaptador. Se verificó que PEFT 0.22.0 con transformers 5.27.1 adjunta el adaptador exactamente a esas 410 matrices, aunque la comprobación se realizó sobre la estructura del modelo y tres capas completas, no con el modelo entero cargado. No se probó con el modo de pensamiento activado, chats más largos, imágenes ni vLLM.

## Capacidades

- Generación de texto narrativo y roleplay multi-turno, con fidelidad medida al fine-tune original en chats de hasta aproximadamente 3.800 tokens.
- Escritura creativa: el adaptador está entrenado específicamente para narrativa y escritura creativa.
- Coherencia de estilo: en las pruebas, las respuestas generadas mantienen longitud, preguntas de cierre y variedad entre respuestas al mismo chat cercanas al release original, sin respuestas vacías ni corruptas.
- Compatibilidad con el modo de pensamiento del modelo base (activado o desactivado), aunque las pruebas de fidelidad se realizaron con el pensamiento desactivado.
- No se ha evaluado tool calling, function calling, capacidades de agente, matemáticas, código ni visión en la información disponible.

## Casos de uso

- Roleplay conversacional en producción: el adaptador reproduce el comportamiento del fine-tune original con una diferencia media de 0,8 puntos porcentuales por token, adecuado para despliegues que necesiten el estilo de MeroMero v2 sin cargar los pesos completos modificados.
- Escritura creativa asistida: el fine-tune está entrenado para narrativa y escritura creativa, por lo que el adaptador sirve para generar relatos y diálogos con el tono del modelo original.
- Integración en SillyTavern: el release original publica presets y samplers recomendados por zerofata, aplicables al adaptador al usar la misma plantilla de chat del modelo base.
- Despliegue con llama.cpp: la versión GGUF Q8_0 (2,08 GB) permite cargar el adaptador con `--lora` sobre un GGUF del base, reduciendo el espacio en memoria a la mitad respecto a float16.
- Evaluación comparativa de fine-tunes: el adaptador permite medir el efecto del fine-tune sobre el base sin almacenar checkpoints completos, útil en pipelines de investigación.
- Ajuste de memoria en entornos con VRAM limitada: al cargarse sin fusionar, el adaptador ocupa aproximadamente el tamaño de su archivo en memoria adicional sobre el base, y la versión de 8 bits reduce ese coste a la mitad con un redondeo que mueve el cambio en los pesos menos del 1 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad frente al release original, no benchmarks estándar:

| Métrica | Adaptador sin fusionar | Adaptador fusionado en BF16 | Sin adaptador |
|---|---|---|---|
| Diferencia media de probabilidad por token en roleplay (380 respuestas, 76 chats) | 0,8 puntos porcentuales | no disponible | 13,5 puntos porcentuales |
| Coincidencia del siguiente token más probable en WikiText-2 y roleplay ajeno (4.033 tokens) | 93,4 % | 95,2 % | 64,1 % |

Correlación del efecto del adaptador en log-probabilidad frente a float32, según la cuantización del base GGUF:

| Base GGUF | Correlación, respuestas de roleplay | Correlación, WikiText-2 |
|---|---|---|
| BF16 | 1,00 | 1,00 |
| Q4_K_M | 0,82 a 0,83 | 0,79 a 0,80 |
| Q3_K_M | 0,76 a 0,77 | 0,62 a 0,63 |

## Requisitos de hardware

- El adaptador se carga sobre el modelo base gemma-4-31B-it; la VRAM total depende de la cuantización del base, no disponible en la información proporcionada.
- Memoria adicional del adaptador sin fusionar: aproximadamente 3,92 GB en float16 y 2,08 GB en Q8_0, según el tamaño de archivo.
- Opciones de despliegue: PEFT con transformers (safetensors) y llama.cpp con `--lora` sobre un GGUF del base.
- Para llama.cpp se recomienda usar el GGUF del base de mayor calidad que quepa en memoria, ya que la correlación con float32 mejora con la precisión del base (1,00 en BF16, 0,82-0,83 en Q4_K_M, 0,76-0,77 en Q3_K_M en respuestas de roleplay).
- No se ha probado con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-LoRA (este) | Adaptador LoRA rango 256 | 410 matrices en 60 capas | no disponible | Apache 2.0 | Hugging Face, safetensors y GGUF |
| zerofata/G4-MeroMero-v2-31B | Fine-tune completo | no disponible | no disponible | Apache 2.0 | Hugging Face |
| zerofata/G4-MeroMero-v2-31B-GGUF | Fine-tune completo en GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | Modelo base | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face |

El adaptador no es una copia exacta del release original: difiere en el redondeo BF16 aplicado tras cada ronda de entrenamiento, que un único LoRA no puede incluir. Para obtener exactamente MeroMero v2 debe usarse el release original o sus GGUF.

## Limitaciones y advertencias

- El adaptador no reproduce el release token a token debido al redondeo BF16 entre rondas del entrenamiento original.
- La ronda tres del fine-tune se recupera con un error del 3 % al 6 %, mayor que las demás rondas.
- En texto ajeno al dominio de roleplay la fidelidad es menor: 93,4 % de coincidencia del siguiente token más probable sin fusionar, frente al 95,2 % fusionado.
- No se ha probado con el modo de pensamiento activado, chats más largos de aproximadamente 3.800 tokens, imágenes ni vLLM.
- La verificación de la unión del adaptador a las 410 matrices se hizo sobre la estructura del modelo y tres capas completas, no con el modelo entero cargado.
- El release QAT de Google tiene pesos distintos y no fue probado; debe usarse un GGUF del base fabricado desde los pesos BF16.
- La correlación del adaptador cae con bases muy cuantizados (0,62-0,63 en WikiText-2 con Q3_K_M).
- Idiomas soportados no disponibles; sesgos conocidos y riesgo de alucinación no documentados en la información disponible.
- Licencia Apache 2.0 tanto para el fine-tune como para el modelo base, según la model card.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fosslora/G4-MeroMero-v2-31B-LoRA
- Modelo base del fine-tune: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- GGUF del fine-tune original: https://huggingface.co/zerofata/G4-MeroMero-v2-31B-GGUF
- Modelo base gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- GGUF del modelo base: https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Autor del fine-tune: https://huggingface.co/zerofata
