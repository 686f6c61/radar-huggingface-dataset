# big-boy-mazid/translategemma-4b-bn2ipa-8lang-lora

## Resumen

`big-boy-mazid/translategemma-4b-bn2ipa-8lang-lora` es un adaptador LoRA (r = 16) entrenado sobre `google/translategemma-4b-it` para traducir bengalí (bangla) al Alfabeto Fonético Internacional (IPA) en ocho lenguas de Bangladés: asamés, urdu de Dhaka (Dhakaiya), garo (dialectos A'beng, Atong y Megam), kokborok (tripura), marma y santali. Lo publica Abdullah Al Mazid Zomader (BRAC University) bajo licencia `gemma`, como parte de un estudio empírico sobre traducción automática con corpus elicitados de baja dotación.

El valor del artefacto es metodológico más que operativo: demuestra qué puede aprender un modelo de 4B con menos de 2.000 pares por lengua, y documenta de forma explícita su propio techo de rendimiento en el test set (chrF++ 28,51, exact match 10,49 %). El propio autor advierte que no debe usarse como traductor realizable.

Técnicamente es un adaptador PEFT de 0,1 GB que requiere descargar el modelo base `google/translategemma-4b-it` (4.000 millones de parámetros, arquitectura Gemma 3 de imagen-texto, bfloat16) y aceptar su licencia en Hugging Face antes de cargarlo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, r = 16) sobre transformer multimodal Gemma (`google/translategemma-4b-it`) |
| Parámetros totales | Adaptador: no disponible en la información; modelo base: 4.000 millones (indicado en el nombre) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | bn (origen), as, grt (garo: A'beng, Atong, Megam), trp (kokborok), rmz (marma), sat (santali), ur (Dhakaiya Urdu) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT, sin checker de base incluido) |

## Arquitectura y entrenamiento

El adaptador se acopla a la capa de modelo de lenguaje del base `google/translategemma-4b-it` mediante LoRA con rango 16; los pesos base no se distribuyen en este repositorio (0,1 GB). El base es un transformer multimodal tipo Gemma que se carga con `AutoModelForImageTextToText`, aunque el ejemplo de la model card solo explota la rama de texto con prompts formateados bajo la plantilla de turnos `user`/`model`.

El entrenamiento usa los ocho idiomas del *Multilingual Cloud Corpus* (Rashid, 2026, arXiv:2603.05272): 14.609 pares totales de frases y entradas de diccionario (palabras sueltas y sintagmas cortos), con un split único de train/dev/test compartido por todos los idiomas y particionado por la frase en bengalí. No se documentan en la información disponible detalles de RLHF, DPO ni composición extendida del corpus más allá de esa cifra. La escala de datos implica menos de 2.000 pares por lengua, lo cual condiciona fuertemente el resultado.

## Capacidades

- Traducción bidimensional texto → IPA: convierte texto en bengalí a transcripción fonética IPA en una de las ocho lenguas de destino, seleccionada por el nombre de la lengua en el prompt (p. ej. "Garo (A'beng dialect)").
- Cobertura multilingüe del adaptador: asamés, urdu de Dhaka, garo en tres dialectos (A'beng, Atong, Megam), kokborok, marma y santali.
- Manejo de dominios mixtos presentes en el corpus: frases completas y entradas léxicas (palabras sueltas y sintagmas cortos).
- Generación autoregresiva condicionada con la plantilla de chat del base (`<start_of_turn>` / `<end_of_turn>`), con `num_beams=4` en el ejemplo oficial.
- Decodificación directa: la salida se recupera con `tok.decode(..., skip_special_tokens=True)`, sin postprocesado adicional documentado.
- Capacidades de la rama de imagen del base: no utilizadas ni verificadas por el adaptador.

## Casos de uso

- Investigación de traducción automática de baja dotación: como referencia reproducible para estudiar el impacto de corpus elicitados con plantillas en lenguas sin apenas datos (menos de 2.000 pares por lengua). Es el uso declarado y el único que el autor respalda.
- Evaluación de metodología de benchmarks: el adaptador permite reproducir en un modelo de 4B las cifras del test set (chrF++ 28,51, CER 61,62, exact match 10,49 %) y comparar con sistemas más grandes como Qwen2.5-14B o ByT5-large dentro del mismo protocolo.
- Experimentos de adaptación paramétricamente eficiente: al ser un LoRA r = 16 sobre el base, sirve para estudiar la capacidad de adaptación de un transformer de 4B a un dominio fonético estrecho.
- Pruebas de pipeline con PEFT y Transformers: el ejemplo de carga (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`) es un caso práctico para validar despliegues de adaptadores sobre bases con licencia propia y acceso restringido.
- Generación de transcripciones IPA de frases elicitadas: útil para producir borradores de transcripción que un especialista debe revisar, siempre dentro del dominio de las plantillas del corpus.
- Extracción de patrones en diccionarios bengalí-lengua indígena: para las entradas de diccionario que coinciden o se parecen a las del corpus, el modelo funciona como un recuperador fonético aproximado, con la advertencia de que la mayoría de las palabras nuevas fallan.

## Benchmarks y rendimiento

| Sistema (test set, 1.649 ítems, 8 lenguas) | chrF++ ↑ | CER ↓ | Exact match % ↑ |
|---|---:|---:|---:|
| Este adaptador (TranslateGemma-4B + LoRA) | 28,51 | 61,62 | 10,49 |
| Respuestas aleatorias del entrenamiento (línea base) | 8,5 | no disponible | no disponible |
| Recuperación del ejemplo de entrenamiento más similar | 22,2 | no disponible | no disponible |
| Qwen2.5-14B con ejemplos similares en el prompt | 26,5 | no disponible | no disponible |
| ByT5-large (mejor sistema del paper, media de 3 ejecuciones) | 36,2 | no disponible | no disponible |

Desglose por lengua en `metrics_test.json` del repositorio; ajustes de entrenamiento en `train_config.json`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el base TranslateGemma-4B en bfloat16 necesita del orden de 8-9 GB para los pesos, más la KV cache y el margen de activaciones, lo que sitúa la inferencia cómoda en torno a 10-12 GB. No hay cifras oficiales en la información.
- Memoria del adaptador: no disponible; con r = 16 sobre un base de 4B es separable en el cálculo.
- GPU recomendadas: cualquier GPU con 16 GB o más (A100 40/80 GB, H100, L40S); el ejemplo oficial usa `device_map="auto"`, que reparte en VRAM disponible.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090/4080 (24/16 GB) y en GPUs de 12 GB con cuantización, aunque no se documentan cuantizaciones publicadas del adaptador.
- Opciones de despliegue: librería PEFT + Transformers (requerida por el ejemplo), con `num_beams=4`; no se documentan exportaciones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (test del paper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TranslateGemma-4B + este LoRA | LoRA sobre base 4B | Base 4.000 M; adaptador r = 16 | no disponible | chrF++ 28,51; EM 10,49 % | gemma | Repo Hugging Face, acceso acordado en el base |
| Qwen2.5-14B (few-shot, sin fine-tune) | LLM general | 14.000 M | no disponible | chrF++ 26,5 | no disponible en la información | Público |
| ByT5-large (mejor del paper) | Seq2seq byte-level | del orden de 0,8B (arquitectura ByT5-large) | no disponible | chrF++ 36,2 | no disponible en la información | No disponible como adaptador para esta tarea |

El adaptador supera en chrF++ al modelo de 14B por prompting, pero queda por debajo de ByT5-large, que es la línea de referencia del artículo.

## Limitaciones y advertencias

- No utilizable como traductor de producción: el autor lo declara explícitamente como "modelo de investigación, no un traductor utilizable".
- Cobertura léxica mínima: en el test set, aproximadamente el 71 % de las respuestas de una sola palabra nunca aparecen en los datos de entrenamiento y el modelo casi nunca acierta.
- Sobreajuste a la plantilla del corpus: el modelo rinde mejor en las formas verbales repetidas de la plantilla de elicitación y peor en vocabulario nuevo.
- Calidad global baja: exact match del 10,49 % y CER del 61,62 % sobre el conjunto de test completo.
- Lengua marma agrupada: la etiqueta cubre dos variedades bajo un único código.
- Restricción de licencia: hereda la licencia `gemma` del modelo base; debe aceptarse en la página de `google/translategemma-4b-it` antes de descargar y se deben respetar los términos del corpus de entrenamiento.
- Dependencia obligatoria del modelo base: no es autocontenido y el repo no incluye pesos base.
- Corpora no distribuido en el repositorio: la reproducción requiere obtener los datos del *Multilingual Cloud Corpus* por otra vía.
- Riesgo de alucinación fonética: al depender de plantillas repetidas, cualquier texto fuera del dominio puede producir transcripciones IPA verosímiles pero incorregibles.
- Válido solo para la dirección bengalí → IPA de destino; no documenta la dirección inversa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/big-boy-mazid/translategemma-4b-bn2ipa-8lang-lora
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Paper (PDF): https://drive.google.com/file/d/1beVxoY3p-lgoqh4tjOgeaolV_S4cKIXU/view?usp=drive_link
- Código: https://github.com/matnos-lab-git/bangla-ipa-indigenous-mt
- Corpus (referencia): https://arxiv.org/abs/2603.05272
