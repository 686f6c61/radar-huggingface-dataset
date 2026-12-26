# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2

## Resumen

SR2-NP (semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2) es un modelo de lenguaje de investigación de 76,4 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: es un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y geometría riemanniana (métrica de Jacobi), sin bloque de atención ni atención clásica. La única vía de comunicación entre tokens son cinco canales de contexto ξ enrutados por contenido.

Esta variante concreta (SR2-NP) es la tercera generación del linaje y se entrena desde cero sin la "fuerza de pares" enrutada V_φ: sin red de puntuación, sin enrutamiento top-k y sin potencial de pares. Pertenece al programa de productización del autor, que aparta esa fuerza de pares para abaratar la inferencia del núcleo conservativo, y sirve de base para medir palancas posteriores.

Su relevancia radica en que demuestra empíricamente que el núcleo conservativo puede prescindir de la fuerza de pares con una pérdida mínima: obtiene una perplejidad de validación de 58,51 en OpenWebText, apenas un 0,3 % peor que el modelo SR2 completo (58,32) con 137.803 parámetros menos. Se entrenó con 532.480.000 tokens en un presupuesto y corpus idénticos a los demás modelos de la escalera, bajo licencia CC-BY-4.0 y solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, basado en mecánica lagrangiana (potencial escalar, modelo basado en energía), sin bloque de atención; integrador exacto tipo damped oscillator para modos rígidos, integrador BAOAB, geometría riemanniana con geodésicas y métrica de Jacobi |
| Parametros totales | 76.434.307 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens; el límite máximo no se especifica en la información disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo de tercera generación (Gen 3) que sustituye el mecanismo de atención por un sistema dinámico lagrangiano: cada token se representa con un potencial escalar anisotrópico gaussiano y la dinámica se integra mediante un esquema exacto para los modos rígidos (osciladores amortiguados) combinado con el integrador BAOAB. El espacio se trata con geometría riemanniana, usando geodésicas y la métrica de Jacobi, lo que el autor enmarca dentro de un enfoque "physics-informed" con estructura de Fock para los canales de contexto. No hay bloque de atención ni attention lineal.

El entrenamiento parte de cero, sin la fuerza de pares enrutada V_φ (sin score network, sin top-k routing, sin pair potential); el único camino de interacción entre tokens son los cinco canales de contexto ξ enrutados por contenido. Se usó el corpus Skylion007/openwebtext con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo dataset, tokenizador, semilla y lotes de validación que el resto de la escalera SR2. El dinámico registra gradientes "live" y la construcción de las llamadas (NP1, NP2, NP3) fue preregistrada antes del entrenamiento. No se menciona en la información disponible ningún proceso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo de investigación orientado a la ablación de mecanismos y a estudios de escalera (ladder study) preregistrados.
- Inferencia con dinámica conservativa: el estado se propaga mediante integración de la ecuaciones de movimiento, no mediante atención.
- Multilingüismo limitado: solo inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre alternativas al transformer: el modelo permite estudiar cómo se comporta un lenguaje model puramente conservativo sin atención en tareas de generación, y comparar la contribución de la fuerza de pares frente al núcleo conservativo (es el brazo de ablación principal de la serie SR2).
- Reproducción de experimentos de escalera preregistrados: al compartir corpus, tokenizador, semilla y presupuesto (532.480.000 tokens) con SR2 y K4-R6, sirve para validar predicciones preregistradas (NP1, NP2, NP3) y medir desviaciones en nanats.
- Investigación en modelos basados en energía y física: útil para grupos que estudian integradores simplécticos, mecánica lagrangiana o geometría riemanniana aplicada al modelado del lenguaje, dado que el repositorio expone tags e implementación PyTorch.
- Estudio de eficiencia de inferencia: el programa de productización sustituye la fuerza de pares para abaratar el coste de inferencia del núcleo conservativo; este modelo es la línea base sobre la que se miden palancas posteriores (Gen 3, live-gradient ladder).
- Generación de texto de dominio general en inglés a escala de investigación: con 76 M de parámetros y perplejidad de validación de 58,51 en OpenWebText, puede usarse como modelo de referencia para comparativas internas de laboratorio.
- Ablación de mecanismos de contexto: al prescindir de la fuerza de pares, el modelo permite aislar el efecto de los cinco canales de contexto ξ enrutados por contenido frente a arquitecturas con pares (SR2, SR2-mix).

## Benchmarks y rendimiento

