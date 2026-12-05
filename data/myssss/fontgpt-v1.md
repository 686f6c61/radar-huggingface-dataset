# myssss/fontgpt-v1

## Resumen

FontGPT v1 es un modelo generativo de tipografías desarrollado por el usuario myssss (publicado en el repositorio de Hugging Face bajo el identificador `myssss/fontgpt-v1`, aunque la model card referencia enlaces de `tenzer0/fontgpt-v1`). Se trata de un transformer decoder-only de 176 millones de parámetros cuyo objetivo no es generar texto, sino dibujar los contornos de glifos tipográficos como una secuencia de trazos de pluma (pen walk) sobre una rejilla de 1/128 em. Cada movimiento del trazo se tokeniza mediante 512 fusiones BPE aprendidas, dando un vocabulario de 526 símbolos.

El modelo resuelve un problema concreto en el ámbito del diseño tipográfico y la investigación en generación de formas vectoriales: dado un conjunto de glifos de una fuente, continuar generando el resto de caracteres manteniendo el estilo. Se distribuye en dos checkpoints: v1 (preentrenado) y v1 RL (v1 tras una etapa corta de GRPO con recompensas basadas en la forma renderizada). Este segundo checkpoint mejora la calidad de los trazos individuales y reduce los dibujos que no terminan.

Es relevante ahora porque demuestra que un modelo autoregresivo de escala moderada (~176M parámetros, ~0,8B tokens de entrenamiento) puede abordar la generación de glifos vectoriales con una métrica objetiva (IoU de forma) y un pipeline de RL aplicado directamente sobre recompensas geométricas. No obstante, es un modelo de nicho, con licencia restrictiva ("other") y sin soporte de lectura de ficheros TTF/OTF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo (pen walk sobre rejilla 1/128 em) |
| Parametros totales | 176M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16 glifos de una misma fuente por secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre caracteres/glifos) |
| Licencia | other |
| Formato de pesos | PyTorch `.pt` (con configs de modelo y datos, merges BPE y nombres de fuentes) |
| Vocabulario | 526 tokens (512 merges BPE + especiales) |
| Tamano del repo | 1,4 GB |
| Checkpoints | `fontgpt_v1.pt` (preentrenado) y `fontgpt_v1_rl.pt` (tras GRPO) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que genera glifos como una secuencia de movimientos de pluma discretizados sobre una rejilla de 1/128 em. Cada contorno se traza como un pen walk cuyos movimientos se comprimen con 512 fusiones BPE aprendidas, resultando en un vocabulario de 526 tokens. Una secuencia de entrenamiento contiene hasta 16 glifos de una misma fuente, cada uno condicionado por su carácter, lo que permite al modelo mantener el estilo de una fuente glifo a glifo. El entrenamiento usó aproximadamente 0,8B tokens y la pérdida final de test fue de 1,608 nats por token sobre glifos retenidos de las fuentes de entrenamiento.

El checkpoint v1 RL se obtiene aplicando una etapa corta de GRPO sobre v1 con recompensas basadas en la forma renderizada (IoU de forma, validez y legibilidad) y un anclaje KL a v1. La arquitectura y el formato de fichero son idénticos entre ambos checkpoints. La innovación principal es la representación del glifo como trazo de pluma tokenizado, junto con el condicionamiento por carácter y por contexto de fuente, más el uso de RL con recompensas geométricas directas sobre la forma renderizada.

## Capacidades

- Generación de glifos vectoriales como contornos trazados por pluma, exportables a SVG y PNG (relleno con regla even-odd, unidades em, eje y hacia abajo).
- Continuación de estilo: dado un conjunto de glifos iniciales de una fuente, genera el resto manteniendo el estilo.
- Generación de una fuente nueva desde cero a partir de una lista de caracteres.
- Condicionamiento por fuente de entrenamiento mediante `--font` (lista en `fonts.txt`).
- Priming desde un banco de glifos `.hand.parquet` (formato de datos de entrenamiento: columnas `writer`, `label` y puntos de trazo).
- Control de muestreo: temperatura (por defecto 0,6), `top_k`, modo greedy, semilla y número de glifos de priming (`--n_prime`, por defecto 6).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.
- No lee ficheros TTF/OTF directamente; convertir TTF/OTF a banco requiere el pipeline de datos del proyecto, que no se incluye.

## Casos de uso

- Generación de fuentes nuevas a partir de una lista de caracteres: usar `generate.py --text "H a m b u r g e f o n s t i v"` para producir un conjunto de glifos en SVG/PNG que sirva como base para una tipografía original.
- Continuación de estilo de una fuente existente: dado un banco `.hand.parquet` con unos pocos glifos de un escritor, usar `--prime BANK.hand.parquet:WRITER` para generar el resto de caracteres en el mismo estilo.
- Exploración de variantes tipográficas: con distintos valores de `--temperature`, `--top_k` y `--seed`, producir múltiples propuestas de un mismo glifo para revisión de diseño.
- Investigación en generación de formas vectoriales: usar el modelo como baseline reproducible con la métrica FE64 (IoU de forma estricta) para comparar métodos de generación de glifos.
- Estudio de RL sobre recompensas geométricas: comparar v1 y v1 RL para analizar el efecto de GRPO en calidad, diversidad y tasa de dibujos que no terminan.
- Prototipado de fuentes de estilo manuscrito: a partir de un banco de glifos manuscritos, generar caracteres adicionales que mantengan la caligrafía del escritor.
- Docencia y demostraciones de tokenización de formas: ilustrar cómo una forma continua se convierte en una secuencia discreta mediante BPE y se modela de forma autoregresiva.

