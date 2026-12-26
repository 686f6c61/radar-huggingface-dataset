# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2

## Resumen

`semsimula-ladder-owt-d384-gpt2-matched-w2` es un GPT-2 pequeno (d = 384, 8 capas, 33,7 M de parametros) entrenado por el autor `dimitarpg13` como **referencia transformer emparejada** dentro del estudio de ablation "Semantic Simulation ladder". El modelo se entrena sobre OpenWebText con el mismo presupuesto de tokens que los modelos de la escalera (532.480.000 tokens, 32.500 pasos) y el mismo schedule WSD con pico de learning rate 1,2e-3, de modo que sus estados internos puedan leerse con exactamente las mismas pruebas de plantillas semanticas.

El problema que resuelve es metodologico: aislar el efecto de la arquitectura (los modelos de la escalera usan mecanica lagrangiana y potencial escalar) frente a un baseline transformer convencional con identico presupuesto de tokens y schedule de entrenamiento. Su relevancia radica en que sirve de referencia para evaluar si los modelos "conservative" mejoran o no frente a un transformer clasico en tareas de pattern matching logico.

No es un modelo pensado para produccion: es un artefacto de investigacion con licencia CC-BY-4.0, solo en ingles y con perplexity de validacion de 48,37 en OpenWebText (block 512).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (causal, decoder-only), d = 384, L = 8 |
| Parametros totales | 33,7 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (block 512 usado en evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

GPT-2 convencional de 8 bloques y dimension oculta 384, con 33,7 M de parametros. Se entrena desde cero sobre `Skylion007/openwebtext` con un schedule WSD (warmup-stable-decay) y pico de learning rate 1,2e-3, replicando exactamente el schedule de los modelos de la escalera Semantic Simulation (verificado contra XRB-F a una precision relativa de 5e-16 en los 650 pasos registrados).

El presupuesto de entrenamiento es de 532.480.000 tokens (32.500 pasos x 32 de batch x 512 de bloque). El entrenamiento se ejecuto en una sesion de Colab con una A100-40GB durante 2,7 horas, con 65 evaluaciones intermedias y un incremento maximo entre evaluaciones de +0,009 nats (paso 15.000). La fase de decay aporta 0,338 nats de mejora (de 67,79 en el paso 21.000 a 48,37), frente a 0,18-0,22 de los brazos Fock.

## Capacidades

- Generacion de texto causal en ingles (pipeline `text-generation`).
- Modelo base de investigacion: su proposito es exponer estados internos (residual stream a la entrada de cada bloque y a la salida del ultimo bloque, antes del LayerNorm final) para pruebas de plantillas semanticas.
- Lectura de formas logicas validas (modus ponens, modus tollens, silogismos disyuntivos DS1 y DS2) y de sus falacias gemelas (AC, DA, disyunto afirmado) a traves de tests de plantillas con umbralcalibrado al 1% de falsos positivos sobre premisas rivales.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de pensamiento, vision o audio no disponibles.

## Casos de uso

- **Ablation de arquitecturas en investigacion:** comparar los estados internos de este GPT-2 emparejado con los de los modelos de la escalera Semantic Simulation bajo el mismo schedule y presupuesto de tokens, para aislar el efecto de la arquitectura lagrangiana frente al transformer clasico.
- **Calibracion de pruebas de plantillas semanticas:** usar sus vectores del residual stream como linea base para fijar umbrales de disparo de plantillas (MP, MT, DS1, DS2) al 1% de falsos positivos sobre premisas rivales.
- **Estudio de mecanismos de comparacion de clausulas:** analizar si las capas del transformer comparan la segunda oracion con las clausulas de la premisa, diferenciando MP de AC (que solo difieren en que clausula se repite).
- **Referencia de perplexity en OpenWebText:** fijar la perplexity de validacion (48,37 en block 512) como punto de comparacion para nuevos modelos entrenados con el mismo presupuesto de 0,53B tokens.
- **Reproducibilidad de schedules de entrenamiento:** validar implementaciones de WSD con pico 1,2e-3 comparando la curva de evaluacion frente a los 650 pasos registrados del modelo.
- **Generacion de texto corta en ingles para prototipos:** usar el modelo en pipelines experimentales de generacion con contexto de hasta 512 tokens, siempre que no se requiera calidad de produccion.
- **Estudio de la contribucion del decay:** medir el efecto de la fase de decay (0,338 nats en este modelo) frente a otros brazos de la escalera (0,18-0,22 nats en los brazos Fock).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplexity de validacion en OpenWebText, block 512 (media de las ultimas tres evaluaciones de 500 pasos, pasos 31.500, 32.000 y 32.500) | 48,37 |
| Mejor y final (paso 32.500) | 48,14 |

Comparativa declarada por el autor en OpenWebText con 0,53B tokens:

| Modelo | Perplexity settled | Diferencia frente a este modelo |
|---|---:|---:|
| Este modelo (GPT-2, d = 384, L = 8, 33,7M) | 48,37 | — |
| GPT-2 con schedule cosine (pico 6e-4, referencia publicada) | 49,81 | +3,0% |
| SR2-NP (Semantic Simulation, L = 2) | 58,51 | +21,0% |
| G2 (Semantic Simulation, L = 2) | 53,12 | +9,8% |
| L4 (Semantic Simulation, L = 4) | 50,10 | +3,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,7 M de parametros, ~135 MB de pesos), y muy por debajo en fp16 o int8; el tamano del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el autor entreno en una A100-40GB durante 2,7 horas, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, GTX 1660, etc.), e incluso en CPU.
- Opciones de despliegue: al ser pesos PyTorch con arquitectura GPT-2 estandar, es compatible con `transformers`, y previsiblemente con `llama.cpp`, `Ollama` y `vLLM` tras conversion; no se documentan recetas oficiales de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (OpenWebText, 0,53B tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPT-2 matched, WSD) | 33,7M | 512 | 48,37 | CC-BY-4.0 | Hugging Face |
| GPT-2 cosine matched (referencia publicada) | 33,7M | 512 | 49,81 | CC-BY-4.0 | Hugging Face |
| SR2-NP (Semantic Simulation, L = 2) | no disponible | no disponible | 58,51 | no disponible | Hugging Face |
| G2 (Semantic Simulation, L = 2) | no disponible | no disponible | 53,12 | no disponible | Hugging Face |
| L4 (Semantic Simulation, L = 4) | no disponible | no disponible | 50,10 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: no disenado para uso en produccion ni para generacion de texto de calidad.
- Solo ingles; no hay soporte multilingue.
- Contexto limitado a 512 tokens.
- Riesgo de alucinacion no evaluado; al ser un modelo base de 33,7 M de parametros entrenado con 0,53B tokens, la calidad generativa es baja.
- Sesgos conocidos: no documentados, pero hereda los de OpenWebText (texto web en ingles).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero al ser un artefacto de investigacion su idoneidad comercial es dudosa.
- El resultado de perplexity esta marcado como `verified: false` en el model-index; son datos declarados por el autor.
- Las pruebas de plantillas semanticas descritas en la model card son resultados preliminares (2026-11-27), no conclusiones cerradas.
- No hay boton ni receta de cuantizacion publicada; el formato es PyTorch, no safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Coleccion Semantic Templates (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Baseline GPT-2 cosine matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- SR2-NP (L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- G2 (L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- L4 (L = 4): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
