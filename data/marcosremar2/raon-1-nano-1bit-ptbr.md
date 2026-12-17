# marcosremar2/raon-1-nano-1bit-ptbr

## Resumen

Raon-1-nano 1-bit PT-BR es una versión cuantizada a 1 bit y ternario del modelo base KRAFTON/Raon-1-nano, desarrollada por marcosremar2 y orientada a personajes no jugadores (NPC) en portugués de Brasil. El modelo aplica cuantización agresiva con entrenamiento consciente de cuantización (QAT) y destilación desde el modelo original en BF16, con el objetivo de reducir el uso de memoria manteniendo la calidad del diálogo en portugués.

La ficha se centra en la variante `bin-r11/`, la más reciente en 1 bit, que incorpora datos de roleplay en portugués brasileño, preguntas de memoria conversacional y DPO sobre errores de portugués. El autor declara explícitamente que se trata de un proyecto de investigación y no de un producto listo para producción.

El modelo es relevante porque demuestra que es posible cuantizar a 1 bit (y ternario) un modelo de ~3,1 B parámetros manteniendo capacidades de diálogo en un idioma distinto del inglés, con métricas de calidad reportadas por el propio autor frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantización 1-bit/ternaria, rotación Hadamard por bloques, PLE (tabla de embedding posicional/extra) y RDA (decaído de atención) |
| Parametros totales | ~3,1 B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1 bit {−1, +1} y ternario {−1, 0, +1}; escala FP16 por grupo de 128 pesos; embedding/salida y PLE también cuantizados; ~43 M parámetros en BF16 (normas, mHC, convoluciones cortas, puertas y decaído de RDA) |
| Idiomas soportados | Portugués de Brasil (pt) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado en la model card (repositorio de 7,9 GB; carpetas `bin-r11/` y `tern-r5/`) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-nano y aplica un esquema de cuantización inspirado en el formato Bonsai 2 de PrismML: rotación de entrada mediante señales aleatorias multiplicadas por Hadamard por bloques de 512 (256 en la tabla PLE), escala FP16 por grupo de 128 pesos y pesos latentes que se redondean a {−1, +1} o {−1, 0, +1}. El gradiente atraviesa el redondeo mediante estimador directo (STE). También se cuantizan el embedding ligado a la salida y la tabla PLE, que representan 1,6 B de los 3,1 B parámetros totales. Las filas de tokens con menos de 1 000 ocurrencias en los datos de entrenamiento se congelan para evitar divergencia.

El entrenamiento se realizó en tres etapas de destilación con el modelo Raon-1-nano en BF16 congelado como profesor y la copia cuantizada como alumno, usando pérdida KL sobre los logits del vocabulario (259 840 tokens). La etapa 1 (r2) usó datos generales en inglés y portugués (smoltalk, Tucano-SFT, FineWeb-2 pt, FineWeb-Edu) con 131 M tokens. La etapa 2 (r3j) introdujo un 40 % de secuencias de diálogos del juego (parle-dialogos-ptbr). La etapa 3 (r4) continuó el entrenamiento con los datos del juego. Sobre esa base, las versiones r5 a r11 añadieron el dataset pt-br-roleplay, preguntas de memoria, preguntas de identidad y rondas de DPO sobre errores de portugués. La optimización usó AdamW de 8 bits, LR con calentamiento lineal y decaimiento coseno, secuencias de 2 048 tokens y una H100 por versión.

## Capacidades

