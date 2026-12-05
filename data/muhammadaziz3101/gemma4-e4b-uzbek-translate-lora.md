# Muhammadaziz3101/gemma4-e4b-uzbek-translate-lora

## Resumen

El modelo `Muhammadaziz3101/gemma4-e4b-uzbek-translate-lora` es un conjunto de adaptadores LoRA (PEFT) para el modelo base `google/gemma-4-E4B-it`, orientados a la traduccion bidireccional entre uzbeko y ingles. Lo desarrolla el usuario independiente Muhammadaziz3101 y se publica bajo la libreria `peft`, con pesos en safetensors y una version GGUF para su uso con llama.cpp. El problema que resuelve es concreto: mejorar el rendimiento del modelo base en traduccion uzbeko-ingles, un par de idiomas con poca representacion en los corpus de entrenamiento de la mayoria de modelos generalistas.

El adaptador se entrena en dos etapas sobre el dataset `Muhammadaziz3101/translate`, que combina texto uzbeko del corpus abierto Digital.uz con traducciones al ingles generadas por maquina. La etapa 2, la recomendada por el autor, contiene 9.999 pares en ambas direcciones (19.998 ejemplos) y se aplica con escala LoRA 0.5. El adaptador ocupa unos 34,9 millones de parametros (0,5 GB de repositorio), lo que lo hace muy ligero frente al modelo base.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino eficiente (QLoRA 4-bit) sobre un modelo reciente de Google, con evaluacion en FLEURS y una comparativa honesta de las dos etapas. El autor reporta que la etapa 2 con escala 0.5 mantiene el rendimiento EN->UZ a nivel del modelo base y mejora ligeramente UZ->EN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-E4B-it` |
| Parametros totales | 34.881.536 (adaptador LoRA); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; GGUF Q4_K_XL para inferencia (segun ejemplo del autor) |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (adaptador convertido para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0.05, aplicado a las capas de atencion y MLP del modelo de lenguaje del base Gemma 4 E4B. El entrenamiento usa QLoRA con cuantizacion 4-bit NF4, computo en bf16, perdida solo sobre la completion (completion-only loss), 1 epoca, batch efectivo 16, learning rate 2e-4 con scheduler coseno, longitud maxima de 768 tokens y una unica GPU NVIDIA L4. La etapa 2 se ejecuto durante 1.243 pasos y la perdida de evaluacion bajo de 1,89 a 0,660.

El dataset combina texto uzbeko del corpus abierto Digital.uz con traducciones al ingles generadas por maquina. La etapa 1 (`stage1-uz-en-10k`) usa 9.999 pares solo UZ->EN; la etapa 2 (`stage2-bidir-20k`) usa 9.999 pares en cada direccion. El autor recomienda la etapa 2 con escala 0.5 porque conserva el rendimiento EN->UZ del base y ofrece el mejor UZ->EN. Un detalle tecnico destacable: los adaptadores generan ortografia uzbeka oficial con los caracteres U+02BB y U+02BC (apostrofes modificadores), mientras que las referencias de FLEURS usan apostrofes ASCII; el autor normaliza antes de evaluar.

## Capacidades

- Traduccion UZ->EN y EN->UZ con prompts especificos (`Translate from Uzbek to English:\n\n<text>` y `Translate from English to Uzbek:\n\n<text>`).
- Generacion de texto bilinguee heredada del modelo base Gemma 4 E4B.
- Uso con plantilla de chat de Gemma 4 con el modo de razonamiento desactivado (etiquetas think desactivadas).
- Compatible con llama.cpp mediante `--lora-scaled` y `--jinja` (ejemplo del autor con `unsloth/gemma-4-E4B-it-GGUF:UD-Q4_K_XL`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica UZ<->EN: el adaptador mejora el chrF/BLEU del base en UZ->EN (60,5/32,5 frente a 59,0/31,2) y mantiene EN->UZ a escala 0.5, por lo que es adecuado para localizar manuales y guias.
- Atencion al cliente en uzbeko: se puede desplegar sobre el base Gemma 4 E4B cuantizado en GGUF con llama.cpp para responder en uzbeko y traducir al ingles cuando se requiera escalado a equipos que no dominan el idioma.
- Preprocesado de corpus para NLP en uzbeko: traduccion masiva UZ->EN para alimentar pipelines de analisis de sentimiento o clasificacion que solo tienen modelos en ingles.
- Localizacion de contenido web y marketing: traduccion EN->UZ de paginas y campanas manteniendo el rendimiento del base (55,7/17,1 en FLEURS) con un adaptador de solo 0,5 GB.
- Investigacion en traduccion de bajos recursos: el par de etapas y la evaluacion en FLEURS sirven como referencia reproducible para estudiar el olvido catastrofico en ajuste bidireccional.
- Prototipado en hardware modesto: al ser un LoRA de 34,9 M de parametros sobre un base E4B, se puede servir en una unica GPU consumer con cuantizacion Q4_K_XL, ideal para demos y pruebas internas.

## Benchmarks y rendimiento

Resultados reportados por el autor en FLEURS (345 frases, decodificacion greedy, base GGUF Q4_K_XL + LoRA, apostrofes normalizados):

| Modelo | UZ->EN chrF / BLEU | EN->UZ chrF / BLEU |
|---|---|---|
| Base Gemma 4 E4B | 59,0 / 31,2 | 55,5 / 17,1 |
| Etapa 1 (UZ->EN 10k) | 60,2 / 31,9 | 25,3 / 4,3 |
| Etapa 2, escala 1.0 | 60,1 / 32,0 | 52,7 / 15,1 |
| Etapa 2, escala 0.5 | 60,5 / 32,5 | 55,7 / 17,1 |

La etapa 1 degrada fuertemente EN->UZ (el modelo responde en ingles). La etapa 2 a escala 0.5 es la configuracion recomendada.

## Requisitos de hardware

- El adaptador en si ocupa unos 0,5 GB; el grueso del coste es el modelo base Gemma 4 E4B (tamano no disponible en la informacion proporcionada).
- El autor entreno en una unica NVIDIA L4, lo que sugiere que el ajuste fino QLoRA 4-bit cabe en GPUs de 24 GB.
- Para inferencia con GGUF Q4_K_XL se puede usar llama.cpp; el autor no publica cifras de VRAM ni de latencia/throughput.
- Despliegue recomendado segun el autor: `llama-server` con `--lora-scaled` y `--jinja`. No se documentan opciones con vLLM, TGI u Ollama.
- No se especifica si cabe en GPUs consumer concretas; no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos de traduccion uzbeko en la informacion disponible. La unica comparacion documentada es contra el propio modelo base Gemma 4 E4B (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | FLEURS UZ->EN (chrF/BLEU) | Licencia |
|---|---|---|---|---|
| Este LoRA (etapa 2, escala 0.5) | 34,9 M (adaptador) | no disponible | 60,5 / 32,5 | no disponible |
| Base Gemma 4 E4B | no disponible | no disponible | 59,0 / 31,2 | no disponible |
| Alternativas de traduccion uzbeko | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El dataset de entrenamiento usa traducciones al ingles generadas por maquina, lo que puede propagar errores y sesgos del traductor automatico.
- La etapa 1 sufre olvido catastrofico en EN->UZ (BLEU cae de 17,1 a 4,3); solo la etapa 2 con escala 0.5 es segura para uso bidireccional.
- Los adaptadores escriben ortografia uzbeka oficial con U+02BB/U+02BC; si el pipeline espera ASCII, hay que normalizar.
- Requiere el prompt exacto documentado y la plantilla de chat de Gemma 4 con razonamiento desactivado; otros formatos pueden degradar la calidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Ademas, la licencia del adaptador queda sujeta a la del modelo base `google/gemma-4-E4B-it`, que no se detalla en la informacion proporcionada.
- Solo se evalua en FLEURS (345 frases); el rendimiento en dominios especializados (legal, medico, tecnico) no esta medido.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- No hay informacion sobre sesgos demograficos o culturales del corpus Digital.uz.

## Enlaces

- Hugging Face: https://huggingface.co/Muhammadaziz3101/gemma4-e4b-uzbek-translate-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Muhammadaziz3101/translate
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF del base usado en la evaluacion: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
