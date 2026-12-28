# EvolutiveX/opus-mt-tc-big-en-es-ct2-int8

## Resumen
`opus-mt-tc-big-en-es-ct2-int8` es una conversión a CTranslate2 con cuantización int8 del modelo de traducción automática OPUS-MT `opus-mt-tc-big-en-es` de Helsinki-NLP, un transformer Marian entrenado en el marco del Tatoeba Translation Challenge (checkpoint `eng-spa`, `opusTCv20210807+bt_transformer-big_2022-03-13`). Lo publica el usuario EvolutiveX como obra derivada sin reentrenamiento: solo cambia el formato de pesos y aplica cuantización entera de 8 bits.

La ficha es relevante porque ofrece una variante lista para servidores de traducción en producción (CTranslate2, librería del ecosistema OpenNMT) con un repositorio de apenas 0,2 GB, lo que reduce drásticamente los requisitos de memoria y latencia frente al checkpoint original en formato Marian `.npz`. Está pensada para integrarse en el proyecto EvolutiveX Voice-InterConnector, pero sirve para cualquier pipeline de traducción inglés-español de alta concurrencia.

Se trata de un modelo solo de traducción (pipeline `translation`), unidireccional en→es, con vocabulario compartido SentencePiece de 32 000 piezas y sin token de idioma de origen en la entrada, ya que el modelo original está especializado en un único par.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer encoder-decoder Marian (MarianMT, variante "big") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (depende de la segmentación SentencePiece; el original se entrenó con secuencias típicas de Marian, sin valor publicado en la información disponible) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | inglés (en) y español (es); traducción solo en→es |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`, `shared_vocabulary.json`, `config.json`) más `source.spm` y `target.spm` (SentencePiece) |

## Arquitectura y entrenamiento
El modelo base es un Marian transformer encoder-decoder de la serie `tc-big` de Helsinki-NLP, entrenado sobre el corpus compilado en el Tatoeba Translation Challenge (`opusTCv20210807+bt_transformer-big_2022-03-13`) con backtranslation (`+bt`) y datos de OPUS de agosto de 2021. La tokenización usa un vocabulario compartido SentencePiece de 32 000 unidades (`spm32k-spm32k`). No hay datos públicos en la información disponible sobre el número exacto de parámetros, el volumen de tokens de entrenamiento ni si se empleó RLHF o DPO; estos extremos no los detalla la model card.

La conversión se realizó con CTranslate2 4.9.4 mediante `ct2-marian-converter`, copiando los ficheros `source.spm` y `target.spm` junto al modelo convertido. Según la model card, la conversión es reproducible byte a byte con esa versión. La cuantización int8 reduce el tamaño del checkpoint a 0,2 GB en el repositorio y permite inferencia CPU y GPU con menor huella de memoria. La model card advierte de que una futura versión de CTranslate2 que rompa el formato exigiría reconvertir el modelo original y publicar una nueva revisión.

## Capacidades
- Traducción automática de inglés a español, palabra a palabra/segmento a segmento.
- Salida condicionada solo por texto fuente en inglés; no requiere indicación de idioma.
- Integración directa con CTranslate2, que soporta ejecución en CPU y GPU con cuantizaciones int8.
- Tokenización incluida (`source.spm`, `target.spm`) para reproducir el preprocesado del origen.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No dispone de modo de razonamiento explícito (no hay etiquetas think).
- No dispone de visión, audio ni generación multimodal.
- Capacidad multilingüe limitada al par en↔es (solo dirección directa en→es).

## Casos de uso
- Traducción de documentación técnica y README de repositorios: al ser un modelo int8 de 0,2 GB puede servir en GPU compartidas y traducir lotes de ficheros Markdown en pipelines CI/CD sin consumir memoria resaltante.
- Localización de interfaces y textos de producto: el par en→es con vocabulario de 32 000 piezas cubre terminología general y de software; su throughput alto permite traducir miles de cadenas de i18n en minutos.
- Atención al cliente multilingüe: puede traducir mensajes entrantes de usuarios en inglés antes de pasarlos al modelo de chat español y traducir las respuestas de vuelta.
- Post-edición de subtítulos o transcripciones: integrado en pipelines de ASR (por ejemplo, Whisper) para obtener transcripciones en español a partir de audio inglés.
- Traducción de correos y formularios en plataformas SaaS: despliegue con CTranslate2 + FastAPI en un contenedor ligero con CPU, útil para empresas con requisitos de confidencialidad.
- Generación de contenido editorial: primera pasada de traducción para artículos y notas de prensa que después revisa un editor humano.
- Interoperabilidad con Voice-InterConnector: caso de uso declarado por el autor, donde el modelo actúa como puente en→es dentro de un sistema de comunicación por voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta métricas BLEU, chrF, COMET ni comparaciones cuantitativas del modelo base ni de la conversión int8.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,2 GB de pesos int8 más overhead de activaciones; en la práctica cabe holgadamente en tarjetas con 4 GB o más y también se ejecuta en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A10, A100, H100) es suficiente; el modelo es tan pequeño que la latencia está dominada por el overhead de lanzamiento, no por el cómputo.
- Cabe en GPU de consumo: sí, en cualquier RTX/RX moderna y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: CTranslate2 (librería nativa), `ctranslate2` vía Python, servidor `ct2`/`CTranslate2` server propio, integración con `faster-whisper`-style wrappers y con OpenNMT-py/OpenMT; no es compatible con llama.cpp, Ollama ni TGI porque el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; CTranslate2 declara aceleraciones típicas de 2-4x frente a inferencia PyTorch para transformers Marian con int8, pero no se aportan cifras concretas de este modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EvolutiveX/opus-mt-tc-big-en-es-ct2-int8` | Marian transformer big, int8 | ~0,2 GB en repo | no disponible | CC-BY 4.0 | Hugging Face, CTranslate2 |
| `Helsinki-NLP/opus-mt-tc-big-en-es` | Marian transformer big, fp32 | varios cientos de MB (no especificado) | no disponible | CC-BY 4.0 | Hugging Face, formato original |
| `Helsinki-NLP/opus-mt-en-es` | Marian transformer base | decenas de millones de parámetros (no especificado) | no disponible | CC-BY 4.0 | Hugging Face |
| Modelos NMT de gran escala tipo NLLB-200 distilled (600M) | transformer encoder-decoder multilingüe | ~600M parámetros | 512 tokens típicos | CC-BY-NC 4.0 | Hugging Face |

