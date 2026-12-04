# LoganResearch/cyborg-translator-en-ru

## Resumen

Cyborg Translator EN↔RU es un modelo de traducción bilingüe inglés-ruso desarrollado por LoganResearch, construido íntegramente desde cero sin partir de ningún modelo preentrenado de traducción. Se trata de un transformer causal de estilo GPT con aproximadamente 260 millones de parámetros (259.764.224 en safetensors), entrenado sobre un corpus propio de unas 40 obras de dominio público en inglés, traducidas al ruso mediante un pipeline automatizado y filtradas por alineación a nivel de frase.

El proyecto pone el foco en la curación de datos, el diseño del tokenizador y la alineación mediante ajuste supervisado, más que en la escala. Emplea un tokenizador SentencePiece BPE de 32.000 tokens entrenado específicamente sobre el corpus combinado en inglés y ruso, lo que permite compartir parámetros entre ambos idiomas.

Es relevante como caso de estudio reproducible de traducción de bajo recurso: demuestra que un modelo de ~300M de parámetros puede lograr traducción coherente a nivel de frase cuando la supervisión está estrictamente alineada, y sirve para investigar el efecto del tokenizador y de la curación de datos en la calidad de traducción automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de estilo GPT |
| Parametros totales | 259.764.224 (~300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por los embeddings posicionales; valor concreto no publicado) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés y ruso |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch / Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar de estilo GPT, inicializado aleatoriamente, sin pesos preentrenados en ninguna fase. El entrenamiento siguió un objetivo de modelado de lenguaje causal con entropía cruzada y optimizador AdamW, acumulación de gradientes para simular lotes mayores y checkpoints evaluados manualmente. Se ejecutó en GPUs de consumo, priorizando estabilidad y coherencia sobre escala.

El proceso se estructuró en tres etapas: (1) modelado de lenguaje monolingüe en inglés y ruso mezclados, (2) modelado bilingüe intercalado para desarrollar representaciones multilingües compartidas, y (3) ajuste de alineación para traducción bidireccional. En esta última fase los ejemplos se formatean con marcadores de idioma (`<EN>` y `<RU>`) en lugar de instrucciones en lenguaje natural, con tasa de aprendizaje baja para preservar la fluidez. El corpus paralelo se generó traduciendo frases inglesas limpias al ruso mediante un pipeline automatizado, manteniendo alineación 1:1 y aplicando filtros de longitud, idioma, puntuación y codificación. No se empleó RLHF ni modelado de preferencias; el autor lo justifica por motivos de interpretabilidad.

## Capacidades

- Traducción bidireccional inglés→ruso y ruso→inglés a nivel de frase, condicionada por marcadores de idioma.
- Modelado de lenguaje causal en inglés y ruso (generación de texto coherente en ambos idiomas).
- Representaciones multilingües compartidas gracias al vocabulario BPE unificado de 32.000 tokens.
- Generación condicionada estricta, sin instrucciones en lenguaje natural ni formato de chat.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- No está ajustado a instrucciones.

## Casos de uso

- Investigación en traducción automática de bajo recurso: sirve como línea base reproducible para estudiar cómo afecta el diseño del tokenizador (BPE compartido de 32k) a la calidad de traducción en modelos pequeños.
- Experimentación educativa: permite reproducir el pipeline completo (curación de corpus, creación de datos paralelos, tokenizador desde cero y ajuste de alineación) en GPUs de consumo.
- Estudio de alineación y fidelidad: al carecer de RLHF y de ajuste a instrucciones, es útil para analizar modos de fallo y deriva semántica bajo ambigüedad en un entorno controlado.
- Traducción de frases literarias y técnicas: el corpus de origen son obras de dominio público y textos técnicos, por lo que el modelo se desenvuelve mejor en ese registro que en lenguaje coloquial o conversacional.
- Prototipado de pipelines de traducción EN↔RU: puede integrarse como componente inicial en pruebas de concepto antes de migrar a modelos mayores, dado su reducido tamaño (~1 GB de repo).
- Análisis comparativo de tokenizadores: permite contrastar el rendimiento de un vocabulario entrenado específicamente frente a tokenizadores genéricos en tareas bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una evaluación manual e iterativa sobre precisión literal, coherencia a nivel de frase, frecuencia de alucinación y estabilidad direccional, sin cifras (BLEU, chrF, MMLU, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1 GB para los pesos (~260M parámetros × 4 bytes), más overhead de activaciones y caché KV.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para inferencia por lotes pequeños.
- GPU de datacenter (A100, H100) no necesarias; solo tendrían sentido para entrenamiento o evaluación masiva.
- Despliegue mediante Hugging Face Transformers (`AutoTokenizer` + `AutoModelForCausalLM`) en PyTorch; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cyborg Translator EN↔RU | ~260M | no disponible | en, ru | MIT | Entrenado desde cero, sin preentrenamiento, sin ajuste a instrucciones |
| Helsinki-NLP opus-mt-en-ru | ~77M | ~512 tokens | en, ru | MIT | Modelo seq2seq específico de traducción, entrenado sobre corpus OPUS |
| NLLB-200 distilled 600M | ~600M | ~512 tokens | 200 idiomas | CC-BY-NC 4.0 | Multilingüe, no apto para uso comercial por licencia |
| M2M-100 418M | ~418M | ~1024 tokens | 100 idiomas | MIT | Multilingüe, traducción directa entre pares |

La comparación de rendimiento cuantitativo no está disponible: el autor no publica métricas que permitan contrastar con estas alternativas.

## Limitaciones y advertencias

- No está ajustado a instrucciones: no responde a peticiones en lenguaje natural ni a formato de chat; requiere el formato de marcadores de idioma.
- Puede alucinar bajo entradas ambiguas y presenta deriva léxica o semántica ocasional, esperable a esta escala.
- Sin ajuste de seguridad: no se han aplicado filtros de contenido ni salvaguardas.
- El autor declara explícitamente que no es apto para producción ni para uso legal o médico.
- Corpus de entrenamiento limitado (~40 libros de dominio público y textos técnicos), lo que restringe la cobertura de registros y dominios.
- Solo cubre inglés y ruso; no hay soporte para otros idiomas.
- La licencia MIT permite uso comercial, pero las limitaciones de calidad y la ausencia de evaluación formal desaconsejan ese escenario sin validación adicional.
- El tokenizador y los datos paralelos generados automáticamente pueden introducir sesgos de traducción heredados del pipeline de generación.

## Enlaces

- Hugging Face: https://huggingface.co/LoganResearch/cyborg-translator-en-ru
- DOI: https://doi.org/10.57967/hf/8290
