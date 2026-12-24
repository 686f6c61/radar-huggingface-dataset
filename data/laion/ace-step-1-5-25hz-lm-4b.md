# laion/ACE-Step-1.5-25Hz-LM-4B

## Resumen

ACE-Step-1.5-25Hz-LM-4B es un modelo de lenguaje Qwen3 de 4.189.554.176 parámetros, publicado por LAION, especializado en la generación autorregresiva de tokens semánticos de música a 25 Hz. Forma parte del ecosistema ACE-Step 1.5 de LAION, que combina un tokenizador semántico de audio, un Diffusion Transformer (DiT) de 4,17B y este LM compositor. El modelo resuelve la tarea de convertir texto (caption, letra, idioma y BPM) en secuencias de tokens semánticos que posteriormente un DiT renderiza a audio estéreo de 48 kHz.

La principal novedad técnica es la resolución temporal: frente al LM original de ACE-Step 1.5 a 5 Hz (un token cada 200 ms), este modelo opera a 25 Hz (un token cada 40 ms), lo que representa una resolución temporal cinco veces mayor para melodía, ritmo, armonía y emoción vocal. El vocabulario de tokens semánticos cubre 64.000 códigos, con 19 idiomas declarados y licencia Apache-2.0. Está marcado como "research preview" y sus pesos son un fine-tune completo (full-FT) sobre `ACE-Step/acestep-5Hz-lm-4B`.

El modelo está pensado para encadenarse con el tokenizador semántico de 25 Hz y el DiT Flow-DPO de 25 Hz del mismo ecosistema. Su entrenamiento se realizó en 32× NVIDIA H100 (MareNostrum 5) con FSDP y una ventana de entrenamiento de 32 segundos, un dato clave para entender su comportamiento en clips más largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo basado en Qwen3, con vocabulario de tokens semánticos de audio de 64.000 códigos |
| Parametros totales | 4.189.554.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 796 tokens = 32,0 s a 25 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, nl, es, pt, it, ru, pl, uk, ro, cs, el, zh, ja, ko, vi, th, id (19 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 398/398 claves, 8,4 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo es un LLM Qwen3 de 4,19B utilizado como compositor de tokens semánticos de música. Genera de forma autorregresiva códigos especiales (`audio_code_0` a `audio_code_63999`) a partir de un prompt estructurado con el formato oficial de chat/CoT de ACE-Step 1.5: `# Instruction`, `# Caption`, `# Lyric` y un bloque YAML dentro de etiquetas think.

El entrenamiento consistió en un fine-tune completo desde `ACE-Step/acestep-5Hz-lm-4B` con un esquema único de learning rate coseno con warmup del 5% (6,0e-5 → 6,0e-6), 61 pasos de warmup sobre 1.223 pasos totales, batch global de 256, 16,8 GB de VRAM por GPU, 0 NaN y 44,4 minutos de tiempo de pared en 32× H100 con FSDP `HYBRID_SHARD`. La fase 1 cubrió 2,0 épocas completas sobre 151.624 canciones multilingües pre-tokenizadas a 25 Hz (ventanas de 796 tokens = 32,0 s, 99,98% de códigos activos), con 15% de dropout CFG "NO USER INPUT" y 40% de recorte variable de duración entre 10 y 30 s. La fase 2 añadió 1,0 época de pulido HQ Gold sobre 10.000 canciones de alta estética balanceadas en 19 idiomas y subgéneros.

## Capacidades

- Generación autorregresiva de tokens semánticos de música a 25 Hz con 64.000 códigos.
- Condicionamiento por caption musical, letra, idioma y BPM.
- Razonamiento en formato CoT mediante un bloque YAML dentro de etiquetas think, con NLL de validación de 0,0143 tras el entrenamiento.
- Generación en 19 idiomas (europeos, asiáticos y otros).
- Producción de ventanas de hasta 32,0 s (796 tokens) dentro de la distribución de entrenamiento.
- Integración con el tokenizador semántico de 25 Hz y el DiT Flow-DPO de 25 Hz del ecosistema ACE-Step 1.5.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio directo: no disponible (el modelo opera sobre tokens semánticos, no sobre audio crudo).

## Casos de uso

- Composición de música a partir de texto y letra: el modelo genera tokens semánticos de 25 Hz condicionados por caption, letra e idioma; el DiT del ecosistema los renderiza a audio estéreo de 48 kHz. Adecuado por su resolución temporal de 40 ms por token.
- Reinterpretación vocal multilingüe: el modelo puede generar variaciones vocales condicionadas por idioma en 19 lenguas; la demo del ecosistema incluye 20 reinterpretaciones vocales en inglés y alemán.
- Prototipado de ideas musicales cortas: para clips de hasta 32 s el modelo opera dentro de la distribución de entrenamiento, con una perplejidad de audio de validación de 1.663,57 (5,0× inferior a la del modelo base a 5 Hz).
- Generación condicionada por BPM y estructura: al aceptar BPM como parte del condicionamiento, es útil para producir bases rítmicas alineadas con tempo en flujos de producción musical.
- Investigación en modelos de lenguaje de audio: el modelo sirve como referencia para estudiar la generación autorregresiva de tokens semánticos a alta tasa (25 Hz frente a 5 Hz) y el efecto de la ventana de entrenamiento en la extrapolación de longitud.
- Cadena de generación texto-a-audio completa: combinado con el tokenizador semántico y el DiT Flow-DPO, permite construir pipelines de texto-a-música sin depender de modelos propietarios, con licencia Apache-2.0.
- Evaluación comparativa de arquitecturas: el modelo se ha usado como brazo evaluado frente a DiT puros en el showcase de 28 canciones, por lo que es útil como baseline en experimentos de generación musical.

## Benchmarks y rendimiento

Métricas de validación durante el entrenamiento (conjunto held-out):

| Checkpoint | Paso | Val Loss ↓ | Val Audio NLL ↓ | Val Audio PPL ↓ | Val Top-1 Acc ↑ | Val CoT NLL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Base `ACE-Step/acestep-5Hz-lm-4B` (zero-shot sobre códigos 25 Hz) | 0 / 1.223 | 8,9689 | 9,0255 | 8.312,39 | 0,60% | 6,3935 |
| Fin de fase 1, época 1 (151,6k canciones) | 592 / 1.223 | 7,2807 | 7,4422 | 1.706,46 | 1,42% | 0,0149 |
| Fin de fase 1, época 2 | 1.184 / 1.223 | 7,2558 | 7,4167 | 1.663,57 | 1,45% | 0,0144 |
| Final, fase 2 HQ Gold | 1.223 / 1.223 | 7,2558 | 7,4167 | 1.663,57 | 1,46% | 0,0143 |

Evaluación end-to-end en el showcase de 28 canciones (76–78 s, 4 idiomas × 7 géneros):

| Brazo del modelo | AudioBox PQ ↑ | AudioBox CE ↑ | AES 497 géneros ↑ | Anti-Hiss ↑ | HF 12–20 kHz ↓ |
|---|---:|---:|---:|---:|---:|
| LM 25 Hz (4,19B) → DiT Flow-DPO (`cover_strength=1.0`, 76–78 s) | 6,913 | 4,778 | 2,146 | 0,348 | -18,01 dB |
| DiT 25 Hz Flow-DPO etapa 3 (T2M puro, `gs=7.0`) | 8,203 | 7,559 | 3,412 | 0,810 | -28,70 dB |
| DiT 25 Hz Gold etapa 2D (T2M puro, `gs=7.0`) | 8,240 | 7,581 | 3,388 | 0,472 | -22,04 dB |
| ACE-Step 1.5 XL Base (T2M puro, `gs=7.0`) | 7,930 | 7,354 | 3,120 | 0,726 | -27,26 dB |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Pesos en BF16 de 4.189.554.176 parámetros: el repositorio ocupa 8,4 GB, lo que implica aproximadamente 8,4 GB de VRAM solo para pesos más el overhead de activaciones y KV cache.
- GPU recomendadas: H100 o A100 para entrenamiento (el autor usó 32× H100 con 16,8 GB de VRAM por GPU en FSDP `HYBRID_SHARD`); para inferencia, GPU de 24 GB o más son suficientes en BF16.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) debería poder cargar los pesos en BF16; con cuantización a 8 o 4 bits el requisito se reduciría, aunque no se han publicado tipos de cuantización soportados.
- Opciones de despliegue: no se especifican en la información disponible; al tratarse de un modelo Qwen3 con safetensors, es compatible con stacks de inferencia estándar para modelos Transformer, pero no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (val PPL audio) | Licencia |
|---|---|---|---|---|
| ACE-Step-1.5-25Hz-LM-4B (este) | 4,19B | 796 tokens = 32,0 s a 25 Hz | 1.663,57 | Apache-2.0 |
| ACE-Step/acestep-5Hz-lm-4B (base) | 4B | no disponible (5 Hz) | 8.312,39 en códigos 25 Hz zero-shot | Apache-2.0 |
| DiT 25 Hz Flow-DPO (etapa 3) | 4,17B | no disponible | AES 3,412; PQ 8,203 en showcase | no disponible |
| DiT 25 Hz Gold (etapa 2D) | no disponible | no disponible | AES 3,388; PQ 8,240 en showcase | no disponible |

