# carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337

## Resumen

LDLM 1.3B r8 control-anneal-s1337 es un modelo de lenguaje de difusión enmascarada (masked diffusion LM) de 1.339.869.696 parámetros únicos, desarrollado por el usuario carry-looped-diffusion como artefacto de investigación. Se trata del brazo de control de una ablación de self-conditioning: un transformer con bucle (looped transformer) de profundidad recurrente media 8, con 8 bloques de preludio, 8 recurrentes y 8 de coda, que ha sido afinado (anneal) sobre una mezcla con un 50,1 % de tokens de matemáticas.

El modelo no es un LM causal de izquierda a derecha, sino un modelo de difusión enmascarada con `causal=False`, orientado a la pipeline `fill-mask`. Su relevancia radica en que sirve de línea base emparejada para medir el efecto del self-conditioning SCMDM en modelos de difusión con bucle, y en que documenta el efecto de una anneal de matemáticas sobre un checkpoint preentrenado (el padre sin anneal puntúa 5,00 con carry off y 6,52 con carry on en GSM8K-CoT, frente a 16,60 y 23,58 de este modelo).

Es un artefacto estrictamente de investigación: sin instruction tuning, sin alineación ni trabajo de seguridad, con una sola semilla y con requisitos de carga no estándar (no funciona con `transformers` ni con el Parcae upstream).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (masked diffusion LM), config `parcae-xlarge-1_3b`; 8 prelude / 8 recurrent / 8 coda, recurrencia media 8 |
| Parametros totales | 1.339.869.696 únicos (1,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (fp32) + `config.json`; tokenizer `tokenizer.json` y `token_bytes.pt`, vocabulario 32769 (padded a 32832) |

Otras especificaciones de arquitectura declaradas: `n_embd` 1536, 12 cabezas, dimensión intermedia 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados (tied), sin biases, profundidad media de backprop 4, muestreo `poisson-truncated-full`, inyección `diagonal` e inicialización de estado `like-init`.

## Arquitectura y entrenamiento

El modelo es un transformer con bucle de profundidad recurrente: el mismo bloque se aplica repetidamente (recurrencia media 8, con 8 bloques de preludio y 8 de coda alrededor), y se entrena como modelo de difusión enmascarada en lugar de como LM autorregresivo. La configuración incluye `causal=False`, lo cual es crítico: construir la config por nombre en lugar de cargar la enviada en el repo hace que `causal` tome el valor por defecto `True` y el modelo se ejecute como LM causal, degradando el rendimiento sin lanzar ningún error.

El preentrenamiento se hereda sin cambios del checkpoint padre `ldlm-1.3b-r8-mix2-packed` hasta el paso 192.512. Este modelo solo difiere en la anneal final: 5.851 pasos adicionales (192.512 → 198.363), 3,07 B de tokens, sobre el corpus `midtrain-premix-omi50`, con semilla 1337, batch de 256 secuencias (micro 8), optimizador Muon + AdamW (AdamW lr 6e-3, Muon lr 8e-3 en pico), schedule trapezoidal con 50 % de cooldown y 0 pasos de warmup, y schedule de recurrencia lineal.

El corpus de anneal intercala 5 documentos de `mix2` por cada 3 documentos de OpenMathInstruct-2 (1.817.210 y 1.090.326 documentos respectivamente), lo que da una cuota del 50,1 % de tokens de matemáticas sobre unos 4,0 B de tokens; OpenMathInstruct-2 se repite aproximadamente 8 veces sobre sus documentos únicos en este presupuesto. `mix2` es `mix2-fwe80-nem20-195b`: 80 % FineWeb-Edu y 20 % Nemotron.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión enmascarada), no mediante decodificación autorregresiva.
- Razonamiento matemático con cadena de pensamiento (GSM8K-CoT), principal dominio reforzado por la anneal.
- Relleno de máscaras (pipeline `fill-mask`).
- Estado de bucle transportable entre pasos de denoising (carry on / carry off), configurable por llamada.
- Profundidad de recurrencia `S` configurable por llamada (el valor entrenado es S=8).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en modelos de difusión de lenguaje: el modelo sirve como brazo de control emparejado para medir el efecto del self-conditioning SCMDM frente al checkpoint `ldlm-1.3b-scmdm-concat-anneal-s1337`, ya que ambos parten del mismo padre y entrenan los mismos 5.851 pasos con la misma semilla.
- Reproducción de resultados de GSM8K-CoT: permite replicar el protocolo 8-shot sobre 1319 ítems con 256 pasos de generación y S=8, comparando las dos convenciones de carry.
- Estudio del efecto de la anneal de matemáticas: comparando contra el padre sin anneal (5,00 / 6,52) se aísla la contribución de los 3,07 B de tokens de anneal, estimada en 12-17 puntos.
- Análisis de la dinámica del estado recurrente: al no haber normalización en el camino recurrente, el radio de estado es un punto fijo emergente, lo que permite estudiar el crecimiento del estado a lo largo de las iteraciones.
- Evaluación de la convención de carry: el modelo permite medir la diferencia entre carry on y carry off (unos 7 puntos en este checkpoint) como variable de operación independiente del checkpoint.
- Experimentos de ablación de profundidad: al fijarse `S` por llamada y no en el checkpoint, se puede evaluar el comportamiento con profundidades distintas de la entrenada (S=8).
- Banco de pruebas para infraestructura de inferencia no estándar: útil para validar loaders y samplers de denoising del repositorio `carry-looped-diffusion`.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación, S=8 (la profundidad entrenada). "Carry" indica si el estado del bucle se transporta entre pasos de denoising.

