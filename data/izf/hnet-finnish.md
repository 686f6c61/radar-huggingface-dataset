# izf/hnet-finnish

## Resumen

H-Net finlandés es una familia de dos checkpoints de investigación (195M y 501M parámetros) que implementan la arquitectura H-Net, un modelo causal a nivel de byte sin tokenizador, desarrollado por el usuario izf como entrenamiento independiente sobre el trabajo original de Hwang, Wang y Gu (arXiv:2507.07955). El modelo lee bytes UTF-8 en crudo y aprende por sí mismo los límites de segmentación mediante un mecanismo de chunking dinámico jerárquico, eliminando la dependencia de un vocabulario BPE o SentencePiece.

El problema que aborda es doble: por un lado, explora si el modelado a nivel de byte puede competir en eficiencia con los tokenizadores subword en un idioma morfológicamente aglutinante como el finlandés; por otro, expone la segmentación aprendida como una señal interpretable (máscaras de frontera y probabilidades de router) que permite analizar qué estructuras lingüísticas descubre el modelo. Ambos checkpoints se entrenaron desde cero en una única GPU de consumo AMD RX 7900 XT, lo que los convierte en una referencia útil para investigación de bajo presupuesto y para el ecosistema ROCm.

Los resultados son llamativos: el modelo de 195M alcanza 1,2540 bits/byte en texto finlandés reservado, frente a los 2,074 bits/byte del checkpoint Cartesia `hnet_1stage_L` de 1,3B entrenado en inglés, chino y código. Escalar 2,5 veces el tamaño con 2,2 veces más datos solo mejora 0,0009 bits/byte, y además empeora la alineación morfológica de la segmentación. Son checkpoints de investigación, sin ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (híbrida SSM + atención con chunking dinámico a nivel de byte) |
| Parámetros totales | 195,1M (variante pequeña) / 501,1M (variante grande) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 8192 bytes) |
| Tipos de cuantización | GGUF Q4_0 en el fork de llama.cpp (con pesos de convolución forzados a f32); otras no documentadas |
| Idiomas soportados | finlandés (entrenamiento); el nivel de byte permite en principio cualquier UTF-8, sin evaluación |
| Licencia | MIT (pesos); datos de entrenamiento con sus propias licencias (CC BY-SA, ODC-By) |
| Formato de pesos | safetensors en bf16 (state_dict de `HNetForCausalLM`); GGUF vía script de conversión del fork |

## Arquitectura y entrenamiento

H-Net combina capas de espacio de estados (SSM) con atención en una disposición jerárquica por etapas. La variante de 195M usa el layout `m4/T12/m4` con `d_model` de 768 a 1024; la de 501M usa `m4/T20/m4` con `d_model` de 1024 a 1280. El modelo no tiene tokenizador: procesa bytes UTF-8 directamente y aprende fronteras de chunk mediante un predictor de fronteras (`bpred_output`) que devuelve, por cada etapa de la jerarquía, una `boundary_mask` y las probabilidades del router. La salida es predicción del siguiente byte.

Los datos de entrenamiento son finlandeses: la variante de 195M se entrenó sobre 690 MB de Wikipedia finlandesa (84.000 pasos × 8192 bytes); la de 501M sobre 1,53 GB combinando 1 GB de FineWeb-2 finlandés y 0,5 GB de Wikipedia (183.000 pasos × 8192 bytes). No se menciona RLHF, DPO ni ajuste por instrucciones. La innovación destacable es la segmentación dinámica aprendida: la longitud media de chunk es de 3,55 bytes en el modelo pequeño y 3,97 en el grande, con un 56,8% y un 73,0% de fronteras dentro de una raíz (stem) respectivamente. El hallazgo del autor es que, a esta escala, el modelado a nivel de byte funciona en finlandés, pero la historia morfológica no: el modelo grande coloca más fronteras dentro de raíces y sus cuotas de fronteras en inicio y fin de palabra quedan por debajo de lo que produciría un corte aleatorio.

## Capacidades

- Predicción del siguiente byte sobre texto UTF-8 en crudo, sin tokenizador.
- Segmentación interpretable: expone máscaras de frontera y probabilidades de router por etapa jerárquica.
- Generación de texto byte a byte mediante el fork `bqv/llama-hnet` (ejemplo de la model card: "Suomen kieli on " → "Suomen kieli on kieli, joka").
- Herramienta de segmentación CLI (`hnet-segment`) que muestra los límites aprendidos.
- Capacidad multilingüe teórica por el nivel de byte, aunque solo hay evidencia de entrenamiento y evaluación en finlandés.
- No dispone de tool calling, function calling, soporte de agentes, modo thinking, visión ni audio.
- No tiene ajuste por instrucciones ni diálogo: no es un modelo de chat.

