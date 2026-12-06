# LibraxisAI/whisper-large-v3-turbo-mlx-PL-BIGOS-LoRA-q8

## Resumen

`whisper-large-v3-turbo-mlx-PL-BIGOS-LoRA-q8` es un checkpoint experimental de reconocimiento automatico del habla (ASR) publicado por LibraxisAI. Se construye fusionando el adaptador PEFT LoRA de dominio medico polaco `AleksanderObuchowski/whisper-large-v3-turbo-med-pl-lora-r64-enc-dec-lr2e-04-ep5-whisper_bigos_all_fair` sobre el checkpoint cuantizado `LibraxisAI/whisper-large-v3-turbo-mlx-q8`, que a su vez deriva de `openai/whisper-large-v3-turbo`. El resultado se re-cuantiza en formato MLX affine de 8 bits con `group_size` 32, pensado para evaluacion en Apple Silicon con Metal.

El modelo hereda la arquitectura Whisper large-v3-turbo: 32 capas de encoder y 4 de decoder, 128 bins mel y un vocabulario de 51.866 tokens. El adaptador LoRA se aplico con rango 64 y alpha 128 sobre 192 proyecciones (encoder y decoder: `q_proj`, `k_proj`, `v_proj`, `fc1`, `fc2`), y reporta en su split de evaluacion upstream un WER del 12,69 % y un CER del 4,34 %.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general, sino una pieza de benchmarking para ASR medico en polaco sobre hardware Apple. El propio autor advierte de que exhibe alucinaciones clinicas ante silencios o ruido de baja SNR y de que degrada numeros aislados, por lo que recomienda los checkpoints sin fusionar para dictado general polaco-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 32 capas encoder / 4 capas decoder |
| Parametros totales | no disponible (pesos cuantizados: 913.684.263 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper: 30 s) |
| Tipos de cuantizacion | MLX affine 8 bits, `group_size` 32 |
| Idiomas soportados | pl, en, multilingue |
| Licencia | MIT |
| Formato de pesos | MLX affine safetensors (`weights.safetensors`, 913,7 MB) |

## Arquitectura y entrenamiento

La base es Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder con 128 bins mel de entrada, 32 capas en el encoder y 4 en el decoder, y vocabulario de 51.866 tokens. Sobre esa base se aplico un adaptador LoRA entrenado por Aleksander Obuchowski sobre corpus de dictado medico polaco y el conjunto BIGOS, con rango 64, alpha 128 y escala 2,0, sobre 192 proyecciones (`q_proj`, `k_proj`, `v_proj`, `fc1`, `fc2`).

La fusion se realizo de forma aritmetica: de-cuantizacion de los pesos base Q8 a FP32, calculo de `W' = W_base + (alpha/r) * B @ A` en FP32, conversion a FP16 y re-cuantizacion a MLX affine de 8 bits con `group_size` 32. Los tensores no objetivo (`decoder.token_embedding`, proyecciones `*.out`, `encoder.conv1/conv2`, parametros de LayerNorm, `positional_embedding` y `alignment_heads`) se preservan bit a bit respecto al checkpoint base. No se documentan en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en polaco e ingles, con soporte multilingue heredado de Whisper.
- Reconocimiento de dictado medico en polaco, incluida terminologia clinica.
- Mejora observada en la recuperacion de arranques de frase suaves (por ejemplo, conjunciones iniciales en voz baja como "Ale").
- Decodificacion greedy con `language="pl"` mediante `mlx_whisper`.
- Ejecucion en Apple Silicon con Metal mediante MLX.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Benchmarking de ASR medico en polaco: sirve como punto de comparacion frente a los checkpoints base sin fusionar (`whisper-large-v3-turbo-mlx-q8` y `whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4`) dentro del pipeline `x9eval` del autor.
- Experimentos de dominio clinico en polaco: util para medir como un adaptador LoRA de dictado medico altera la distribucion de errores en terminologia especializada.
- Comparacion de ensembles: al preservar bit a bit los tensores no objetivo, permite aislar el efecto del adaptador en pruebas A/B controladas.
- Prototipado en Apple Silicon: con 913,7 MB de pesos en 8 bits, se puede cargar en portatiles Mac para pruebas de transcripcion local sin GPU dedicada.
- Investigacion sobre alucinaciones ASR: el comportamiento documentado ante silencios (frases de alta medica en polaco) lo convierte en un caso de estudio util para disenar y validar puertas VAD.
- Evaluacion de robustez en code-switching polaco-ingles: permite analizar la recuperacion de arranques suaves y la degradacion en numerales tecnicos.
- No se recomienda para dictado general polaco-ingles en produccion; para ese fin el autor remite a los checkpoints sin fusionar.

