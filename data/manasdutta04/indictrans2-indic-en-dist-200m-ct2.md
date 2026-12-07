# manasdutta04/indictrans2-indic-en-dist-200M-ct2

## Resumen

IndicTrans2 indic-en (destilado, 200M) en formato CTranslate2 es una conversión del modelo de traducción automática de AI4Bharat, empaquetada por manasdutta04 con pesos cuantizados a 8 bits (211 MB). El modelo original forma parte de la familia IndicTrans2, publicada en 2023 y entrenada para traducir entre inglés y las 22 lenguas programadas de la India. Esta versión concreta traduce únicamente en la dirección indic-inglés y está optimizada para inferencia en CPU: según la model card, procesa una frase en aproximadamente 0,1-0,2 segundos en un portátil.

La relevancia de esta conversión es práctica: el checkpoint original de Hugging Face depende de PyTorch y de un pipeline específico (IndicProcessor), mientras que este paquete usa CTranslate2, un motor de inferencia ligero que permite desplegar traducción multilingüe india sin GPU. El repositorio ocupa 0,2 GB e incluye el binario del modelo, las configuraciones y los modelos SentencePiece de origen y destino.

Arquitectónicamente es un transformer pre-norm de 18 capas de encoder y 18 de decoder, con vocabularios separados para fuente y destino, layer norm sobre los embeddings y posiciones sinusoidales desplazadas en 2. La licencia MIT del modelo original se mantiene en esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder pre-norm (18+18 capas), layer norm sobre embeddings, embeddings escalados, posiciones sinusoidales desplazadas en 2, vocabularios fuente y destino separados |
| Parámetros totales | 200M (modelo destilado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (8 bits) en CTranslate2 |
| Idiomas soportados | inglés y las 22 lenguas programadas de la India (dirección indic-inglés) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `source_vocabulary.json`, `target_vocabulary.json`) más SentencePiece (`model.SRC`, `model.TGT`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder pre-norm con 18 capas en cada torre. Emplea layer norm sobre los embeddings, embeddings escalados, codificación posicional sinusoidal con desplazamiento de 2 y vocabularios independientes para fuente y destino. La conversión a CTranslate2 se realizó mapeando esta arquitectura directamente sobre la especificación Transformer de CTranslate2, leyendo el checkpoint de Hugging Face con el cargador weights-only de PyTorch y cuantizando a int8.

El modelo original es la variante destilada de 200M de IndicTrans2, entrenada por AI4Bharat para traducción entre inglés y las 22 lenguas programadas de la India. La model card de esta conversión no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al paper original de IndicTrans2 (Gala et al., 2023), no reproducido aquí. El flujo de uso requiere anteponer las etiquetas de idioma FLORES (por ejemplo `eng_Latn`, `hin_Deva`) a los tokens SentencePiece y, para lenguas en escritura brahmica, convertir el texto a devanagari antes de la tokenización y revertirlo después, tal como hace IndicProcessor en el modelo original.

## Capacidades

- Traducción automática de lenguas programadas de la India al inglés.
- Cobertura de las 22 lenguas programadas de la India más inglés, con etiquetas de idioma FLORES para seleccionar el par.
- Tokenización SentencePiece específica para fuente y destino, incluida en el repositorio.
- Inferencia en CPU con latencia de aproximadamente 0,1-0,2 segundos por frase según el autor.
- Cuantización int8 que reduce el peso a 211 MB, apta para entornos con poca memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de documentación técnica: el modelo convierte textos de lenguas indias al inglés para su revisión por equipos internacionales, con la ventaja de ejecutarse en CPU y no requerir infraestructura GPU.
- Localización de interfaces y contenido web: al ser un paquete CTranslate2 de 211 MB, puede integrarse en servicios backend ligeros que traduzcan cadenas de UI desde hindi, bengalí, tamil u otras lenguas al inglés en tiempo casi real.
- Procesamiento de atención al cliente: traducción de mensajes entrantes en lenguas indias a inglés para su enrutamiento o análisis por parte de agentes que solo operan en inglés, con latencia de décimas de segundo por frase.
- Moderación de contenido multilingüe: traducción previa al inglés de publicaciones en lenguas indias para aplicar clasificadores entrenados en inglés, aprovechando la cobertura de 22 lenguas.
- Investigación lingüística y corpus paralelos: generación de traducciones alineadas para estudios comparativos o para aumentar datasets de evaluación en lenguas con pocos recursos.
- Despliegue en dispositivos o entornos sin GPU: al funcionar con CTranslate2 en CPU, es adecuado para portátiles, servidores pequeños o contenedores con recursos limitados donde no cabe un modelo mayor.
- Pipelines de subtitulado o transcripción: traducción de segmentos cortos de audio transcritos en lenguas indias al inglés, dado el bajo coste por frase del modelo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo está pensado para CPU. En GPU, el peso int8 de 211 MB permite inferencia con muy poca memoria, aunque no se documentan cifras.
- GPU recomendadas: no disponible; el autor no especifica requisitos de GPU.
- Cabe en cualquier GPU consumer y en CPU de portátil, según la model card (0,1-0,2 s por frase en CPU).
- Opciones de despliegue: CTranslate2 (motor nativo del paquete), con integración posible en servidores Python mediante la API `ctranslate2.Translator`. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: aproximadamente 0,1-0,2 segundos por frase en CPU de portátil con `compute_type="int8"` y `beam_size=2`, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| IndicTrans2 indic-en dist 200M (CTranslate2, este) | 200M | no disponible | 22 lenguas indias + inglés (indic→en) | MIT | CTranslate2 int8 |
| IndicTrans2 indic-en dist 200M (original, ai4bharat) | 200M | no disponible | 22 lenguas indias + inglés (indic→en) | MIT | PyTorch / Hugging Face |
| IndicTrans2 indic-en dist 1B (original, ai4bharat) | 1B | no disponible | 22 lenguas indias + inglés (indic→en) | MIT | PyTorch / Hugging Face |

La comparación se limita a variantes de la misma familia porque la información disponible no incluye datos de rendimiento de alternativas externas. La diferencia principal frente al checkpoint original es el motor de inferencia y la cuantización: esta versión prioriza despliegue ligero en CPU a costa de la posible pérdida de precisión asociada al int8, no cuantificada en la información disponible.

## Limitaciones y advertencias

- Solo traduce en la dirección indic-inglés; no cubre inglés a lenguas indias.
- La cuantización int8 puede introducir pérdida de calidad respecto al checkpoint original en PyTorch; no se han publicado métricas que la cuantifiquen.
- Requiere preprocesado específico: etiquetas FLORES antepuestas y conversión a devanagari para escrituras brahmicas, con reversión posterior. Omitir este paso degrada la traducción.
- No se documentan sesgos conocidos del modelo destilado; al ser un modelo de traducción entrenado con corpus de AI4Bharat, hereda los sesgos de esos datos, no detallados aquí.
- Riesgo de alucinación en traducción: posible generación de contenido no presente en el texto fuente, especialmente en frases ambiguas o fuera de dominio.
- Longitud de contexto no documentada; no se recomienda para documentos largos sin segmentación previa.
- La licencia MIT permite uso comercial, pero conviene citar el paper original de IndicTrans2 según indica el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria documentada.
- Fecha de creación del repositorio indicada como 2026-12-07, dato que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/manasdutta04/indictrans2-indic-en-dist-200M-ct2
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Repositorio IndicTrans2 (AI4Bharat): https://github.com/AI4Bharat/IndicTrans2
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper: Gala et al., *IndicTrans2: Towards High-Quality and Accessible Machine Translation Models for all 22 Scheduled Indian Languages*, Transactions on Machine Learning Research, 2023.
