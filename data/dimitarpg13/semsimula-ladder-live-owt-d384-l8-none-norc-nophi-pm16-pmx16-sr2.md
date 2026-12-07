# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2 es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia "semsimula". No es un transformer: se trata de un modelo de lenguaje conservativo, sin atención, construido sobre mecánica lagrangiana con un potencial escalar y un integrador exacto de flujo amortiguado (BAOAB) para los modos rígidos. Esta variante concreta es la tercera generación de la escalera de ablaciones ("ladder study") del autor y combina ocho capas con dieciséis "pozos" de modo Poisson integrados de forma exacta en el flujo.

El modelo resuelve una pregunta de investigación muy acotada: cuantificar, con presupuesto de tokens emparejado y comparación paso a paso, cuánto aportan los pozos de modo (16) y la profundidad (8 capas) sobre el núcleo conservativo base (SR2-NP). Con 76,6 millones de parámetros y 532,48 millones de tokens de entrenamiento sobre OpenWebText, alcanza una perplejidad de validación de 48,55, un 1,46 % mejor que el mismo modelo sin pozos.

Es relevante ahora porque documenta un resultado negativo interesante: los pozos aportan una ventaja inicial grande (5,5 % en el paso 1.500) que se diluye con la profundidad (7,3 % a dos capas frente a 1,46 % a ocho). Además, el autor compara contra GPT-2 emparejado en parámetros, que obtiene 44,07, dejando claro que esta familia aún no supera a un transformer convencional de igual tamaño. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin atención), mecánica lagrangiana con potencial escalar, integrador BAOAB de flujo amortiguado, 8 capas |
| Parámetros totales | 76.600.361 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se indica safetensors ni GGUF |
| Dataset de entrenamiento | Skylion007/openwebtext |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo abandona la arquitectura transformer y la atención por completo. Se enmarca en la línea "semsimula" del autor: un modelo de lenguaje conservativo donde la dinámica se define mediante un potencial escalar y se integra con un esquema de segundo orden (BAOAB) sobre flujo amortiguado de modos rígidos. Incorpora registros de modo Poisson ("poisson-mode registers"), un potencial gaussiano anisotrópico y geometría riemanniana (geodésicas de Riemann, métrica de Jacobi) como componentes del diseño. Esta variante añade dieciséis pozos de modo compartidos entre capas, con una profundidad por modo y capa, y una anchura y semivida por modo.

