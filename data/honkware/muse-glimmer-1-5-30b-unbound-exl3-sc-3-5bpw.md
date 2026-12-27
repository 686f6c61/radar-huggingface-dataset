# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw es una cuantización ExLlamaV3 (EXL3) del modelo multimodal Muse-Glimmer-1.5-30B-Unbound, publicada por Honkware el 24 de diciembre de 2026. El modelo original lo desarrolla nokeepai y está orientado a tareas image-text-to-text con capacidad vision. Esta versión cuantizada comprime el modelo a 3,5 bits por peso (exactamente 3.5 bpw, variante H6) mediante la herramienta pack-llama, reduciendo la huella del repositorio a 16,2 GB y estimando una necesidad de VRAM de 11,2 GiB.

El modelo base recibe el nombre de 30B, pero los metadatos del Hub indican un total de 8.087.124.352 parámetros en los pesos publicados, por lo que el etiquetado como 30B no concuerda con el número de parámetros declarado en el Hub; no hay datos disponibles que expliquen esta discrepancia. La cuantización usa calibración auto-generada (self-calibrated) con una mezcla 85/15 de datos de autogeneración y asignación por sondeo (probe allocation), lo que, según la model card, reduce la deriva en el dominio conversacional comparado con la cuantización estándar.

La relevancia práctica de esta versión es que permite ejecutar un modelo multimodal de contexto conversacional en GPUs de consumo con 12-16 GB de VRAM, con una degradación de perplejidad declarada del 1,80 % frente al modelo BF16 de referencia en la evaluación wiki2. Es una cuantización derivada destinada a equipos que quieren ejecutar el modelo en producción o investigación con un presupuesto de memoria ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `muse_glimmer` sugiere familia propia de nokeepai; el formato no la especifica) |
| Parámetros totales | 8.087.124.352 según metadatos del Hub (el nombre comercial «30B» no coincide con este dato) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 3,5 bpw, variante H6, self-calibrated (SC) con probe allocation |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 empaquetado con pack-llama) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base: no se indica si es un transformer, una mezcla de expertos, un híbrido ni la disposición de sus capas. Lo único verificable es que el pipeline es image-text-to-text, que el modelo base es nokeepai/Muse-Glimmer-1.5-30B-Unbound y que está etiquetado como vision, lo que confirma capacidades de entrada de imágenes combinadas con texto. No se dispone de detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

Lo que sí documenta esta ficha es el proceso de cuantización. La model card describe una build self-calibrated con asignación por sondeo (SC/P) que usa una mezcla 85/15 de datos auto-generados, junto con YAQA de dos lados completo («full 2-sided YAQA»). La model card distingue dos estrategias de calibración: Standard, que minimiza la deriva en `wiki2` general, y SC/P, que minimiza la deriva en chat `self-gen`. Esta versión concreta la SC/P. Las métricas declaradas (KL y PPL frente a BF16) se muestran en la tabla de cuantizaciones de la model card: esta build obtiene KL 0,0275 y PPL 6,63 (+1,80 %) en wiki2, y KL 0,0245 y PPL 1,65 (+2,14 %) en self-gen.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta conversational).
- Comprensión de imágenes y generación de texto a partir de imagen y texto (pipeline image-text-to-text).
- Capacidad de visión, aunque no se detalla si incluye detección, OCR, razonamiento visual o todas ellas.
- No hay información sobre soporte de tool calling o function calling.
- No hay información sobre razonamiento multimodo o cadenas de pensamiento; no se citan etiquetas think.
- Multilingüismo: no disponible; los idiomas del repo no están declarados.

## Casos de uso

