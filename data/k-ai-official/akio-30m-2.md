# K-Ai-Official/Akio-30M

## Resumen

AKIO-30M es un modelo de lenguaje causal de tipo decoder-only desarrollado por K-Ai (Kortex AI) dentro de la generacion Haru (春), la primera generacion de la familia AKIO. Con 29.920.128 parametros, se entrenó desde inicializacion aleatoria, sin pesos preentrenados de otros modelos, sobre texto en indonesio, ingles y japones. Es el hermano mayor de AKIO-10M y forma parte de una familia que tambien incluye AKIO-60M.

El modelo emplea una arquitectura Transformer estandar con pre-norm RMSNorm, RoPE, SwiGLU, embeddings compartidos (tied embeddings) y sin sesgos. Su ventana de contexto es de 512 tokens y utiliza un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback. El objetivo declarado por el autor es la investigacion y la educacion: se trata de un modelo base, no de un asistente conversacional ni de un sistema listo para produccion.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento desde cero con presupuesto minimo (3000 pasos de optimizador, aproximadamente 49 millones de tokens vistos, una GPU Tesla T4), util para estudiar el comportamiento de modelos pequenos y para comparar escalado dentro de una misma familia con tokenizador y datos compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, tied embeddings, sin sesgos |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors), tokenizador SentencePiece (akio_sp.model), config.json y codigo propio akio_model.py |

Capas / dimension oculta / cabezas / FFN: 14 / 384 / 6 / 1152. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only de 14 capas con dimension oculta 384, 6 cabezas de atencion y dimension de FFN 1152. Usa normalizacion RMSNorm aplicada antes de cada subcapa (pre-norm), codificacion posicional rotatoria (RoPE), activacion SwiGLU en la capa feed-forward, embeddings de entrada y salida compartidos y ninguna capa con sesgos. La implementacion es propia: no es compatible con `transformers`, sino que se carga mediante `akio_model.py` incluido en el repositorio, con `AkioConfig` y `AkioModel`.

El entrenamiento se realizo desde inicializacion aleatoria con objetivo de modelado de lenguaje causal (entropia cruzada por token), optimizador AdamW, calentamiento seguido de decaimiento coseno y recorte de gradiente. Se ejecutaron 3000 pasos con batch de 32 x 1 de acumulacion x 512 tokens, con un corpus de 47.125.334 tokens y 49.152.000 tokens vistos (aproximadamente una pasada sobre el corpus). Se uso precision mixta en torch.float16 sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1 y safetensors 0.8.0. El autor advierte explicitamente que el checkpoint esta subentrenado segun la regla habitual de unos 20 tokens por parametro. No se documenta RLHF, DPO ni ajuste por instrucciones.

Los datos de entrenamiento proceden de `wikimedia/wikipedia` (configuraciones 20231101.id, .en y .ja), `roneneldan/TinyStories` (ingles) y `openai/gsm8k` (main, usado en entrenamiento y tambien como evaluacion). El autor indica que no se usaron datos privados.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles y japones.
- Modelado de lenguaje base: continuacion de texto, no conversacion ni seguimiento de instrucciones.
- Generacion de muestras con decodificacion configurable (temperatura, top-k, top-p, eos_id) mediante el metodo `generate` de la implementacion incluida.
- Exposicion a texto de matematicas basicas por la inclusion de GSM8K en el corpus.
- Exposicion a texto narrativo sencillo en ingles por la inclusion de TinyStories.
- Tokenizacion SentencePiece BPE con 8000 piezas y byte-fallback.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion sobre escalado en familias pequenas: AKIO-30M y AKIO-10M comparten tokenizador, datos y presupuesto de tokens, por lo que comparar sus perdidas en los mismos conjuntos de validacion aislado permite estudiar el efecto del tamano de forma controlada.
- Docencia sobre entrenamiento de modelos de lenguaje: el repositorio incluye codigo de carga, configuracion, manifest de datasets y reportes de evaluacion, lo que lo convierte en un caso practico completo y reproducible para explicar desde la inicializacion aleatoria hasta la evaluacion.
- Validacion de pipelines de inferencia propios: al requerir una implementacion a medida (`akio_model.py`), sirve como banco de pruebas para integrar modelos no estandar en herramientas de despliegue, gestion de safetensors o scripts de evaluacion.
- Generacion de texto sintetico controlado en experimentos de data augmentation: con 512 tokens de contexto y decodificacion por temperatura, puede producir continuaciones para analizar repetibilidad, colapso y coherencia en modelos subentrenados.
- Integracion en sistemas embebidos o entornos con GPUs muy limitadas: con 29,92 M de parametros y pesos en float16 (unos 60 MB), cabe en cualquier GPU consumer moderna e incluso en CPU para pruebas de latencia.
- Estudio de multilingueidad en modelos pequenos: al cubrir indonesio, ingles y japones con el mismo tokenizador y presupuesto, permite analizar diferencias de perdida entre idiomas y la influencia de la composicion del corpus.
- Evaluacion comparativa de tokenizadores y perdidas por token: util como referencia para discutir por que la perplejidad por token no es comparable entre modelos con tokenizadores distintos, tal como advierte la model card.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (todos los idiomas) | 2,902 |
| Perplejidad de validacion (por token) | 18,207 |
| Perdida en texto de GSM8K-test retenido | 1,903 |

