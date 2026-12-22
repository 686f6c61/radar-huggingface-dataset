# Huggyb/slm-250m

## Resumen

SLM 250M es un modelo de lenguaje decoder-only de 255 millones de parametros entrenado desde cero en PyTorch por el autor Huggyb, con arquitectura estilo Llama. No es un modelo orientado a produccion, sino un banco de experimentos reproducible sobre post-entrenamiento: el repo incluye el modelo base, el modelo tras SFT, el modelo tras DPO y todas las variantes de experimentos con GRPO, cada una con tres semillas. El objetivo declarado es responder a una pregunta de investigacion concreta: si el post-entrenamiento ensena una habilidad real a un modelo pequeno o solo un formato.

El modelo base se preentreno con 5.000 millones de tokens de FineWeb-Edu (`sample-10BT`, 4.850.595 documentos) en 9.536 pasos de 524.288 tokens, con AdamW, bf16 y `torch.compile`, durante unas 15 horas en una unica A100 de 40 GB a 92.000 tokens/s y 45 % de MFU. La validacion alcanza una perdida de 2,917 (0,917 bits por byte), frente a 3,196 (1,004 bpb) del modelo hermano de 125M sobre el mismo texto.

Su relevancia actual es metodologica: publica resultados de evaluacion sobre sumas de dos digitos y conteo de letras con conjuntos de test reservados, comparando respuesta directa, cadena de pensamiento, llamada a calculadora y GRPO con recompensa de respuesta frente a recompensa de proceso. La ventana de contexto es de solo 1.024 tokens y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama, escrito desde cero en PyTorch |
| Parametros totales | 255.108.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints en precision de entrenamiento, bf16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.pt` (weights-only, aproximadamente 1,1 GB cada uno); no se publican safetensors ni GGUF |

Detalles adicionales de arquitectura: 20 capas, ancho de modelo 1.024, 16 cabezas de atencion de tamano 64, 4 cabezas key/value con grouped-query attention, feed-forward SwiGLU con tamano oculto 2.752, RoPE con base 10.000, RMSNorm pre-norm y pesos de embedding de entrada y salida compartidos. Vocabulario de 32.768 tokens con BPE a nivel de byte entrenado desde cero sobre FineWeb-Edu.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con GQA y SwiGLU, sin innovaciones de atencion (no hay atencion lineal ni SSM). El preentrenamiento usa 5.000 millones de tokens de FineWeb-Edu, optimizador AdamW con betas 0,9/0,95, weight decay 0,1, learning rate pico 6e-4, 400 pasos de warmup y decaimiento coseno hasta 6e-5. El tokenizador se entrena tambien desde cero, lo que implica que el modelo no comparte vocabulario con Llama ni con la mayoria de modelos abiertos.

El post-entrenamiento se realizo con SFT sobre `HuggingFaceTB/smol-smoltalk` y datos propios (`Huggyb/slm-posttrain-data`), seguido de DPO con `HuggingFaceH4/ultrafeedback_binarized`. Sobre esa base se anaden experimentos de GRPO implementado desde cero (muestreo por grupos, ventajas, perdida de politica recortada y KL contra una referencia congelada), con dos variantes de recompensa: recompensa por respuesta final correcta y recompensa por proceso (traza completa correcta). Las tareas de evaluacion son sumas de dos digitos y conteo de letras, con formatos que incluyen etiquetas think para la traza de cadena de pensamiento y una llamada a herramienta del tipo `calc(a+b)` que el bucle de evaluacion resuelve e inserta.

## Capacidades

- Generacion de texto en ingles con calidad de modelo pequeno (255M).
- Razonamiento de cadena de pensamiento mediante etiquetas think, entrenado especificamente para trazas paso a paso en sumas.
- Uso de herramientas en un formato concreto: llamada a calculadora `calc(a+b)` con insercion del resultado por el bucle externo.
- Conteo de letras en palabras mediante traza de deletreo previo y conteo caracter a caracter.
- Aritmetica de dos digitos con precision alta cuando se usa el formato adecuado (96,3 % con CoT SFT y 97,9 % con CoT SFT + GRPO en el conjunto reservado).
- Conversacion basica tras SFT y DPO (checkpoints `m250_sft.pt` y `m250_dpo.pt`).
- No dispone de vision, audio, tool calling generico ni capacidades de agente multietapa fuera de los formatos entrenados.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion reproducible de post-entrenamiento: el repo permite replicar con un solo comando (`python train_all.py`) los experimentos de SFT, DPO y GRPO con tres semillas, util para estudiar si el RL con recompensa de proceso mejora frente a recompensa de respuesta en modelos pequenos.
- Estudio de formatos de cadena de pensamiento: sirve para medir como el formato de la traza (con o sin deletreo previo) determina cuanta informacion almacenada puede explotar el modelo, un experimento aplicable a modelos mayores.
- Ensenanza de tokenizacion y razonamiento sobre caracteres: el modelo ilustra de forma medible por que un modelo con tokenizador BPE no puede contar letras sin una etapa de deletreo, con tasas del 0 % al 96,7 % segun el formato.
- Evaluacion de tecnicas de RLHF/GRPO a escala reducida: con 255M parametros y una sola GPU es viable iterar sobre disenos de recompensa (respuesta frente a proceso) y detectar recompensas que incentivan respuestas acertadas por azar.
- Base para fine-tuning didactico: el checkpoint `m250_sft.pt` puede servir como punto de partida para experimentos de ajuste en tareas de formato o aritmetica con presupuesto de computo minimo (una A100 de 40 GB, 15 horas de preentrenamiento).
- Referencia para comparativas de escalado: el par 125M/250M con datos duplicados permite analizar el efecto conjunto de tamano y datos sobre la perdida de validacion (2,917 frente a 3,196) en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviacion estandar sobre 3 semillas, 16 muestras por item con temperatura 0,7 y top-k 50; porcentaje de acierto en conjuntos reservados):

| Sumas de 2 digitos reservadas, % correcto | 125M | 250M |
|---|---|---|
| Direct SFT | 6,0 ± 0,2 | 8,6 ± 0,3 |
| Direct SFT + GRPO | 6,8 ± 1,0 | 9,2 ± 0,4 |
| Direct SFT, 10 epochs | 27,1 ± 5,9 | 93,5 ± 0,4 |
| CoT SFT | 85,3 ± 0,6 | 96,3 ± 0,3 |
| CoT SFT + GRPO | 93,3 ± 0,7 | 97,9 ± 0,4 |
| Calculator SFT + GRPO | 99,7 ± 0,0 | 100,0 ± 0,0 |
| Combined model (SFT + GRPO) | 94,6 ± 0,5 (2 semillas) | 98,5 ± 0,3 |
| Plain GRPO en sumas de 1 digito, test en 2 digitos | 1,4 ± 0,1 (2 semillas) | 1,8 ± 0,1 |

| Conteo de letras, % totalmente correcto (vistas / solo deletreadas) | 125M | 250M |
|---|---|---|
| Traza de conteo sin etapa de deletreo | 0,0 / - | 0,0 / - |
| Spelling SFT, luego conteo | 51,8 / 19,1 | 80,2 / 42,6 |
| + spelling replay | 68,5 / 30,3 | 86,5 / 48,8 |
| + traza spell-first | 90,8 / 56,7 | 96,7 / 68,0 |
| + GRPO, recompensa de proceso | 93,7 / 58,0 | 97,2 / 67,4 |
| + GRPO, recompensa de respuesta | 90,5 / 55,9 | 96,0 / 66,8 |

Las palabras nunca deletreadas durante el entrenamiento se quedan cerca del 0 % de acierto total en ambos tamanos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 0,5 GB de pesos (255M parametros x 2 bytes), mas cache KV; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- Entrenamiento de referencia: 1x A100 40 GB, unas 15 horas para el preentrenamiento completo a 92.000 tokens/s y 45 % de MFU.
- GPU recomendadas: A100 40 GB para replicar el entrenamiento; para inferencia basta una RTX 3060, RTX 4090 o incluso CPU, dado el tamano.
- Despliegue: los pesos se publican como checkpoints `.pt` weights-only, no como safetensors ni GGUF; no hay integracion directa documentada con vLLM, llama.cpp, Ollama ni TGI. El codigo de referencia esta en el repositorio de GitHub del autor.
- Latencia y throughput de inferencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLM 250M (Huggyb) | 255M | 1.024 | From-scratch, banco de experimentos de post-entrenamiento | Apache 2.0 | Hugging Face, checkpoints `.pt` |
| SLM 125M (Huggyb) | 125M | 1.024 | Mismo pipeline, mitad de tamano y datos | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8.192 (segun documentacion publica) | Modelo pequeno de produccion de Hugging Face | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 (segun documentacion publica) | Modelo pequeno multilingue | Apache 2.0 | Hugging Face |

La comparativa con SmolLM2 y Qwen2.5 se ofrece como referencia de categoria; los datos de contexto y licencia de esos modelos provienen de su documentacion publica y no de la informacion proporcionada en esta ficha. El valor diferencial de SLM 250M no es el rendimiento general, sino la trazabilidad completa de los experimentos y la publicacion de resultados por semilla.

## Limitaciones y advertencias

- Ventana de contexto de solo 1.024 tokens: insuficiente para la mayoria de aplicaciones de produccion con conversaciones largas o documentos.
- Solo ingles; no hay soporte multilingue.
- Modelo de 255M parametros: la calidad de chat y generacion general es limitada y el autor senala que el entrenamiento directo de 10 epocas para aritmetica degrada la calidad de conversacion.
- Riesgo alto de alucinacion fuera de las tareas entrenadas (sumas y conteo de letras); no hay datos de evaluacion en tareas abiertas.
- El conteo de letras en palabras nunca deletreadas durante el entrenamiento se queda cerca del 0 % de acierto total.
- GRPO con recompensa de respuesta incentiva respuestas acertadas con trazas incorrectas ("lucky"); la recompensa de proceso evita ese efecto.
- Los pesos se distribuyen como `.pt` weights-only sin safetensors ni GGUF, lo que complica el despliegue con herramientas estandar.
- El repositorio ocupa 66,3 GB, en gran parte por logs, resultados y checkpoints de todos los experimentos y semillas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- No hay paper publicado todavia; el autor indica "paper in preparation".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huggyb/slm-250m
- Modelo hermano SFT 125M: https://huggingface.co/Huggyb/slm-125m-sft
- Modelo hermano DPO 125M: https://huggingface.co/Huggyb/slm-125m-dpo
- Repositorio de codigo: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de post-entrenamiento: https://huggingface.co/datasets/Huggyb/slm-posttrain-data
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
