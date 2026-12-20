# Bayhakl1/MiniGrimm

## Resumen
MiniGrimm es un modelo de lenguaje decoder-only en ingles de 48,29 millones de parametros (42,00 M sin contar embeddings) desarrollado por Bayhakl1 y entrenado desde cero sobre aproximadamente 12,55 mil millones de tokens unicos. Se disena siguiendo el escalado "deep-and-thin" al estilo MobileLLM, con 28 capas y una dimension oculta de 384, y se entrena con el optimizador Muon (AdamW para embeddings y normalizaciones). Tras el preentrenamiento recibe una etapa corta de Supervised Fine-Tuning con mascara de asistente.

El modelo se exporta en formato nativo `Qwen3ForCausalLM` (`model_type: qwen3`) sin archivos `.py` personalizados, por lo que carga directamente en `transformers` (version 4.51 o superior) sin `trust_remote_code=True` y se convierte a GGUF para inferencia en CPU o movil con `llama.cpp`. Su interes reside en explorar hasta donde llegan la calidad de datos, la profundidad y una tokenizacion con separacion de digitos individuales en el regimen sub-50M, especialmente en aritmetica de primaria y razonamiento corto.

Es un modelo experimental con ventana de contexto de solo 512 tokens y licencia CC-BY-NC-4.0 (no comercial). El propio autor advierte de que no es un asistente general fiable: alucina trivia, nombres y fechas, y falla en logica multi-paso compleja. Su uso realista es la investigacion en modelos diminutos, la experimentacion en dispositivo y como base ligera para fine-tunes de dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 28 capas, hidden_size 384, intermediate_size 960, SwiGLU con SiLU sin bias |
| Parametros totales | 48.292.736 (48,29 M), con embeddings de entrada/salida atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en la model card; al exportarse a GGUF es compatible con las cuantizaciones habituales de llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 193,2 MB, tensores en FP32); conversion directa a GGUF |

Datos adicionales de arquitectura: atencion Grouped-Query Attention con 6 cabezas de query, 2 cabezas KV y head_dim 64, mas QK-Norm; normalizacion Pre-norm RMSNorm; posiciones RoPE con `rope_theta = 10000.0`; tokenizer Byte-Level BPE propio de 16.384 tokens con separacion de digitos individuales (`\p{N}`) y 6 tokens de control.

## Arquitectura y entrenamiento
MiniGrimm es un transformer decoder-only denso de 48,29 M de parametros totales, de los cuales 42,00 M son no-embedding (la tabla de embeddings aporta 6.291.456 parametros y esta atada entre entrada y salida). La profundidad y anchura siguen el patron MobileLLM de 28 capas con `hidden_size = 384` e `intermediate_size = 960`, con activacion SwiGLU/SiLU sin bias. La atencion usa GQA (6 cabezas de query y 2 KV, `head_dim = 64`) con QK-Norm, y el bloque de normalizacion y posiciones combina RMSNorm pre-norm y RoPE con theta 10000.

El preentrenamiento se realizo desde cero sobre unos 12,55 mil millones de tokens unicos con el optimizador Muon, reservando AdamW para embeddings y normalizaciones. Durante el entrenamiento en PyTorch se aplico mascara causal intra-documento en los limites de `<|endoftext|>` y logit soft-capping a 30,0; el checkpoint publicado se mapea a `Qwen3ForCausalLM` estandar (`rms_norm_eps = 1e-6`, sin soft-capping) para compatibilidad nativa con `transformers` y `llama.cpp`. Posteriormente se aplico una etapa corta de SFT con mascara de asistente usando una mezcla amplia de datasets: GSM8K, SmolTalk, UltraChat 200k, Tulu-3 personas, No Robots, FineWeb-Edu, SmolLM Corpus, Wikipedia, OpenOrca, WebInstructSub, OpenMathInstruct-2, CoT-Collection, orca-math-word-problems-200k, WildChat-1M, Magpie-Pro-1M, UltraInteract SFT y WizardLM Evol Instruct. La tokenizacion con separacion de digitos individuales es una innovacion deliberada orientada a aritmetica elemental.

