# abdkdn/pk-app-review-sentiment

## Resumen

El modelo `abdkdn/pk-app-review-sentiment` es un clasificador de sentimiento binario obtenido mediante ajuste fino de XLM-T (`cardiffnlp/twitter-xlm-roberta-base`) sobre reseñas de aplicaciones móviles de la Google Play Store de Pakistán. Lo desarrolla el usuario abdkdn en el marco de un proyecto académico de NLP del Institute of Space Technology de Islamabad (otoño de 2026). Resuelve el problema de clasificar reseñas cortas e informales escritas en inglés y en roman urdu (urdu escrito con alfabeto latino) como negativas (0) o positivas (1).

El modelo tiene 278.045.186 parámetros (arquitectura XLM-RoBERTa base) y una ventana de entrada limitada a 128 tokens. Su relevancia radica en que aborda un caso poco cubierto: el análisis de sentimiento en texto code-mixed inglés-roman urdu de aplicaciones pakistaníes de comercio electrónico, monederos móviles y reparto de comida, donde los modelos multilingües genéricos rinden peor en la variante roman urdu.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base, ajustado desde XLM-T) |
| Parámetros totales | 278.045.186 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantización | No disponible (el repo contiene safetensors en precisión completa) |
| Idiomas soportados | Inglés y roman urdu (urdu en alfabeto latino); el urdu en escritura árabe se eliminó del entrenamiento |
| Licencia | No disponible (el modelo base no declara licencia; el autor no reclama ninguna) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-xlm-roberta-base` (XLM-T, Barbieri et al., 2022), un encoder transformer multilingüe preentrenado sobre tuits. Sobre él se añade una cabeza de clasificación binaria y se ajusta con los datos descritos a continuación.

Los datos de entrenamiento son reseñas públicas de Google Play recogidas en diciembre de 2026 (`lang=en`, `country=pk`, ordenadas de más reciente a más antigua) de Daraz (comercio electrónico), JazzCash y Easypaisa (monederos móviles) y foodpanda (reparto de comida). La limpieza eliminó duplicados, textos de menos de 4 palabras, escrituras no latinas y reseñas de 3 estrellas. Las etiquetas derivan de la puntuación: 4-5 estrellas = positivo, 1-2 = negativo. Los splits son: 3.763 reseñas de entrenamiento, 778 de validación y 781 de test, estratificados por aplicación y etiqueta. Se añadieron además un conjunto de transferencia con aplicaciones no vistas (SadaPay, NayaPay, PriceOye, FoodPapa; 1.943 reseñas) y un conjunto de referencia de 200 reseñas etiquetadas por un anotador de IA (Claude), fuera del entrenamiento.

El ajuste fino usó hasta 3 épocas, tasa de aprendizaje 2e-5, tamaño de lote 16, 70 pasos de calentamiento, weight decay 0,01, semilla 42 y precisión mixta en una GPU T4, con parada temprana sobre macro-F1 de validación (0,916, 0,926 y 0,926 por época; se publica el mejor checkpoint, época 3). No se mencionan RLHF, DPO ni innovaciones como decodificación especulativa; es un ajuste fino supervisado estándar de clasificación.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) de reseñas cortas de aplicaciones.
- Manejo de texto code-mixed inglés-roman urdu, con rendimiento superior en roman urdu que los modelos base y los baselines clásicos (ver benchmarks).
- Entrada de hasta 128 tokens; requiere sustituir URL por `http` y menciones de usuario por `@user`, tal como en el entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador de secuencia, no un modelo generativo.
- Capacidad multilingüe limitada a inglés y roman urdu; el urdu en escritura árabe no está cubierto.

## Casos de uso

- Monitorización de opiniones en tiendas de aplicaciones: el modelo puede etiquetar automáticamente miles de reseñas de Google Play de aplicaciones pakistaníes (comercio electrónico, fintech, reparto) para detectar caídas de satisfacción y priorizar alertas de producto o soporte.
- Análisis de sentimiento en roman urdu: para equipos que reciben reseñas en urdu escrito con alfabeto latino, el modelo supera a baselines TF-IDF y al XLM-T preentrenado (0,840 frente a 0,761 y 0,819 de macro-F1 en el subconjunto roman urdu), lo que lo hace adecuado para pipelines específicos de ese mercado.
- Clasificación de feedback en monederos móviles: aplicaciones como JazzCash, Easypaisa, SadaPay o NayaPay pueden usar el modelo para separar quejas de elogios en reseñas de usuarios y alimentar paneles de experiencia de cliente.
- Transferencia a aplicaciones nuevas: el modelo generaliza a aplicaciones no vistas (0,918 de macro-F1 en el conjunto de transferencia de 1.943 reseñas), por lo que sirve para desplegar un clasificador inicial en una app nueva sin reentrenar.
- Investigación académica en NLP multilingüe: como referencia reproducible para estudiar sentimiento en texto code-mixed inglés-roman urdu, con baselines comparativos publicados (TF-IDF + Naive Bayes, TF-IDF + regresión logística y XLM-T preentrenado).
- Filtrado previo en pipelines de atención al cliente: clasificar rápidamente reseñas negativas para enrutarlas a un equipo humano o a un sistema de tickets, dado su bajo coste computacional (encoder de 278 M de parámetros) y su latencia reducida en GPU consumer.
- Análisis de mercado por categoría: agregar el sentimiento por aplicación y categoría (comercio electrónico, fintech, reparto) para comparar la percepción de competidores en el mercado pakistaní.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1):

| Conjunto de evaluación | n | Este modelo | TF-IDF + NB | TF-IDF + LR | XLM-T preentrenado |
|---|---|---|---|---|---|
| Test con etiquetas de estrellas | 781 | 0,883 | 0,859 | 0,864 | 0,868 |
| - Inglés / no marcado | 670 | 0,889 | 0,871 | 0,870 | 0,883 |
| - Roman urdu (marcado) | 111 | 0,840 | 0,774 | 0,819 | 0,761 |
| Aplicaciones no vistas (las cuatro) | 1.943 | 0,918 | 0,850 | 0,875 | 0,911 |
| - FoodPapa (reparto) | 692 | 0,909 | 0,864 | 0,881 | 0,922 |
| - NayaPay (fintech) | 450 | 0,915 | 0,853 | 0,882 | 0,900 |
| - PriceOye (comercio electrónico) | 407 | 0,912 | 0,788 | 0,820 | 0,913 |
| - SadaPay (fintech) | 394 | 0,905 | 0,835 | 0,865 | 0,868 |
| Conjunto de referencia anotado por IA | 198 | 0,906 | 0,873 | 0,880 | 0,935 |

Bootstrap emparejado (1.000 remuestreos), diferencia de este modelo frente a baselines: en aplicaciones no vistas, +0,068 (IC 95 % +0,053 a +0,082) frente a NB y +0,043 (IC 95 % +0,030 a +0,057) frente a LR; en el test con estrellas, +0,024 (IC 95 % +0,002 a +0,046) frente a NB y +0,020 (IC 95 % −0,001 a +0,041) frente a LR. En el conjunto de referencia las mejoras sobre los baselines no son estadísticamente significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,1 GB en safetensors; en FP32 el modelo ocupa aproximadamente 1,1 GB de pesos, y en FP16/BF16 unos 0,56 GB, más el overhead de activaciones para secuencias de hasta 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en T4 (usada en el entrenamiento), A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo está etiquetado como compatible con endpoints), y exportación a ONNX o cuantización dinámica si se necesita menor huella; no se indica soporte nativo de GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 278 M de parámetros con entradas de 128 tokens, se espera latencia de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abdkdn/pk-app-review-sentiment` | 278 M | 128 tokens | Macro-F1 0,883 en test; 0,918 en apps no vistas | No disponible | Hugging Face |
| `cardiffnlp/twitter-xlm-roberta-base` (XLM-T) | ~278 M | 128 tokens | Macro-F1 0,868 en test; 0,761 en roman urdu | No disponible | Hugging Face |
| TF-IDF + Naive Bayes (baseline del autor) | No aplica | No aplica | Macro-F1 0,859 en test; 0,850 en apps no vistas | No aplica | No disponible |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Macro-F1 0,864 en test; 0,875 en apps no vistas | No aplica | No disponible |

