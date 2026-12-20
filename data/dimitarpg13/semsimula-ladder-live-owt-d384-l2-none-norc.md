# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula y encuadrado en un estudio de ablación de mecanismos ("ladder study") de tercera generación. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con potencial escalar, sin mecanismo de atención y con inferencia de memoria constante. El modelo tiene una dimensión de representación d=384 y dos capas (L=2), y se entrenó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512).

Su relevancia es fundamentalmente metodológica: demuestra que el paso a gradientes "vivos" (live gradients) en los canales de contexto Vφ y ξ reduce la perplejidad un 34,3% respecto a su gemelo de generación 2 con el mismo forward pass, hasta 57,76 de perplejidad de validación en bloque 512. Además, el modelo sirve como punto de referencia en una escalera de ablaciones que compara variantes con y sin mecanismo de Fock, con y sin campo de intercambio, y frente a un GPT-2 emparejado en presupuesto de tokens.

Es un modelo de investigación, en inglés y con licencia CC-BY-4.0, orientado a estudiar alternativas no-transformer con memoria constante, no a competiciones de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención (energy-based, potencial escalar lagrangiano, espacio de Fock ausente en esta variante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,6 GB; safetensors no confirmado) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula (tags: `parflm`, `cfc`, `baoab`, `riemannian-geodesics`, `jacobi-metric`). Se describe como un modelo conservativo de lenguaje con potencial escalar Vθ(ξ, h) + Vφ, donde la fuerza sobre cada token es el gradiente de ese potencial en sus propias coordenadas manteniendo el contexto fijo. No emplea atención y declara inferencia de memoria constante. La variante concreta es "conservative-only" y "no Fock mechanism": carece del mecanismo de registro de Fock presente en otras ramas de la escalera. La integración se asocia a esquemas BAOAB y a geometría riemanniana con geodésicas de Jacobi.

El entrenamiento usa OpenWebText (split de validación para evaluación), con 32.500 pasos de 32 secuencias de 512 tokens, totalizando 532.480.000 tokens, el mismo presupuesto que el resto de brazos de la escalera y que un GPT-2 emparejado. La innovación clave de esta generación 3 es que los gradientes de Vφ y ξ son "vivos" (`vphi_grad_path='live'`, `xi_grad_path='live'`): en la generación 2 esos canales desacoplaban sus fuentes y los tokens anteriores nunca se entrenaban como contexto. El forward pass es bit-idéntico al de su gemelo de generación 2 (máx |Δlogit| = 0 verificado antes del entrenamiento), y el gradiente desde un token hacia tokens anteriores pasa de exactamente 0 a no nulo. El autor declara un monitor de fuga causal SCAF limpio en siete auditorías (5k a 30k y 32,5k). No se mencionan RLHF ni DPO.

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Modelado de lenguaje autorregresivo con contexto causal verificado (monitor SCAF limpio).
- Inferencia de memoria constante, sin atención, lo que permite procesar secuencias sin crecimiento cuadrático de memoria.
- Entrenamiento con gradientes vivos en los canales de contexto Vφ y ξ.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como brazo de control en estudios de ablación para medir el efecto de los gradientes vivos frente a fuentes desacopladas, con presupuesto de tokens idéntico al resto de brazos.
- Reproducción de experimentos pre-registrados: el autor fijó un punto de pre-registro (punto 67, banda 60–79) antes de la extensión del entrenamiento, por lo que el modelo es útil para validar protocolos de investigación reproducible.
- Estudio de modelos basados en energía y mecánica lagrangiana: permite analizar cómo un potencial escalar con geodésicas riemannianas modela lenguaje sin atención.
- Evaluación de inferencia de memoria constante: útil para prototipar despliegues en entornos con memoria limitada donde el crecimiento cuadrático de la atención es un cuello de botella.
- Análisis de salud de entrenamiento: el modelo registra 0 watchdog, 0 spikes y 0,6% de clip-hit (4 de 650 pasos registrados, norma máxima 2,19), lo que lo hace útil como referencia de estabilidad de entrenamiento.
- Comparación con GPT-2 emparejado: sirve para medir la brecha de perplejidad (1,160× frente a GPT-2) de una arquitectura conservativa con el mismo presupuesto de tokens.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Perplejidad de validación (bloque 512, asentada) | Diferencia frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| **Este modelo** | **57,76** | — | **1,160×** |
| no-exchange, Fock on, L=4, gradientes vivos (Gen 3) | 50,10 | +15,3% | 1,006× |
| no-exchange, Fock on, L=2, gradientes vivos (Gen 3) | 53,12 | +8,7% | 1,066× |
| attention_potential, Fock on, L=2, todo vivo (Gen 3) | 54,21 | +6,5% | 1,088× |
| attention_potential, campo de intercambio vivo (Gen 2) | 61,11 | −5,5% | 1,227× |
| brazo attention (Gen 2) | 63,51 | −9,1% | 1,275× |
| brazo no-exchange (Gen 2, Fock on) | 66,98 | −13,8% | 1,345× |
| brazo conservative-only (Gen 2, gemelo) | 87,93 | −34,3% | 1,765× |
| brazo gpt2-matched | 49,81 | +16,0% | 1,000× |

