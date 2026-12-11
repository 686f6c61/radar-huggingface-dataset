# aybarsayan/Aybars-Bilge-9B-Base-GGUF

## Resumen

Aybars-Bilge-9B-Base-GGUF es una conversión no oficial a formato GGUF del modelo BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de 9.000 millones de parámetros, preentrenado en turco e inglés, que se distribuye como modelo base (no instruido). Esta conversión, publicada por el usuario independiente aybarsayan, permite ejecutar el modelo localmente con llama.cpp en cuantizaciones Q8_0 y Q4_K_M.

La relevancia de esta ficha radica en que Bilge-9B es uno de los pocos modelos abiertos de escala media con entrenamiento nativo en turco, un idioma tradicionalmente infrarrepresentado en los grandes modelos multilingües. La conversión incluye una innovación técnica destacable: Bilge-9B emplea su propio pre-tokenizador BPE, cuya expresión regular es la de Llama 3 sin la rama de contracciones inglesas, lo que obliga a introducir un tipo de pre-tokenizador nuevo (`bilge`) que el llama.cpp upstream todavía no reconoce.

El repositorio es explícitamente no oficial y no está respaldado por TÜBİTAK. Al ser un modelo base, no dispone de plantilla de chat ni sigue instrucciones: está pensado para continuación de texto. La licencia es la Bilge Community License 1.0, propia de TÜBİTAK, con sección de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base preentrenado) |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q8_0 (8 bits), Q4_K_M (4 bits); referencia bf16 no subida |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | GGUF (conversion desde safetensors bf16) |

## Arquitectura y entrenamiento

