# julioalonzom/interpres-9b-v1

## Resumen

`interpres-9b-v1` es un modelo de traduccion especializado en latin escolastico medieval y moderno temprano hacia ingles, desarrollado por julioalonzom como fine-tuning de `Qwen/Qwen3.5-9B` (9.409.813.744 parametros). Forma parte del pipeline de traduccion Schola Thomistica / Vetera Novis y esta disenado para traducir parrafo a parrafo obras de Aquino, Escoto, Cayetano, Soto, Bañez, Torquemada, Alvarez, Juan de Santo Tomas (Poinsot) y Guillermo de la Mare.

El modelo opera en dos modos seleccionables por prompt: `markdown`, que preserva el formato Markdown de Vetera Novis (cursivas, negritas, encabezados) y la paridad exacta de notas al pie `^[footnote]`, y `plain`, traduccion academica de texto a texto sin Markdown ni notas. Su propuesta de valor es economica y de velocidad: el autor lo posiciona como un borrador de primera pasada de bajo coste (aproximadamente 1.316 tokens de salida por segundo en una L40S y unos 0,38 dolares por tratado de 300.000 palabras) que debe combinarse con triaje por log-probabilidad y revision humana o de modelos frontera, no como sustituto autonomo de estos ultimos.

La relevancia actual radica en que cubre un nicho poco atendido (traduccion de prosa escolastica densa con estructura editorial compleja) y publica una auditoria ciega honesta que documenta tanto sus fortalezas estructurales como sus errores graves de parsing latino, algo poco habitual en model cards de fine-tunings pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 18,8 GB) |
| Idiomas soportados | Latin (`la`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (LoRA, segun la referencia a un "40-step smoke LoRA" en la tabla de benchmarks) sobre `Qwen/Qwen3.5-9B`, un modelo base de 9,4 mil millones de parametros con soporte multimodal image-text-to-text segun los tags del Hub, aunque la pipeline declarada para este fine-tuning es `text-generation`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Un detalle tecnico destacable que el propio autor documenta es un efecto secundario del sobremuestreo (2x upsampling) de las traducciones de Peter Simpson: el modelo aprendio la peculiaridad lexica de traducir el termino escolastico `ratio` como "idea" (por ejemplo, `eiusdem rationis` como "of the same idea"), lo que incremento el chrF++ en +4,4 puntos sobre la *Ordinatio* pero genero penalizaciones mayores de terminologia en la auditoria MQM ciega. El modelo esta etiquetado como compatible con vLLM y con endpoints.

## Capacidades

- Traduccion de latin escolastico a ingles parrafo a parrafo, en dos modos: `markdown` (preserva formato y notas al pie) y `plain` (texto limpio).
- Preservacion estructural: 100% de paridad estructural y de notas al pie en el benchmark `interpres-bench v0`.
- Generacion de texto conversacional (`text-generation`, `conversational`).
- Soporte multilingue limitado a latin e ingles.
- Compatibilidad con vLLM y despliegue via endpoints.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Traduccion de primera pasada de tratados escolasticos: el modelo genera un borrador rapido (aproximadamente 1.316 tok/s en L40S, 0,38 dolares por 300.000 palabras) que luego se revisa con triaje por log-probabilidad y revision humana, reduciendo el coste frente a usar modelos frontera para todo el volumen.
- Edicion digital de textos con notas al pie: el modo `markdown` mantiene la paridad exacta de `^[footnote]` y el formato Vetera Novis, lo que permite integrar la salida directamente en pipelines de publicacion sin post-procesado manual de estructura.
- Traduccion de comentarios biblicos y sumas teologicas: obras como la *Summa* de Aquino o el *Correctorium* de Guillermo de la Mare se traducen por bloques con el modo `plain` para ediciones academicas limpias.
- Procesamiento por lotes de corpus completos: la velocidad y el coste por tratado lo hacen adecuado para digitalizar colecciones enteras de filosofia y teologia escolastica en un primer pase, con revision posterior de los bloques de baja confianza.
- Investigacion en humanidades digitales: permite generar traducciones alineadas de corpus latinos para analisis comparativo, busqueda semantica o construccion de datasets paralelos.
- Clasificacion y triaje de calidad: las log-probabilidades del modelo correlacionan con chrF++ (Spearman +0,5345, p < 1e-13), de modo que el 85% de bloques mas confiados promedia 77,62 chrF++ frente a 69,34 del 15% inferior, lo que permite priorizar la revision humana.

## Benchmarks y rendimiento

Resultados en `interpres-bench v0` (176 bloques publicos: 128 en modo markdown y 48 en modo plain, sobre 8 obras, incluidas 2 obras no vistas):

| Modelo | chrF++ (176) | human_open (n=44) | Post. Anal. no vista | De Anima no vista | Gate pass | Fuga de latin | Glosas no deseadas | Velocidad (tok/s) | Coste/300k palabras |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B (zero-shot) | 66,00 | 64,27 | — | — | 90,3% | 0,6% | 0,0% | 959 (A10) | 0,26 $ |
| Tower-Plus-9B (zero-shot) | 65,62 | 63,91 | — | — | 84,1% | 0,0% | 0,0% | 769 (L40S) | 0,66 $ |
| Qwen3-8B (zero-shot) | 66,14 | 64,14 | — | — | 94,9% | 0,0% | 0,0% | 1.798 (L40S) | 0,28 $ |
| Qwen3.5-9B (zero-shot) | 69,23 | 65,38 | 68,62 | 68,98 | 97,7% | 0,0% | 0,0% | 1.480 (L40S) | 0,34 $ |
| Qwen3.5-9B + LoRA 40 pasos | 74,11 | 68,34 | — | — | 100,0% | 0,0% | 0,0% | 1.314 (L40S) | 0,38 $ |
| **interpres-9b-v1** | **75,82** | **73,14** | **78,56** | **71,10** | **100,0%** | **0,0%** | **0,0%** | **1.316 (L40S)** | **0,38 $** |
| Gemini Helium (frontera, ciego) | 76,17 | 69,35 | 79,78 | 76,85 | 100,0% | 0,0% | 0,0% | API | — |
| Claude Sonnet 5.5 (frontera, ciego) | 76,54 | 69,81 | 77,64 | 77,79 | 100,0% | 0,0% | 0,0% | API | — |

Diferencia emparejada con bootstrap por cluster de obra (chrF++): frente a Qwen3.5-9B zero-shot, +7,29 (IC 95% [+5,51, +8,87], significativo, gana 157/176 bloques); frente a Gemini Helium, -0,35 (IC 95% [-2,75, +1,99], empate estadistico); frente a Claude Sonnet 5.5, -0,85 (IC 95% [-3,48, +1,55], empate estadistico).

Auditoria ciega GEMBA-MQM sobre 20 pasajes estratificados (juez Gemini Neon High, rubrica escolastica de 7 categorias; menor penalizacion es mejor):

| Modelo | Victorias por pares (de 20) | Menores (-1) | Mayores (-5) | Criticos (-25) | Penalizacion media MQM |
|---|---:|---:|---:|---:|---:|
| Gemini Helium | 17 | 7 | 0 | 0 | 0,35 |
| interpres-9b-v1 | 1 (+2 empates) | 26 | 16 | 3 | 9,05 |

El autor documenta errores mayores y criticos concretos: `tantum bonum` traducido como "only the good", `non modo nostro` como "not only into us", inversion de `Nec retractata ... Non retractata` y alucinacion de "Socrates" como sujeto no expreso en un pasaje doctrinal. El triaje por log-probabilidad detecto algunas de las peores traducciones, pero no las alucinaciones confiadas ni las inversiones de negacion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por tamano (9,4B parametros, repo de 18,8 GB en safetensors) se situa en la gama de GPUs profesionales de 24-48 GB en precision alta, aunque el dato no esta confirmado por el autor.
- GPU recomendadas segun los benchmarks: L40S (referencia de velocidad: 1.316 tok/s de salida) y A10 (medida para el modelo base de 4B).
- Cabe en GPU de consumo: no confirmado; no se publican datos de cuantizacion ni de despliegue en GPUs consumer.
- Opciones de despliegue: vLLM (etiquetado y soportado), `transformers`, endpoints compatibles.
- Latencia y throughput: aproximadamente 1.316 tokens de salida por segundo en una L40S; coste estimado de 0,38 dolares por tratado de 300.000 palabras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (176) | MQM medio | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| interpres-9b-v1 | 9,4B | no disponible | 75,82 | 9,05 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (zero-shot) | 9,4B | no disponible | 69,23 | no evaluado | Apache 2.0 (base) | Hugging Face |
| Tower-Plus-9B (zero-shot) | 9B | no disponible | 65,62 | no evaluado | no disponible | Hugging Face |
| Gemini Helium | API | no disponible | 76,17 | 0,35 | propietaria | API |

En chrF++ el modelo empata estadisticamente con los modelos frontera, pero en la auditoria MQM ciega queda muy por detras (9,05 frente a 0,35 de penalizacion media, con 16 errores mayores y 3 criticos frente a 0 y 0). Frente a su modelo base zero-shot mejora +7,29 chrF++ de forma significativa.

## Limitaciones y advertencias

- No es un sustituto autonomo de modelos frontera en prosa escolastica densa: la auditoria ciega documenta 16 errores mayores y 3 criticos (parsing de latin, inversiones de negacion, alucinaciones de sujetos no expresos).
- Sesgo lexico aprendido por sobremuestreo: traduce `ratio` como "idea", peculiaridad heredada de Peter Simpson que penaliza la terminologia escolastica.
- El triaje por log-probabilidad no detecta alucinaciones confiadas ni inversiones de negacion; requiere revision humana o de modelo frontera en los bloques dudosos.
- El juez de la auditoria (Gemini Neon High) comparte familia con Gemini Helium, lo que puede favorecer a Helium en decisiones estilisticas ajustadas, aunque la brecha en errores verificables contra el texto fuente es objetiva.
- Cobertura linguistica limitada a latin e ingles; no soporta otros idiomas.
- No se dispone de datos sobre longitud de contexto, cuantizaciones ni sesgos generales del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero las garantias de calidad en produccion no estan respaldadas por los benchmarks publicados.
- El modelo tiene 59 descargas y 0 likes en el Hub: ecosistema de uso muy limitado y poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julioalonzom/interpres-9b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del pipeline Schola Thomistica / Vetera Novis: https://github.com/julioalonzom/interpres