La ventaja diferencial de la variante CTranslate2 int8 es la mínima huella de memoria y la compatibilidad con el motor de inferencia optimizado CTranslate2, a costa de no ser interoperable con herramientas basadas en transformers directamente. Frente a `Helsinki-NLP/opus-mt-en-es` (modelo base más pequeño), la variante `tc-big` se entrenó con más datos y backtranslation, y suele obtener mayores puntuaciones en calidad de traducción. Frente a NLLB-200, este modelo no es multilingüe, pero su licencia (CC-BY 4.0) permite uso comercial sin las restricciones NC.

## Limitaciones y advertencias
- Riesgo de alucinación léxica en traducción: los modelos Marian pueden omitir o inventar segmentos cuando la entrada es muy larga o ambigua; conviene validar longitud de salida y aplicar control de calidad automático.
- Sesgos de género y demográficos heredados del corpus OPUS/Tatoeba, sin mitigaciones documentadas.
- Solo admite la dirección inglés → español: no traduce español → inglés, ni otros idiomas.
- Sin token de idioma de origen, por lo que la entrada debe ser estrictamente inglés; texto mezclado o en otro idioma degradará la salida.
- La cuantización int8 introduce una pérdida de calidad típica de 0,2-0,5 puntos BLEU frente al modelo original, aunque no se reportan mediciones en esta ficha.
- La licencia CC-BY 4.0 exige atribución a Helsinki-NLP, OPUS-MT y al Tatoeba Translation Challenge al redistribuir o publicar resultados derivados.
- Al ser una conversión de un modelo preexistente, el soporte y la evolución dependen del autor de la conversión; el propio autor advierte que versiones futuras de CTranslate2 incompatibles requerirán reconvertir.
- Longitud máxima de entrada no documentada; para documentos largos conviene segmentar en frases.
- No soporta `safetensors`, GGUF ni `transformers` estándar sin conversión previa.

## Enlaces
- [Repositorio del modelo en Hugging Face](https://huggingface.co/EvolutiveX/opus-mt-tc-big-en-es-ct2-int8)
- [Modelo base en Hugging Face: Helsinki-NLP/opus-mt-tc-big-en-es](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es)
- [Checkpoint original Tatoeba-MT eng-spa](https://object.pouta.csc.fi/Tatoeba-MT-models/eng-spa/opusTCv20210807+bt_transformer-big_2022-03-13.zip)
- [Repositorio Tatoeba Translation Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge)
- [Repositorio OPUS-MT](https://github.com/Helsinki-NLP/Opus-MT)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
- [Proyecto EvolutiveX Voice-InterConnector](https://github.com/EvolutiveX/Voice-InterConnector)
- [Licencia CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)
