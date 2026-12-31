# iamkkronly85/kkrmind-multilingual-clean

## Resumen

kkrmind-multilingual-clean es un modelo de lenguaje causal extremadamente pequeno (16,11 millones de parametros) entrenado desde cero por Kaustav Kanti Ray (Kaustav Kanti Ray Lab, Sonarpur, India). Emplea una arquitectura transformer decoder-only de 4 capas con tamano oculto de 128 y un vocabulario de 119.547 tokens basado en el tokenizador de `bert-base-multilingual-cased`, orientado a generacion de texto en ingles, espanol, frances y bengali.

Su propuesta principal es resolver la mezcla de idiomas ("language bleed") en arquitecturas diminutas mediante condicionamiento por prefijos de idioma explicitos (`[ENG]`, `[ESP]`, `[FRA]`, `[BEN]`), que fuerzan la representacion interna hacia el idioma objetivo. Es relevante como experimento reproducible de entrenamiento desde cero con recursos minimos y como demostracion de soporte de escrituras no latinas (bengali) en un modelo por debajo de 20M de parametros, aunque su ventana de contexto de 128 tokens limita drasticamente las aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), 4 capas, hidden size 128 |
| Parametros totales | 16.114.304 (16,11M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Ingles, espanol, frances, bengali |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), libreria PyTorch / transformers |
| Vocabulario | 119.547 tokens (tokenizador `bert-base-multilingual-cased`) |
| Prefijos de idioma | `[ENG]`, `[ESP]`, `[FRA]`, `[BEN]` |

## Arquitectura y entrenamiento

Modelo causal decoder-only de tipo GPT con 4 capas de atencion y dimensionalidad oculta de 128, lo que da los 16,11M de parametros reportados. El vocabulario de 119.547 tokens proviene del tokenizador multilingue de BERT, lo que garantiza representacion nativa de escrituras no latinas como el bengali a costa de una matriz de embeddings desproporcionadamente grande respecto al resto de la red (un cuello de botella tipico en modelos tan pequenos).

El entrenamiento se realizo desde cero con condicionamiento por prefijos de idioma: se antepone una etiqueta (`[ENG]`, `[ESP]`, `[FRA]`, `[BEN]`) al prompt durante el entrenamiento para crear barreras de correlacion entre idiomas y evitar la mezcla. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni detalles de hardware o duracion del entrenamiento. El autor compara el modelo con otras configuraciones propias (kkrmind-tiny de 16,16M y kkrmind-nano de 7,06M) y con distilgpt2 (~82M), destacando que las anteriores producian corrupcion o mezcla de escritura bengali.

## Capacidades

- Generacion de texto autoregresiva en ingles, espanol, frances y bengali.
- Condicionamiento explicito de idioma mediante prefijos (`[ENG]`, `[ESP]`, `[FRA]`, `[BEN]`) para evitar mezcla de idiomas.
- Representacion nativa de escritura bengali gracias al vocabulario BERT multilingue.
- Generacion con muestreo configurable (top_k, top_p, temperature) segun el ejemplo de la model card.
- Compatible con el ecosistema `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Experimentacion educativa en entrenamiento desde cero: sirve para reproducir un pipeline completo de tokenizacion, preentrenamiento causal y evaluacion con menos de 20M de parametros, ejecutable en CPU o en una GPU de gama baja.
- Generacion de continuaciones cortas de texto en cuatro idiomas: con 128 tokens de contexto, es adecuado para completar frases, titulos o eslóganes breves, no para documentos largos.
- Pruebas de tokenizacion multilingue: permite validar el comportamiento de un vocabulario tipo BERT multilingue en tareas de generacion, incluida la escritura bengali.
- Prototipado de investigacion sobre mezcla de idiomas: el mecanismo de prefijos de idioma es un caso de estudio replicable para medir "language bleed" en modelos diminutos.
- Demo interactiva ligera: puede desplegarse en un Space de Hugging Face o en un portatil sin GPU para demostraciones de inferencia en tiempo real.
- Generacion de texto sintetico de bajo coste para pruebas de pipelines de NLP (por ejemplo, datos de relleno para tests de ingestas o formateo), dado su reducido consumo de recursos.
- Base para fine-tuning experimental en dominios muy acotados y con vocabulario limitado, siempre que las secuencias no superen los 128 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una comparacion cualitativa con modelos propios y con distilgpt2 sobre soporte de escritura bengali:

| Modelo | Parametros | Enfoque | Soporte bengali |
|---|---|---|---|
| distilgpt2 | ~82M | Generacion general en ingles | Fallo / corrupto |
| kkrmind-tiny | 16,16M | Prueba ligera desde cero | Salida mezclada |
| kkrmind-nano | 7,06M | Reduccion agresiva de parametros | Corrupcion de escritura |
| kkrmind-multilingual-clean | 16,11M | Prefijos estructurados, vocab BERT multilingue | Limpio y preciso |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en FP16 (16,11M de parametros, ~32 MB de pesos) mas el estado de la cache KV para 128 tokens, despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en Raspberry Pi o telefonos de gama media.
- Opciones de despliegue: `transformers` en PyTorch (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo, aunque la conversion a GGUF seria trivial por tamano.
- Latencia y throughput estimados: no disponibles; por el tamano, la generacion en CPU deberia ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkrmind-multilingual-clean | 16,11M | 128 tokens | en, es, fr, bn | MIT | Hugging Face |
| distilgpt2 | ~82M | 1.024 tokens | en | MIT | Hugging Face |
| kkrmind-tiny (mismo autor) | 16,16M | no disponible | no disponible | no disponible | Hugging Face |
| kkrmind-nano (mismo autor) | 7,06M | no disponible | no disponible | no disponible | Hugging Face |

Frente a distilgpt2, kkrmind-multilingual-clean es unas cinco veces menor en parametros y anade cobertura multilingue con escritura bengali, pero su contexto es ocho veces menor (128 frente a 1.024 tokens). No hay datos de rendimiento cuantitativo que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Contexto de solo 128 tokens: inviable para conversaciones multi-turno, documentos o prompts con instrucciones largas.
- Tamano de 16,11M de parametros: la coherencia semantica y factual sera muy limitada; alta probabilidad de texto repetitivo o sin sentido en generaciones largas.
- Requiere el prefijo de idioma correcto (`[ENG]`, `[ESP]`, `[FRA]`, `[BEN]`); sin el, el comportamiento multilingue no esta garantizado.
- Riesgo elevado de alucinacion y de incoherencia gramatical, inherente a modelos de este tamano.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Sesgos conocidos: no documentados; al estar entrenado desde cero con datos no especificados, los sesgos son desconocidos e impredecibles.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantias de calidad ni soporte del autor.
- El ejemplo de la model card usa `pad_token_id=tokenizer.sep_token_id`, lo que sugiere que el tokenizador puede no tener `pad_token` definido; conviene verificarlo en produccion.
- Modelo con 1 like y 327 descargas en el momento de la consulta: no existe validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/iamkkronly85/kkrmind-multilingual-clean
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