## Casos de uso

- Investigación sobre tokenización libre: analizar si el chunking dinámico aprende unidades morfológicas en lenguas aglutinantes, usando la `boundary_mask` como objeto de estudio en lugar de un vocabulario fijo.
- Experimentos de eficiencia en lenguas de bajos recursos: servir como línea base de bits/byte para finlandés y comparar con modelos subword del mismo presupuesto de parámetros.
- Prototipado de segmentadores morfológicos: el CLI `hnet-segment` produce segmentaciones como `|S|uom|en| kieli| o|n| va|i|ke|a|.`, útiles como señal auxiliar en pipelines de NLP finlandés.
- Validación de despliegues ROCm: los checkpoints se entrenaron en una RX 7900 XT y el fork compila con CUDA; sirven para probar cadenas de conversión a GGUF y cuantización en hardware AMD.
- Estudio de escalado a pequeña escala: comparar las curvas de 195M y 501M (0,0009 bits/byte de mejora con 2,5× parámetros) para calibrar expectativas en presupuestos de cómputo reducidos.
- Docencia y reproducción: el código de carga en PyTorch y el fork de llama.cpp permiten reproducir la inferencia byte a byte en CPU en unos 2 segundos para 12 bytes, un coste asumible para demostraciones.

## Benchmarks y rendimiento

| Métrica | 195M | 501M | Referencia `hnet_1stage_L` (1,3B) |
|---|---|---|---|
| Parámetros | 195,1M | 501,1M | 1,3B |
| Datos de entrenamiento | 690 MB Wikipedia | 1,53 GB (FineWeb-2 + Wikipedia) | inglés/chino/código |
| Bits/byte en finlandés reservado | 1,2540 | 1,2531 | 2,074 |
| Longitud media de chunk | 3,55 bytes | 3,97 bytes | no disponible |
| Fronteras dentro de raíz | 56,8% | 73,0% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 0,4 GB (195M) y 1,0 GB (501M); el repo completo pesa 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; el entrenamiento se realizó en una AMD RX 7900 XT.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RX 7600 y superiores).
- Despliegue: PyTorch con el paquete `hnet` del repositorio `bqv/hnets`; fork experimental `bqv/llama-hnet` con backend CPU de referencia y soporte CUDA; conversión a GGUF con `convert_hnet_to_gguf.py`.
- Cuantización GGUF Q4_0: de 956 MB a 270 MB manteniendo las convoluciones en f32.
- Latencia: en CPU, unos 2 segundos para generar 12 bytes de finlandés con el modelo de 501M cuantizado; en una GPU pequeña con CUDA, varias veces más rápido por byte según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits/byte (finlandés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H-Net finlandés 195M | 195,1M | 8192 bytes de entrenamiento | 1,2540 | MIT | Hugging Face |
| H-Net finlandés 501M | 501,1M | 8192 bytes de entrenamiento | 1,2531 | MIT | Hugging Face |
| `hnet_1stage_L` (Cartesia) | 1,3B | no disponible | 2,074 | no disponible | checkpoint de referencia |
| Modelos subword finlandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con modelos subword finlandeses no está documentada en la información disponible; el único punto de referencia publicado es el checkpoint Cartesia de 1,3B.

## Limitaciones y advertencias

- Checkpoint de investigación: sin ajuste por instrucciones, sin diálogo y sin alineamiento de seguridad; no debe usarse como asistente.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, dado que solo predice el siguiente byte sin post-entrenamiento.
- Evaluación limitada al finlandés; no hay evidencia de calidad en otros idiomas pese a la naturaleza byte-level.
- El modelo de 501M muestra peor alineación morfológica que el de 195M (73% de fronteras dentro de raíz), lo que contradice la intuición de que más escala mejora la segmentación.
- El fork de llama.cpp no está en upstream; puede tener carencias y cambios incompatibles. La cuantización requiere mantener las convoluciones en f32.
- Licencia MIT en los pesos, pero los datos de entrenamiento conservan CC BY-SA y ODC-By, y las salidas pueden reflejar esas condiciones.
- Sin datos publicados sobre sesgos, toxicidad o robustez; uso comercial posible por licencia pero no recomendado sin evaluación propia.
- Contexto efectivo no documentado más allá de las secuencias de 8192 bytes usadas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/izf/hnet-finnish
- Repositorio del entrenador y herramientas: https://github.com/bqv/hnets
- Fork de llama.cpp con arquitectura `hnet`: https://github.com/bqv/llama-hnet
- Paper de H-Net: https://arxiv.org/abs/2507.07955