## Benchmarks y rendimiento

Resultados publicados en la model card. La métrica principal es IoU de forma estricta (shape IoU) con el glifo real; un dibujo que no termina puntúa 0.

Evaluación v1 RL vs v1: primeras 16 fuentes retenidas (familias nunca entrenadas), glifos alternos (1.439 glifos), mismos prompts (glifos de referencia H o a g), temperatura 0,6, 8 muestras por glifo.

| Metrica | v1 | v1 RL |
|---|---|---|
| Greedy (un dibujo) | 0,546 | **0,587** |
| Primera valida de 8 | 0,555 | **0,601** |
| Mas probable valida de 8 | 0,564 | **0,600** |
| Consenso de 8 | 0,600 | **0,618** |
| Mejor de 8 (techo, elige con el glifo real) | 0,694 | 0,696 |
| Dibujos greedy sin fin (menor es mejor) | 11,7% | **6,0%** |
| Diversidad entre 8 (1 - IoU medio por pares) | 0,416 | 0,284 |
| Unseen-6, nats por glifo (menor es mejor) | **135,4** | 143,9 |

En FE64 (5.758 glifos de 64 fuentes retenidas): v1 dibuja 0,5216 en greedy y v1 RL 0,5497. En v1, los dibujos greedy no terminan en 290 de los 5.758 glifos de FE64 y en el 11,7% de los glifos retenidos del benchmark de RL.

Comparación con v1.5 en FE64: v1 dibuja 0,5216 en greedy y v1 RL 0,5497; v1.5 dibuja 0,5003 en greedy y 0,5109 con su decodificación por mediana. Las pérdidas en nats no son comparables entre ambos tokenizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 176M parámetros, los pesos en fp32 ocupan aproximadamente 0,7 GB y en fp16 unos 0,35 GB, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) es suficiente por tamaño; la model card indica que la inferencia es "mucho más rápida en GPU" sin dar cifras.
- Cabe en GPU consumer: sí, por el tamaño del modelo (176M parámetros).
- Opciones de despliegue: el repositorio incluye `generate.py` (CLI de inferencia que carga el modelo y escribe SVG y PNG) y el código de entrenamiento en `code/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 30 segundos por glifo en 4 núcleos de CPU (más cuando se usa priming); en GPU la model card indica que es mucho más rápida, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FE64 greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FontGPT v1 | 176M | hasta 16 glifos por secuencia | 0,5216 | other | Hugging Face (`myssss/fontgpt-v1`) |
| FontGPT v1 RL | 176M | hasta 16 glifos por secuencia | 0,5497 | other | Hugging Face (`myssss/fontgpt-v1`) |
| FontGPT v1.5 | no disponible | no disponible | 0,5003 (greedy); 0,5109 (mediana) | no disponible | Hugging Face (`tenzer0/fontgpt-v1.5`) |

No se dispone de información sobre otros modelos comparables de generación de glifos en la información proporcionada.

## Limitaciones y advertencias

- Las curvas se representan como polilíneas, no como curvas suaves; la calidad geométrica está limitada por la rejilla de 1/128 em y la tokenización BPE.
- En v1, el 11,7% de los glifos retenidos del benchmark de RL y 290 de los 5.758 glifos de FE64 no terminan en modo greedy (dibujos que no cierran).
- v1 RL reduce los dibujos sin fin (11,7% a 6,0%) y mejora el greedy (+0,041), pero reduce la diversidad entre muestras (0,416 a 0,284) y empeora la pérdida unseen-6 (135,4 a 143,9 nats), es decir, los glifos reales de fuentes retenidas se vuelven menos probables.
- El techo best-of-8 no mejora con RL (0,694 a 0,696), lo que sugiere que el margen de mejora por selección de muestras es limitado.
- No lee ficheros TTF/OTF; el pipeline de datos para convertir fuentes a bancos `.hand.parquet` no está incluido en el repositorio.
- Licencia "other": no se especifican en la información disponible los términos exactos para uso comercial; debe consultarse la licencia del repositorio antes de usarlo en producción.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.
- El modelo se condiciona a fuentes de entrenamiento o a bancos de glifos; la generalización a estilos muy alejados de los datos de entrenamiento no está cuantificada más allá de la métrica unseen-6.
- Riesgo de sesgo: al entrenarse sobre fuentes concretas, puede reproducir características estilísticas de las fuentes de entrenamiento; no se documentan análisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myssss/fontgpt-v1
- Model card de referencia (v1.5): https://huggingface.co/tenzer0/fontgpt-v1.5
- Repositorio de referencia citado en la model card: https://huggingface.co/tenzer0/fontgpt-v1
- Código de entrenamiento e inferencia: incluido en el repositorio (`code/`, `generate.py`)
- Paper: no disponible
- Blog o demo: no disponible
