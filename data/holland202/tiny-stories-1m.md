# holland202/tiny-stories-1m

## Resumen

tiny-stories-1m es un modelo de lenguaje generativo de 1.018.624 parámetros (aproximadamente 1 millón) desarrollado por el usuario holland202, entrenado desde cero sobre una única fuente de datos: TinyStories V2, un corpus de cuentos infantiles generados por GPT-4. Se trata de un GPT a nivel de byte (vocabulario de 256 símbolos) con 5 bloques transformer, anchura 128 y una longitud de contexto de 256 bytes. Su entrenamiento se realizó en CPU (2 núcleos, unas 2 horas) sobre 51,2 millones de bytes, lo que lo convierte en un caso de estudio reproducible de entrenamiento de bajo coste.

El modelo no pretende competir con LLM de producción: es un experimento de investigación cuyo objetivo es demostrar que un transformer de 1M de parámetros puede aprender estructura lingüística estadística a nivel de byte y superar a una línea base de n-gramas (byte 8-gram). Su relevancia actual reside en las métricas registradas antes del entrenamiento (1,1242 bits por byte en cuentos de validación frente a 1,1736 del rival n-grama) y en su transparencia metodológica, con todos los logs, semillas y muestras publicados.

La model card incluye límites explícitos del autor: las historias no mantienen una coherencia narrativa completa, la ventaja sobre el n-grama es pequeña (0,05 bpb) y el modelo ha sido diseñado, entrenado y evaluado por una IA (Claude de Anthropic) sin reproducción independiente por humanos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT transformer decoder-only a nivel de byte, pre-LN |
| Parámetros totales | 1.018.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | inglés (en) |
| Licencia | CDLA-Sharing-1.0 (datos y pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors) |
| Vocabulario | 256 símbolos (1 byte por token) |
| Ancho del modelo | 128 |
| Bloques | 5 bloques pre-LN |
| Atención | 4 cabezas con posiciones rotatorias (RoPE) |
| MLP | GELU |
| Embedding | compartido (tied embedding) |
| Optimizador | AdamW (lr 1e-3, betas 0.9/0.95, weight decay 0.1) |
| Pasos de entrenamiento | 6.250 pasos (32 × 256 bytes por paso), schedule coseno |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only muy compacto, definido en el fichero `gpt.py`. La arquitectura corresponde a 5 bloques con normalización previa (pre-LN), atención de 4 cabezas con RoPE (posiciones rotatorias), capa MLP con activación GELU y embedding compartido entre entrada y salida. El vocabulario es de 256 símbolos, uno por cada byte, de modo que la tokenización es trivial y no requiere un tokenizador BPE o word-piece.

El entrenamiento se realizó con AdamW (lr 1e-3, betas 0.9/0.95, weight decay 0.1) durante 6.250 pasos de 32 × 256 bytes, con un schedule de learning rate coseno, sobre 51,2 millones de bytes de TinyStories V2 (cuentos escritos por GPT-4). El cálculo se ejecutó en 2 núcleos de CPU durante aproximadamente 2 horas. No se menciona el uso de RLHF, DPO ni otras fases de ajuste por alineamiento.

Las métricas registradas antes del entrenamiento se publican en la model card: 1,1242 bits por byte (bpb) en cuentos de validación (semilla 22), 99,48% de palabras reales (presentes en el texto de entrenamiento) y 4,51% de fragmentos de 50 bytes copiados verbatim del entrenamiento. El autor documenta que un primer intento (TLM-001, 20,5M bytes) perdía frente a un byte 8-grama, pero que con 2,5 veces más datos superó al rival en ambas semillas evaluadas.

## Capacidades

- Generación de texto en inglés a nivel de byte, orientada a cuentos infantiles cortos.
- Aprendizaje de estructura estadística del lenguaje (palabras, frases y jerarquía de cuentos infantiles) con un modelo de solo 1M de parámetros.
- Generación autoregresiva con decodificación por muestreo multinomial y temperatura configurable (el ejemplo de uso usa temperatura 0,8).
- Completa secuencias de texto dada una porción inicial (por ejemplo, "Once upon a time").
- No dispone de tool calling, function calling ni soporte de agentes: el modelo es un generador de texto puro.
- No ofrece capacidades multilingües: el corpus de entrenamiento y la evaluación son en inglés.
- No dispone de modo de razonamiento ni de etiquetas think.
- No es multimodal: no procesa visión ni audio.
- Aplicación puramente experimental: no está pensado para uso en producción.

## Casos de uso

- Reproducibilidad de experimentos de entrenamiento: un desarrollador puede cargar `model.safetensors` con el código `gpt.py` y reproducir los datos de bits por byte (1,1242 bpb) en un portátil, gracias a sus 4 MB de pesos y su entrenamiento en CPU.
- Investigación sobre modelos de juguete y escalado: sirve para estudiar el comportamiento de transformers muy pequeños frente a líneas base de n-gramas; el autor publica los scripts de evaluación (`train_eval.py`, `ngram.py`).
- Enseñanza de arquitecturas transformer: por su tamaño y su tokenización trivial, permite ilustrar cada componente (RoPE, pre-LN, embedding compartido) sin necesidad de infraestructura GPU.
- Generación de cuentos infantiles de baja fidelidad: útil para prototipos y demostraciones interactivas, siempre aceptando que la coherencia narrativa es limitada (como se indica en la card).
- Demostraciones en navegador: existe un Space público (`holland202/tiny-stories-1m-demo`) que permite probar el modelo sin instalación, útil para divulgación.
- Estudio de memorización y copia: los ficheros `gencheck.py` y `shufcheck.py` permiten analizar hasta qué punto el modelo copia fragmentos de entrenamiento (4,51% de 50 bytes) y comparar contra cuentos reales (7,82%).

