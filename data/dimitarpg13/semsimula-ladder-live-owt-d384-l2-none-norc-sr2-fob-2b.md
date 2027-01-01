# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b

## Resumen
FO-b-2B es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: elimina por completo el bloque de atención y se formula como un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y un espacio de Fock. En concreto, esta variante entrena SR2-2B (dos capas) como un flujo de gradiente de primer orden real sobre 2,13 mil millones de tokens de OpenWebText.

El objetivo del experimento es aislar el efecto del orden dinámico: comparar una dinámica de primer orden frente a su gemela de segundo orden manteniendo idénticos datos, lotes, ventanas de evaluación, calendario de tasa de aprendizaje y semilla, de modo que la comparación sea emparejada por paso. La relevancia radica en que documenta que, con cuatro veces más tokens, la brecha entre ambas formulaciones se reduce aproximadamente a la mitad, hasta 0,025 nats (un 2,6 % en perplejidad).

El modelo está orientado exclusivamente a generación de texto en inglés y su interés es fundamentalmente científico: es un eslabón de un estudio pre-registrado en escalera (ladder study) sobre alternativas sin atención a los transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo en espacio de Fock con potencial gaussiano anisotrópico (PARFLM), dos capas, sin bloque de atención |
| Parametros totales | 76.572.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch, pesos .pt en repositorio de 3,1 GB) |

## Arquitectura y entrenamiento
El modelo sustituye el mecanismo de atención por una dinámica física. Se trata de un modelo conservativo con un potencial escalar Vθ y fuerza de pares, formulado sobre espacio de Fock con un potencial gaussiano anisotrópico. Incorpora geometría riemanniana, métrica de Jacobi y geodésicas riemannianas, con integración mediante cfc y BAOAB. En esta variante de primer orden, en cada paso de capa los modos rígidos de Vθ se relajan de forma exacta, el resto de fuerzas aplica el paso de gradiente h ← h + (Δt²/2m) f(h) y no existe variable de velocidad; el amortiguamiento γ queda sin uso y el paso de primer orden no añade ningún parámetro respecto a SR2-2B.

El entrenamiento cubre exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), con ventanas aleatorias muestreadas del conjunto de OpenWebText de 2,0 mil millones de tokens usado por la escalera. La comparación con SR2-2B es emparejada por paso: mismo corpus, mismos lotes, mismas ventanas de evaluación, mismo calendario de tasa de aprendizaje y misma semilla. Los pronósticos de las pruebas TL6, TL5, TL3 y TL4 se pre-registraron el 22 de octubre de 2026, antes de ejecutar ningún entrenamiento de 2 mil millones de tokens, y los pronósticos FD1 y FD2 se propusieron y confirmaron el 25 de diciembre de 2026 antes del lanzamiento.

## Capacidades
- Generación de texto autogresiva en inglés mediante el pipeline `text-generation`.
- Modelado de lenguaje y estimación de perplejidad sobre OpenWebText.
- Capacidad de cómputo de gradientes vivos (live gradients) para experimentación en mecanismos de ablación.
- Funciona como pieza de una escalera de ablación controlada para comparar dinámicas de primer y segundo orden.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- Sin modo de pensamiento, visión ni audio documentados.

