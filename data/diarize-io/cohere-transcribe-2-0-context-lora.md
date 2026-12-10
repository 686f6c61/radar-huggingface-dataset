# diarize-io/cohere-transcribe-2.0-context-lora

## Resumen

Cohere Transcribe 2.0 Context LoRA (`lora_kl`) es un adaptador LoRA de 28 MB desarrollado por Diarize (diarize.io) sobre el modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0`. Su funcion es activar el slot de decodificador `<|startofcontext|>`, que el modelo base deja vacio, para permitir el sesgo contextual (phrase boosting) mediante una lista de vocabulario personalizado de hasta aproximadamente 50 terminos separados por punto y coma introducida en tiempo de inferencia. Resuelve un problema concreto: ningun modelo ASR puede transcribir nombres propios, marcas o jerga de dominio que nunca ha visto, y el modelo base no soporta listas de vocabulario personalizado.

Tecnicamente, el adaptador congela el encoder y la cabeza de alineamiento Bayes Risk CTC, y aplica LoRA de rango 32 (`alpha=64`) sobre las capas `self_attn`, `encoder_attn` y `mlp` del decodificador, ademas de la unica fila de embedding del token `<|startofcontext|>`. Incorpora un anclaje por divergencia KL (`kl_beta=0.25`) frente al modelo base de 2B en tokens no entidad, lo que limita la deriva en el modo sin contexto.

Es relevante para equipos que despliegan ASR en dominios con entidades densas (finanzas, atencion al cliente, medios) y necesitan mejorar la exactitud en nombres propios sin reentrenar el modelo completo ni sacrificar la estabilidad de los timestamps a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer ASR (modelo base Cohere Transcribe 2.0, 2B) |
| Parametros totales | 7,08 M entrenables en el adaptador (28,4 MB); modelo base de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, fr, de, it, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se anade sobre `CohereLabs/cohere-transcribe-2.0`, un modelo ASR de 2B parametros. La estrategia de entrenamiento congela el encoder y la cabeza de alineamiento Bayes Risk CTC (lo que preserva la alineacion de timestamps a nivel de palabra), asi como la atencion cruzada del modelo base (`encoder_attn`). Sobre el decodificador se aplica LoRA de rango 32 con `alpha=64` en `self_attn`, `encoder_attn` y `mlp`, mas la fila de embedding del token `<|startofcontext|>`. Se usa anclaje por divergencia KL (`kl_beta=0.25`) contra los logits del modelo base 2B congelado en todos los tokens no entidad y en `<|endoftext|>`.

La mezcla de contexto durante el entrenamiento fue: 45% positivos (terminos hablados mas distractores no hablados, con dropout aleatorio de terminos hablados), 35% negativos duros (terminos no hablados) y 20% vacio. El adaptador incluye un modo de contexto vacio con deriva cero: desactivando los adaptadores (`enable_adapters(False)`) se obtiene exactamente el modelo base Cohere 2B en el mismo modelo cargado.

## Capacidades

- Reconocimiento automatico del habla con sesgo contextual mediante lista de hasta ~50 terminos separados por punto y coma.
- Phrase boosting de nombres propios, marcas, tickers y terminos de dominio.
- Preservacion de timestamps a nivel de palabra (offset mediano de 0,22 s, 0 palabras desalineadas o fuera de orden).
- Modo de contexto vacio con deriva cero respecto al modelo base.
- Multilingue: ingles, espanol, frances, aleman, italiano y portugues.
- Gestion de distractores: mantiene el rendimiento cuando la lista contiene terminos que no aparecen en el audio.
- No soporta tool calling, agentes ni vision (es un modelo ASR).

## Casos de uso

- Transcripcion de llamadas de resultados financieros: se pasa una lista con nombres de directivos, firmas de analistas y tickers para corregir confusiones como `morgan → JPMorgan` o `city → Citi`, con mejora medida de WER en palabras de la lista de 17,12% a 15,28%.
- Atencion al cliente automatizada: inyectar nombres de productos, planes y toponimos de la empresa para reducir errores en la transcripcion de conversaciones multi-turno.
- Subtitulado de medios y podcasts: lista de nombres de invitados y marcas para mejorar la exactitud en entidades sin tocar el encoder ni los timestamps.
- Actas de reuniones corporativas: sesgo hacia nombres de asistentes y siglas internas para generar transcripciones mas fiables en dominios con jerga propia.
- Investigacion clinica o legal: listas de terminos especializados para reducir errores en transcripciones donde la exactitud terminologica es critica.
- Pipeline ASR mas correccion LLM posterior: combinado con un paso de correccion, el EER baja a 9,32% frente al 9,84% del modelo base con enrutado, segun la evaluacion interna del autor.

## Benchmarks y rendimiento

Evaluacion publica sobre ConEC / Earnings-21 (44 llamadas completas, 39,26 h, zero-shot fuera de dominio, listas limitadas a 50 terminos):

| Sistema | WER global | EER entidades (n=12.136) | EER PER+ORG (n=9.049) | WER palabras de lista (n=5.806) | Distractor entre llamadas / h |
|---|---:|---:|---:|---:|---:|
| Base Cohere 2B (sin contexto) | 6,06% | 17,45% | 19,31% | 17,12% | 0,33 |
| Context LoRA (lista real de 50 terminos) | 6,20% (+0,14) | 17,15% (-0,30) | 18,68% (-0,63) | 15,28% (-1,84 [-3,37,-0,61]) | 0,18 |
| Context LoRA (35 reales + 15 distractores) | 6,16% (+0,10) | 17,91% (+0,46) | 19,73% (+0,42) | 16,83% (-0,29) | 0,33 (+0,00 neto) |

Evaluacion interna sobre 39 videos de YouTube reservados (23,3 h, 30 canales), en el corte de 25 videos a pipeline completo (16,0 h, IC 95% agrupado por canal):

| Sistema | WER | EER |
|---|---:|---:|
| Base Cohere 2B | 7,03% | 11,09% |
| Context LoRA (`lora_kl`) | 7,00% | 10,28% (-0,81 pts, IC 95% [-1,45, -0,36]) |
| Context LoRA + correccion LLM posterior | 6,96% | 9,32% (vs 9,84% base+route; -0,53 [-0,97, -0,16]) |

## Requisitos de hardware

- El adaptador ocupa 28,4 MB; requiere cargar el modelo base Cohere Transcribe 2.0 (2B parametros) en memoria.
- VRAM estimada para el modelo base en FP16: aproximadamente 4-5 GB, mas overhead de activaciones y cache de atencion; no disponible una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabe en GPUs consumer de gama alta (RTX 3090, RTX 4090) y en A100/H100 para mayor throughput.
- El modo de contexto vacio no consume VRAM adicional (se desactivan los adaptadores en el mismo modelo cargado).
- Opciones de despliegue: no disponible; el autor remite a `example.py` del repositorio para un script ejecutable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sesgo contextual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Context LoRA (`lora_kl`) | 7,08 M adaptador sobre base 2B | no disponible | Si, hasta ~50 terminos | apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 (base) | 2B | no disponible | No (slot `<|startofcontext|>` vacio) | no disponible en la informacion | Hugging Face |
| Parakeet TDT v3 + GPU phrase boosting | no disponible | no disponible | Si, via phrase boosting | no disponible en la informacion | no disponible en la informacion |

Segun el autor, el pipeline con este adaptador mas correccion LLM alcanza un EER de 9,32% frente al 12,10% de Parakeet TDT v3 con phrase boosting en GPU y enrutado, una mejora de 2,78 puntos (23% relativo) en su evaluacion interna.

## Limitaciones y advertencias

- Canciones o canticos con repeticion extrema: la decodificacion greedy puede entrar en bucle; el autor recomienda el guardia de repeticion a nivel de clip de `example.py` para redecodificar con `enable_adapters(False)`.
- Listas de palabras con errores ortograficos: si la lista contiene una grafia incorrecta foneticamente similar y no la correcta, el adaptador puede copiar el error (+1,24/h en una prueba sintetica con 100% de erratas; +0,12/h cuando tambien esta la grafia correcta).
- Jerga fuera de dominio: en llamadas financieras no vistas, el WER global sube +0,14% en terminos fuera de la lista como `EBITDA`.
- Audio no ingles: evaluado en 37 videos en espanol, italiano y portugues sin regresion (0,9-1,7% de diferencia de tokens frente al base), pero el sesgo contextual multilingue no se ha evaluado formalmente contra transcripciones de referencia.
- El sesgo contextual depende de la calidad de la lista proporcionada; listas con distractores reducen la mejora en palabras de la lista.
- Licencia apache-2.0 en el adaptador; verificar la licencia del modelo base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarize-io/cohere-transcribe-2.0-context-lora
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Sitio del autor: https://diarize.io
- Script de ejemplo: `example.py` en el repositorio del modelo
