# amDANIEL2024/nami_finetuned

## Resumen

`nami_finetuned` es un modelo de traducción automática neuronal inglés-luganda y luganda-inglés desarrollado por el usuario amDANIEL2024. Se trata de un transformer encoder-decoder de 89 millones de parámetros que parte de una base preentrenada (`nami`) sobre pares generados por traducción automática y posteriormente se afina sobre el split de entrenamiento del corpus SALT, compuesto por traducciones humanas. El modelo resuelve un problema concreto: la escasez de sistemas de traducción de calidad para el luganda, una lengua bantú hablada por millones de personas en Uganda, para la que existen pocos recursos paralelos de calidad.

La relevancia del modelo reside en su tamaño reducido (89M de parámetros, 0,5 GB de pesos en float32), que lo hace desplegable en hardware modesto, combinado con resultados competitivos en el conjunto de test de SALT: 27,5 BLEU en inglés-luganda y 34,4 BLEU en luganda-inglés. La dirección de traducción se controla mediante un token de prefijo (`<2lug>` o `<2eng>`), lo que permite cubrir ambas direcciones con un único conjunto de pesos.

El modelo emplea una arquitectura transformer pre-LN estándar con 6 capas de encoder y 6 de decoder, dimensión de modelo 640 y tokenizador SentencePiece compartido de 32.000 piezas. No es un modelo de la librería `transformers`, sino una implementación PyTorch personalizada que requiere cargar el código incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder pre-LN, 6 + 6 capas, d_model 640, 8 cabezas, FFN 2560, activación GELU |
| Parametros totales | 89.418.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 posiciones (embeddings sinusoidales); pares de entrenamiento limitados a 128 piezas por lado |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en), luganda (lg) |
| Licencia | TODO (sin definir; el autor advierte de que debe comprobarse antes las licencias del dataset inglés, del modelo NLLB base, de tulati y de SALT) |
| Formato de pesos | safetensors (`model.safetensors`, float32) |
| Tokenizador | SentencePiece unigram compartido, 32.000 piezas, preserva mayúsculas, separa dígitos (`spm.model`) |
| Libreria | PyTorch (modelo personalizado, no compatible con `AutoModel`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder pre-LN convencional con 6 capas en cada bloque, dimensión de modelo 640, 8 cabezas de atención y FFN de 2560 unidades con activación GELU. Los embeddings de entrada, los del decoder y la proyección de salida están atados (weight tying), lo que contribuye a mantener el recuento en 89M de parámetros. El tokenizador es un SentencePiece unigram compartido entre ambos idiomas con 32.000 piezas, que preserva mayúsculas y separa los dígitos. La dirección de traducción se indica con un token de prefijo.

El entrenamiento se desarrolló en dos fases. Primero, un preentrenamiento sobre el dataset `tulati`, con aproximadamente 1,5 millones de pares tras el filtrado, usados en ambas direcciones durante 5 épocas y 19.825 pasos de optimizador en una única GPU Kaggle T4 en fp16. El lado inglés proviene del pool completo de `agentlans/high-quality-english-sentences`, mientras que el lado luganda fue generado por traducción automática. Después, un afinamiento sobre el split de entrenamiento de SALT, compuesto por traducciones humanas. La model card no documenta el uso de RLHF ni DPO.

## Capacidades

- Traducción bidireccional inglés-luganda y luganda-inglés con un único modelo, seleccionando la dirección mediante los prefijos `eng2lug` y `lug2eng`.
- Traducción de frases sueltas y de listas de frases (la función `translate` acepta una cadena o una lista).
- Decodificación por beam search configurable (beam 4 por defecto).
- Traducción de párrafos completos, aunque con degradación de calidad observable en textos largos.
- Preservación de mayúsculas y separación de dígitos gracias al tokenizador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente seq2seq de traducción.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Traducción de documentación comunitaria y material educativo al luganda: el modelo traduce párrafos completos con beam 4 y un contexto de 256 posiciones, adecuado para textos de extensión moderada como guías o folletos.
- Localización de interfaces y contenido web: al preservar mayúsculas y separar dígitos, puede integrarse en pipelines de localización para cadenas cortas y frases de UI, con revisión humana posterior.
- Subtitulado y traducción de contenido audiovisual de bajo volumen: la traducción frase a frase con beam search encaja en flujos donde se procesan segmentos individuales de subtítulos.
- Atención al cliente en luganda: permite traducir consultas de usuarios lugandahablantes al inglés para que un sistema o agente humano las procese, y devolver la respuesta traducida al luganda.
- Investigación lingüística sobre lenguas de bajos recursos: sirve como línea base reproducible (89M de parámetros, BLEU documentado en SALT) para experimentos de traducción de luganda.
- Despliegue en hardware modesto: con 0,5 GB de pesos en float32, puede ejecutarse en CPU o en GPUs de consumo para traducción por lotes de volúmenes pequeños o medianos.
- Generación de datos sintéticos paralelos: puede usarse para ampliar corpus inglés-luganda en proyectos de investigación, siempre con control de calidad humano.

## Benchmarks y rendimiento

Resultados en los conjuntos SALT traducidos por humanos (beam 4, una referencia por frase, sacreBLEU). El test es la métrica principal; el dev se usó para seleccionar el checkpoint y es ligeramente optimista.

| Split | Dirección | Frases | BLEU | chrF++ |
|---|---|---|---|---|
| test | Inglés → Luganda | 500 | 27,5 | 57,2 |
| test | Luganda → Inglés | 500 | 34,4 | 55,3 |
| dev | Inglés → Luganda | 500 | 29,0 | 58,4 |
| dev | Luganda → Inglés | 500 | 33,8 | 55,7 |

Comparación con el modelo profesor y con la base preentrenada:

| Inglés → Luganda, SALT test | BLEU | chrF |
|---|---|---|
| `Sunbird/translate-nllb-1.3b-salt` (profesor) | 30,4 | 63,2 |
| `nami_finetuned` | 27,5 | 61,1 |
| `nami` (base preentrenada, antes del afinamiento SALT) | 24,8 | 59,0 |

| Luganda → Inglés, SALT test | BLEU | chrF++ |
|---|---|---|
| `nami` (base preentrenada) | 26,1 | 47,9 |
| `nami_finetuned` | 34,4 | 55,3 |

El autor advierte de que, con 500 frases, las diferencias de 1 a 2 BLEU están dentro del ruido. Las cifras del profesor provienen de la documentación de tulati y no se registran sus ajustes de decodificación; el chrF del profesor es chrF plano (sin n-gramas de palabras).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (0,5 GB de pesos más overhead de activaciones); en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: el modelo se entrenó en una Kaggle T4 (16 GB) en fp16; para inferencia basta una T4, una RTX 3060 o superior. También puede ejecutarse en CPU para lotes pequeños.
- Cabe en cualquier GPU de consumo actual; no requiere A100 ni H100.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo PyTorch personalizado que se carga con la clase `Translator` incluida en el repositorio. Requiere `torch`, `sentencepiece`, `safetensors` y `huggingface_hub`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BLEU EN→LG (SALT test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nami_finetuned` | 89M | 256 | 27,5 | TODO (sin definir) | Hugging Face, código PyTorch personalizado |
| `Sunbird/translate-nllb-1.3b-salt` | 1.300M | No disponible | 30,4 | No disponible en la información | Hugging Face (modelo profesor) |
| `nami` (base preentrenada) | 89M | 256 | 24,8 | No disponible en la información | Hugging Face |

El modelo profesor, con más de 14 veces los parámetros, obtiene 2,9 BLEU más en inglés-luganda, mientras que `nami_finetuned` supera ampliamente a su base preentrenada en luganda-inglés (34,4 frente a 26,1 BLEU).

## Limitaciones y advertencias

- Licencia sin definir (TODO): el autor advierte explícitamente de que debe comprobarse la licencia del dataset inglés, del modelo NLLB que generó el lado luganda, de tulati y de SALT antes de cualquier uso comercial. No se debe asumir uso comercial permitido.
- El lado luganda de los datos de preentrenamiento es traducción automática, lo que puede propagar errores y sesgos del modelo generador.
- Riesgo de alucinación y de traducciones incorrectas: los ejemplos de la model card muestran errores como traducir "fashion industry" por "fashion stadium" o introducir fallos gramaticales en párrafos largos ("It everyone away from support to our schools").
- Contexto limitado a 256 posiciones y pares de entrenamiento de 128 piezas por lado: los textos largos pueden truncarse o degradar la calidad.
- Solo cubre inglés y luganda; no es multilingüe.
- No es compatible con la librería `transformers` ni con herramientas estándar de despliegue; requiere cargar código personalizado del repositorio, lo que añade fricción de integración y superficie de riesgo.
- Con 500 frases de evaluación, las diferencias de 1 a 2 BLEU están dentro del ruido; las métricas deben interpretarse con cautela.
- El repositorio tiene 124 descargas y 0 likes, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amDANIEL2024/nami_finetuned
- Modelo base preentrenado: https://huggingface.co/amDANIEL2024/nami
- Dataset tulati: https://huggingface.co/datasets/amDANIEL2024/tulati
- Dataset de frases en inglés: https://huggingface.co/datasets/agentlans/high-quality-english-sentences
- Modelo profesor: https://huggingface.co/Sunbird/translate-nllb-1.3b-salt