Bilge-9B-base es un transformer decoder-only de 9.000 millones de parámetros, preentrenado por TÜBİTAK BİLGEM sobre datos en turco e inglés. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya ajuste por preferencias, pero este dato no está confirmado en la información disponible. El tokenizador es un BPE propio derivado del patrón de Llama 3, al que se le ha eliminado la rama de contracciones inglesas (`'s`, `'t`, `'re`, `'ve`, `'m`, `'ll`, `'d`); esta decisión preserva el tratamiento de los sufijos con apóstrofo del turco, de modo que `İstanbul'da` se segmenta como `İstanbul` + `'da` en lugar de `'d` + `a`.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` sobre los safetensors bf16 originales (18,06 GB) y posteriormente con `llama-quantize` para producir Q8_0 y Q4_K_M. No hubo fine-tuning ni otras modificaciones de los pesos. La validación incluyó una comprobación del tokenizador sobre 1.735 textos (~97.000 tokens) con coincidencia exacta de IDs en todos los casos, una comparación de perplejidad entre transformers (fp32) y el GGUF bf16 en llama.cpp con desviación inferior al 0,1 %, y un análisis de divergencia KL frente al bf16: Q8_0 presenta KLD media de 0,0017 con el mismo token top-1 el 97,0 % de las veces, mientras que Q4_K_M coincide en el top-1 el 90,6 % de las veces.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, sin instrucciones).
- Capacidad nativa en turco, incluyendo morfología con sufijos y apóstrofos.
- Capacidad en inglés como segundo idioma de entrenamiento.
- Inferencia local mediante llama.cpp con soporte de aceleración GPU (`-ngl`).
- Ejecución en cuantizaciones de 8 y 4 bits con pérdida de calidad medida y acotada.
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso instruido.
- No dispone de plantilla de chat ni de etiquetas think.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Continuación de texto en turco para generación de borradores: el modelo completa fragmentos de texto administrativo o divulgativo en turco con fluidez nativa, aprovechando su preentrenamiento específico en ese idioma; se usa con `llama-server` y el endpoint `/completion`.
- Investigación lingüística sobre turco: al ser un modelo base con tokenizador propio, permite estudiar segmentación BPE, morfología y distribución de probabilidades en corpus turcos sin sesgo de ajuste instruccional.
- Generación de datos sintéticos en turco: sirve como generador de texto para aumentar corpus de entrenamiento o evaluación en dicho idioma, con la advertencia de que puede producir contenido fluido pero factualmente incorrecto.
- Evaluación comparativa de cuantizaciones: los ficheros Q8_0 y Q4_K_M, con perplejidad y KLD documentadas, permiten medir el impacto real de la cuantización en un modelo de 9B sobre texto turco de oficina.
- Fine-tuning posterior como base: al ser un modelo preentrenado, es un punto de partida adecuado para ajuste supervisado o DPO en tareas turcas específicas (clasificación, extracción, resumen) antes de desplegar en producción.
- Despliegue en hardware de gama consumer: con 5,5 GB en Q4_K_M, cabe en GPUs de 8 GB de VRAM y permite prototipado local de aplicaciones en turco sin depender de servicios en la nube.
- Traducción asistida turco-inglés como tarea de continuación: con prompts del tipo "Türkçe: ... İngilizce:", el modelo puede producir traducciones aproximadas, aunque sin garantías de calidad por no estar instruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente aporta métricas de calidad de la conversión y cuantización:

| Metrica | bf16 (referencia) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Tamano del fichero | 18,1 GB | 9,6 GB | 5,5 GB |
| Perplejidad (turco, llama-perplexity) | 11,98 | 12,00 | 12,40 |
| KLD media vs bf16 | — | 0,0017 | No disponible |
| Coincidencia token top-1 vs bf16 | — | 97,0 % | 90,6 % |

La perplejidad se midió con `llama-perplexity`, `-c 512 --chunks 8`, sobre ~350.000 caracteres de turco administrativo cotidiano; el autor advierte que solo deben compararse entre sí.

## Requisitos de hardware

- VRAM estimada: ~5,5 GB para Q4_K_M y ~9,6 GB para Q8_0, más overhead de contexto KV cache.
- GPU recomendadas: A100 o H100 para despliegue de producción con contexto largo; RTX 4090 (24 GB) para Q8_0 con margen amplio.
- Cabe en GPU consumer: Q4_K_M en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060); Q8_0 en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`) con el parche `bilge-pretokenizer.patch` aplicado y compilación con `-DGGML_CUDA=ON`. LM Studio, Ollama y otras herramientas basadas en llama.cpp upstream rechazarán los ficheros con `unknown pre-tokenizer type: 'bilge'` hasta que se incorpore el soporte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-base (esta conversion) | 9B | No disponible | tr, en | bilge-community-1.0 | GGUF (Q8_0, Q4_K_M) |
| Llama 3.1 8B | 8B | 128k | Multilingue (incluye turco) | Llama 3.1 Community | safetensors, GGUF |
| Qwen2.5 7B | 7B | 128k | Multilingue (incluye turco) | Apache 2.0 (mayoria de tamanos) | safetensors, GGUF |
| Gemma 2 9B | 9B | 8k | Multilingue | Gemma Terms of Use | safetensors, GGUF |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada. La ventaja diferencial de Bilge-9B es su entrenamiento nativo en turco y su tokenizador adaptado a la morfología turca; su desventaja es la licencia propia restrictiva y la falta de soporte en herramientas estándar.

## Limitaciones y advertencias

- Modelo base sin instrucciones: no sigue órdenes ni dispone de plantilla de chat; debe usarse como continuación de texto.
- Riesgo alto de alucinación: el autor advierte que, como cualquier modelo base, puede generar texto fluido pero factualmente incorrecto.
- Requiere llama.cpp parcheado: sin el parche `bilge-pretokenizer.patch`, las herramientas estándar (Ollama, LM Studio) rechazan los ficheros.
- Conversión no oficial: no está aprobada, probada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Licencia restrictiva: la bilge-community-1.0 incluye una sección de uso aceptable y condiciones propias; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto oficial no documentada en la información disponible; los ejemplos usan 4.096 tokens.
- Sesgos específicos no documentados en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/aybarsayan/Aybars-Bilge-9B-Base-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
- Parche del pre-tokenizador: `bilge-pretokenizer.patch` (incluido en el repositorio de la conversión)
