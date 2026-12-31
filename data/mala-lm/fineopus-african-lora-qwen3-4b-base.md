# MaLA-LM/FineOPUS-African-LoRA-Qwen3-4B-Base

## Resumen

FineOPUS-African-LoRA-Qwen3-4B-Base es un conjunto de adaptadores LoRA para el modelo base Qwen/Qwen3-4B-Base, desarrollado por el grupo MaLA-LM, orientado a traduccion automatica entre ingles y 20 lenguas africanas. No es un modelo completo sino tres adaptadores PEFT independientes (`stage6`, `mala` y `nllb`), uno por corpus de entrenamiento, que se cargan sobre el modelo base mediante la libreria `peft`.

El problema que aborda es la baja cobertura de traduccion neuroral para lenguas africanas de bajos recursos (hausa, yoruba, igbo, suajili, amharico, zulu, xhosa, kinyarwanda, somali, tigriña, wolof, bambara, fon, ewe, lingala, twi, shona, luganda, setsuana, chichewa). Segun la model card, los adaptadores elevan el chrF++ medio en FLORES-200 devtest de 6.9 a 23.3 (ingles a africano) y de 21.1 a 34.8 (africano a ingles) respecto al modelo base sin ajuste.

Su relevancia practica es que demuestra que un ajuste LoRA ligero (rango 32, alpha 64) sobre un modelo de 4.000 millones de parametros puede aportar decenas de puntos de chrF++ en idiomas donde los modelos genericos fallan casi por completo, con un coste de almacenamiento de unos 0,8 GB por repositorio. La licencia MIT y el formato PEFT estandar facilitan su integracion en pipelines existentes de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptadores LoRA en todas las capas lineales |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base de 4.000 millones de parametros; tamano de repo 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documenta cuantizacion del adaptador ni del base) |
| Idiomas soportados | Ingles y 20 lenguas africanas: ha, yo, ig, sw, am, zu, xh, rw, so, ti, wo, bm, fon, ee, ln, tw, sn, lg, tn, ny |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3-4B-Base en bfloat16) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-Base es un transformer decoder-only denso de 4.000 millones de parametros. Sobre el se insertan adaptadores LoRA de rango 32 y alpha 64 aplicados a todas las capas lineales. Existen tres variantes segun el corpus: `stage6` (FineOPUS Filtered Stage 6), `mala` (corpus bilingue de traduccion MaLA) y `nllb` (filas NLLB de FineOPUS-Original).

Cada adaptador se entreno con 50.000 pares de frases por idioma, en ambas direcciones de traduccion, durante una epoca. Los adaptadores se entrenaron sin ejemplos en el prompt, de modo que la inferencia debe usar el formato de prompt indicado en la model card ("Translate from English to <idioma>. Output only the translation." seguido del par English:/<Idioma>:). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible. El codigo de entrenamiento y la configuracion completa estan publicados en el repositorio GitHub MaLA-LM/FineOPUS, rama `add-african-language-eval`.

## Capacidades

- Traduccion automatica inglés a 20 lenguas africanas y viceversa, con un adaptador especializado por corpus.
- Generacion de texto condicionada a un prompt de traduccion de una sola linea.
- Salida restringida a la traduccion mediante instrucciones ("Output only the translation.") y decodificacion determinista (do_sample=False).
- Soporte multilingue en 21 idiomas (ingles mas el grupo de lenguas africanas anteriormente listado).
- Uso directo sobre Qwen/Qwen3-4B-Base mediante `PeftModel.from_pretrained`, seleccionando la subcarpeta del adaptador.
- No se documentan capacidades de tool calling, uso como agente, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Traduccion de contenido editorial y noticias a lenguas africanas: dado un parrafo en ingles, el adaptador `stage6` produce una traduccion autonoma, con el rutado de idioma indicado en el prompt. Es adecuado porque el modelo de base eleva chrF++ de 6.9 a 23.3 en la direccion ingles a africano.
- Localizacion de interfaces y documentacion tecnica: los prompts cortos y la salida controlada facilitan traducir cadenas cortas y frases de interfaz por lotes con decodificacion determinista.
- Traduccion colaborativa asistida para organizaciones humanitarias: traducir testimonios y reportes entre ingles y suajili, somali o amharico con un modelo desplegable en una sola GPU, comparando los adaptadores `stage6`, `mala` y `nllb` y eligiendo el de mayor chrF++ en el par concreto.
- Generacion de pares paralelos para corpus de entrenamiento: dado un texto en ingles, producir traducciones candidatas en lenguas de bajos recursos que despues se filtran y revisan, usando `mala` o `nllb` como fuentes alternativas.
- Evaluacion comparativa de adaptadores: el repositorio permite intercambiar la subcarpeta del adaptador (`stage6`, `mala`, `nllb`) sobre el mismo modelo base para medir chrF++ por idioma sin recargar el base.
- Pipelines de investigacion en PLN multilingue: servir los tres adaptadores mediante `transformers` y `peft` en un script de generacion por lotes para reproducir los resultados de FLORES-200 devtest documentados.
- Traduccion en despliegues con presupuesto de VRAM reducido: al cargar el base Qwen3-4B en bfloat16 y un adaptador de 0,8 GB, el modelo cabe en GPU de gama entusiasta y puede ejecutarse en entornos academicos sin acceso a hardware de centro de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card: chrF++ en FLORES-200 devtest, media sobre 20 idiomas (ingles a africano / africano a ingles):