Notas del autor: "asentada" es la media de las tres últimas evaluaciones (58,39; 57,54; 57,35); mejor y final 57,35 en el paso 32.500, con la ejecución aún mejorando al final. En el paso 3.000 la perplejidad era 127,73 frente a 158,09 del gemelo Gen 2 (−19,2%). El pre-registro apuntaba a 67 con banda 60–79, con resultado 57,76 (fallo por el lado bueno). El mecanismo de Fock, cuando también entrena con gradientes vivos, aporta un 8,0% adicional (53,12 frente a 57,76 a igual profundidad y convención), pero con un coste: con la ruta de registro presente, Vφ queda inerte (su cuota del paso es −0,0002 frente a −0,291 aquí) y el refinamiento de pila completa falla mucho peor (2,620 nats a 1,5× los pasos frente a 0,889 aquí).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, aunque no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,6 GB), pero no confirmado por el autor.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch y el modelo requiere código propio (`model_parf_multixi.py`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (conservative-only, live, L=2) | no disponible | no disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Fock on, live) | no disponible | no disponible | 53,12 | no disponible | Hugging Face |
| semsimula-ladder-live-owt-d384-l4-none (Fock on, L=4, live) | no disponible | no disponible | 50,10 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc (gemelo Gen 2) | no disponible | no disponible | 87,93 | no disponible | Hugging Face |
| gpt2-matched (referencia emparejada) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

La comparativa se limita a los brazos de la misma escalera SemSimula y al GPT-2 emparejado en presupuesto de tokens; no se dispone de datos frente a modelos externos de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación: no está orientado a producción ni a uso general; los resultados son declarados por el autor y marcados como no verificados (`verified: false`).
- Solo inglés; no hay soporte multilingüe.
- Sin mecanismo de Fock en esta variante: rinde peor que las variantes con Fock y gradientes vivos (57,76 frente a 53,12 y 50,10).
- Brecha de perplejidad de 1,160× frente al GPT-2 emparejado, por lo que su calidad de generación es inferior a la de un transformer de referencia con el mismo presupuesto.
- La ejecución seguía mejorando al final del entrenamiento (57,35 en el paso 32.500), por lo que el modelo no está convergido.
- Riesgo de alucinación y sesgos: no evaluados ni declarados en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el código de inferencia no está empaquetado en librerías estándar, lo que añade fricción de integración.
- Longitud de contexto máxima no declarada; solo se confirma evaluación en bloques de 512 tokens.
- No se declara soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Gemelo Gen 2 (conservative-only): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- no-exchange, Fock on, L=4, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- no-exchange, Fock on, L=2, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- attention_potential, Fock on, L=2, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- attention_potential, campo de intercambio vivo (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- brazo no-exchange (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
