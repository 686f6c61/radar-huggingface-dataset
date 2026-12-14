# edededdy/dilmac-tr-en-28m

## Resumen

Dilmaç 28M es un modelo de traducción automática neuronal turco→inglés de 28,1 millones de parámetros, desarrollado por el usuario edededdy y publicado bajo licencia Apache-2.0. Se trata de un transformer encoder-decoder compacto (8 capas de encoder y 2 de decoder) con vocabulario BPE compartido de 24.000 tokens, diseñado específicamente para traducción a nivel de frase con entradas de hasta 128 tokens. El modelo se presenta como una alternativa ligera y totalmente offline, capaz de ejecutarse en CPU de portátil y en GPU integradas.

Su relevancia radica en la combinación de tamaño reducido (112 MB en fp32, 56 MB en bf16) con resultados competitivos para su escala: 56,76 chrF++ en FLORES-200 devtest, un benchmark estándar de traducción multilingüe. Incluye su propia arquitectura personalizada (`modeling_dilmac.py` y `configuration_dilmac.py`, unas 300 líneas de PyTorch), por lo que requiere `trust_remote_code=True` y no utiliza la API `generate()` ni `pipeline()` de transformers. El modelo tiene una dirección única (turco→inglés); para la dirección inversa existe `dilmac-en-tr-28m` con la misma arquitectura y vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 2 capas decoder) |
| Parametros totales | 28,1M (18,9M excluyendo embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Nivel de frase, hasta 128 tokens de entrada |
| Tipos de cuantizacion | fp32, bf16 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Vocabulario | BPE de 24.000 tokens compartido entre inglés y turco |
| Direccion | Turco → Inglés (unidireccional) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder asimétrica, con 8 capas en el encoder y solo 2 en el decoder, lo que reduce el coste computacional en la fase de decodificación. El vocabulario BPE de 24.000 tokens es compartido entre ambos idiomas, lo que permite una representación eficiente de las dos lenguas. La implementación es código PyTorch personalizado incluido en el repositorio (aproximadamente 300 líneas en `modeling_dilmac.py` y `configuration_dilmac.py`), lo que implica que el modelo no es compatible con la API estándar `generate()` ni con `pipeline()` de transformers; la traducción se realiza mediante el método `model.translate()`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que los hiperparámetros de decodificación por defecto (num_beams=4, no_repeat_ngram_size=4, max_length_ratio=1.5, length_penalty=1.0) fueron ajustados sobre el modelo inglés→turco y no se han reajustado para esta dirección. Se ofrece decodificación greedy (num_beams=1, aproximadamente 3× más rápida pero con ~1,5 chrF++ menos) y beam search con 4 haces.

## Capacidades

- Traducción automática turco→inglés a nivel de frase, con soporte para procesamiento por lotes (batch_size configurable, por defecto 32, con ordenación interna por longitud).
- Entrada de hasta 128 tokens de origen por frase.
- Decodificación con beam search (4 haces por defecto) o greedy, con control de repeticiones mediante `no_repeat_ngram_size` y límite de longitud proporcional (`max_length_ratio`).
- Ejecución totalmente offline, sin dependencias de red ni APIs externas.
- Inferencia en fp32 y bf16, con calidad equivalente según el autor y mayor velocidad en bf16.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo especializado exclusivamente en traducción.

## Casos de uso

- Traducción de documentación técnica y manuales de turco a inglés: el modelo procesa frases de hasta 128 tokens con beam search de 4 haces, adecuado para documentación con frases bien delimitadas; su tamaño permite ejecutarlo en cualquier portátil sin GPU dedicada.
- Localización de interfaces y textos de producto: con ~28 frases por segundo en CPU bf16 o ~75 en GPU integrada bf16, puede traducir catálogos de cadenas de UI en lotes de forma rápida y offline, integrándose en pipelines de CI/CD sin coste de API.
- Procesamiento de correos y mensajes de atención al cliente en turco: al ser un modelo de nivel de frase, se puede segmentar el texto en frases y traducir cada una por lotes, facilitando la revisión por agentes humanos que no hablan turco.
- Subtitulado y traducción de transcripciones: la velocidad de ~130 frases/s en greedy sobre GPU integrada permite traducir transcripciones largas segmentadas en frases con latencia baja en entornos locales.
- Análisis de corpus y minería de datos en turco: investigadores que necesiten convertir grandes volúmenes de texto turco a inglés para su posterior procesamiento con modelos de análisis pueden usar el modelo en modo batch offline, evitando enviar datos a servicios en la nube.
- Traducción en entornos con restricciones de privacidad o conectividad: al ejecutarse completamente offline y ocupar 56 MB en bf16, es adecuado para despliegues en dispositivos sin conexión o con requisitos de confidencialidad de datos.
- Prototipado y evaluación de sistemas de traducción: su licencia Apache-2.0 y su reducido tamaño lo hacen útil como línea base o componente en experimentos de investigación sobre traducción turco-inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con sacrebleu, chrF++ (word_order=2) y BLEU (tokenización 13a):

| Conjunto de test | Frases | Greedy chrF++ / BLEU | Beam 4 chrF++ / BLEU | Beam 4 (bf16) chrF++ / BLEU |
|---|---|---|---|---|
| FLORES-200 devtest | 1.012 | 55,47 / 29,65 | 56,76 / 31,77 | 56,81 / 31,74 |
| WMT17 newstest2017 | 3.006 | 47,30 / 21,90 | 48,92 / 23,76 | 49,00 / 23,88 |
| NTREX-128 | 1.997 | 47,39 / 20,29 | 48,97 / 22,61 | 48,93 / 22,51 |

Velocidad medida en un portátil con lotes de 64 frases turco→inglés:

| Dispositivo | Greedy | Beam 4 |
|---|---|---|
| AMD Radeon 890M (GPU integrada), fp32 | ~130 frases/s | ~47 frases/s |
| AMD Radeon 890M (GPU integrada), bf16 | no disponible | ~75 frases/s |
| CPU de portátil, bf16 | no disponible | ~28 frases/s |

El autor advierte de que estos resultados no deben compararse con los del modelo inglés→turco, ya que las puntuaciones contra referencias en inglés y en turco están en escalas diferentes.

## Requisitos de hardware

- VRAM estimada para inferencia: 112 MB en fp32 y 56 MB en bf16 para los pesos; el consumo total en GPU es mínimo y cabe en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en GPU integradas como la AMD Radeon 890M y en cualquier GPU consumer (RTX 4090, etc.) con holgura.
- Cabe en GPU consumer y en CPU de portátil: el autor confirma ejecución en CPU de portátil a ~28 frases/s en bf16 con beam 4.
- Opciones de despliegue: el modelo usa arquitectura personalizada con `trust_remote_code=True` y método `translate()`, por lo que no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama; se despliega con la librería transformers estándar. Existen pesos en formato ONNX en el repositorio.
- Latencia y throughput: ~130 frases/s en greedy y ~47 frases/s en beam 4 sobre GPU integrada AMD Radeon 890M en fp32; ~75 frases/s en beam 4 con bf16; ~28 frases/s en CPU bf16 con beam 4.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el propio autor menciona el modelo `dilmac-en-tr-28m` (misma arquitectura y vocabulario, dirección inversa), pero no se ofrecen métricas comparables entre ambos. No se han publicado comparativas con otros modelos de traducción turco-inglés de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce turco→inglés; para la dirección inversa debe usarse `dilmac-en-tr-28m`.
- Nivel de frase: la entrada está limitada a 128 tokens de origen; textos más largos deben segmentarse en frases, lo que puede degradar la coherencia entre frases.
- Los hiperparámetros de decodificación por defecto se ajustaron sobre el modelo inglés→turco y no se han reajustado para esta dirección.
- El autor documenta errores en los ejemplos: omisión de matices ("drops 'to be homicide'") y traducciones imprecisas ("4-month-old mice" traducido como "four months of mice"), lo que indica riesgo de pérdida de información y alucinación en frases complejas.
- Las puntuaciones de benchmarks son declaradas por el autor y no están verificadas (`verified: false`).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe revisarse `modeling_dilmac.py` y `configuration_dilmac.py` antes de usarlo en producción.
- No es compatible con `generate()`, `pipeline()`, vLLM, TGI ni llama.cpp; la integración debe hacerse a través de la API `translate()` del modelo.
- No se dispone de información sobre sesgos conocidos, composición del dataset de entrenamiento ni evaluación en dominios específicos.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo de 28M parámetros con resultados modestos en dominios complejos, conviene validar su calidad en el dominio de aplicación antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edededdy/dilmac-tr-en-28m
- Modelo dirección inversa (inglés→turco): https://huggingface.co/edededdy/dilmac-en-tr-28m
- Repositorio de sacrebleu (herramienta de evaluación citada): https://github.com/mjpost/sacrebleu
