# carneasado/lingoboard-26m

## Resumen

LingoBoard 26M es un modelo de lenguaje causal de tipo decoder-only Transformer, desarrollado por el usuario carneasado, disenado especificamente para autocorrector y autocompletado de texto en teclados iOS totalmente offline. Con 26,49 millones de parametros (`d_model=512`, 8 capas, 8 cabezas, `max_seq_len=32`), el modelo prioriza la latencia minima y el consumo de memoria reducido frente a la capacidad generativa general, lo que lo hace adecuado para inferencia en dispositivo (on-device).

El modelo cubre 8 idiomas en escritura latina con igual prioridad: ingles, espanol, frances, portugues, italiano, roman urdu, hinglish y arabizi (dialectos del Golfo, egipcio, levantino y magrebi). Emplea un tokenizador byte-level BPE de 3.072 tokens y se exporta a Core ML en dos variantes cuantizadas (paletizado k-means de 6 bits e INT8), con tamanos de 19,45 MB y 25,52 MB respectivamente.

Su relevancia reside en el enfoque de privacidad total (`RequestsOpenAccess = false`), la preservacion de log-probabilidades calibradas (sin RLHF) y la evaluacion especifica de correccion sobre errores tipograficos y slang dificil, con un macro de precision de correccion del 47,2% y una tasa de falsos positivos sobre texto limpio del 0,49%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (RoPE, SwiGLU, RMSNorm, embeddings compartidos) |
| Parametros totales | 26.485.248 (26,49 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (`max_seq_len=32`) |
| Tipos de cuantizacion | Paletizado k-means de 6 bits por canal agrupado (Core ML, iOS 18+); INT8 lineal simetrico por canal (Core ML, iOS 17+); PyTorch fp32/fp16 sin cuantizar |
| Idiomas soportados | Ingles, espanol, frances, portugues, italiano, roman urdu, hinglish, arabizi |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (solo pesos); Core ML `.mlpackage`; tokenizador JSON y trie `.lbtrie` |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con dimensiones `d_model=512`, `n_layers=8`, `n_heads=8`, `d_ff=1344` y `max_seq_len=32`, con atencion rotatoria (RoPE), activacion SwiGLU, normalizacion RMSNorm y embeddings compartidos entre entrada y salida. El tokenizador es un byte-level BPE con vocabulario de 3.072 tokens, disponible en dos artefactos (`tokenizer.json` para Hugging Face `tokenizers` y `tokenizer_mobile.json` como tabla BPE JSON compacta para Swift).

El entrenamiento se realizo con objetivo de entropia cruzada de prediccion del siguiente token, sin RLHF ni GRPO, lo que conserva log-probabilidades calibradas para la seleccion de candidatos. El muestreo de idiomas usa una temperatura equilibrada entre las 8 lenguas (`alpha = 0.6`) con un 10% de enfriamiento conversacional (`is_real: true`). La evaluacion y el ajuste de umbrales (`alpha`, `margin`, `real_word_margin`, penalizaciones desacopladas de `del`/`ins`/`swap`) se realizaron exclusivamente sobre `splits/val.jsonl`, manteniendo congelados `splits/test.jsonl` y `splits/hard_eval_collisions_and_slang.jsonl`. El paquete incluye un trie espacial `lingoboard_vocab.lbtrie` (binario mmap `LBT1` sin heap, 107.949 palabras, 5,44 MB, 237.799 nodos) para busqueda de candidatos.

## Capacidades

- Generacion de texto causal con prediccion de siguiente token y log-probabilidades calibradas.
- Autocorreccion y autocompletado en 8 idiomas latinos, con soporte de arabizi digitado (`7abibi`, `3amel`, `5alas`), hinglish y roman urdu.
- Correccion de errores tipograficos por sustitucion, eliminacion, insercion y transposicion (metricas desacopladas `sub`, `del`, `ins`, `swap`).
- Deteccion de palabras reales y proteccion de slang duro frente a sustitucion automatica (100% de preservacion en el conjunto `hard_eval_collisions_and_slang`).
- Sugerencia de candidatos en ranuras multiples con Recall@12 del 80,6% de macro media.
- Inferencia 100% offline en dispositivo sin acceso a red (sin permisos de request en iOS).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Teclado iOS offline: la app LingoBoard integra el modelo como `LingoBoardLM.mlpackage` junto al trie `.lbtrie` para autocorregir y autocompletar mientras el usuario escribe sin enviar datos a la red, gracias a la inferencia local en 4-5 ms de latencia.
- Correccion en mensajeria multilingue: en conversaciones que mezclan ingles con roman urdu o hinglish, el modelo procesa un contexto de 32 tokens y aplica penalizaciones calibradas, con una tasa de falsos positivos sobre texto limpio del 0,3-0,8%.
- Proteccion de slang y jerga: en entornos donde las palabras digitadas como `7abibi` o `5alas` no deben reemplazarse, el modelo las marca como protegidas y ofrece sugerencias en la ranura central, con 100% de preservacion en el conjunto de slang duro.
- Autocompletado en 8 lenguas europeas y de Asia del Sur: util para teclados y aplicaciones de escritura donde se requiere prioridad equitativa entre ingles, espanol, frances, portugues, italiano, roman urdu e hinglish, sin mostrar sesgo hacia una lengua dominante.
- Aplicaciones de privacidad regulatoria: en sectores como salud o banca donde el texto del usuario no puede salir del dispositivo, el modelo se despliega como paquete Core ML y ejecuta la inferencia en un pico de memoria en caliente de 12,89 MB (variante paletizada).
- Investigacion en modelos compactos: el checkpoint PyTorch de 101 MB con pesos completos y `config.json` permite reproducir el entrenamiento y fine-tuning sobre dominios especificos, como vocabulario jergal o medico, partiendo de log-probabilidades sin sesgo de RLHF.
- Despliegue en iOS 17 y 18: la coexistencia de una variante INT8 (iOS 17+) y una paletizada de 6 bits (iOS 18+) permite cubrir el parque de dispositivos con un coste de 19,45-25,52 MB por instalacion.

## Benchmarks y rendimiento

Evaluacion de compuerta de salida congelada en 8 lenguas (test limpio + 480 errores 2D-Gaussianos por lengua, modo par `en + <lang>`):

| Idioma | val_loss | Clean FWR (<1%) | Typo Acc | sub | del | ins | swap | Recall@12 | Hard Slang Preserve |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ingles (`en`) | 3,523 | 0,30% | 56,2% | 53,3% | 20,0% | 70,8% | 80,8% | 90,6% | 100,0% |
| Espanol (`es`) | 3,448 | 0,40% | 57,1% | 56,7% | 26,7% | 68,3% | 76,7% | 85,2% | 100,0% |
| Frances (`fr`) | 3,148 | 0,50% | 58,5% | 43,3% | 45,0% | 74,2% | 71,7% | 89,8% | 100,0% |
| Portugues (`pt`) | 3,206 | 0,50% | 62,5% | 44,2% | 45,8% | 79,2% | 80,8% | 89,8% | 100,0% |
| Italiano (`it`) | 3,199 | 0,50% | 58,5% | 38,3% | 47,5% | 70,0% | 78,3% | 87,1% | 100,0% |
| Roman Urdu | 3,426 | 0,30% | 37,7% | 32,5% | 15,0% | 39,2% | 64,2% | 86,9% | 100,0% |
| Hinglish | 3,998 | 0,80% | 41,2% | 30,0% | 24,2% | 42,5% | 68,3% | 83,3% | 100,0% |
| Arabizi (82% 1-word) | 4,089 | 0,60% | 5,4% | 5,0% | 4,2% | 0,8% | 11,7% | 32,3% | 100,0% |
| **Macro 8 idiomas** | **3,505** | **0,49%** | **47,2%** | **37,9%** | **28,5%** | **55,6%** | **66,6%** | **80,6%** | **100,0%** |

Porcion multipalabra conversacional de arabizi con fuga cero (472 filas en dialectos del Golfo, egipcio, levantino y magrebi): 0,70% de Clean FWR y 50,2% de Recall@12.

Paridad de cuantizacion Core ML y latencia Swift en Apple M4:

| Exportacion | iOS minimo | Tamano | Paridad coseno de logits | Spearman rho de candidatos | p50/p99 en caliente | Pico `phys_footprint` |
|---|---|---:|---:|---:|---:|---:|
| `LingoBoardLM_v2_26m_pal6.mlpackage` | iOS 18 | 19,45 MB | 0,999846 | 0,993 | 4,80 / 4,99 ms | 12,89 MB |
| `LingoBoardLM_v2_26m_int8.mlpackage` | iOS 17 | 25,52 MB | 0,999980 | 1,000 | 4,28 / 5,54 ms | 13,31 MB |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: el checkpoint de pesos ocupa aproximadamente 101 MB en fp32; con cuantizacion a 8 bits, el modelo cabe en torno a 27 MB, y en la variante paletizada de 6 bits, aproximadamente 20 MB.
- GPU recomendadas: para el despliegue movil objetivo, Apple A16/A17/A18 (o superior) con Neural Engine y, como referencia de medida, Apple M4 con 4,28-4,80 ms de p50 en caliente. En escritorio o servidor, cualquier GPU con al menos 1 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo no esta optimizado para esos entornos.
- Cabe en GPU de consumo: si; con 26,49 M de parametros y 20-27 MB cuantizado, cualquier GPU consumer con 2 GB o mas es sobrada. En CPU tambien es viable.
- Opciones de despliegue: Core ML (`.mlpackage`) en iOS 17+ (INT8) e iOS 18+ (pal6); PyTorch en CPU/GPU para desarrollo e investigacion; vLLM, llama.cpp, Ollama y TGI: no documentados, y la arquitectura hibrida de 32 tokens de contexto y vocabulario reducido hace poco probable su uso directo en esos motores sin adaptacion.
- Latencia y throughput estimados: p50 de 4,28 ms (INT8) y 4,80 ms (pal6) en Apple M4; p99 de 5,54 ms y 4,99 ms respectivamente, segun la tabla de paridad Core ML. El pico de memoria fisica en caliente es de 12,89 MB (pal6) y 13,31 MB (INT8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LingoBoard 26M | 26,49 M | 32 tokens | Autocorrector on-device 8 idiomas (incluye arabizi/hinglish) | MIT | HF + Core ML + repo GitHub |
| Modelos de autocorrector de teclado (Gboard, teclados comerciales) | No disponible | No disponible | Cerrado, en la nube | Propietaria | No disponible como pesos abiertos |
| Gemma/Qwen/Phi en versiones pequenas (1B-3B) | 1.000 M - 3.000 M | 2.048 - 8.192 tokens | LLM generico multilingue | Terminos especificos | HF, vLLM, llama.cpp |
| Whisper/otros modelos on-device | No aplica | No disponible | Tareas distintas (voz) | Distintas | No disponible |

Nota: la model card no proporciona comparativa directa con modelos de la misma categoria (autocorrectores on-device multilingues). No se dispone de resultados de benchmarks frente a Gemma, Qwen o Phi en la informacion suministrada.

## Limitaciones y advertencias

- Contexto muy corto: `max_seq_len=32` tokens limita la correccion de dependencias que aparezcan mas alla del entorno inmediato de la frase; el modelo no sirve para generacion de texto largo ni razonamiento multi-paso.
- Arabizi con digitos: las palabras que contienen digitos (`7abibi`, `3amel`, `5alas`) estan protegidas intencionadamente frente a sustitucion automatica; el modelo no corrige estas formas aunque esten mal escritas, solo sugiere en la ranura central.
- Precision asimetrica entre idiomas: el arabizi (82% de una palabra) obtiene solo un 5,4% de Typo Acc y 32,3% de Recall@12, frente a un 58-62% de Typo Acc en las lenguas europeas; el roman urdu y el hinglish quedan en 37,7% y 41,2%.
- Sesgo de lengua: el muestreo de entrenamiento usa temperatura `alpha = 0.6` para equilibrar 8 idiomas, pero los resultados de `val_loss` (3,148-4,089) muestran un sesgo hacia las lenguas europeas con mas datos.
- Riesgo de alucinacion en autocompletado: aunque se restrinjan los candidatos via trie y se proteja el slang duro, el modelo no dispone de verificacion semantica mas alla del token siguiente; entradas no vistas o sin contexto suficiente pueden producir sugerencias incorrectas.
- Licencia del modelo y de los datos: los pesos y el codigo estan bajo MIT, pero el entrenamiento mezcla corpus permisivos (MIT, Apache-2.0, CC0, CC-BY) con corpus de investigacion y no comerciales de arabizi (CC BY-NC o sin especificar). Antes de una redistribucion comercial de los pesos o del pipeline entrenado, deben revisarse las licencias aguas arriba documentadas en `docs/DATA_ATTRIBUTION.md` del repositorio.
- Restriccion de plataforma: las exportaciones Core ML estan limitadas a iOS 17+ (INT8) e iOS 18+ (pal6); no hay versiones Android, web o de escritorio documentadas.
- Fecha y autor: el repositorio aparece creado el 2026-12-24 con 0 descargas y 0 likes en el momento de la consulta; no existe evidencia publica de uso en produccion ni de auditoria externa.

## Enlaces

- Hugging Face: https://huggingface.co/carneasado/lingoboard-26m
- Repositorio GitHub (codigo y app iOS): https://github.com/Archdiner/lingoboard
- Documentacion de atribucion de datos: `docs/DATA_ATTRIBUTION.md` en el repositorio GitHub
- Paper o blog tecnico: no disponible