## Benchmarks y rendimiento

Resultados reportados por el autor del adaptador LoRA upstream en su split de evaluacion: WER 12,69 % y CER 4,34 %. No se detalla la composicion exacta de ese split en la informacion disponible.

Comparativa cualitativa observada en Apple Silicon Metal con `x9stt` (`language="pl"`, decodificacion greedy):

| Caso de prueba | mlx-q8 | mlx-GPTQ-Hessian-q4 | PL-BIGOS-LoRA-q8 |
|---|---|---|---|
| Frase continua PL + EN con inicio suave | Pierde "Ale" inicial, conserva "computer use" | Pierde "Ale" inicial, conserva "computer use" | Recupera "Ale" inicial y conserva "computer use" |
| Comando tecnico PL + EN de canal | Exacto ("...na kanale 7.") | Exacto ("...na kanale 7.") | Inserta "w tej chwili" e inflexiona "7 → siódtym" |
| Numerales polacos aislados (5x "piec") | Exacto | Exacto | Degrada ("Panci Pansci Pansci.") |
| Clip casi silencioso sin puerta VAD | Cierre generico de Whisper ("Dziekuje za uwage.") | Cierre generico de Whisper | Alucinacion medica ("Wskazana kontrola w poradni kardiologicznej...") |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por no ser aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB para los pesos en 8 bits; el pico real depende del buffer de audio y del runtime MLX.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con backend Metal.
- GPU dedicadas NVIDIA (A100, H100, RTX 4090): no es el objetivo del checkpoint; el formato MLX affine no es directamente compatible con vLLM, TGI o llama.cpp.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Despliegue: `mlx_whisper` en Python; el autor referencia el pipeline `x9stt` y el ecosistema `x9bus`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| LibraxisAI/whisper-large-v3-turbo-mlx-PL-BIGOS-LoRA-q8 | no disponible (913,7 MB en 8 bits) | ventana audio 30 s | MLX affine 8 bits, group 32 | MIT | ASR medico polaco, fusion LoRA |
| LibraxisAI/whisper-large-v3-turbo-mlx-q8 | no disponible | ventana audio 30 s | MLX affine 8 bits | MIT | ASR general PL + EN, sin fusion |
| LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4 | no disponible | ventana audio 30 s | GPTQ-Hessian 4 bits | MIT | ASR general PL + EN, 4 bits |
| openai/whisper-large-v3-turbo | 809 M (aproximado, large-v3-turbo) | ventana audio 30 s | FP16 / FP32 | MIT | ASR multilingue de proposito general |

## Limitaciones y advertencias

- Alucinaciones clinicas ante silencio o ruido de baja SNR: sin una puerta VAD estricta aguas arriba, puede generar frases de alta medica en polaco (por ejemplo, "Wskazana kontrola w poradni kardiologicznej...").
- Degradacion en numerales aislados y en inflexiones tecnicas de numeros: "piec" repetido se transcribe como "Panci Pansci Pansci" y "7" puede convertirse en "siódtym".
- Insercion de texto no presente en el audio: en comandos tecnicos puede anadir "w tej chwili".
- No apto para dictado general polaco-ingles en produccion; el autor recomienda explicitamente los checkpoints sin fusionar.
- Modelo experimental: no hay garantias de estabilidad entre versiones ni de soporte a largo plazo.
- Licencia MIT, permisiva para uso comercial, pero la responsabilidad sobre el uso clinico recae en el integrador; no es un dispositivo medico.
- Riesgo de sesgo hacia el dominio medico polaco por el corpus de entrenamiento del adaptador.
- El formato MLX affine limita el despliegue a Apple Silicon; no es portable a stacks CUDA sin conversion.
- No se documentan metricas de latencia, throughput ni consumo energetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-PL-BIGOS-LoRA-q8
- Checkpoint base MLX Q8: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-q8
- Checkpoint GPTQ-Hessian Q4: https://huggingface.co/LibraxisAI/whisper-large-v3-turbo-mlx-GPTQ-Hessian-q4
- Adaptador LoRA upstream: https://huggingface.co/AleksanderObuchowski/whisper-large-v3-turbo-med-pl-lora-r64-enc-dec-lr2e-04-ep5-whisper_bigos_all_fair
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