| Modelo | Fuerza de pares | Parámetros | PPL validación (settled) | vs GPT-2 |
|---|---|---:|---:|---:|
| Este modelo (SR2-NP) | ninguna | 76.434.307 | **58,51** | **1,175×** |
| SR2 (Gen 3) | entrenada | 76.572.110 | 58,32 (+0,3 % frente a SR2-NP) | 1,171× |
| K4-R6 (Gen 3, banco menor) | entrenada | 64.761.802 | 59,61 (−1,8 %) | 1,197× |
| gpt2-matched | no disponible | no disponible | 49,81 (+17,5 %) | 1,000× |

- La métrica "settled" es la media de las tres últimas evaluaciones a bloque 512 sobre OpenWebText (split validation): 58,45, 58,54 y 58,55. Mejor PPL: 56,71 en el paso 31.000 (SR2: 56,49, también en el paso 31.000).
- Entrenar sin la fuerza de pares frente a eliminarla: quitar la fuerza a SR2 ya entrenado cuesta un 1,8 % sobre 16 ventanas de validación de 512 tokens (59,36 frente a 58,28); SR2-NP obtiene 58,41 en esas mismas ventanas.
- Evolución por pasos (PPL, este modelo frente a SR2): paso 500: 463,11 frente a 461,83 (+0,0028 nats); paso 5.000: 108,04 frente a 108,36 (−0,0030); paso 10.000: 86,00 frente a 85,96 (+0,0005); paso 20.000: 70,39 frente a 70,82 (−0,0061); paso 25.000: 65,70 frente a 65,92 (−0,0035); paso 30.000: 58,29 frente a 58,07 (+0,0038); settled: 58,51 frente a 58,32 (+0,0033). La brecha nunca superó 0,009 nats en las 65 evaluaciones compartidas.
- Predicciones preregistradas: NP1 (HIT, 58,51), NP2 (HIT), NP3 (HIT, −0,0041 nats de media en la fase estable).
- Salud del entrenamiento: sin pasos saltados; norma global de gradiente > 1,0 en 1 de 560 pasos registrados (paso 300, 1,08); 0,68 s por paso en una A100 40 GB; memoria pico de entrenamiento 15,1 GB (19,4 GB con evaluación).

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,6 GB, lo que sitúa los pesos en el orden de cientos de MB para 76,4 M de parámetros en PyTorch.
- GPU recomendadas: no se especifican para inferencia; el autor midió el entrenamiento en una A100 40 GB (0,68 s por paso, 15,1 GB de pico; 19,4 GB con evaluación).
- ¿Cabe en GPU de consumo? No disponible (los pesos de 76 M de parámetros son compatibles con memoria de consumo, pero la información no confirma requisitos de inferencia ni cuantizaciones).
- Opciones de despliegue: librería pytorch; no se documentan vLLM, llama.cpp, Ollama ni TGI, y los formatos de cuantización son "no disponible".
- Latencia y throughput estimados: no disponibles para inferencia; solo se conoce el coste de entrenamiento (0,68 s por paso en A100 40 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP (este modelo) | 76.434.307 | No disponible (eval. a 512 tokens) | 58,51 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2 | 76.572.110 | No disponible | 58,32 | No disponible en la información | Hugging Face (dimitarpg13) |
| K4-R6 | 64.761.802 | No disponible | 59,61 | No disponible en la información | Hugging Face (dimitarpg13) |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible en la información | Hugging Face (dimitarpg13) |

Los modelos comparables directos son las otras variantes de la escalera SR2 del propio autor, ya que no se dispone de información sobre modelos externos de la misma categoría (lenguaje models conservativos no-transformer). El gpt2-matched es el modelo transformer de referencia con el que se calibra la escalera.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento con OpenWebText hereda los sesgos de contenido web sin filtrar, pero no se documenta análisis de sesgo.
- Riesgo de alucinación: no se documenta evaluación; el modelo tiene 76 M de parámetros y un presupuesto de entrenamiento de 532,48 M tokens, lejos del estado del arte en factibilidad.
- Limitaciones de idioma y contexto: solo entrenado en inglés; el contexto máximo no está especificado y las evaluaciones se realizan con bloques de 512 tokens.
- Licencia: CC-BY-4.0 permite uso comercial con atribución; sin embargo, al ser un modelo de investigación no se documentan garantías de robustez en producción.
- Caveat de arquitectura: es un modelo experimental no-transformer basado en dinámica lagrangiana; las herramientas estándar (vLLM, chat templates, tool calling) no están soportadas según la información disponible.
- Caveat de designación: SR2-NP es un brazo de ablación del programa de productización del autor; su uso previsto es la investigación comparativa, no el despliegue de aplicaciones.
- Datos verificados: las métricas del model-index están marcadas como "verified: false" (declaradas por el autor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- Modelo K4-R6: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Modelo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (mean-field pair force): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de la etapa 3 (setup y scoring de las llamadas NP1-NP3): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3_SR2_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