El entrenamiento usa OpenWebText con un presupuesto fijo de 532.480.000 tokens, idéntico al resto de la escalera: mismo corpus, tokenizer, lotes y batches de validación que los modelos comparados, de modo que las diferencias se atribuyen al cambio de mecanismo y no al presupuesto. La comparación es emparejada por paso, compartiendo los lotes de evaluación. El autor reporta salud del entrenamiento: ningún paso omitido, ningún disparo de watchdog ni de picos, y la norma de gradiente global superó 1,0 en 4 de 662 pasos registrados (máximo 1,81 en el paso 18.800, recuperado de inmediato). Hubo dos reanudaciones desde checkpoints con estado del optimizador y muestreador de lotes restaurado.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline text-generation).
- Modelado de lenguaje a nivel de token con perplejidad medible sobre OpenWebText.
- Investigación de mecanismos: sirve como punto de comparación controlado para estudiar el efecto de pozos de modo y profundidad.
- Reproducibilidad experimental: comparte lotes de evaluación y presupuesto de tokens con el resto de la escalera.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- No se documenta modo de razonamiento ("thinking mode") ni etiquetas think.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo permite estudiar si una dinámica conservativa sin atención puede modelar lenguaje, comparando su perplejidad contra un GPT-2 emparejado en parámetros (44,07 frente a 48,55).
- Ablación de mecanismos controlada: al compartir corpus, tokenizer, lotes y presupuesto de tokens con SR2-NP-L8 y PMX-K16-NP, se puede aislar el efecto de los pozos de modo (1,46 % a ocho capas, 7,35 % a dos) en un experimento emparejado por paso.
- Reproducción de experimentos de física estadística aplicada al aprendizaje: el integrador BAOAB, el potencial gaussiano anisotrópico y la métrica de Jacobi permiten reproducir y extender el estudio de la escalera.
- Docencia y divulgación: como ejemplo didáctico de modelo de lenguaje no basado en atención, útil para explicar energía, potenciales y dinámica de segundo orden en lugar de self-attention.
- Estudio de eficiencia de datos: el registro de perplejidad por paso (warm-up, fase estable, decaimiento) permite analizar cómo aprende un mecanismo físico a lo largo del entrenamiento.
- Base para experimentos de seguimiento: al ser un artefacto pequeño (76,6 M de parámetros, 1,2 GB de repositorio), es viable reentrenarlo o afinarlo en un solo equipo para probar variantes del potencial o del número de pozos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`). Perplejidad de validación sobre OpenWebText, bloque de 512 tokens, media de las tres últimas evaluaciones de 500 pasos.

| Modelo | Capas | Pozos | Parámetros | PPL asentada |
|---|---:|---:|---:|---:|
| Este modelo (L8-PMX-K16-NP) | 8 | 16 | 76.600.361 | 48,55 |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 |
| GPT-2 FF14 emparejado | 8 | — | 76.614.144 | 44,07 |
| GPT-2 W2 emparejado (mismo schedule y LR) | 8 | — | 33.691.776 | 48,37 |
| GPT-2 emparejado, schedule propio a 6e-4 | 8 | — | 33.691.776 | 49,81 |

Evolución frente a SR2-NP-L8 por paso (mismos lotes de evaluación):

| Paso | Fase | SR2-NP-L8 | Este modelo | Diferencia (nats) |
|---|---:|---:|---:|---:|
| 500 | warm-up | 501,33 | 494,87 | −0,013 |
| 1.500 | warm-up | 193,10 | 182,47 | −0,057 |
| 3.500 | estable | 112,99 | 112,16 | −0,007 |
| 10.000 | estable | 70,30 | 70,33 | +0,000 |
| 20.000 | estable | 58,76 | 57,57 | −0,021 |
| 30.000 | decaimiento | 49,34 | 48,52 | −0,017 |
| Asentada (31.500–32.500) | — | 49,27 | 48,55 | −0,015 |

Mejor PPL puntual: 46,75 en el paso 31.000 (SR2-NP-L8 baja a 47,43 en el mismo paso sobre los mismos lotes, por lo que la diferencia se atribuye al lote y no a una discontinuidad del modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,6 M de parámetros, en fp32 ocupa aproximadamente 0,31 GB de pesos; en fp16/bf16 unos 0,15 GB. El repositorio pesa 1,2 GB, lo que sugiere que incluye checkpoints u optimizador además de los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también CPU. No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: sí, en cualquier tarjeta con 4 GB o más de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch no transformer y sin soporte declarado en vLLM, llama.cpp, Ollama ni TGI, el despliegue requiere el código propio del autor. No se documenta integración con frameworks estándar de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Paradigma | Parámetros | Contexto | PPL OpenWebText | Licencia |
|---|---|---:|---|---:|---|
| Este modelo (L8-PMX-K16-NP) | Conservativo, sin atención | 76,6 M | no disponible | 48,55 | CC-BY-4.0 |
| SR2-NP-L8 (mismo autor) | Conservativo, sin atención | 76,6 M | no disponible | 49,27 | CC-BY-4.0 |
| GPT-2 FF14 emparejado | Transformer | 76,6 M | no disponible | 44,07 | no disponible |
| GPT-2 W2 emparejado | Transformer | 33,7 M | no disponible | 48,37 | no disponible |

La comparativa interna de la escalera es la más informativa: los pozos de modo mejoran un 1,46 % a ocho capas y un 7,35 % a dos capas; la profundidad mejora un 15,8 % sin pozos y un 10,4 % con ellos. Frente a un transformer emparejado en parámetros, el modelo conservativo queda un 10,17 % por detrás en perplejidad.

## Limitaciones y advertencias

- No supera a un transformer emparejado en parámetros: 48,55 frente a 44,07 de PPL, un 10,17 % peor. No es una alternativa práctica a GPT-2 a igualdad de tamaño.
- Solo inglés; no hay soporte multilingüe documentado.
- Entrenado con bloques de 512 tokens; no se documenta una ventana de contexto mayor ni su comportamiento más allá de esa longitud.
- Sin soporte declarado en frameworks estándar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en producción.
- Modelo de investigación con 0 likes y sin verificación de métricas (`verified: false`); los resultados son declarados por el autor.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus de web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni evaluación de seguridad.
- El resultado principal es un hallazgo negativo (los pozos rinden poco a profundidad), no una mejora de estado del arte.
- No se documentan capacidades de tool calling, agentes, código, matemáticas, visión ni audio; no debe asumirse ninguna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP-L8 (modelo base de la comparación): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- PMX-K16-NP (pozos a dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP (núcleo a dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