Comparativa con modelos de generación musical de otras familias: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de entrenamiento de 32,0 s (796 tokens): generar clips de hasta 32 s permanece dentro de la distribución; extrapolar a 76–78 s (1.946 tokens, 2,45× la longitud de entrenamiento) con `cover_strength=1.0` introduce deriva en la parte final de algunas piezas.
- En el showcase de 76–78 s, la cadena LM → DiT obtiene peores métricas de calidad (PQ 6,913, AES 2,146, HF -18,01 dB) que los DiT puros (PQ 8,203–8,240, AES 3,388–3,412, HF -27,26 a -28,70 dB); el modelo es una pieza de un pipeline, no un generador de audio autónomo.
- Estado "research preview": no es un modelo de producción y no se documentan garantías de estabilidad.
- Precisión top-1 de validación baja (1,46%) sobre el vocabulario de 64.000 códigos; la calidad final depende del DiT de renderizado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo generativo autorregresivo sobre 64.000 códigos, puede producir secuencias poco plausibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se han documentado términos adicionales sobre los datos de entrenamiento ni derechos de las canciones usadas.
- Idiomas: 19 declarados; no se detalla el rendimiento por idioma más allá de 20 reinterpretaciones vocales en inglés y alemán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B
- Modelo base: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
- Tokenizador semántico 25 Hz: https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer
- DiT Flow-DPO 25 Hz: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO
- Space de showcase: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase
- Space de codec lab: https://huggingface.co/spaces/laion/acestep-15-25hz-codec-lab
