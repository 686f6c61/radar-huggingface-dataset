# Dragox2005/JorSenti-LoRA

## Resumen

JorSenti-LoRA es un adaptador LoRA de 1,2 MB para clasificación de sentimiento en árabe jordano (dialecto levantino) sobre reseñas cortas. Lo desarrolla Dragox2005 y se publica como proyecto de estudiante orientado al aprendizaje y a demostraciones, con una demo web en jorsenti.vercel.app y el código de entrenamiento en GitHub. El problema que resuelve es acotado pero útil: etiquetar automáticamente reseñas de aplicaciones móviles escritas en dialecto jordano en tres clases (negativo, neutro, positivo) sin necesitar un modelo completo afinado desde cero.

Técnicamente es un adaptador PEFT (LoRA, rango 8, alpha 32) sobre el codificador UBC-NLP/MARBERTv2, un transformer BERT bidireccional preentrenado para árabe. El adaptador incluye también la cabeza de clasificación entrenada, por lo que sustituye los pesos `classifier` que MARBERTv2 inicializa al cargarse. Se entrenó con unas 29.000 reseñas públicas de Google Play de la app Talabat en Jordania más 800 filas sintéticas, y alcanza un 93,94 % de exactitud y un macro F1 de 0,68 en la partición de test del autor.

Su relevancia actual es doble: por un lado, muestra cómo un adaptador de tamaño mínimo (1,2 MB) puede resolver una tarea de clasificación dialectal concreta sin GPU dedicada; por otro, la propia model card documenta con honestidad la degradación por desequilibrio de clases, fugas entre train y test y el efecto de la limpieza del texto, lo que lo convierte en un buen caso de estudio sobre evaluación defectuosa en NLP árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer bidireccional UBC-NLP/MARBERTv2 (BERT base, 12 capas) |
| Parametros totales | No disponible (adaptador LoRA de 1,2 MB; los parametros del MARBERTv2 base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de MARBERTv2); en inferencia el ejemplo usa max_length=128 |
| Tipos de cuantizacion | No disponible (pesos LoRA en float; sin cuantización documentada) |
| Idiomas soportados | Árabe (ar), con foco en árabe jordano / levantino |
| Licencia | MIT para el adaptador; MARBERTv2 exige contacto con los autores para uso comercial |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es MARBERTv2 de UBC-NLP, un encoder BERT bidireccional entrenado sobre árabe moderno estándar y dialectal. Sobre él se aplica un adaptador LoRA de rango 8, alpha 32 y dropout 0,1 en las matrices `query` y `value`, más una cabeza de clasificación de 3 clases entrenada de forma conjunta. La suma de pesos adaptados y cabeza ocupa 1,2 MB, de ahí que el repo pese 0,0 GB.

Los datos de entrenamiento provienen de unas 29.000 reseñas públicas de Google Play de la app Talabat solicitadas en árabe para Jordania, más 800 filas sintéticas sobre comida y bebida fría para enseñar al modelo que "بارد" (frío) es positivo en helados y bebidas. Las etiquetas no las anotaron personas leyendo el texto: se derivaron de la puntuación en estrellas (1-2 negativo, 3 neutro, 4-5 positivo). El entrenamiento usó entropía cruzada con pesos de clase 1,2 (negativo), 3,0 (neutro) y 0,8 (positivo), 3 épocas, learning rate 2e-4 y batch size 16 en una RTX 4050 Laptop GPU, con 4.503 pasos. Antes de entrenar, el texto se limpió eliminando puntuación, cifras, letras latinas y palabras árabes frecuentes, incluidas negaciones como "مش", "ما" y "ولا". El autor declara inyección de etiquetas think en lugar de RLHF o DPO.

## Capacidades

- Clasificación de texto en árabe dialectal (jordano/levantino) en tres clases: negativo, neutro y positivo.
- Pipeline `text-classification` compatible con la API de transformers y PEFT.
- Devuelve probabilidades (`logits.softmax`) por clase, lo que permite umbrales configurables.
- Inferencia sobre textos cortos (el ejemplo trunca a 128 tokens), adecuada para reseñas de tienda de aplicaciones.
- Funciona sobre texto limpiado; sobre texto crudo la precisión no está medida por el autor.
- No soporta tool calling, agentes, multimodalidad, generación de texto libre ni capacidades de razonamiento multi-paso.
- Multilingüe limitado: marcado solo para `ar`; otras variantes dialectales árabes aparecen en los datos pero no se evalúan por separado.

## Casos de uso

- Monitorización de opinión en tiendas de aplicaciones: procesar en lote reseñas de Google Play o App Store en árabe jordano y obtener etiquetas de sentimiento con probabilidades, integrándolo en un pipeline de analítica diaria.
- Enrutado de tickets en árabe: usar la clase negativa con alta confianza (recall 0,93) para escalar automáticamente reseñas o comentarios a un equipo de atención al cliente.
- Análisis de satisfacción de una app de delivery: las reseñas analizadas son de Talabat, así que el modelo encaja en productos similares con vocabulario de entrega, repartidores y comida.
- Investigación sobre dialectos árabes: punto de partida barato para comparar técnicas LoRA sobre MARBERTv2 en variantes levantinas frente a modelos afinados completos.
- Demostraciones educativas: ejemplo didáctico de PEFT de 1,2 MB que se sirve desde una web sin GPU dedicada (jorsenti.vercel.app).
- Clasificación de comentarios en redes sociales con vocabulario dialectal jordano, aceptando la limitación de que la cobertura de la clase neutra es muy baja.
- Enriquecimiento de datasets etiquetados por estrellas: servir como etiquetador auxiliar para filtrar reseñas positivas de alta confianza (F1 0,97 en positivo).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una partición de test del 20 % (6.004 filas) procedente del cuaderno de entrenamiento:

| Clase | Precision | Recall | F1 | Reseñas |
|---|---|---|---|---|
| Negativo | 0,91 | 0,93 | 0,92 | 1.655 |
| Neutro | 0,23 | 0,10 | 0,14 | 144 |
| Positivo | 0,96 | 0,97 | 0,97 | 4.205 |
| **Global** | — | — | **Accuracy 93,94 % / Macro F1 0,68** | 6.004 |

Referencia del propio autor: predecir siempre "positivo" daría un 70 % de exactitud en esa misma partición. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja. El adaptador pesa 1,2 MB; el grueso es MARBERTv2, un BERT base (~110 M de parámetros) que ocupa en torno a 0,5 GB en fp32 y algo menos en fp16. Cualquier GPU con 2-4 GB de VRAM es suficiente; el autor entrenó en una RTX 4050 Laptop.
- GPU recomendadas: no requiere GPU de clase servidor. Sirve cualquier GPU consumer reciente (RTX 30/40, incluso integradas con suficiente memoria) y también CPU para inferencia en lote.
- Cabe claramente en GPU consumer: RTX 3060, RTX 4060, móviles o incluso WSL/CPU sin problema.
- Opciones de despliegue: transformers + peft (versiones testadas: torch 2.11.0, transformers 5.5.0, peft 0.18.1). El autor advierte que PyTorch más reciente (2.16) puede rechazar el fichero de pesos de MARBERTv2. No hay binarios GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles cifras publicadas. Por tamaño del modelo base (BERT base) cabe esperar latencias de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no es un dato medido por el autor.
- Nota de versión: el entorno debe mantener torch==2.11.0 o compatible; actualizar a versiones recientes puede romper la carga de los pesos antiguos de MARBERTv2.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JorSenti-LoRA (este) | LoRA sobre MARBERTv2 | Adaptador 1,2 MB + base BERT | 512 tokens | Accuracy 93,94 %, macro F1 0,68 (test propio) | MIT (adaptador) + términos MARBERT | Hugging Face (0 descargas, 0 likes) |
| MARBERTv2 | Encoder árabe base | ~110 M | 512 tokens | No disponible en esta ficha | Requiere contacto con autores para uso comercial | Hugging Face (UBC-NLP) |
| MARBERT (v1) | Encoder árabe base | ~110 M | 512 tokens | Referencia sin resultados en esta ficha | Igual que MARBERTv2 | Hugging Face |
| MARBERTv2 + cabeza aleatoria | Clasificador sin ajuste | ~110 M | 512 tokens | No disponible | Igual que MARBERTv2 | Hugging Face |

La comparativa con otros clasificadores de sentimiento árabe (como AraBERT o CAMeLBERT) no está disponible en la información proporcionada; el autor no publica comparaciones directas.

## Limitaciones y advertencias

- **Falla en la clase neutra**: recall 0,10 y F1 0,14. Encuentra aproximadamente 1 de cada 10 reseñas neutras; no es fiable usar la etiqueta "neutral" en producción.
- **Fuga entre train y test**: la model card admite que se añadieron filas sintéticas antes del split (incluidas 10 frases repetidas 50 veces cada una) y no se eliminaron duplicados de reseñas reales. Las métricas publicadas son optimistas; en texto nuevo bajarán.
- **Entrenado sobre texto limpiado**: se eliminaron puntuación, cifras, letras latinas y palabras comunes, incluidas negaciones ("مش", "ما", "ولا"). La demo web envía texto crudo y el autor no midió la precisión sobre texto sin limpiar. En una comprobación rápida, "الاكل مش زاكي" se clasificó correctamente, pero "التوصيل مش متأخر" salió como neutro.
- **Sensibilidad a jerga**: expresiones como "البرجر قطاعة" (elogio) se etiquetan como negativas.
- **Etiquetas derivadas de estrellas**: 1-2 estrellas negativas, 3 neutra, 4-5 positivas; no hay anotación humana leyendo el texto, lo que introduce ruido alinamiento entre estrellas y sentimiento real.
- **Sesgo de dominio**: los datos provienen de una sola app (Talabat) en Jordania, y muchas reseñas hablan de la app y no de la comida. Algunas están en otros dialectos árabes.
- **Licencia y uso comercial**: el adaptador es MIT, pero MARBERTv2 pide contactar a sus autores antes de un uso comercial; esa condición aplica al modelo completo cuando se usa adaptador y base juntos. Verificar antes de desplegar comercialmente.
- **Proyecto de estudiante**: el autor indica explícitamente que es para aprendizaje y demostraciones y que no debe usarse para tomar decisiones sobre personas.
- **Compatibilidad de versiones**: el fichero de pesos de MARBERTv2 puede fallar en versiones recientes de PyTorch; conviene fijar dependencias (torch 2.11.0, transformers 5.5.0, peft 0.18.1).

## Enlaces

- Hugging Face: https://huggingface.co/Dragox2005/JorSenti-LoRA
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Repositorio de MARBERT: https://github.com/UBC-NLP/marbert
- Código de entrenamiento: https://github.com/DRAGOX7/JorSenti-LoRA
- Código del sitio web: https://github.com/DRAGOX7/jorsenti-site
- Demo en vivo: https://jorsenti.vercel.app
- Licencia del adaptador (MIT): https://github.com/DRAGOX7/JorSenti-LoRA/blob/main/LICENSE
- Paper de MARBERT: https://aclanthology.org/2021.acl-long.551/