| Modelo | Carry off | Carry on |
|---|---|---|
| Este modelo (control) | 16,60 | 23,58 |
| scmdm-concat, misma semilla | 21,15 | 25,02 |
| Δ (scmdm − control) | +4,55 | +1,44 |
| Padre sin anneal (referencia) | 5,00 | 6,52 |

No hay test de significación asociado a la fila Δ: los ficheros de resultados de estas dos celdas solo registran precisión agregada, no corrección por ítem, por lo que no se puede calcular el test pareado que daría un p-valor. Los valores +4,55 y +1,44 deben tratarse como estimaciones puntuales de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, los pesos se publican en fp32 (1,34 B de parámetros, repo de 5,4 GB), lo que implica del orden de 5,4 GB solo para pesos en fp32.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; no se documentan cuantizaciones ni formatos GGUF.
- Opciones de despliegue: no es un modelo `transformers` ni carga con el Parcae upstream (su clase de config no tiene campo `causal` y lanza `TypeError` con este `config.json`). Es necesario clonar `github.com/sdi1100041/carry-looped-diffusion`, añadirlo al `PYTHONPATH` y cargar con `parcae_lm.from_pretrained(..., device="cuda")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-CoT (carry off / on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ldlm-1.3b-control-anneal-s1337 (este) | 1,34 B | No disponible | 16,60 / 23,58 | MIT | Hugging Face, carga vía `parcae_lm` |
| ldlm-1.3b-scmdm-concat-anneal-s1337 | 1,34 B (mismo padre) | No disponible | 21,15 / 25,02 | No disponible | Hugging Face |
| ldlm-1.3b-r8-mix2-packed (padre sin anneal) | 1,34 B | No disponible | 5,00 / 6,52 | No disponible | Hugging Face |

Los tres comparten arquitectura y padre; las diferencias son la anneal de matemáticas (padre frente a los dos hijos) y la presencia de self-conditioning SCMDM (scmdm-concat frente a este control).

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: sin instruction tuning, sin trabajo de seguridad y sin alineación.
- Anneal de dominio matemático muy agresivo, con OpenMathInstruct-2 repetido unas 8 veces: se espera que las ganancias sean estrechas y que el comportamiento en dominio general se haya desplazado; esto no se ha medido en amplitud.
- Una sola semilla (1337); la ventaja del brazo compañero no se ha demostrado significativa con estos ficheros.
- No hay normalización en el camino recurrente: el radio de estado es un punto fijo emergente y se espera que el estado del bucle crezca con las iteraciones.
- Riesgo de carga silenciosamente incorrecta: si se construye la config por nombre en lugar de usar `from_pretrained`, `causal` toma el valor `True`, el modelo carga con 0 claves faltantes y 0 inesperadas y se ejecuta como LM causal, degradando el rendimiento sin error. Esto ya ha invalidado mediciones en esta familia de checkpoints.
- Los números del modelo no son interpretables sin declarar `S` y la convención de carry, ya que ambos se fijan por llamada y no están en el checkpoint. Ninguno de los dos brazos tiene embedding carry entrenado, por lo que el interruptor de embedding carry es un no-op.
- Restricciones de licencia: los pesos son MIT, pero el corpus de anneal incluye OpenMathInstruct-2 (CC-BY-4.0, requiere atribución) y FineWeb-Edu (ODC-By 1.0, también con atribución); el componente Nemotron está sujeto a los términos de NVIDIA. Cualquier redistribución de los pesos o derivados debe mantener esa atribución.
- La arquitectura proviene del código Parcae upstream (MIT, (c) 2026 Hayden Prairie); estos pesos se entrenaron de forma independiente y no son una release oficial de Parcae.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337
- Brazo compañero (scmdm-concat): https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337
- Checkpoint padre: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Código (loaders, sampler, carry de estado, harness de evaluación): https://github.com/sdi1100041/carry-looped-diffusion
- Parcae upstream: https://github.com/sandyresearch/parcae
- Paper: https://arxiv.org/abs/2612.24815