- Asistente visual en GPU de consumo: con 11,2 GiB de VRAM estimados y 3,5 bpw, el modelo se ejecuta en una RTX 4070 Ti o RTX 3090, permitiendo prototipos de conversaciones con imagen en estaciones de trabajo locales sin GPU profesional.
- Atención al cliente con adjuntos: el pipeline image-text-to-text permite procesar capturas o fotografías enviadas por el usuario y responder a partir de ellas, siempre que se confirme la ventana de contexto, que no está disponible.
- Extracción de información de documentos escaneados: combinando instrucciones de texto con imágenes de facturas o formularios, el modelo puede describir o resumir el contenido; la exactitud de OCR no está documentada.
- Evaluación de modelos en investigación: la build SC incluye métricas de perplejidad y KL frente a BF16, útil para estudiar el efecto de la cuantización en tareas multimodales en entornos con menos memoria.
- Despliegue en servidores con presupuesto de VRAM reducido: al ocupar 16,2 GB en disco, cabe en GPUs de 16-24 GB, lo que permite ofrecer un modelo multimodal a varios usuarios mediante ExLlamaV3 en lugar de requerir una GPU de 48 GB o superior.
- Prototipado de agentes visuales: si el modelo base admite instrucciones de texto complejas, esta cuantización permite iterar en bucles de visión-lenguaje en hardware asequible; conviene verificar el soporte de tool calling antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de degradación por cuantización frente a BF16.

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|
| SC 2,5 bpw H6 | 13,0 GB / 8,3 GiB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3,0 bpw H6 | 14,6 GB / 9,7 GiB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 3,5 bpw H6 (esta) | 16,2 GB / 11,2 GiB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| SC 4,0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |

Referencia BF16: PPL wiki2 de 6,51 (32x2048, sin plantilla) y PPL self-gen de 1,61.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,2 GiB según la model card (huella de pesos de 16,2 GB en disco). Hay que añadir memoria para el contexto KV, cuyo tamaño depende de la longitud de contexto no especificada.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM, como RTX 4080/4090, RTX 3090, A10G o L40S; con 12 GB puede ajustarse en resoluciones de contexto cortas.
- Caben en GPU de consumo: sí, en RTX 3090, RTX 4070 Ti/Super y RTX 4080/4090, siempre que el contexto y el número de capas en GPU lo permitan.
- Opciones de despliegue: ExLlamaV3 (librería declarada, `library_name: exllamav3`), con la herramienta pack-llama para el empaquetado. La model card indica `inference: false` en los metadatos, pero esto se refiere a que el repositorio no incluye un script de inferencia listo; la librería y el formato son los de ExLlamaV3. No hay soporte declarado para llama.cpp, Ollama o TGI en esta versión.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

Se compara con otras builds del mismo modelo y con la variante estándar del mismo fabricante, que son las únicas alternativas documentadas en la información disponible. No se dispone de datos de modelos comparables de otros autores.

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Rendimiento declarado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (BF16 base) | 8,09 mil millones según Hub | no disponible | Apache 2.0 | BF16 | PPL wiki2 6,51; self-gen 1,61 |
| exl3-SC-3,5bpw H6 (esta) | 8,09 mil millones | no disponible | Apache 2.0 | EXL3 3,5 bpw | ΔPPL +1,80 % / +2,14 % |
| exl3-4.0bpw H6 (Standard) | 8,09 mil millones | no disponible | Apache 2.0 | EXL3 4,0 bpw | ΔPPL +0,51 % / +1,49 % (wiki2) |
| exl3-SC-3.0bpw H6 | 8,09 mil millones | no disponible | Apache 2.0 | EXL3 3,0 bpw | ΔPPL +4,54 % / +3,95 % |

No hay modelos comparables de otros desarrolladores documentados en la información disponible.

## Limitaciones y advertencias

- La cuantización a 3,5 bpw introduce una degradación medible: +1,80 % de PPL en wiki2 y +2,14 % en self-gen frente a BF16. Para tareas sensibles a la precisión (cálculo, código, extracción precisa) puede ser preferible la build de 4,0 bpw.
- La longitud de contexto no está disponible, por lo que no puede garantizarse el comportamiento en conversaciones o documentos largos.
- Los idiomas soportados no están declarados; conviene validar en castellano antes de usarlo en producción.
- No hay datos sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- El nombre comercial «30B» no concuerda con los 8,09 mil millones de parámetros del Hub: es necesario verificar el tamaño real antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la model card del modelo base (nokeepai) por si añade restricciones.
- El repositorio tiene `inference: false` en los metadatos y solo 73 descargas y 1 like: es una build reciente y poco validada por la comunidad.
- El formato EXL3 solo es compatible con ExLlamaV3; no se puede cargar con llama.cpp, Ollama ni TGI sin conversión adicional, que no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Colección de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Build de 2,5 bpw SC: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Build de 3,0 bpw SC: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Build de 4,0 bpw SC: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Build de 2,5 bpw Standard: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Build de 3,0 bpw Standard: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Build de 4,0 bpw Standard: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Build de 4,0 bpw SC H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
