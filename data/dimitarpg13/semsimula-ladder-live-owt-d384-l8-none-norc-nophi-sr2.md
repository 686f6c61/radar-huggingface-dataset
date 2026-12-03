# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la serie SemSimula, que explora una arquitectura de lenguaje "conservativa" no basada en transformers ni en atención. El modelo se entrena desde cero sobre OpenWebText y sustituye el mecanismo de atención por un potencial escalar y dinámica lagrangiana integrada con esquemas numéricos (BAOAB, CFC), con un flujo de modo rígido amortiguado y sin fuerza de par enrutada ("no-pair-force").

Esta variante concreta es el modelo de ocho capas de la serie de profundidad ("ladder") y constituye el lado conservativo de una comparación controlada con un GPT-2 de la misma profundidad y anchura. Con 76.594.057 parámetros y anchura 384, mantiene el tiempo total de integración constante (T = L·Δt = 8) frente a su gemelo de dos capas, de modo que cada capa aplica un paso cuatro veces menor (Δt = 1 frente a 4). El entrenamiento usa exactamente el mismo presupuesto de tokens que el resto de la escalera: 532.480.000 tokens.

El resultado principal es una perplejidad de validación asentada de 49,27 sobre OpenWebText (bloque 512), un 15,8 % mejor que su gemelo de dos capas (58,51) y un 1,9 % mejor que el GPT-2 de igual profundidad y anchura con el mismo calendario (48,37). Frente al GPT-2 de parámetros igualados (FF14, 44,07) queda un 11,8 % por detrás. Es un modelo relevante como pieza de ablación reproducible sobre mecanismos alternativos a la atención, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, dinámica lagrangiana, integración BAOAB/CFC y flujo de modo rígido amortiguado |
| Parámetros totales | 76.594.057 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque 512) |
| Tipos de cuantización | no disponible (pesos en PyTorch; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint nativo; no se documenta safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de atención, la representación se propaga mediante un potencial escalar compartido entre profundidad y canales de contexto, integrado con un esquema de dinámica molecular (BAOAB con integrador CFC). La variante SR2-NP incorpora un flujo de modo rígido amortiguado exacto y prescinde de la fuerza de par enrutada; los tags de la model card mencionan además geometría riemanniana, geodésicas de Jacobi y potencial gaussiano anisotrópico como componentes del marco. El potencial, los canales de contexto y los embeddings se comparten a lo largo de la profundidad; solo los códigos de profundidad (11.520 parámetros, 1.920 por capa) y las compuertas de destrucción de registros (148.230 en total) son específicos de cada capa, y estas últimas no tienen camino hacia los tokens con el canal inverso desactivado.

El entrenamiento se realizó desde cero sobre OpenWebText (split de validación para evaluación), con 32.500 pasos de 32 secuencias de 512 tokens, es decir, 532.480.000 tokens vistos, el mismo corpus, tokenizador y lotes de validación que el resto de la escalera. Se mantuvieron datos, calendario, tamaño de lote, tasa de aprendizaje y semilla idénticos a SR2-NP; el único cambio es la profundidad (8 capas en lugar de 2) con tiempo de integración total constante. El autor reporta salud de entrenamiento limpia: ningún paso omitido, ninguna activación de watchdog o detector de picos, norma de gradiente global por debajo de 1,0 en los 661 pasos registrados y una reanudación desde el paso 23.365 con el muestreador de lotes restaurado. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en inglés, entrenada sobre OpenWebText.
- Modelado de lenguaje a nivel de token con evaluación de perplejidad a bloque 512.
- Arquitectura sin atención ("attention-free") y sin mecanismo transformer, orientada a estudiar alternativas a la atención.
- Ablación de mecanismos controlada: variantes con y sin fuerza de par, con y sin canal inverso, con distintas profundidades y con presupuesto de tokens igualado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo "thinking", visión, audio ni capacidades multimodales.
- Multilingüismo: solo inglés; no hay evidencia de capacidades en otros idiomas.

## Casos de uso

- Investigación sobre alternativas a la atención: el modelo sirve como punto de comparación reproducible frente a GPT-2 de igual profundidad y anchura, con datos, calendario y semilla controlados, para aislar el efecto del mecanismo conservativo.
- Estudios de ablación de profundidad: al compartir el tiempo total de integración (T = 8) entre 2 y 8 capas, permite analizar cómo afecta la profundidad al rendimiento con el mismo cómputo de integración.
- Reproducción de experimentos de dinámica molecular aplicada al modelado de lenguaje: el uso de BAOAB/CFC y potenciales escalares es directamente reutilizable por grupos que investigan integradores simplécticos en redes neuronales.
- Evaluación de perplejidad comparada: con 532,48 millones de tokens y los mismos lotes de validación que la escalera, sirve para validar pipelines de evaluación de perplejidad a bloque 512.
- Docencia y divulgación: ejemplo funcional y de tamaño contenido (76,6 M de parámetros, repo de 0,9 GB) para explicar modelos de energía y mecánica lagrangiana en lugar de atención.
- Estudio de eficiencia de parámetros: con solo 1.920 parámetros específicos de capa en el potencial, es útil para analizar el reparto de parámetros compartidos frente a específicos por profundidad.
- Base para experimentos de escalado controlado: el autor mantiene colecciones de plantillas semánticas y de la escalera con gradientes vivos que permiten extender el estudio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Capas | Parámetros | PPL asentada (OpenWebText, bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-L8) | 8 | 76.594.057 | 49,27 | — |
| SR2-NP (2 capas) | 2 | 76.434.307 | 58,51 | −15,8 % |
| SR2 (con fuerza de par, 2 capas) | 2 | 76.572.110 | 58,32 | −15,5 % |
| GPT-2 FF14 igualado en parámetros | 8 | 76.614.144 | 44,07 | +11,8 % |
| GPT-2 W2 igualado en profundidad y anchura | 8 | 33.691.776 | 48,37 | +1,9 % |
| Brazo gpt2-matched (calendario coseno propio, 6e-4) | 8 | 33.691.776 | 49,81 | −1,1 % |

La perplejidad "asentada" es la media de las tres últimas evaluaciones cada 500 pasos (49,25, 49,36, 49,19). El mejor valor registrado fue 47,43 en el paso 31.000, que el autor atribuye a la facilidad del lote de evaluación en ese paso y no a una mejora del modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 76,6 M de parámetros, en FP32 ocuparía aproximadamente 0,3 GB de pesos; en FP16/BF16, unos 0,15 GB, más activaciones y estado del integrador.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería alojar los pesos; el cuello de botella probable es el coste por paso de integración, no la memoria.
- Cabe en GPU consumer: sí, por tamaño de parámetros; el autor no publica requisitos ni latencias.
- Opciones de despliegue: el repo usa PyTorch nativo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser transformer ni publicarse en GGUF, estos motores no son aplicables sin trabajo de portabilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula SR2-NP-L8 (este) | 76,6 M | no disponible | 49,27 | CC-BY-4.0 | Hugging Face, PyTorch |
| GPT-2 W2 igualado (8 capas, anchura 384) | 33,7 M | 1.024 tokens (GPT-2 estándar) | 48,37 | no disponible en la información | Hugging Face (repo del autor) |
| GPT-2 FF14 igualado en parámetros | 76,6 M | 1.024 tokens (GPT-2 estándar) | 44,07 | no disponible en la información | Hugging Face (repo del autor) |
| SR2-NP (2 capas) | 76,4 M | no disponible | 58,51 | CC-BY-4.0 | Hugging Face |

La comparación relevante es interna a la escalera del autor: frente a GPT-2 de igual profundidad y anchura pierde un 1,9 % en perplejidad asentada, y frente a GPT-2 de parámetros igualados pierde un 11,8 %. No hay comparación con modelos de la misma categoría (no transformer, sin atención) fuera de esta serie.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a producción ni a uso general; el autor lo presenta como experimento de ablación.
- Solo inglés: no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no evaluado; no se publican métricas de factualidad ni de robustez.
- Sesgos: no documentados; OpenWebText hereda los sesgos de los enlaces de Reddit de los que se extrajo.
- Contexto: la evaluación se hace a bloque 512 y no se documenta una ventana de contexto mayor; no debe asumirse un contexto largo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- Ecosistema: al no ser transformer ni publicarse en safetensors o GGUF, no es compatible con los motores de inferencia habituales sin trabajo adicional.
- Benchmarks no verificados: los resultados del model-index están marcados como `verified: false` y proceden del propio autor.
- Comparaciones de perplejidad entre ejecuciones distintas: el autor advierte que solo son comparables los valores asentados, porque los lotes de evaluación difieren entre algunas ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Gemelo de dos capas SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Variante SR2 con fuerza de par: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 igualado en parámetros: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 igualado en profundidad y anchura: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera con gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección de plantillas semánticas Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Notas del autor sobre GPT-2 igualado en parámetros: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