Comparativa interna con AKIO-10M sobre el mismo texto retenido y el mismo tokenizador (perdida media por siguiente token, menor es mejor):

| Conjunto retenido | AKIO-10M | AKIO-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

El autor indica que no se evaluaron benchmarks de comprension lectora, programacion ni seguimiento de instrucciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en float16: los 29,92 M de parametros ocupan aproximadamente 60 MB de pesos; sumando estados de atencion, activaciones y tokenizador, la huella es inferior a 1 GB de VRAM para secuencias de 512 tokens.
- Cabe sin dificultad en cualquier GPU consumer, incluida una GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4060 o RTX 4090, e incluso en CPU.
- El entrenamiento original se realizo en una Tesla T4 con precision mixta float16, lo que indica que una GPU de ese nivel es suficiente para reproducir el regimen de entrenamiento.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque la arquitectura es propia y requiere `akio_model.py`. El despliegue documentado es la carga directa con `safetensors.torch.load_file` y PyTorch.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AKIO-30M | 29,92 M | 512 | cc-by-sa-4.0 | Entrenado desde cero; mismo tokenizador y datos que AKIO-10M |
| AKIO-10M | no disponible en la informacion proporcionada (es el hermano menor) | no disponible | cc-by-sa-4.0 | Mismo tokenizador; perdida de validacion 3,169 frente a 2,902 de AKIO-30M |
| AKIO-60M | no disponible en la informacion proporcionada (es el hermano mayor) | no disponible | no disponible | Miembro de la misma generacion Haru |

No se identifica en la informacion proporcionada ningun otro modelo comparable de ~30 M de parametros con el que contrastar rendimiento; la unica comparacion con numeros publicados es la interna con AKIO-10M.

## Limitaciones y advertencias

- Modelo subentrenado: unos 49 M de tokens vistos frente a la regla habitual de ~20 tokens por parametro (del orden de 600 M para 29,92 M de parametros). El propio autor lo advierte.
- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene conversaciones.
- Riesgo alto de alucinacion: las muestras incluidas en la model card contienen datos facturados incorrectos y repeticiones (por ejemplo, confunde la capital de Francia con una referencia a una iglesia luterana o atribuye contenido incorrecto sobre Indonesia).
- Ventana de contexto muy limitada (512 tokens), lo que restringe tareas que requieran documentos largos o dialogos extensos.
- Cobertura limitada a indonesio, ingles y japones; sin documentacion de comportamiento en castellano ni en otros idiomas.
- Licencia cc-by-sa-4.0: permite uso comercial segun la propia licencia, pero impone atribucion y share-alike sobre la obra derivada, lo que puede afectar a la distribucion de productos derivados.
- Las licencias de los datasets de origen (CC BY-SA 3.0 y GFDL para Wikipedia, CDLA-Sharing-1.0 para TinyStories, MIT para GSM8K) pueden imponer condiciones adicionales de atribucion o compartir igual; el propio autor recomienda verificar `license_report.md`.
- Arquitectura no estandar: no funciona con `transformers` ni con los runners habituales, lo que anade coste de integracion y mantenimiento.
- La perplejidad por token (18,207) no es comparable con la de modelos que usen otro tokenizador.
- No hay datos de evaluacion de programacion, comprension lectora ni seguimiento de instrucciones; no debe emplearse en produccion sin validacion propia.
- Sesgos conocidos: no disponible; no se documenta evaluacion de sesgos ni de seguridad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/K-Ai-Official/Akio-30M
- Modelo hermano menor: https://huggingface.co/K-Ai-Official/AKIO-10M
- Modelo hermano mayor: https://huggingface.co/K-Ai-Official/AKIO-60M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
