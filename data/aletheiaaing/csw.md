# AletheiaAING/csw

## Resumen

csw (301M) es un modelo de lenguaje derivado de google/gemma-3-270m-it, desarrollado por AletheiaAING, especializado en code-switching (mezcla de lenguas en un mismo enunciado) y reescritura idiomática en 37 lenguas africanas, además de traducción desde el inglés. El modelo resuelve un problema concreto y poco cubierto: la mayoria de los modelos multilingues tratan cada lengua de forma aislada, mientras que los hablantes reales alternan idiomas dentro de una misma frase (por ejemplo, yoruba con insertos de inglés). csw se entrena especificamente para generar y transformar ese tipo de texto.

Con 301.539.968 parámetros reales (según safetensors) y un repositorio de 2,3 GB, es un modelo pequeño pensado para generación de datos sintéticos, aumento de corpus para ASR/TTS, pruebas de robustez de sistemas NLP y aprendizaje de lenguas. Su linaje es Gemma 3 (arquitectura gemma3_text), lo que implica que hereda las condiciones de uso de Gemma además de la licencia propia del autor.

Es relevante ahora porque cubre tareas de baja cobertura (mezcla de lenguas africanas con inglés, francés, árabe, portugués u otras lenguas locales) con un coste computacional mínimo, y porque expone tareas mediante etiquetas de prompt explícitas (eng_m, eng_hm, m_hm, eng_ood, m_ood, hm_ood) que permiten integrarlo en pipelines de generación de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text, derivado de google/gemma-3-270m-it) |
| Parametros totales | 301.539.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona una variante CPU-friendly de 0.8B, no cuantizaciones de este modelo) |
| Idiomas soportados | 37 lenguas africanas + inglés: afr, amh, bam, ewe, fon, ful, gpe, hau, ibo, kik, kin, kon, lin, lug, luo, mlg, nde, nso, nya, orm, pcm, run, sna, som, sot, ssw, swh, tir, tsn, tso, tum, twi, wes, wol, xho, yor, zul, en |
| Licencia | other: uso comercial y no comercial libre con atribución a AletheiaAING; se aplican además los Gemma Terms of Use por derivar de Google Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 en su variante de texto. El repositorio declara la arquitectura como gemma3_text y los pesos en safetensors con 301,5M parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovación técnica principal no está en la arquitectura sino en la interfaz de tareas: el modelo se controla mediante etiquetas de prompt que seleccionan la transformación deseada (traducción, code-switching o reescritura idiomática) y mediante un bloque de desarrollo que marca los tramos mezclados o las expresiones idiomáticas generadas. El autor documenta además una tabla de lenguas de cambio permitidas por lengua base (por ejemplo, yoruba con inglés y pidgin nigeriano; hausa con inglés y árabe; suajili con inglés, árabe y sheng), lo que restringe el espacio de mezclas a las combinaciones vistas en entrenamiento y evita generar pares fuera de distribución.

## Capacidades

