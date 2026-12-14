# hamfreebird/RadioMorph-1

## Resumen

RadioMorph-1 es un modelo multimodal especializado en clasificación de modos de transmisión de radiofrecuencia en banda HF (alta frecuencia, 3-30 MHz) a partir de grabaciones IQ en crudo. Lo desarrolla el usuario independiente hamfreebird y se construye sobre el modelo base Qwen/Qwen3.5-0.8B (0,8 mil millones de parámetros, licencia Apache-2.0). El sistema combina un codificador convolucional de señales IQ de 27,5 millones de parámetros con un adaptador LoRA sobre el backbone de texto de Qwen3.5, de modo que el modelo recibe 2048 muestras complejas y las proyecta como 64 tokens de embedding que se insertan delante de las embeddings de texto.

El problema que resuelve es la identificación automática del modo de transmisión (18 clases, entre ellas USB, LSB, CW, RTTY, NAVTEX, Olivia y variantes FSK) en señales de radioaficionado, con ruido y desvanecimiento. El modelo se entrena sobre el dataset Panoradio HF (172.800 recortes, SNR de +25 a −10 dB, frecuencia de muestreo de 6 kHz) y alcanza un 74,7% de acierto en el conjunto de validación con el corpus completo, frente a un 5,6% de línea base aleatoria y un 33,8% de una línea base clásica basada en log-PSD y regresión logística.

Es relevante ahora porque demuestra un patrón poco habitual: inyectar señales físicas (IQ) como tokens en un LLM pequeño mediante `inputs_embeds`, sin tocar el vocabulario ni las embeddings atadas, y con un coste de entrenamiento de 5,7 horas en una única GPU de consumo (Intel Arc A750). El repositorio incluye también una build GGUF del backbone de texto, pero el autor advierte explícitamente de que esa build no puede clasificar señales: solo reproduce el formato de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional 1D (5 etapas, stride 2, 2048 → 64 posiciones) + 2 capas transformer pre-norm + proyección lineal a 1024; backbone LLM Qwen3.5-0.8B con LoRA r=16 |
| Parametros totales | No disponible (el codificador IQ tiene 27,5 M; el backbone es Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo (solo backbone de texto); el pipeline real usa bfloat16 en PyTorch |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `iq_encoder.pt` (PyTorch), `adapter/` (PEFT/LoRA), `gguf/radiomorph-1-q4_k_m.gguf` (solo texto) |

## Arquitectura y entrenamiento

La arquitectura tiene dos componentes acoplados. El codificador IQ es una pila de 5 convoluciones 1D con stride 2 que reduce 2048 muestras complejas a 64 posiciones, seguidas de una proyección lineal al tamaño oculto del LLM (1024) y dos capas transformer con pre-norm. La entrada es un tensor `(2, 2048)` float32 con partes real e imaginaria, normalizado a potencia media unitaria. Los 64 tokens resultantes se insertan delante de las embeddings de texto mediante `inputs_embeds`, sin modificar el vocabulario ni las embeddings atadas del modelo base.

El entrenamiento se hizo en dos etapas. La etapa 1 entrena el codificador con una cabeza lineal de 18 vías (pooling por atención), 4.000 pasos, AdamW con lr 3e-4, batch 64, pesos bf16 con maestro fp32, alcanzando un 69,5% de acierto en held-out (25.920 recortes). La etapa 2 congela el codificador y aplica LoRA r=16 sobre todas las proyecciones de atención y MLP del backbone, con la pérdida ponderada 5× en el primer token de respuesta para evitar fuga de prefijo. Con el corpus completo (172.800 recortes, 12.240 pasos, una época) se obtiene un 74,7% de acierto. El autor documenta que afinar el codificador durante el SFT degrada el rendimiento del 40,6% al 23,4% en datos pequeños, de ahí la congelación. El coste total fue de 5,7 horas en una Arc A750, 6,0 recortes/s y 2,36 GiB de pico de memoria.

## Capacidades

- Clasificación de modos de transmisión HF a partir de IQ crudo: 18 clases cubiertas, incluidas USB, LSB, CW, RTTY, NAVTEX y familias Olivia.
- Generación de texto condicionada a señal: el modelo emite el nombre del modo como respuesta generativa, no solo como logits de clasificación.
- Funcionamiento con SNR moderada: acierto del 83% a +25 dB, 91% a +10 dB y 67% a 0 dB.
- Integración con el ecosistema Hugging Face: `transformers`, PEFT y un pipeline de inferencia propio en `code/`.
- Soporte de cuantización GGUF para el backbone de texto (demostrador de formato, no clasificador).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking; es un modelo de tarea única.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Monitorización automática de banda HF: el modelo puede clasificar recortes IQ de 2048 muestras (fs = 6 kHz) en tiempo casi real para etiquetar la actividad de una banda de radioaficionado y generar un registro de modos presentes.
- Asistencia a radioaficionados en la identificación de señales: integrado en una herramienta SDR, el operador captura un fragmento y el modelo devuelve el nombre del modo, útil para distinguir USB de LSB o variantes FSK cuando el oído no basta.
- Etiquetado semi-automático de corpus SDR: con un 74,7% de acierto en distribución, sirve como pre-etiquetador para reducir el trabajo manual antes de una revisión humana en conjuntos de señales HF.
- Investigación en clasificación de señales: el patrón de inyección de IQ como tokens en un LLM pequeño es reutilizable para otras tareas de radio cognitiva (detección de interferencias, identificación de balizas).
- Docencia y demostraciones de radio cognitiva: el pipeline PyTorch completo, con codificador y adaptador separados, permite explicar cómo se acopla una modalidad física a un LLM sin reentrenar el vocabulario.
- Filtrado previo en estaciones de escucha: combinado con un detector de señal y un umbral de confianza de 0,85, puede descartar capturas sin comunicación y clasificar las que sí la tienen, reduciendo falsos positivos en flujos de monitorización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acierto held-out, etapa 1 (encoder + cabeza lineal) | 69,5% (25.920 recortes) |
| Linea base aleatoria | 5,6% |
| Linea base log-PSD 64 bins + regresion logistica | 33,8% |
| Acierto etapa 2, 6.000 recortes, 700 pasos | 64,3% (n=300) |
| Acierto etapa 2, corpus completo, 1 epoca | 74,7% (n=300) |

Acierto por SNR del modelo de corpus completo:

| SNR | +25 | +20 | +15 | +10 | +5 | 0 | −5 | −10 |
|---|---|---|---|---|---|---|---|---|
| Acierto | 83% | 83% | 79% | 91% | 88% | 67% | 65% | 38% |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 2,36 GiB de pico durante el entrenamiento en bf16 con batch 12; la inferencia en bf16 con batch 1 debería quedar por debajo de esa cifra, aunque no se publica un dato específico de inferencia.
- GPU recomendadas: cualquier GPU con soporte bf16 y al menos 4 GB de VRAM; el autor entrenó en una Intel Arc A750 (8 GB) y el código soporta CUDA, XPU y CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060, RTX 4060, Arc A750); en CPU es viable pero más lento.
- Opciones de despliegue: PyTorch con `transformers` + PEFT para el pipeline real; Ollama/llama.cpp solo para la build GGUF del backbone de texto, que no clasifica señales.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se midieron 6,0 recortes/s con batch 12 en Arc A750.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadioMorph-1 | Codificador 27,5 M + Qwen3.5-0.8B | No disponible | Clasificacion de modos HF desde IQ | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible | LLM de texto general | Apache-2.0 | Hugging Face |
| Clasificador log-PSD + regresion logistica | No aplica | No aplica | Clasificacion de modos HF | No aplica | Referencia del propio autor |