Frente al XLM-T preentrenado, el ajuste fino mejora especialmente en roman urdu (0,840 frente a 0,761) y en aplicaciones no vistas (0,918 frente a 0,911), aunque en el conjunto de referencia anotado por IA el XLM-T preentrenado obtiene mejor puntuación (0,935 frente a 0,906). No se dispone de comparación con otros clasificadores específicos de reseñas pakistaníes en la información proporcionada.

## Limitaciones y advertencias

- Etiquetas ruidosas: las etiquetas de entrenamiento provienen de estrellas y algunas reseñas de 4-5 estrellas contienen quejas; en 198 reseñas, las estrellas y las etiquetas de referencia de IA coinciden en un 85,9 % (kappa de Cohen 0,72).
- Las etiquetas del conjunto de referencia las generó un anotador de IA (Claude), no humanos; no se ha medido su acuerdo con juicio humano.
- El roman urdu es más difícil que el inglés (0,840 frente a 0,889 de macro-F1) y el subconjunto roman urdu es pequeño y se identificó con una lista de palabras simple.
- El filtro `country=pk` no garantiza que los autores de las reseñas sean pakistaníes: una heurística conservadora marca el 7,2 % de las reseñas de las apps de entrenamiento (foodpanda 13,2 %, Daraz 6,7 %) como probablemente de otros países, incluidos textos en filipino, malayo y bengalí; una comprobación puntual sugiere que la proporción real es mayor.
- Clasificación binaria únicamente: las reseñas neutras y mixtas se fuerzan a una de las dos clases; el urdu en escritura árabe se eliminó del entrenamiento.
- Alcance limitado a reseñas de comercio electrónico, monederos móviles y reparto de comida; no es adecuado para juzgar a personas individuales.
- Licencia no disponible: el modelo base no declara licencia y el autor no reclama ninguna, por lo que debe consultarse con los autores antes de cualquier uso más allá de investigación y docencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en reseñas ambiguas o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdkdn/pk-app-review-sentiment
- Modelo base XLM-T: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base