- Generación de texto y diálogo multi-turno en portugués de Brasil e inglés.
- Roleplay de personajes (NPC) con mantenimiento de personaje y respuesta al interlocutor.
- Memoria conversacional de 10 turnos (métrica reportada de 0,99 / 1,00 sin y con ficha de hechos en `bin-r11`).
- Respuesta a preguntas de identidad ("¿eres un robot?") introducidas en la versión r5b.
- Capacidad de seguir fichas de hechos del personaje.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Diálogo de NPC en videojuegos en portugués de Brasil: el modelo está entrenado específicamente con diálogos del juego (parle-dialogos-ptbr) y mantiene el personaje y la memoria de conversación, lo que lo hace adecuado para personajes con guion abierto en proyectos de bajo presupuesto de memoria.
- Sistemas de roleplay conversacional: la combinación de pt-br-roleplay y DPO sobre errores de portugués permite generar respuestas en registro coloquial brasileño con menor tasa de errores gramaticales.
- Asistentes educativos con personaje: la versión r9 incorpora un "profesor asistente", por lo que puede usarse en escenarios de tutoría con tono de personaje.
- Prototipado de chatbots en entornos con VRAM limitada: al estar cuantizado a 1 bit, el modelo reduce drásticamente el espacio de pesos frente al BF16 y puede desplegarse en GPUs de consumo.
- Investigación en cuantización extrema: el repositorio incluye código de QAT, cuantización y preparación de datos (`qat.py`, `raon_quant.py`, `prep_*.py`), útil para reproducir experimentos de 1 bit y ternario.
- Evaluación comparativa de métodos de cuantización: las métricas de KL y top-1 frente al BF16 permiten comparar variantes ternarias y de 1 bit en un caso real de idioma no inglés.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Version | Modo | Tokens de entrenamiento | KL / top-1 vs BF16 (validación general) | KL en diálogos del juego | Datos del juego |
|---|---|---|---|---|---|
| tern-r4 | Ternario {−1, 0, +1} | 22 M | 0,3911 / 75,0 % | 0,2009 | 40 % de secuencias |
| bin-r4 | 1 bit {−1, +1} | 19 M | 0,7156 / 68,1 % | 0,2643 | 40 % de secuencias |
| tern-r5 | Ternario {−1, 0, +1} | 33 M | 0,4196 / 74,1 % | 0,2125 | 60 % de secuencias |
| bin-r5 | 1 bit {−1, +1} | 21 M | 0,7216 / 67,9 % | 0,2663 | 60 % de secuencias |
| bin-r9 | 1 bit {−1, +1} | 13 M | 0,7306 / 67,5 % | 0,2715 | 60 % de secuencias |
| bin-r10 | 1 bit {−1, +1} | 13 M | 0,7379 / 67,2 % | 0,2716 | 60 % de secuencias |
| bin-r11 | 1 bit {−1, +1} | 13 M | 0,7411 / 67,2 % | 0,2689 | 60 % de secuencias |

Métricas adicionales reportadas para `bin-r11`: 82,1 % de intervenciones sin error confirmado de portugués (frente a 79,8 % en `bin-r10` y 72,7 % en `bin-r9`), 93,4 % en npc-p2 (por encima del propio profesor BF16 con 91,4 %), flujo 74,0 frente a 70,3, juez de lengua en npc-p2 del 96,8 % (texto humano del dataset en 98,3 %) y nota del NPC de 4,16. Para `tern-r5`: nota 4,14 en npc-p2 frente a 4,09 del Raon BF16, 89,5 % de intervenciones sin error de portugués frente a 86,9 % y memoria de 0,92.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,9 GB, pero el peso efectivo en 1 bit de un modelo de ~3,1 B parámetros con escalas FP16 por grupo de 128 y ~43 M parámetros en BF16 se sitúa en el orden de 1-2 GB, más overhead de activaciones y KV cache (no disponible cifra exacta).
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se realizó en una H100 por versión.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido tras cuantización, aunque no se documentan pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio incluye scripts propios de cuantización e inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano 1-bit PT-BR (`bin-r11`) | ~3,1 B (1 bit) | No disponible | Apache-2.0 | Hugging Face (marcosremar2) | Especializado en NPC en pt-BR |
| KRAFTON/Raon-1-nano (BF16) | No disponible | No disponible | No disponible | Hugging Face (KRAFTON) | Modelo base y profesor de destilación |
| Raon-1-nano 1-bit ternario (`tern-r5`) | ~3,1 B (ternario) | No disponible | Apache-2.0 | Hugging Face (marcosremar2) | Mejor KL general que 1 bit, ligeramente peor nota NPC |

No se dispone de datos de otros modelos comparables de cuantización extrema en portugués de Brasil en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es un proyecto de investigación y no un producto; no recomienda su uso fuera de experimentación.
- La mejora de `bin-r11` sobre `bin-r10` está dentro del ruido según el propio autor; solo la mejora sobre `bin-r9` es clara.
- La cuantización a 1 bit degrada la fidelidad frente al BF16: KL general de 0,7411 y top-1 de 67,2 % en `bin-r11`, con pérdida apreciable respecto al ternario.
- Las filas de tokens poco frecuentes (219 000 de 259 840 en r4, incluyendo coreano y otros) quedan congeladas, por lo que el modelo no está entrenado para esos idiomas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-nano tiene condiciones no detalladas en esta ficha.
- No se documentan formatos estándar de despliegue (GGUF, safetensors), lo que puede complicar la integración en pipelines existentes.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones largas más allá de los 10 turnos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/raon-1-nano-1bit-ptbr
- Repositorio de origen (versión previa): https://huggingface.co/marcosremar2/raon-1-nano-1bit-ternario
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Dataset pt-br-roleplay: https://huggingface.co/datasets/marcosremar2/pt-br-roleplay
- Dataset parle-dialogos-ptbr: https://huggingface.co/datasets/marcosremar2/parle-dialogos-ptbr