No se dispone de otros modelos comparables de clasificación de modos HF basados en LLM en la información proporcionada. La comparación con el modelo base y con la línea base clásica es la única documentada por el autor.

## Limitaciones y advertencias

- La build GGUF no acepta IQ: solo reproduce el formato de respuesta y produce nombres malformados (por ejemplo, `aminoex11111`) si se le da solo texto. No debe usarse como clasificador.
- El acierto cae bruscamente por debajo de 0 dB de SNR: 36% a −10 dB según el autor (38% en la tabla por SNR).
- Solo cubre modos de banda HF; las formas de onda VHF/UHF quedan fuera de distribución.
- El codificador se entrenó con datos de canal sintético (AWGN y desvanecimiento Watterson); las grabaciones reales por radio pueden sufrir desplazamiento de dominio.
- Cinco clases comparten firmas FSK similares (familias rtty/navtex/olivia) y dominan la matriz de confusión.
- No existe clase "desconocido": toda entrada se mapea a uno de los 18 modos. En capturas sin comunicación (barridos OTH R, portadoras EMI, ruido) el modelo responde igualmente con confianza de 0,49-0,71 frente a una mediana de 0,995 en distribución; se recomienda una puerta con detector de señal y/o umbral de confianza de 0,85.
- El desplazamiento de dominio es real: regrabaciones acústicas de CW y audio AM reconstruido se clasificaron mal; los datos de entrenamiento no contienen imperfecciones de receptor (DC, imagen, AGC, espurias). Se recomienda afinar con unos minutos de IQ real antes de usar en campo.
- Convención de conjugación: el dataset Panoradio almacena IQ con signo opuesto a la mayoría de SDR; sin conjugar la entrada, el modelo intercambia USB y LSB con confianza de 0,93-0,99. La función `prepare_iq()` lo gestiona.
- Licencia Apache-2.0 heredada de Qwen3.5-0.8B; no se imponen términos más estrictos según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamfreebird/RadioMorph-1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Panoradio HF: https://panoradio-sdr.de/radio-signal-classification-dataset/
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1906.04459
