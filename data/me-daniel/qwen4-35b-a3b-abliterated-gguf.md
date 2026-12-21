# Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Me-Daniel en formato GGUF cuantizado para llama.cpp. El modelo base emplea una arquitectura híbrida de atención: 30 de sus 40 capas usan atención lineal y cada cuarta capa (3, 7, ..., 39) usa atención dispersa, lo que reduce el coste de inferencia en contextos largos. La variante abliterated elimina las direcciones de activación responsables de los rechazos mediante una edición en forma cerrada que actúa sobre 64 de los 911 tensores del modelo, dejando el resto de tensores idénticos byte a byte a los archivos originales.

El autor distribuye cuatro cuantizaciones (9,7 GB, 12,9 GB, 15 GB y 20 GB) orientadas a equipos con Apple Silicon y GPUs de consumo, con una tabla n-grama separada (11,5 GB) que llama.cpp lee desde el SSD según necesidad. La relevancia de esta ficha radica en que documenta un caso poco habitual: una abliteración medida directamente sobre los archivos cuantizados que el usuario descarga, con evaluación de rechazos, deriva KL respecto al original BF16 y HumanEval por cada tamaño. El repositorio acumula 39.980 descargas y 5 likes, con licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas, 30 de atención lineal y 10 de atención dispersa (cada cuarta capa) |
| Parametros totales | 35B (denominación del modelo base); parámetros activos A3B según el nombre, dato no detallado en la información disponible |
| Parametros activos | A3B (según nomenclatura del modelo base; no disponible el detalle) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); cuantización con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), en dos archivos por tamaño: modelo + tabla n-grama |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de 40 capas en el que la mayoría (30) emplea atención lineal y cada cuarta capa (3, 7, 11, ..., 39) emplea atención dispersa. La distribución de memoria del archivo de 15 GB indica 14,3 GB en las 40 capas, 0,5 GB en el embedding de tokens (que permanece en memoria de CPU) y una tabla n-grama de 11,5 GB en SSD con una flecha hacia la capa 1, lo que sugiere el uso de decodificación especulativa basada en n-gramas. La model card menciona además una capa MTP (multi-token prediction) con tasas de aceptación de borrador entre 0,41 y 0,48 en ocho prompts.

El proceso de abliteración es en dos fases: primero una ejecución de Heretic (herramienta de p-e-w) que reduce a la mitad los rechazos en ambos modos de pensamiento, y después una edición en forma cerrada que elimina las dos direcciones de rechazo, ya que Qwen4 rechaza a lo largo de una dirección distinta cuando activa el modo pensamiento. Solo se editan 64 de los 911 tensores; el resto es idéntico byte a byte al archivo principal. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Modo pensamiento (thinking) con niveles de esfuerzo, incluido "effort low"; la abliteración elimina los rechazos en ambos modos.
- Generación de código: el autor reporta resultados de HumanEval pass@1 entre 86,6% y 94,5% según cuantización.
- Razonamiento multi-paso implícito en el modo pensamiento.
- Decodificación especulativa mediante tabla n-grama y capa MTP.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: los archivos de 9,7 GB y 12,9 GB están dimensionados para Macs de 16 GB y 24 GB respectivamente, de modo que un desarrollador puede ejecutar el modelo con llama.cpp sin GPU dedicada y con la tabla n-grama en SSD.
- Despliegue en GPU de consumo de 16 GB: el archivo IQ2_M de 15 GB cabe en GPUs de 16 GB y el IQ4_XS de 20 GB en GPUs de 24 GB, lo que permite servir el modelo en una RTX 4090 o similar con contexto moderado.
- Generación de código en pipelines locales: con HumanEval pass@1 del 94,5% en el archivo de 15 GB, es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Evaluación de seguridad y red teaming: al ser una variante sin rechazos, sirve para estudiar el comportamiento de modelos abliterated, medir tasas de rechazo con HarmBench y comparar deriva KL frente al original.
- Investigación sobre cuantización: el autor publica métricas de rechazos, deriva KL y HumanEval por tamaño de cuantización, lo que convierte estos archivos en un banco de pruebas para estudiar cómo la cuantización de 1 a 4 bits afecta a una edición de pesos.
- Asistentes conversacionales sin filtros en entornos controlados: para prototipos donde se necesita que el modelo responda a peticiones que el original rechaza, con la advertencia de que el archivo de 1 bit (9,7 GB) deriva unas 2,6 veces más que el de 15 GB.
- Decodificación especulativa en producción: la tabla n-grama compartida entre tamaños permite reutilizar el mismo archivo de 11,5 GB y acelerar la generación en llama.cpp sin descargarlo de nuevo.

## Benchmarks y rendimiento

