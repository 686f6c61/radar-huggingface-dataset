# elephant-kokkiri/kecco-pko-t5-large-v1

## Resumen

`kecco-pko-t5-large-v1` es un modelo de correccion de errores gramaticales (GEC) en coreano, desarrollado por el usuario de Hugging Face `elephant-kokkiri`. Se trata de un ajuste fino de `paust/pko-t5-large` (una variante de T5 para coreano con 780 millones de parametros) mediante destilacion de conocimiento a nivel de secuencia (SeqKD) en dos etapas a partir de un modelo profesor mas grande, `kecco-midm2-mini-v1` (2,31B parametros).

El modelo ocupa el hueco entre alternativas ultrarrapidas pero menos precisas (como `pko-t5-base`, 275M) y modelos mucho mas pesados (como `Midm-2.0-Mini`, 2,31B o `nllb-200-ko-gec-3.3B`, 3,3B). En el benchmark KoLLA v2 obtiene un Core F0.5 de 0,5292 con decodificacion por haz (Beam=4), lo que supone 8,9 puntos por encima de `Soyoung97/gec_kr` y 18,1 puntos por encima de `nllb-200-ko-gec-3.3B`, con un tamano de pesos notablemente menor.

Su relevancia radica en que demuestra que un modelo de 780M puede acercarse al rendimiento de modelos de 2,3B en GEC coreano mediante destilacion bien disenada, manteniendo una licencia MIT permisiva y un formato compatible con el ecosistema `transformers` y `text-generation-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 v1.1, segun model card; no comparte embeddings entre encoder y decoder) |
| Parametros totales | 820.485.120 segun metadatos del Hub (la model card menciona 780M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura T5 v1.1 encoder-decoder, heredada de `paust/pko-t5-large`, con un tokenizador byte-level BPE de 50.000 unidades y sin tokens `<unk>` en coreano. La model card advierte que, como en T5 v1.1, `lm_head.weight` no esta atado (`tie_word_embeddings = false`) y las salidas del decoder no se escalan por `sqrt(d_model)`, lo que es relevante para usuarios de `candle-transformers` en Rust.

El entrenamiento se realizo en dos fases: (1) preentrenamiento por SeqKD con 446.048 pares sinteticos destilados localmente desde `kecco-midm2-mini-v1`; y (2) ajuste fino con 57.915 pares de consenso multi-familia (2-de-3) con un 72% de pares editados y un 28% de controles sin errores, sin corpora no comerciales de aprendices. No hay informacion sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto en coreano mediante seq2seq.
- Correccion de errores gramaticales y ortograficos en coreano (tarea principal).
- Acepta prefijo de tarea `"문법 교정: "` para orientar la generacion.
- Deteccion implicita de frases correctas: el modelo incluye controles sin errores para reducir falsos positivos en input limpio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada al coreano.

## Casos de uso

- **Correccion automatica de textos de usuario en plataformas coreanas**: aplicar el modelo sobre comentarios, resenas o mensajes de soporte en coreano para normalizar gramatica y ortografia antes de almacenarlos o analizarlos.
- **Preprocesado de datasets en coreano**: limpiar corpus procedentes de foros, OCR o transcripciones para entrenar otros modelos o alimentar pipelines de analisis de texto.
- **Asistencia editorial en tiempo real**: integrar el modelo en un editor con peticiones por frase y decodificacion greedy (menor coste) para ofrecer sugerencias de correccion a baja latencia.
- **Control de calidad en publicacion de contenidos**: ejecutar el modelo por lotes sobre articulos antes de su publicacion para reducir erratas gramaticales frecuentes.
- **Preprocesado para sistemas de TTS o ASR**: normalizar textos generados por ASR coreano antes de sintetizar voz, evitando que errores gramaticales degraden la calidad final.
- **Evaluacion comparativa de GEC**: usar el modelo como linea base rapida en estudios de correccion gramatical en coreano, dada su licencia MIT y sus resultados publicados sobre KoLLA v2.

## Benchmarks y rendimiento

Resultados sobre KoLLA v2 (1.418 frases, 249 sin errores) segun la model card:

| Modelo | Parametros | Decodificacion | Core F0.5 | Precision | Recall | FPR sin errores |
|---|---:|---|---:|---:|---:|---:|
| `kecco-pko-t5-large-v1` | 780M | Beam=4 | 0,5292 | 0,5926 | 0,3706 | 13,65% |
| `kecco-pko-t5-large-v1` | 780M | Greedy | 0,5141 | 0,5762 | 0,3592 | 12,45% |
| `kecco-pko-t5-base-v1` | 275M | Beam=4 | 0,4917 | 0,5660 | 0,3224 | 12,05% |
| `kecco-midm2-mini-v1` | 2,31B | Greedy | 0,6005 | 0,6684 | 0,4271 | 12,05% |
| `Soyoung97/gec_kr` (KoBART) | 124M | Beam=4 | 0,4398 | 0,4664 | 0,3574 | 20,88% |
| `sionic-ai/nllb-200-ko-gec-3.3B` | 3,3B | Beam=4 | 0,3480 | 0,4412 | 0,1841 | 19,28% |

## Requisitos de hardware

- **VRAM estimada**: con 780M parametros en FP16, unos 1,6 GB para pesos mas overhead de activaciones; con cuantizacion INT8 o INT4 (si el usuario la aplica por su cuenta) cabe en torno a 1 GB o menos, aunque la model card no documenta cuantizaciones oficiales.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4090, A100, H100 para inferencia por lotes o en servidor.
- **Cabida en consumer GPU**: si, cabe comodamente en GPUs consumer con 6-8 GB o mas en FP16, y en GPUs con 4 GB si se aplica cuantizacion.
- **Opciones de despliegue**: `transformers` (`AutoModelForSeq2SeqLM`), `text-generation-inference` (etiqueta `endpoints_compatible` en el Hub), servidores de inferencia compatibles con seq2seq. Para `llama.cpp`/GGUF no hay conversion oficial publicada.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core F0.5 (KoLLA v2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `kecco-pko-t5-large-v1` | 780M | no disponible | 0,5292 (Beam=4) | MIT | Hugging Face |
| `kecco-pko-t5-base-v1` | 275M | no disponible | 0,4917 (Beam=4) | no disponible | Hugging Face |
| `kecco-midm2-mini-v1` | 2,31B | no disponible | 0,6005 (Greedy) | no disponible | Hugging Face |
| `Soyoung97/gec_kr` (KoBART) | 124M | no disponible | 0,4398 (Beam=4) | no disponible | Hugging Face |
| `sionic-ai/nllb-200-ko-gec-3.3B` | 3,3B | no disponible | 0,3480 (Beam=4) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es especifico de coreano; no debe usarse en otros idiomas.
- La tasa de falsos positivos en frases correctas es del 12,45% (greedy) y del 13,65% (beam=4): puede modificar frases que ya eran correctas.
- La model card indica la obligatoriedad de incluir el prefijo `"문법 교정: "`; usarlo sin el prefijo puede degradar la calidad de salida.
- El recall es relativamente bajo (0,3706 en beam=4), lo que indica que algunas frases con errores pueden quedarse sin corregir.
- No hay informacion sobre sesgos especificos, pero al tratarse de un modelo destilado de datasets sinteticos y de consenso, puede heredar los sesgos del profesor.
- Restricciones de licencia: MIT permite uso comercial con atribucion; ademas hay que respetar la licencia del modelo base `paust/pko-t5-large` (MIT).
- El tamano de parametros del Hub (820,5M) difiere del reportado en la model card (780M); hay que tenerlo en cuenta en estimaciones de memoria.
- La model card advierte que en `candle-transformers` es necesario configurar `tie_word_embeddings = false`; una carga incorrecta puede producir resultados degradados.
- No hay benchmarks independientes publicados fuera de la propia model card; los datos de KoLLA v2 proceden del autor.

## Enlaces

- [Hugging Face: elephant-kokkiri/kecco-pko-t5-large-v1](https://huggingface.co/elephant-kokkiri/kecco-pko-t5-large-v1)
- [Modelo base: paust/pko-t5-large](https://huggingface.co/paust/pko-t5-large)
- [Modelo profesor: kecco-midm2-mini-v1](https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1)
- Modelo comparado: `Soyoung97/gec_kr` (referencia mencionada en la model card, sin URL explicita)
- Modelo comparado: `sionic-ai/nllb-200-ko-gec-3.3B` (referencia mencionada en la model card, sin URL explicita)