## Casos de uso
- Investigación en alternativas a la atención: el modelo permite estudiar cómo se comporta un lenguaje modelado con dinámica lagrangiana de primer orden sin bloque de atención, sirviendo de punto de control reproducible para quien explore arquitecturas no transformer.
- Ablación emparejada de dinámica: al compartir semilla, datos y calendario de tasa de aprendizaje con SR2-2B, permite atribuir diferencias de perplejidad únicamente al orden de la dinámica (aproximadamente 0,025 nats en 2,13 mil millones de tokens).
- Reproducción de estudios pre-registrados: útil para equipos que quieran verificar pronósticos registrados antes del entrenamiento y medir la fiabilidad de la predicción experimental en este dominio.
- Línea base de física informada en PNL: proporciona una referencia cuantitativa (perplejidad de validación de 49,84 a bloque 512) para comparar con otras formulaciones conservativas y con modelos GPT-2 emparejados.
- Análisis de escalado con presupuesto fijo de tokens: el par con la versión de 0,53 mil millones de tokens (FO-b-OWT, 61,16) permite estudiar cómo evoluciona la brecha de rendimiento con el número de tokens.
- Docencia y divulgación técnica: su formulación en mecánica lagrangiana, métrica de Jacobi y espacio de Fock lo convierte en material concreto para explicar modelos de lenguaje basados en energía y métodos de integración BAOAB.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (perplejidad de validación en OpenWebText, bloque de 512, valor asentado como media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Capas | Tokens | Perplejidad asentada | Diferencia frente a FO-b-2B | Orden |
|---|---:|---:|---:|---:|---|
| FO-b-2B (este modelo) | 2 | 2,13B | 49,84 | — | Primer orden |
| SR2-2B (misma configuración, segundo orden) | 2 | 2,13B | 48,59 | +2,6 % | Segundo orden |
| FO-b-OWT (este modelo a 0,53B) | 2 | 0,53B | 61,16 | −18,5 % | Primer orden |
| SR2 a 0,53B | 2 | 0,53B | 58,32 | −14,5 % | Segundo orden |
| PMX-K16-2B (16 pozos de modo de Poisson) | 2 | 2,13B | 43,34 | +15,0 % | Segundo orden |
| GPT-2 emparejado a 2B | 8 | 2,13B | 42,69 | +16,7 % | Transformer |

Detalles declarados: las tres últimas evaluaciones de este modelo son 49,60, 50,40 y 49,52 (media 49,84); el mejor resultado fue 48,87 en el paso 126,500 y el valor final 49,52. La brecha frente a SR2-2B equivale a ln(49,84 / 48,59) = 0,0255 nats; en el presupuesto de 0,53B esa brecha era de 0,0475 nats. Ningún resultado está verificado de forma independiente (`verified: false`).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; con 76,57 millones de parámetros en precisión completa (4 bytes) los pesos ocupan unos 306 MB, y el repositorio pesa 3,1 GB, lo que incluye material adicional.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar que cualquier GPU con al menos 1-2 GB de memoria libre sea suficiente, pero el autor no publica requisitos concretos.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU de consumo actual (por ejemplo RTX 3060, RTX 4090), al ser un modelo de 76 millones de parámetros; no obstante, no se confirma en la información proporcionada.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen conversiones a GGUF publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| FO-b-2B (este) | 76,57M | 2 | no disponible | 49,84 | CC BY 4.0 | Hugging Face |
| SR2-2B | 76,57M | 2 | no disponible | 48,59 | no disponible | Hugging Face |
| FO-b-OWT | no disponible | 2 | no disponible | 61,16 (0,53B tokens) | no disponible | Hugging Face |
| PMX-K16-2B | no disponible | no disponible | no disponible | 43,34 | no disponible | Hugging Face |
| GPT-2 emparejado 2B | 33,7M | 8 | no disponible | 42,69 | no disponible | Hugging Face |

El autor advierte que GPT-2 tiene 33,7 millones de parámetros y ocho capas, y que las ratios son solo orientativas, no una afirmación de eficiencia comparable.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el modelo se entrena únicamente con OpenWebText, por lo que hereda los sesgos de ese corpus.
- Riesgo de alucinación: elevado en usos generativos reales, dado el tamaño reducido y el enfoque experimental; no dispone de ajuste por instrucciones ni RLHF documentados.
- Limitaciones de idioma: entrenado y evaluado solo en inglés.
- Limitaciones de contexto: no se documenta longitud máxima de contexto; las métricas se obtienen con bloques de 512 tokens.
- Licencia: CC BY 4.0, que permite uso comercial con atribución, aunque el carácter experimental del modelo desaconseja su uso en producción.
- Es un modelo de investigación no transformer sin mecanismo de atención; no se documentan integraciones de despliegue, cuantización ni herramientas de agentes.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- En la comparación con la variante PMX-K16-2B el autor indica que la causa de la brecha observada en un episodio concreto del calendario de tasa de aprendizaje no está establecida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b
- SR2-2B (versión de segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- FO-b-OWT (mismo modelo con 0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SR2 a 0,53B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- PMX-K16-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- FO-b-PMX-K16-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección de modelos de 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Notas del estudio de escalera (pronósticos pre-registrados): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Notas FO-b a 2B: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FO_b_at_2B_Two_Layers.md