## Capacidades
- Generacion de texto en ingles con formato de chat por turnos mediante tokens de control (`<|endoftext|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento aritmetico de primaria (word problems estilo GSM8K) favorecido por la tokenizacion de digitos individuales.
- Instrucciones cortas y Q&A factual de baja complejidad tras la etapa de SFT.
- Soporte opcional de system prompt.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo thinking ni de capacidades de vision o audio.
- Capacidad de agentes y razonamiento multi-paso: no disponible; el autor indica explicitamente que falla en logica multi-paso compleja.
- Multilingue: solo ingles.

## Casos de uso
- Investigacion en modelos sub-50M: sirve como punto de partida reproducible para estudiar el efecto de la profundidad (28 capas con d_model 384), el optimizador Muon y la tokenizacion de digitos en el regimen de 48 M de parametros.
- Experimentacion on-device y en CPU: al exportarse a GGUF y cargarse sin codigo personalizado, puede ejecutarse en portatiles, Raspberry Pi o moviles con `llama.cpp`, con un coste de memoria en el orden de cientos de MB en FP32 y menos tras cuantizar.
- Base para fine-tunes de dominio estrecho: el propio autor cita `Bayhakl1/MiniGrimm-Social` como ejemplo; su tamano permite reentrenar en una sola GPU consumer con datasets pequenos y ciclos rapidos.
- Prototipado de pipelines de chat con formato de turnos: permite validar plantillas de prompt con tokens especiales y estrategias de parada (`<|end|>` y `<|endoftext|>`) antes de migrar a modelos mayores.
- Evaluacion de tecnicas de decodificacion: util para comparar greedy frente a muestreo (temperatura 0,65, top_p 0,9, repetition_penalty 1,1 segun la model card) en tareas de aritmetica y Q&A corto.
- Docencia y formacion: ejemplo completo y pequeno de un pipeline de preentrenamiento mas SFT con exportacion a formato `transformers` y GGUF, apto para explicar el ciclo de vida de un LLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 193,2 MB en FP32 (48,29 M de parametros); en FP16/BF16 serian unos 97 MB y en cuantizacion de 4 bits del orden de 25-30 MB de pesos, mas la memoria de la cache KV para 512 tokens de contexto, que es despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) ejecuta el modelo con holgura; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU sin problemas.
- Opciones de despliegue: `transformers` (>= 4.51, sin `trust_remote_code`), `llama.cpp` via GGUF, y en general cualquier runtime compatible con Qwen3ForCausalLM; la model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MiniGrimm | 48,29 M | 512 | en | CC-BY-NC-4.0 | SFT, tokenizacion con digitos individuales, formato Qwen3 |
| SmolLM2-135M | 135 M | 2048 (segun version) | en | Apache-2.0 | Mayor tamano y contexto; no disponible en la informacion proporcionada mas detalle |
| Qwen3-0.6B | ~0,6 B | no disponible | multilingue | no disponible | Mismo formato de arquitectura, escala muy superior |
| MobileLLM-125M | 125 M | no disponible | en | no disponible | Referencia de escalado deep-and-thin citada por el autor |

La comparativa se limita a datos de catalogo; no hay resultados de benchmarks de MiniGrimm que permitan comparar rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias
- Alucinacion alta en conocimiento factual: el autor advierte de que inventa trivia, nombres y fechas.
- Razonamiento multi-paso limitado: falla en logica compleja; solo es razonable en aritmetica de primaria y Q&A corto.
- Contexto muy reducido (512 tokens): `prompt + max_new_tokens` no puede superar ese limite, lo que descarta conversaciones largas o documentos.
- Solo ingles; no hay soporte multilingue.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin permiso del autor.
- Requiere anteponer `<|endoftext|>` manualmente porque el tokenizer no inserta BOS automaticamente; omitirlo degrada la calidad.
- Diferencias entre entrenamiento y checkpoint publicado: soft-capping y `norm_eps` cambiaron al mapear a `Qwen3ForCausalLM`, por lo que el comportamiento puede diferir ligeramente del entrenado.
- No hay benchmarks publicados que respalden afirmaciones de rendimiento.
- Modelo experimental con 250 descargas y 1 like en el Hub; no hay garantia de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Bayhakl1/MiniGrimm
- Fine-tune de dominio citado por el autor: https://huggingface.co/Bayhakl1/MiniGrimm-Social
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
