# LhajTechno/fihrIA-ASR-0.6B

## Resumen

fihrIA-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos especializado en darija marroquí, desarrollado por LhajTechno (fihrIA lab) y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino sobre Qwen/Qwen3-ASR-0.6B orientado a transcripción robusta de árabe marroquí con salida nativa en escritura árabe y manejo de code-switching (palabras en francés e inglés embebidas en frases habladas en darija). El repositorio aloja los pesos BF16 sin cuantizar, con 717.979.648 parámetros según los metadatos del Hub (1,4 GB de tamaño de repo).

Su relevancia actual reside en ocupar un hueco poco cubierto: el darija marroquí tiene pocos sistemas ASR de pesos abiertos y las alternativas existentes (como Voxtral Mini 4B de Mistral o MoulSot 1.7B) presentan mayores tasas de error semántico. La variante de 0.6B está diseñada para despliegue ligero en CPU de portátil en tiempo real (a través de una build GGUF) y en GPU para inferencia en lote o alta concurrencia mediante vLLM. El modelo forma parte de una familia con una versión hermana de 1.7B, que comparte tokenizer de 89k tokens y protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer audio-detección + proyector multimodal + modelo de lenguaje); arquitectura registrada por `qwen-asr` en `transformers` |
| Parametros totales | 717.979.648 (metadatos Hub; denominado comercialmente "0.6B") |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_K_M disponible en la build GGUF de llama.cpp (721 MB en Q4) |
| Idiomas soportados | ar (árabe), ary (árabe marroquí / darija); code-switching con francés e inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |
| Libreria | transformers (backend `qwen-asr`; también compatible con vLLM) |
| Tamano del repo | 1,4 GB (model.safetensors: 1,44 GB en BF16) |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Hugging Face ID | LhajTechno/fihrIA-ASR-0.6B |

## Arquitectura y entrenamiento

La arquitectura se corresponde con la familia Qwen3-ASR: un codificador de audio, un proyector multimodal y un modelo de lenguaje que emite la transcripción. El repositorio distribuye el conjunto completo de pesos BF16 (codificador de audio, proyector y LM) junto con `config.json`, `generation_config.json`, `preprocessor_config.json` y el tokenizer compartido de 89k tokens específico para darija (`tokenizer.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json`, `special_tokens_map.json`, `chat_template.json`). La inferencia se ejecuta a través del paquete `qwen-asr==0.0.6`, que registra la arquitectura `qwen3_asr` en `transformers` al importarse.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Se indica que la familia se entrenó con un tokenizer compartido de 89k tokens para darija y se evaluó bajo un protocolo unificado, con énfasis en robustez ante code-switching y salida directa en escritura árabe optimizada para estructuras lingüísticas locales. Aparece una referencia a "fihria", que probablemente designa el corpus o marco de entrenamiento, aunque no se aportan detalles sobre su contenido o volumen.

## Capacidades

- Reconocimiento automático del habla para darija marroquí con salida directamente en escritura árabe, sin transliteración intermedia.
- Manejo robusto de code-switching: transcripción de frases donde se mezclan darija, francés e inglés de forma natural.
- Transcripción en modo batch y en tiempo real (en GPU con BF16; en CPU con GGUF Q4_K_M).
- Compatible con `transformers` (backend estándar) y con vLLM para alto rendimiento con batching.
- Entrada de audio a 16 kHz mono (el repositorio incluye `sample.wav` de 3,11 s como referencia de prueba).
- No se documentan capacidades de visión, tool calling, agentes, razonamiento multi paso ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual marroquí: películas, series, pódcast y vídeos de YouTube donde el diálogo mezcla darija con francés. El modelo transcribe directamente en escritura árabe y tolva el code-switching sin pasos de post-procesado lingüístico.
- Atención al cliente telefónica: transcripción de llamadas de soporte en darija en tiempo real sobre CPU de portátil (5,98x tiempo real en Q4 sobre portátil) o en servidores con GPU para procesar lotes de grabaciones.
- Documentación clínica y legal: dictado en darija para historiales médicos o actas, con salida en escritura árabe que luego puede pasar por un modelo de lenguaje para estructurar el texto.
- Análisis de audio en móvil o edge: con la build GGUF Q4_K_M (721 MB) cabe en dispositivos con pocos recursos, permitiendo transcripción offline en aplicaciones de notas de voz o asistentes locales.
- Generación de corpus de entrenamiento: transcripción masiva de archivos de audio marroquíes para construir datasets etiquetados de darija; la alta tasa de rendimiento en GPU (255x tiempo real) permite procesar horas de audio con una sola tarjeta.
- Moderación y búsqueda de contenido hablado: indexación de audio de plataformas locales para búsqueda por texto, aprovechando el rendimiento en batch con vLLM.
- Accesibilidad: subtítulos automáticos para vídeos en darija dirigidos a personas con discapacidad auditiva, con la ventaja de un modelo de pesos abiertos desplegable en infraestructura propia.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan fihrIA-ASR 0.6B y 1.7B con Mistral Voxtral Mini 4B y MoulSot 1.7B (valores en BF16 salvo la fila Q4, que corresponde a la build GGUF):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| Held-out mean SER (menor mejor) | **7.1%** | **6.1%** | 8.4% | 11.2% |
| DarijaCS CER Prism (menor mejor, BF16) | **7.98%** | **6.24%** | 6.68% | 10.27% |
| DarijaCS CER Probe (menor mejor, BF16) | **9.80%** | **8.71%** | 9.69% | 14.93% |
| Rendimiento GPU (veces tiempo real, mayor mejor) | **255x** | **243x** | 34x | 147x |
| CPU de portátil, Q4 (veces tiempo real, mayor mejor) | **5.98x** | — | — | 3.06x |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | — | — |

En la build Q4 los CER publicados son 7.98 / 9.84% para el 0.6B y 6.54 / 9.23% para el 1.7B. Las métricas held-out son la media de cuatro jueces LLM independientes sobre 508 clips; las cifras de DarijaCS de Voxtral provienen de sus propias publicaciones, mientras que el resto son re-ejecuciones del autor sobre los mismos clips. No se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB para BF16 (1,44 GB de pesos más KV cache y activaciones); 8 GB recomendados para trabajo con batching. El modelo hermano de 1.7B necesita unos 8 GB.
- GPU recomendadas: cualquier NVIDIA con CUDA compatible y al menos 4 GB de VRAM; se mencionan NVIDIA GPU genéricas, sin desglose por A100, H100 o RTX 4090 en la información disponible.
- Consumo en GPU: el modelo cabe cómodamente en una GPU de consumo con 8 GB (por ejemplo, RTX 3060, RTX 4060 o RTX 4070) para inferencia en lote, y en tarjetas de 4 GB para inferencia no por lotes.
- CPU: la inferencia BF16 en CPU es impracticable (muy por debajo del tiempo real). Para CPU hay que usar la build GGUF Q4_K_M con `llama.cpp`, que alcanza 5,98x tiempo real en un portátil.
- Opciones de despliegue: `qwen-asr==0.0.6` con backend `transformers`; `qwen-asr[vllm]==0.0.6` (fija `vllm==0.14.0`) para alto rendimiento con batching; `llama.cpp` con la build GGUF para CPU.
- Rendimiento: 255x tiempo real en GPU (BF16, 0.6B) y 5,98x tiempo real en CPU portátil (Q4).
- Requisitos de software: Python 3.10 a 3.12, driver NVIDIA con CUDA compatible. El entorno virtual ocupa unos 6 GB en disco (incluye PyTorch CUDA 13.2 por defecto en el wheel de `qwen-asr==0.0.6`); si el driver está en CUDA 12 hay que instalar un wheel de PyTorch que coincida. `qwen-asr[vllm]==0.0.6` fija `vllm==0.14.0` y `torch==2.9.x` con CUDA 12, por lo que conviene usar un virtualenv separado por backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER (held-out) | CER DarijaCS (Prism/Probe) | Rendimiento GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fihrIA-ASR 0.6B | 717.979.648 | no disponible | 7.1% | 7.98 / 9.80% | 255x tiempo real | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| fihrIA-ASR 1.7B | no disponible | no disponible | 6.1% | 6.24 / 8.71% | 243x tiempo real | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Mistral Voxtral Mini 4B | 4B (aprox., por nombre) | no disponible | 8.4% | 6.68 / 9.69% | 34x tiempo real | no disponible en esta ficha | no disponible en esta ficha |
| MoulSot 1.7B | 1.7B (aprox., por nombre) | no disponible | 11.2% | 10.27 / 14.93% | 147x tiempo real | no disponible en esta ficha | no disponible en esta ficha |

El 0.6B supera a Voxtral Mini 4B en SER (7,1% frente a 8,4%) con menos de una sexta parte de parámetros y 7,5x más rápido en GPU, aunque Voxtral tiene un CER ligeramente mejor en el conjunto Prism (6,68% frente a 7,98%). Frente a MoulSot 1.7B, el 0.6B de fihrIA consigue un SER notablemente menor (7,1% frente a 11,2%) con un tamaño menor.

## Limitaciones y advertencias

- Es un modelo ASR: no se documentan capacidades de generación de texto libre, razonamiento, código o matemáticas, por lo que no debe evaluarse con benchmarks de LM.
- Sesgo y dominio: entrenado específicamente para darija marroquí; su comportamiento en otros dialectos árabes (egipcio, levantino, golfo) o en árabe estándar moderno no está documentado en la información disponible.
- Riesgo de alucinación en pasajes ininteligibles: como todo ASR generativo, puede producir texto plausible donde el audio es ruidoso o elocución solapada; no se documenta mecanismo de detección de baja confianza.
- El repositorio `LhajTechno/fihrIA-ASR-0.6B` registra 0 descargas y 0 likes en el momento de la consulta, mientras que la model card enlaza a los repositorios de la organización `fihriaLab`; conviene verificar cuál es la fuente canónica antes de desplegar en producción.
- En CPU, la inferencia BF16 no es viable: es obligatorio usar la build GGUF Q4_K_M. El modelo GGUF y el tokenizer deben obtenerse de repositorios separados.
- El rendimiento de 5,98x tiempo real en CPU se ha medido con Q4; la cuantización a 4 bits introduce una degradación del CER (9,80% a 9,84% en Probe para el 0.6B), pequeña pero medible.
- La ventana de contexto no está documentada; el audio de ejemplo es de 3,11 s, y no se especifica el máximo de duración por segmento.
- Dependencia de versión: `qwen-asr==0.0.6` fija `transformers==4.57.6` y, en la variante vLLM, `vllm==0.14.0`; la compatibilidad con versiones futuras no está garantizada.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios; el modelo base Qwen/Qwen3-ASR-0.6B debe cumplir su propia licencia (no detallada en la información proporcionada).

## Enlaces

- Repositorio principal (este): https://huggingface.co/LhajTechno/fihrIA-ASR-0.6B
- Repositorio de la organización 0.6B safetensors: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Repositorio de la organización 1.7B safetensors: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Build GGUF 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Build GGUF 1.7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Código de inferencia (qwen-asr): https://github.com/QwenLM/Qwen3-ASR
- PyTorch (instalación por versión de CUDA): https://pytorch.org/get-started/locally/
