# micic-mihajlo/diffusiongemma-tweet-v5-lora

## Resumen

DiffusionGemma-26B-A4B-it Tweet-v5 LoRA es un adaptador PEFT de tipo LoRA sobre el modelo base google/diffusiongemma-26B-A4B-it, un transformer de difusión por bloques (block-diffusion) de 26.000 millones de parámetros totales con 4.000 millones activos (MoE). El adaptador lo desarrolla el usuario micic-mihajlo y su objetivo es convertir indicaciones breves ("sparks") en publicaciones de X/Twitter con tono humano, directas y naturales, evitando los vicios típicos de texto generado por IA: antítesis de relleno, palabras de moda y hechos inventados.

El adaptador tiene un rango LoRA de 32 con alpha 64, lo que supone 74,82 millones de parámetros entrenables (0,289 % del total). Se entrenó en tres fases sobre 619 tuits humanos auditados y 68 candidatos verificados generados por el propio modelo (ReST adversarial), todo ello en 38,3 minutos sobre una NVIDIA H200. El repositorio ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en que demuestra un flujo de alineación completo sobre una arquitectura de difusión (no autorregresiva clásica) para una tarea de estilo muy concreta, con evaluación cuantitativa contra el modelo base y contra referencias humanas. No obstante, el propio autor documenta una limitación clara: los textos generados son mucho más cortos que los humanos (77,5 caracteres de media frente a 185,7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusión por bloques con encoder causal y decoder de difusión; mezcla de expertos (MoE) en el modelo base |
| Parametros totales | 74,82 M de parámetros entrenables en el adaptador (0,289 % del base); modelo base de 26B |
| Parametros activos | 4B en el modelo base (A4B); no aplica al adaptador |
| Longitud de contexto | Canvas de 256 posiciones para el adaptador; contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento usó bitsandbytes con PagedAdamW8bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DiffusionGemma, un modelo con encoder causal y decoder de difusión con pesos atados entre ambos. Los módulos objetivo del LoRA son self_attn.{q,k,v,o}_proj y mlp.{gate,up,down}_proj en el decoder (410 módulos) y en encoder.language_model (410 módulos), más decoder.self_conditioning.{gate,up,down}_proj (6 módulos), sumando 826 tensores LoRA. Se excluyen explícitamente vision_tower, router.proj, embed_tokens y lm_head. El autor advierte de que no debe llamarse a merge_and_unload() porque los pesos están atados; hay que mantener el adaptador vía PEFT y generar con model.get_base_model().generate(...).

El entrenamiento se organiza en tres fases. La fase 1 es SFT de difusión por bloques sobre 619 tuits humanos auditados (3 épocas, 117 pasos, lr 1,5e-4, pérdida de 2,4473 a 0,4834). La fase 2 es minería ReST adversarial: se generan 1.440 candidatos a partir de 240 sparks, se filtran con tweet_gate_v6 (70,1 % limpios) y se puntúan con un super-ensemble detector de humanidad de tres arquitecturas (ModernBERT-base 0,40 + DeBERTa-v3-large 0,35 + RoBERTa-base 0,25), del que pasan 159; tras un juez de fidelidad JSON del modelo base, quedan 68 ganadores verificados. La fase 3 es SFT conjunto con los 619 humanos más los 68 ganadores con peso doble (755 filas, 2 épocas, 96 pasos, lr 8e-5). El objetivo de difusión usa empaquetado en canvas único de 256 posiciones, corrupción aleatoria uniforme de tokens t ~ U(1e-3, 1) sin token [MASK], entropía cruzada plana sobre todas las posiciones supervisadas, autocondicionamiento en dos pasadas al 50 % y una pérdida auxiliar autorregresiva del encoder causal (alpha 0,15, softcap de logits 30,0).

## Capacidades

- Generación de texto breve en inglés con estilo de publicación de X/Twitter, a partir de indicaciones escuetas ("sparks").
- Supresión de muletillas de IA: antítesis, palabras de moda y "slop" (cero violaciones de este tipo en las 71 pruebas no vistas).
- Fidelidad factual al contenido de la indicación, con verificación mediante juez de fidelidad JSON en el pipeline de entrenamiento.
- Generación por difusión por bloques con autocondicionamiento, no solo decodificación autorregresiva.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingües limitadas al inglés.
- Sin soporte de visión, audio ni modo de razonamiento explícito documentado (aunque el modelo base incluye vision_tower, el adaptador lo excluye).

## Casos de uso

- Generación de borradores para redes sociales: dado un hecho o idea breve, el adaptador produce un tuit directo y con tono humano, adecuado para equipos de contenido que quieren evitar el estilo reconocible de IA.
- Reescritura de contenido corporativo: convertir notas de prensa o mensajes internos en publicaciones concisas para X, aprovechando que el adaptador elimina antítesis y palabras de moda.
- Pruebas A/B de mensajes: generar variantes cortas de un mismo mensaje para medir engagement, dado que el modelo produce salidas de ~77 caracteres de media.
- Investigación sobre detección de texto generado: el adaptador y su pipeline de evaluación (super-ensemble detector de humanidad) sirven como caso de estudio para estudiar la frontera entre texto humano y sintético.
- Prototipado de asistentes de comunicación: integrar el adaptador en un pipeline PEFT sobre DiffusionGemma para generar respuestas breves en inglés en herramientas de gestión de comunidad.
- Fine-tuning de referencia para arquitecturas de difusión: el flujo de tres fases (SFT, ReST adversarial con filtros y SFT conjunto) es replicable para otras tareas de estilo sobre modelos de difusión.
- Generación de contenido con restricciones factuales: cuando se necesita que el texto no invente datos, el adaptador mantiene fidelidad factual en el 100 % de las pruebas no vistas (frente al 98,6 % del base).

## Benchmarks y rendimiento

Evaluación sobre 71 prompts no vistos (max_new_tokens=256, max_denoising_steps=48, t de 0,4 a 0,8), comparando base (disable_adapter) frente a LoRA entrenado y referencia humana:

| Métrica | Base | LoRA entrenado | Delta | Referencia humana |
|---|---|---|---|---|
| p_human medio (ensemble de 3) | 0,2048 | 0,3457 | +0,1409 | 0,5950 |
| p_human mediano | 0,1802 | 0,3065 | +0,1263 | 0,6061 |
| p_human >= 0,55 | 1,4 % | 16,9 % | +15,5 % | 60,6 % |
| p_human >= 0,70 | 0,0 % | 7,0 % | +7,0 % | 38,0 % |
| ModernBERT-base p_human | 0,3098 | 0,3264 | +0,0166 | 0,6866 |
| DeBERTa-v3-large p_human | 0,0613 | 0,2159 | +0,1546 | 0,4825 |
| RoBERTa-base p_human | 0,2377 | 0,5583 | +0,3206 | 0,6059 |
| Gate v6 limpio | 95,8 % | 87,3 % | -8,5 % | 94,4 % |
| Limpio y p_human >= 0,55 | 1,4 % | 14,1 % | +12,7 % | 56,3 % |
| Sin antítesis | 98,6 % | 100,0 % | +1,4 % | 98,6 % |
| Sin muletillas | 100,0 % | 100,0 % | 0,0 % | 100,0 % |
| Sin palabras tabú | 98,6 % | 100,0 % | +1,4 % | 100,0 % |
| Fidelidad factual | 98,6 % | 100,0 % | +1,4 % | 98,6 % |
| Coherencia correcta | 100,0 % | 100,0 % | 0,0 % | 97,2 % |
| Fidelidad al spark (heurística) | 100,0 % | 73,2 % | -26,8 % | 87,3 % |
| Longitud media (caracteres) | 199,0 | 77,5 | -121,5 | 185,7 |
| Tokens por pasada | 6,57 | 1,22 | -5,35 | — |

En comparación directa, el LoRA gana al base en el 71,8 % de los casos según p_human bruto (+0,1408 de delta medio) y en el 64,8 % según métrica compuesta (primero gate limpio, luego p_human). No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base de 26B requiere VRAM considerable. El entrenamiento se hizo con pico de 69,2 GB sobre una H200 de 141 GB.
- Para inferencia del base en precisión completa se estiman del orden de 50-60 GB de VRAM; con cuantización de 8 bits, alrededor de 26-30 GB; con 4 bits, alrededor de 14-16 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: H200 o H100 para el base sin cuantizar; A100 80 GB como alternativa; RTX 4090 (24 GB) solo con cuantización agresiva del base.
- Cabe en GPU de consumo únicamente con cuantización de 4 bits del modelo base y manteniendo el adaptador en PEFT.
- Opciones de despliegue: PEFT con transformers desde main (5.26+); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo (tres fases) tardó 38,3 minutos en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-it Tweet-v5 LoRA | 74,82 M entrenables sobre base de 26B (4B activos) | Canvas de 256 posiciones | LoRA de difusión por bloques para tuits | Apache 2.0 | Hugging Face |
| google/diffusiongemma-26B-A4B-it (base) | 26B (4B activos) | No disponible | Difusión por bloques generalista | No disponible | Hugging Face |
| poseljacob/Inkling-2-Mini-tweet-v5 | No disponible | No disponible | Detector de humanidad de tuits (ensemble de 3) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de texto generalistas (tipo Llama o Mistral) para esta tarea específica en la información proporcionada.

## Limitaciones y advertencias

- Brevedad excesiva: las salidas son mucho más cortas que las humanas (77,5 frente a 185,7 caracteres); 9 de 71 prompts activan el filtro too_short por debajo de 35 caracteres. El autor lo atribuye a la entropía cruzada plana sobre 256 posiciones, que pondera en exceso los ~210 tokens de relleno <eos>.
- Menor fidelidad al spark en compresión de múltiples hechos: 73,2 % frente al 100 % del base, por la tendencia a recortar contenido.
- Solo inglés; no hay soporte multilingüe documentado.
- Es un adaptador, no un modelo autónomo: requiere el base google/diffusiongemma-26B-A4B-it y transformers desde main (5.26+).
- No debe llamarse a merge_and_unload() por los pesos atados; hay que usar PeftModel.from_pretrained y generar con get_base_model().generate(...).
- Riesgo de alucinación mitigado pero no eliminado: la fidelidad factual se midió con un juez del propio modelo base, no con verificación externa independiente.
- Sesgos: el corpus de entrenamiento son 619 tuits humanos y candidatos filtrados por un detector concreto; puede heredar sesgos de estilo y temática de ese conjunto.
- Uso comercial permitido por Apache 2.0, pero la calidad está validada solo para publicaciones breves en X/Twitter en inglés.
- Sin datos publicados de latencia, throughput ni despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-lora
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Detector de humanidad usado en el pipeline: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset de entrenamiento: poseljacob/tweet-human-vs-ai-v5 (referenciado en la model card)
- Evaluación detallada: eval_summary.md y eval_comparison.json incluidos en el repositorio del adaptador
