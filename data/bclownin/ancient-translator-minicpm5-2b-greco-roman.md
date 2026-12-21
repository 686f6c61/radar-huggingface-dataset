# bclownin/ancient-translator-minicpm5-2b-greco-roman

## Resumen

Ancient Translator — MiniCPM5-2B Greco-Roman (`E7 v3 P0c`) es un checkpoint de investigación de traducción automática de 2,52 mil millones de parámetros, desarrollado por el usuario bclownin, especializado en traducción en seis direcciones entre latín clásico (`la`), griego antiguo (`grc`) e inglés (`en`). Se construye a partir del modelo base `openbmb/MiniCPM5-2B` mediante un proceso de dos fases: un preentrenamiento continuado (CPT) sobre corpus greco-romano y un ajuste fino con LoRA posteriormente fusionado en BF16.

El modelo resuelve la traducción entre idiomas clásicos y lenguas modernas, un nicho poco cubierto por los modelos generalistas. Su relevancia radica en ser un baseline reproducible con licencia Apache-2.0 y libre de derechos, orientado a investigación filológica y a la generación de corpus, aunque el propio autor advierte explícitamente de que no está cualificado para producción ni para generación de corpus sintéticos sin supervisión. La arquitectura es un transformer estándar tipo `LlamaForCausalLM` de 42 capas, con `hidden_size` de 2048 y vocabulario de 130.560 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo `LlamaForCausalLM` (42 capas, `hidden_size=2048`) |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenamiento con `block_size=1024` y `max_length=1536` en SFT) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Griego antiguo (`grc`), latin clasico (`la`), ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (BF16 fusionado, `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-2B`, un transformer causal estándar con 42 capas, `hidden_size=2048` y vocabulario de 130.560 tokens, que se carga nativamente con `transformers` sin `trust_remote_code`. El entrenamiento se dividió en dos fases. La fase 1 consistió en un preentrenamiento continuado (CPT) de 2.195 pasos sobre 17.981.440 tokens objetivo con `block_size=1024`, BF16 de parámetros completos y `AdamW8bit`, alcanzando una pérdida final de 2,6442. La composición del corpus fue 42,00% latín clásico primario (7.552.691 tokens), 40,62% griego clásico primario (7.303.480 tokens), 12,00% diálogo antiguo atestiguado de retención (2.157.568 tokens), 2,83% estudios de lengua y gramáticas (508.692 tokens), 1,49% anclas literarias e históricas en inglés (267.866 tokens) y 1,06% separadores `<eos>`.

La fase 2 aplicó un ajuste fino LoRA en seis direcciones (`E7 v3 P0c`) con `r=24`, `lora_alpha=48`, `lora_dropout=0.05` sobre las proyecciones `q/k/v/o/gate/up/down`, entrenado sobre 63.640 filas supervivientes por época con `max_length=1536`. El conjunto incluyó 14.309 pares clásicos `lat<->en` de 77 obras romanas, pares `grc<->en` y 941 pares históricos únicos `grc<->lat`. Se seleccionó el checkpoint de la época 4 (`best_macro_6dir_dev_chrf2 = 32.99`, `agg_dev_loss = 1.9514`; la pérdida de validación más baja fue 1.9188 en la época 3) y se fusionó en los pesos del CPT en BF16 sobre CPU mediante `merge_and_unload()`. Se realizó una auditoría de memorización literal bajo Apache-2.0 con resultado favorable: 0,717% (11 de 1.534 generaciones evaluadas) por debajo del umbral del 5,0%.

## Capacidades

- Traducción en seis direcciones entre latín clásico, griego antiguo e inglés: `lat->en`, `grc->en`, `en->lat`, `en->grc`, `grc->lat` y `lat->grc`.
- Generación de texto en registro académico y filológico en inglés, y en registro ciceroniano o de alto imperio para el latín.
- Producción de griego antiguo en UTF-8 politónico.
- Traducción directa entre las dos lenguas clásicas sin pasar por inglés (`grc<->lat`).
- Instrucciones mediante plantilla de chat integrada de MiniCPM5 con etiquetas think desactivadas (`enable_thinking=False`).
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Investigación filológica y edición crítica: traducción asistida de pasajes latinos o griegos a inglés académico para cotejo con traducciones publicadas, usando la dirección `lat->en` o `grc->en` con salida controlada por plantilla.
- Creación de borradores de traducción para revisión humana: generación de una primera versión `en->lat` en registro ciceroniano que un filólogo revisa y corrige, aprovechando la indicación explícita de "non verbum pro verbo".
- Estudio comparado de textos bilingües greco-latinos: la dirección directa `grc->lat` permite generar versiones latinas de pasajes griegos para análisis de tradición y estilo.
- Docencia de lenguas clásicas: generación de ejercicios de traducción `en->grc` o `en->lat` con solución de referencia, siempre con supervisión del profesorado.
- Benchmarking de traducción de lenguas de bajos recursos: el checkpoint sirve como baseline reproducible Apache-2.0 para comparar métodos de ajuste en el dominio greco-romano.
- Prototipado de pipelines de corpus: extracción de traducciones preliminares sobre corpus de dominio clásico, con filtrado humano obligatorio dado el aviso del autor sobre generación sintética no supervisada.
- Análisis de corpus históricos: normalización de citas latinas o griegas dispersas en documentos en inglés para su catalogación.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre un conjunto de test retenido de seis direcciones (`N=200` por dirección, `max_new_tokens=256`):

| Direccion | chrF2 (IC 95% cluster) | chrF++ | chrF2 sin bucle (n/200) | Bucles | Corte a 256 tokens | Pureza |
|---|---:|---:|---:|---:|---:|---:|
| `lat -> en` | 40,96 [36,21; 45,22] | 39,22 | 42,01 (189) | 11 | 4 | 94,5% |
| `grc -> en` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales del autor: `best_macro_6dir_dev_chrf2 = 32.99` y `agg_dev_loss = 1.9514` en la época 4 del ajuste LoRA. La auditoría de memorización literal registró 0,717% (11/1.534) de generaciones con solapamiento de 8 o más palabras con los 8-gramas indexados del conjunto de entrenamiento SFT. En la auditoría filológica a ciegas del 17 de diciembre de 2026, el checkpoint obtuvo 0/12 usables tal cual en `en->lat` y 0/10 usables en `lat->en`, pese a los chrF2 de corpus de 33,33 y 40,96 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5-6 GB de pesos más el overhead de activaciones y caché KV; el tamaño del repositorio es de 5,0 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con `device_map="auto"`; A100, H100 o L40S para mayor throughput.
- Compatibilidad con GPU de consumo: cabe en RTX 3090, RTX 4080, RTX 4090 y, con cuantización no documentada, potencialmente en GPUs de 6-8 GB; el autor no publica versiones cuantizadas.
- Opciones de despliegue: `transformers` nativo (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ancient Translator MiniCPM5-2B Greco-Roman | 2,52B | No disponible | `grc`, `la`, `en` | Apache-2.0 | Hugging Face (checkpoint de investigacion) |
| Modelo base `openbmb/MiniCPM5-2B` | 2,52B | No disponible | Multilingue general | Apache-2.0 | Hugging Face |
| Traductores comerciales (DeepL) | No disponible | No disponible | Multilingue moderno, sin griego antiguo ni latin clasico documentados | Propietaria | API / web |

El modelo base comparte arquitectura y licencia, pero no está especializado en lenguas clásicas. Los traductores comerciales como DeepL no documentan soporte para griego antiguo ni latín clásico en la información disponible.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor advierte explícitamente de que no está cualificado para producción ni para generación de corpus sintéticos sin supervisión.
- Auditoría filológica a ciegas con 0/12 usables en `en->lat` y 0/10 en `lat->en`, pese a chrF2 de corpus de 33,33 y 40,96; las métricas de corpus no reflejan la usabilidad real de las traducciones.
- Bucles de generación detectados: 11 bucles en `lat->en` sobre 200 muestras, con 4 cortes al límite de 256 tokens.
- Riesgo de alucinación y de memorización literal: aunque la auditoría de memorización pasó con 0,717%, existe riesgo de reproducir fragmentos de las fuentes de entrenamiento.
- Cobertura limitada a tres idiomas (`grc`, `la`, `en`); no se documenta soporte para otras lenguas clásicas ni modernas.
- Longitud de contexto no documentada; el entrenamiento usó `block_size=1024` y `max_length=1536`, por lo que pasajes largos pueden degradar la calidad.
- Licencia Apache-2.0: permite uso comercial, pero el aviso del autor sobre idoneidad debe tenerse en cuenta en cualquier despliegue.
- Requiere `max_new_tokens >= 512` para entradas de longitud de pasaje y `enable_thinking=False` en la plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/bclownin/ancient-translator-minicpm5-2b-greco-roman
- Informe técnico (actualización diciembre 2026): https://huggingface.co/bclownin/ancient-corpus-technical-report
- Repositorio de investigación: https://github.com/b-clown-code/ancient-text-research
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
