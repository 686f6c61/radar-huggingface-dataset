# markliu2013/my-gpt

## Resumen

`my-gpt` es un modelo de lenguaje experimental publicado por el usuario markliu2013 (ID en el Hub: `markliu2013/my-gpt`, creado el 25 de diciembre de 2026) que implementa un bigram de vocabulario cerrado sobre una sola frase en chino mandarín: "我喜欢机器学习" ("me gusta el aprendizaje automático"). Se trata de un transformer sin atención ni embeddings, formado por una única matriz de pesos de 7x7 (49 parámetros) entrenada para predecir el siguiente carácter a partir del actual.

El autor lo presenta como una prueba de concepto docente: demuestra que un modelo puede aprender una regularidad de bigramas con un único `nn.Linear(7, 7, bias=False)` y softmax, sin recurrir a GPT ni a mecanismos de atención. El entrenamiento se realiza con AdamW a lr=0.05 durante 1000 pasos sobre 6 pares (x, y) autocontenidos, y la pérdida desciende de 2,03 a 0,0044.

Su relevancia actual es fundamentalmente didáctica: documenta con detalle el proceso de exportación a GGUF y las limitaciones de llama.cpp y LM Studio con modelos mínimos (necesidad de padding a 16 dimensiones, bloque identidad, LayerNorm en la salida). Es útil como referencia para quien quiera entender el formato GGUF o construir modelos juguete, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lineal (bigram): una matriz W de 7x7 sin atencion ni embeddings; exportado como GPT-2 de 1 bloque identidad |
| Parametros totales | 49 parametros reales (el repo declara 3664 en metadatos del Hub por los tensores de relleno del GGUF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 tokens (campo `-c 8` usado en la prueba con `llama-server`); el modelo bigram solo mira el token actual |
| Tipos de cuantizacion | no disponible (solo se ha probado en F32) |
| Idiomas soportados | no disponible; el vocabulario esta formado por 7 ideogramas chinos ("我 喜 欢 机 器 学 习") |
| Licencia | MIT |
| Formato de pesos | `tiny-model.pt` (checkpoint de PyTorch) y `tiny-model.gguf` (16,7 KB) |

## Arquitectura y entrenamiento

El modelo es un bigram lineal: `scores = xW` seguido de softmax, donde `x` es un vector one-hot de 7 dimensiones y `W` pertenece a R^{7x7}. No hay atención, embeddings entrenables ni sesgo. Diámetro efectivo: 49 parámetros. El entrenamiento es autoregresivo de un solo paso, con 6 pares (x, y) extraídos de la frase "我喜欢机器学习" (`我→喜`, `喜→欢`, `欢→机`, `机→器`, `器→学`, `学→习`), optimizador AdamW con lr=0.05 y 1000 iteraciones de descenso de gradiente sobre entropía cruzada.

Al exportar a GGUF se produce una equivalencia con un GPT-2 de 1 bloque "identidad": se rellena la representación one-hot de 7 a 16 dimensiones con ceros, se añade un bloque `blk.0.*` con pesos de atención y FFN a cero, se fija `output_norm.weight=1`, `output_norm.bias=0.1` y se resuelve `output.weight = X^T` mediante una ecuación `VX = W` sobre la salida de LayerNorm. Este truco permite que `llama.cpp` y LM Studio carguen el archivo; sin él, `block_count=0` provoca el fallo `0xc0000409` en `llama-quantize`, y `N_EMBD=7` activa la aserción `q->nb[1] % 16 == 0` en LM Studio. El autor documenta además la creación de un tokenizer GPT-2 byte-level para los 7 ideogramas, con 14 merges, y que el modelo no ve posiciones (`position_embd.weight` a cero).

## Capacidades

- Generacion de texto a nivel de caracter: completa la secuencia "我喜欢机器学习" a partir de un caracter inicial.
- Prediccion determinista del siguiente token para los 6 bigramas presentes en el corpus de entrenamiento (probabilidad maxima entre 0,9959 y 0,9964).
- Inferencia mediante `llama.cpp`, Ollama y LM Studio tras la conversion a GGUF.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidad multilingue: solo conoce 7 ideogramas chinos.
- Sin vision, audio ni modo de razonamiento extendido.
- Token de mayor probabilidad aleatorio para el caracter "习" (no aparece como entrada durante el entrenamiento; su fila en W permanece con la inicializacion aleatoria; probabilidad 0,1688, proxima a 1/7).

## Casos de uso

- Docencia sobre bigramas: sirve para explicar la diferencia entre un modelo sin contexto (bigrama) y un transformer con atención; el código `TinyModel` y el proceso de entrenamiento caben en una pantalla y son reproducibles.
- Tutorial de conversión a GGUF: el repositorio documenta paso a paso la escritura manual de un archivo GGUF con `GGUFWriter` y la construcción de un tokenizer GPT-2 byte-level para vocabularios Unicode; útil como guía para quien cree modelos propios.
- Validación de compatibilidad de inferidores: valida que una versión de `llama.cpp` o LM Studio puede cargar un modelo pequeño, acepta un archivo de 16,7 KB y responde en milisegundos, útil como prueba de humo en pipelines de despliegue.
- Pruebas unitarias de tokenización: permite verificar el pipeline de tokenización byte-level de GPT-2 con caracteres multibyte chinos, ya que cada ideograma se descompone en 3 bytes y se recombinan mediante merges.
- Demostraciones educativas de autoatención ausente: el comportamiento anómalo en "习" (`习 → 机` con probabilidad 0,1688 frente a 0,996 en el resto) es un ejemplo concreto de token que no recibe gradiente cuando solo aparece como etiqueta (y) y nunca como entrada (x).
- Evaluación de cuantizaciones y formatos de bajo nivel: archivo lo bastante pequeño para inspeccionar header y tensores del GGUF byte a byte, útil para estudiar el formato en herramientas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son los del propio entrenamiento y las probabilidades por bigrama:

| Metrica | Valor |
|---|---|
| Perdida inicial (paso 0) | 2,0294 |
| Perdida final (paso 1000) | 0,0044 |
| Perdida de referencia aleatoria (ln 7) | 1,946 |
| Probabilidad maxima en bigramas entrenados | 0,9959–0,9964 |
| Probabilidad maxima para "习" | 0,1688 (≈ 1/7) |
| Parametros | 49 |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el GGUF ocupa 16,7 KB en F32 y cabe en cualquier CPU, GPU o incluso memoria L1.
- GPU recomendadas: no requiere GPU; probado con la AVX2 y el backend Vulkan de `llama.cpp` en x86-64 Windows.
- Cabe en cualquier GPU de consumo y en CPU sin aceleracion; el cuello de botella es el arranque del proceso, no el calculo.
- Opciones de despliegue: `llama.cpp` (binario `llama-server`), Ollama (`ollama create tiny-bigram -f Modelfile`) y LM Studio. No se ha probado en vLLM ni TGI, ni con cuantizaciones GGUF (Q4, Q8, etc.).
- Latencia y throughput: no se han publicado mediciones; con `-c 8 --no-webui` la respuesta llega en milisegundos. El ejemplo del autor usa el puerto 18099 y devuelve `我 -> 喜欢机器学习`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| `markliu2013/my-gpt` | 49 (real) | 8 tokens | MIT | Bigram lineal, vocabulario de 7 ideogramas chinos |
| `markliu2013/21-mini-gpt` (mencionado en la model card) | no disponible | no disponible | no disponible | Arquitectura estandar convertible con `convert_hf_to_gguf.py` |
| `markliu2013/20-full-gpt` (mencionado en la model card) | no disponible | no disponible | no disponible | Mismo autor, exportado con `GGUFWriter` |
| Otros modelos GPT-2 minimos con bigramas (p. ej. bigramas byte-level) | no disponible | un token | MIT/GPL segun implementacion | No hay datos concretos en la informacion disponible |

No se dispone de modelos comparables con cifras verificables mas alla de las referencias internas del propio autor.

## Limitaciones y advertencias

- El modelo solo conoce 7 ideogramas; cualquier entrada fuera de ese vocabulario es ininterpretable. No es multilingue ni intercambiable con un LLM generico.
- No tiene contexto: solo predice a partir del token actual. La frase completa "我喜欢机器学习" no se modela como texto, sino como 6 bigramas independientes.
- El comportamiento para "习" es aleatorio entre ejecuciones porque la fila correspondiente de W nunca recibe gradiente si no se fija una semilla; no es un fallo, es una consecuencia de que "习" solo aparece como etiqueta.
- Las etiquetas de razonamiento no son de aplicacion en este modelo; no existe modo de pensamiento.
- La arquitectura exportada es un GPT-2 de 1 bloque identidad con padding a 16 dimensiones, un artefacto para compatibilidad con `llama.cpp`; la cuantizacion no se ha probado y podria romper la equivalencia numerica.
- No hay garantia de comportamiento en inferidores que no manejen `block_count=1` o requieran `n_embd` multiplo de 16; LM Studio 2.89/2.90 lo acepta, pero no hay pruebas de otros clientes.
- Licencia MIT: permite uso comercial sin atribucion adicionales, pero el modelo no tiene utilidad productiva realista (no es un asistente, ni un clasificador, ni un generador de codigo).
- La model card contiene instrucciones manuales (`ollama create`, `llama-server` con el puerto 18099) y advertencias tecnicas que el usuario debe ejecutar manualmente; no existe pipeline ni endpoint publico del autor.

## Enlaces

- Hugging Face: https://huggingface.co/markliu2013/my-gpt
- Repositorio mencionado en la model card: carpeta local `19-bigram-matrix/` (archivos `train.py`, `predict.py`, `export_gguf.py`, `Modelfile`); no se ha publicado una URL publica de repositorio en la información disponible.
- Directorios referenciados en la model card: `20-full-gpt/` y `21-mini-gpt/` (mismo autor, no disponibles como enlaces directos).
- Documentacion de `llama.cpp` (referencia de conversion GGUF): no disponible en la información proporcionada.
- Paper o blog tecnico del autor: no disponible.