- Traducción del inglés a 37 lenguas africanas (tarea eng_m), usando el nombre de la lengua en el prompt.
- Generación de texto con code-switching a partir de inglés (eng_hm) o de texto monolingüe en la lengua base (m_hm), mezclando la lengua base con una lengua de cambio permitida.
- Reescritura idiomática e informal a partir de inglés (eng_ood), de la lengua base (m_ood) o de texto ya mezclado (hm_ood), produciendo lenguaje coloquial rico en expresiones.
- Marcado de tramos: las salidas incluyen un bloque dev con las frases mezcladas o los modismos empleados, útil para etiquetado de spans.
- Generación de datos sintéticos para entrenamiento de chatbots, sistemas ASR/TTS y modelos de identificación de lengua.
- Generación de texto conversacional de un solo turno de usuario, sin system prompt, mediante tokenizer.apply_chat_template.
- Capacidades multilingues limitadas a las 37 lenguas africanas listadas y al inglés; no se documentan otras lenguas.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de datos de chat code-switched: convertir consultas de usuario en inglés a versiones mezcladas con la lengua base (eng_hm) para entrenar asistentes que respondan a como la gente escribe realmente en contextos bilingües.
- Creación de corpus para ASR y TTS: generar frases mezcladas y listas de palabras con los tramos cambiados para guiones de grabación; el audio debe grabarlo hablantes reales y el texto revisarse por un nativo.
- Pruebas de robustez de sistemas NLP: producir entradas mezcladas para evaluar cómo responden chatbots, traductores, detectores de lengua y modelos de sentimiento o NER ante code-switching.
- Entrenamiento y evaluación de detectores de cambio de lengua: el bloque dev proporciona spans etiquetados de las frases mezcladas, aprovechables directamente como datos supervisados.
- Copy y diálogo con tono natural: reescribir texto plano en estilo idiomático y conversacional (ood) para relatos, diálogos de videojuegos, publicaciones sociales o textos publicitarios, con revisión posterior por un hablante nativo.
- Didáctica de lenguas: mostrar a estudiantes cómo los hablantes alternan lenguas y qué expresiones idiomáticas usan en contextos reales.
- Aumento de datos para modelos propios: muestrear varias salidas por prompt (o aplicar MBR para seleccionar la mejor) y filtrarlas para ampliar corpus de entrenamiento de terceros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,6-0,7 GB solo para pesos; con overhead de activaciones y KV cache, aproximadamente 1-2 GB según longitud de secuencia.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,3-0,4 GB de pesos; en 4 bits, alrededor de 0,15-0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también GPU de datacenter (A100, H100) para despliegues de alto throughput con muchas réplicas.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia en cuantización baja; el autor comercializa una variante separada de 0.8B descrita como CPU-friendly.
- Opciones de despliegue: transformers (código de ejemplo del autor), llama.cpp/Ollama si se generan pesos GGUF (no publicados en la información disponible), vLLM o TGI para servir en lote.
- Latencia y throughput estimados: no disponibles; por el tamaño (301M), se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AletheiaAING/csw | 301,5M | no disponible | Code-switching e idiomas en 37 lenguas africanas | other (atribución + Gemma Terms) | Hugging Face |
| AletheiaAING/gemma-3-1b-csw-best | no disponible (familia 1B) | no disponible | Misma tarea, mayor tamaño | other (atribución + Gemma Terms) | Hugging Face |
| AletheiaAING/gemma-3-0.8b-csw | no disponible (familia 0.8B) | no disponible | Misma tarea, orientado a CPU | other (atribución + Gemma Terms) | Hugging Face |
| google/gemma-3-270m-it | 270M | no disponible | Modelo base instructivo general | Gemma Terms of Use | Hugging Face |

## Limitaciones y advertencias

- Todo el texto generado es sintético: el autor recomienda filtrarlo y revisarlo por hablantes nativos antes de usarlo en producción o en datasets.
- Solo se entrenaron los pares de lenguas de cambio listados en la tabla SWITCH; cualquier otra combinación queda fuera de distribución y puede producir salidas incoherentes.
- El formato de salida es estricto (código de lengua inicial, bloque dev, dos espacios tras los dos puntos); si la estructura falta, el autor indica volver a muestrear, lo que complica su uso en pipelines deterministas.
- Solo soporta un turno de usuario y sin system prompt; no está pensado para diálogo multi-turno ni para instrucciones complejas.
- Riesgo de alucinación y de modismos incorrectos o inventados en lenguas de bajos recursos; la calidad varía entre las 37 lenguas.
- La licencia exige atribución a AletheiaAING y mantener el aviso, y añade los Gemma Terms of Use; conviene revisar ambas antes de uso comercial.
- No se documentan contexto máximo, cuantizaciones oficiales ni resultados de benchmarks, lo que limita la evaluación previa a su adopción.
- No dispone de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/csw
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo relacionado: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-best
- Modelo relacionado orientado a CPU: https://huggingface.co/AletheiaAING/gemma-3-0.8b-csw
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