## Benchmarks y rendimiento

Los resultados publicados corresponden a métricas registradas antes del entrenamiento, no a benchmarks estándar (no hay MMLU, HumanEval, GSM8K u otros).

| Modelo | Bits por byte (validación) | Palabras reales | Fragmentos de 50 bytes copiados |
|---|---|---|---|
| tiny-stories-1m (semilla 22) | 1,1242 | 99,48% | 4,51% |
| Mismo modelo, semilla 21 | 1,1422 | 99,60% | 2,81% |
| Byte 8-gram con más texto (60 MB) | 1,1736 | no disponible | no disponible |
| Mismo modelo entrenado 2,5× menos (TLM-001) | 1,3633 / 1,3698 | 98,0% / 97,0% | 1,4% / 3,2% |
| Cuentos reales de validación (referencia) | no disponible | 100% | 7,82% |

Notas del autor: menor bits por byte es mejor; el azar puro corresponde a 8,0 bpb; al barajar los bytes del mismo texto, el modelo obtiene 10,56 bpb, lo que indica que la puntuación refleja estructura real. Las muestras de generación (40 registradas en `results/`) muestran palabras y frases correctas pero tramas incoherentes. Resultados posteriores en la misma línea (no publicados con pesos): TLM-003 (3.215.872 parámetros) obtiene 1,0587 bpb; TLM-004 (989.520 parámetros con 1.024 tipos de token) obtiene 0,8487 / 0,8571 en un evaluador distinto.

## Requisitos de hardware

- VRAM estimada: insignificante. Los pesos ocupan aproximadamente 4 MB, por lo que caben en cualquier GPU moderna e incluso en memoria de CPU.
- GPU recomendadas: ninguna en particular; el modelo fue entrenado en CPU con 2 núcleos y las inferencias se describen como ejecutables en el navegador (Space de Hugging Face).
- Cabe en cualquier GPU consumidora (RTX 4090, RTX 3060, iGPU) e incluso en teléfonos no medidos, según la card ("Linux CPU only; not measured on a phone").
- Opciones de despliegue: el propio código PyTorch del repo (`gpt.py`, carga con `safetensors.torch.load_file`) y el Space de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada.
- Carga en memoria: requiere Python con PyTorch y safetensors, más un fichero `gpt.py` del repositorio GitHub del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits por byte (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-stories-1m (este modelo) | 1.018.624 | 256 bytes | 1,1242 | CDLA-Sharing-1.0 (pesos) / MIT (código) | Pesos publicados en Hugging Face y GitHub |
| TLM-003 (misma línea) | 3.215.872 | no disponible | 1,0587 | no disponible | Pesos no publicados |
| TLM-004 (misma línea, tokens) | 989.520 | no disponible | 0,8487 / 0,8571 (evaluador distinto) | no disponible | Pesos no publicados |
| TinyStories (referencia del paper, Eldan & Li 2023) | 1M–33M | no disponible | no disponible en esta ficha | no disponible en esta ficha | Referencia académica |
| Byte 8-gram (línea base) | n-grama, 8 bytes de contexto | 8 bytes | 1,1736 | no aplica (línea base) | Implementación en `ngram.py` |

## Limitaciones y advertencias

- Coherencia narrativa baja: el autor reconoce que las tramas divagan y los personajes cambian entre frases; las historias no se sostienen.
- Ventaja metodológica pequeña frente a la línea base n-grama (0,05 bpb), y esa línea base tiene solo 8 bytes de contexto.
- Contexto limitado a 256 bytes: no soporta conversaciones largas ni documentos extensos.
- Solo inglés; el dato de entrenamiento (TinyStories V2) está generado por GPT-4, con lo que puede heredar sesgos y estilos del corpus original.
- Riesgo de reproducción de texto de entrenamiento: la card indica que 4,51% de los fragmentos de 50 bytes generados aparecen verbatim en el entrenamiento; el autor aclara que la muestra es pequeña y no prueba ausencia de memorización.
- Licencia CDLA-Sharing-1.0 en pesos y datos; el código es MIT. Revisar las condiciones de CDLA antes de un uso comercial.
- Sin validación humana ni reproducción independiente: el modelo fue diseñado, entrenado y evaluado por una IA (Claude, Anthropic); la responsabilidad humana figura en Chad Holland, con nivel de revisión "direction only".
- No medido en dispositivos móviles; resultados limitados a CPU Linux.
- No es un modelo de propósito general ni apto para producción sin reentrenamiento o ajuste.
- El repositorio menciona modelos posteriores mejores (TLM-003, TLM-004) cuyos pesos no se publican; el modelo publicado no es el mejor de su línea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holland202/tiny-stories-1m
- Demo en Space: https://huggingface.co/spaces/holland202/tiny-stories-1m-demo
- Repositorio del autor (principia-artificialis, experimentos tiny_lm): https://github.com/holland202/principia-artificialis/tree/main/experiments/tiny_lm
- Resultados TLM-003: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_lm/RESULTS_TLM003.md
- Resultados TLM-004: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_lm/RESULTS_TLM004.md
- Resultados TLM-005: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_lm/RESULTS_TLM005.md
- Resultados TLM-006: https://github.com/holland202/principia-artificialis/blob/main/experiments/tiny_lm/RESULTS_TLM006.md
- Dataset TinyStories (referencia): https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan & Li 2023): https://arxiv.org/abs/2305.07759