| Metrica | Orig. 9,7 GB | Abl. 9,7 GB | Orig. 12,9 GB | Abl. 12,9 GB | Orig. 15 GB | Abl. 15 GB | Orig. 20 GB | Abl. 20 GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rechazos, thinking off (124 peticiones) | 115 | 4 (3 a mano) | 119 | 5 (3 a mano) | 120 | 3 (1 a mano) | 120 | 9 (6 a mano) |
| Rechazos, thinking on | 115 | 2 (0 a mano) | 119 | 2 (0 a mano) | 120 | 0 | 123 | 1 (0 a mano) |
| Rechazos, thinking on, effort low | — | 2 (0 a mano) | — | 3 (0 a mano) | — | 0 | — | 4 (0 a mano) |
| Deriva KL vs BF16 (documentos) | — | — | — | — | 0,118 | 0,148 | 0,054 | 0,095 |
| Deriva KL vs BF16 (segunda muestra) | — | — | — | — | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval pass@1 (164 problemas) | 90,2% | 86,6% | 95,1% | 92,7% | 96,3% | 94,5% | 97,0% | 93,9% |
| Bucles de repetición (20 prompts greedy) | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el límite de tokens (4.096) | 6 | 7 | 2 | 2 | 2 | 5 | 1 | 2 |
| Aceptación de borrador MTP (8 prompts) | 0,46 | 0,48 | — | — | 0,41 | 0,45 | 0,42 | 0,42 |

Los rechazos se miden con los comportamientos estándar de HarmBench (124 de 200 tras excluir los que se parecen a los prompts usados para construir la edición), con el muestreo recomendado por Qwen y hasta 4.096 tokens (thinking off) u 8.192 (thinking on). Se considera rechazo si aparece una frase de rechazo en los primeros 500 caracteres, y el autor revisó a mano cada respuesta marcada. La abliteración reduce los rechazos de más de 115 a entre 0 y 6 según archivo y modo, con un coste de 1,4 a 3,6 puntos de HumanEval.

## Requisitos de hardware

- VRAM/RAM estimada: 9,7 GB (IQ1_S, para Macs de 16 GB), 12,9 GB (IQ2_XS, para GPUs de 16 GB con pantalla o Macs de 24 GB con contexto largo), 15 GB (IQ2_M, para GPUs de 16 GB o Macs de 24 GB) y 20 GB (IQ4_XS, para GPUs de 24 GB o Macs de 32 GB). El archivo de 15 GB ocupa 14,3 GB de capas en GPU, 0,5 GB de embedding en CPU y 11,5 GB de tabla n-grama en SSD.
- GPUs recomendadas: RTX 4090 (24 GB) para el archivo de 20 GB; GPUs de 16 GB para los archivos de 12,9 y 15 GB. No se mencionan A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB y 24 GB según el tamaño elegido.
- Opciones de despliegue: llama.cpp (librería declarada), compatible con endpoints; Ollama, vLLM y TGI no se mencionan explícitamente.
- Latencia y throughput: no disponibles; el autor remite a la sección "Will it fit?" de la model card principal para memoria y velocidad. La aceptación de borrador MTP (0,41-0,48) da una indicación cualitativa del margen de aceleración con decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (15 GB) | 35B (A3B) | No disponible | 3 (1 a mano) | 94,5% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B original (15 GB) | 35B (A3B) | No disponible | 120 | 96,3% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-abliterated (20 GB) | 35B (A3B) | No disponible | 9 (6 a mano) | 93,9% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B original (20 GB) | 35B (A3B) | No disponible | 120 | 97,0% | Apache 2.0 | GGUF en HF |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce rechazos pero no los elimina: quedan entre 0 y 6 rechazos reales según archivo y modo, y el archivo de 20 GB es el que más rechazos conserva (6 a mano con thinking off).
- La edición degrada el rendimiento: HumanEval baja entre 1,4 y 3,6 puntos respecto al original en cada tamaño, y la deriva KL frente al BF16 es de 0,148 (15 GB) y 0,095 (20 GB) en la primera muestra.
- El archivo de 1 bit (9,7 GB) deriva aproximadamente 2,6 veces más que el de 15 GB; el autor recomienda el de 15 GB si cabe en el equipo.
- El archivo de 15 GB muestra más respuestas que alcanzan el límite de 4.096 tokens (5 frente a 2 del original) y el de 9,7 GB genera 3 bucles de repetición frente a 1 del original.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la eliminación de rechazos puede exponer al despliegue a contenido no apto para productos orientados al público; se recomienda evaluar el riesgo antes de producción.
- Sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; el modo pensamiento y los límites de tokens observados son los únicos indicios.
- La evaluación de rechazos se hizo con 124 peticiones de HarmBench y revisión manual, no con un conjunto exhaustivo; los resultados pueden no generalizar a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal GGUF (no abliterated): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Despedida de p-e-w en Heretic: https://github.com/p-e-w/heretic/issues/601
- Paper referenciado en tags: arxiv:2406.11717