| Modelo | chrF++ (en a afr / afr a en) |
|---|---:|
| Modelo base, sin entrenamiento | 6.9 / 21.1 |
| Stage 6 (FineOPUS Filtered Stage 6) | 23.3 / 34.8 |
| MaLA (corpus bilingue MaLA) | 20.0 / 33.6 |
| NLLB (filas NLLB de FineOPUS-Original) | 19.4 / 32.8 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Inferencia del modelo base Qwen3-4B-Base en bfloat16: en torno a 8 GB de VRAM solo para pesos, mas memoria para la cache de atencion.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) ejecuta el base en bfloat16 con el adaptador cargado y margen para contexto moderado; tarjetas de 16 GB pueden ser viables en fp16 con contexto corto.
- Los adaptadores LoRA anaden unos pocos cientos de MB (el repositorio completo ocupa 0,8 GB y contiene tres adaptadores).
- GPU de centro de datos recomendadas para lotes grandes: A100, H100 o A6000.
- Opciones de despliegue: `transformers` junto con `peft` es el flujo oficial documentado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ FLORES-200 devtest | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineOPUS-African-LoRA (stage6) | LoRA sobre base de 4.000 M | No disponible | 23.3 / 34.8 | MIT | PEFT/LoRA en Hugging Face |
| Qwen/Qwen3-4B-Base sin ajuste | 4.000 M | No disponible | 6.9 / 21.1 | No disponible | Hugging Face |
| NLLB (referencia en los resultados) | No disponible | No disponible | 19.4 / 32.8 | No disponible | No disponible |
| MaLA adaptador | LoRA sobre base de 4.000 M | No disponible | 20.0 / 33.6 | MIT | PEFT/LoRA en Hugging Face |

## Limitaciones y advertencias

- La direction ingles a africano sigue siendo debil en terminos absolutos (chrF++ de 23.3); no es apta para traduccion critica sin revision humana.
- Calidad de datos: segun la propia model card, cerca del 32 % de los objetivos hausa de Stage 6 estan dominantemente en caracteres cirilicos, y un objetivo xhosa se repite 23.456 veces en 50.000 pares, lo que puede inducir salidas corruptas o repetitivas en esos idiomas y el adaptador `stage6`.
- Riesgo de alucinacion y de deriva: al ser un modelo generativo sin verificacion, puede inventar contenido no presente en la frase original; se recomienda decodificacion determinista y revision en produccion.
- Requiere el modelo base Qwen/Qwen3-4B-Base; el adaptador no funciona de forma autonoma.
- Los adaptadores se entrenaron sin ejemplos en el prompt, por lo que desviarse del formato documentado degrada la calidad.
- La model card no documenta la longitud de contexto del base ni el comportamiento con entradas largas.
- No se documentan evaluaciones por idioma individual, solo la media sobre los 20 idiomas, lo que oculta la varianza entre lenguas.
- Licencia MIT del adaptador, pero el uso debe respetar tambien las condiciones del modelo base Qwen/Qwen3-4B-Base, no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaLA-LM/FineOPUS-African-LoRA-Qwen3-4B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Codigo y configuracion de entrenamiento: https://github.com/MaLA-LM/FineOPUS/tree/add-african-language-eval/african_eval
- Dataset FineOPUS Filtered Stage6: https://huggingface.co/datasets/MaLA-LM/FineOPUS-Filtered-Stage6
- Dataset FineOPUS Original: https://huggingface.co/datasets/MaLA-LM/FineOPUS-Original
- Dataset corpus bilingue MaLA: https://huggingface.co/datasets/MaLA-LM/mala-bilingual-translation-corpus
