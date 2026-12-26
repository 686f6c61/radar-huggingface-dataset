# Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-2.5bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Honkware. El modelo original es un modelo de vision-lenguaje (pipeline `image-text-to-text`) de 30.000 millones de parámetros nominales, y esta versión lo comprime a 2,5 bits por peso (configuración `H6`) con el objetivo de reducir el espacio en disco a 13,1 GB y la VRAM de inferencia a unos 8,3 GiB.

El paquete está pensado para ejecutar un modelo multimodal de 30B en GPUs de consumo o en servidores con poca memoria, manteniendo el modelo razonablemente fiel al original. Según la tabla de calidad del autor, frente a la referencia en BF16 (PPL `wiki2` de 6,56) esta cuantización obtiene una perplejidad de 6,89 (+4,98 %) con divergencia KL de 0,0655, lo que supone una degradación medible pero contenida.

Es relevante ahora porque, con fecha de diciembre de 2026, permite desplegar un modelo de 30B con capacidad visual en tarjetas de 12 GB o 16 GB, algo que en BF16 (unos 60 GB de pesos) resulta inviable en hardware de consumo. La cuantización se generó con la herramienta `pack-llama` del propio autor, que aplica asignación de bits sensible a la sensibilidad y un pulido posterior a la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); arquitectura exacta del modelo base no disponible |
| Parámetros totales | 30B nominales (modelo base); metadatos del Hub: 6.514.497.920 parámetros de pesos (se refiere a los tensores del checkpoint cuantizado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 de 2,5 bpw en esta build; la colección del autor incluye 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw, además de una colección EXL3-SC autocalibrada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 sobre safetensors (librería `exllamav3`) |
| Divergencia KL (`wiki2`) | 0,0655 frente a la referencia BF16 |
| Perplejidad `wiki2` | 6,89 (+4,98 % sobre la referencia de 6,56) |
| Divergencia KL (`self-gen`) | 0,1234 |
| Perplejidad `self-gen` | 1,75 (+12,99 % sobre la referencia de 1,55) |
| Huella en disco | 13,1 GB |
| VRAM estimada | 8,3 GiB |
| Repo en el Hub | 13.1 GB |
| Fecha de creación | 18 de diciembre de 2026 |
| Fecha de actualización | 25 de diciembre de 2026 |
| Descargas / likes | 304 / 1 |

## Arquitectura y entrenamiento

La información disponible describe un modelo multimodal del que solo conocemos que el pipeline declarado es `image-text-to-text`, que está asociado a la etiqueta `muse_glimmer` y que el modelo base se llama `meta-models/Muse-Glimmer-1.5-30B`. El autor no detalla si la arquitectura interna emplea atención lineal, decodificación especulativa u otras optimizaciones, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Todos esos datos son, por tanto, no disponibles en esta ficha.

En lo que sí incide la documentación es en el proceso de cuantización. Se ha usado ExLlamaV3 (`EXL3`) con la herramienta `pack-llama`, aplicando asignación de bits sensible a la sensibilidad por capa y un "pulido" posterior a la cuantización. La build 2,5 bpw usa la configuración `H6`. El autor mantiene además una colección "EXL3-SC" con builds autocalibradas sobre las salidas del propio modelo, orientada a quienes quieran optimizar la fidelidad en dominios de generación propios.

La evaluación de calidad se hizo con la herramienta `qbench` de ExLlamaV3, comparando contra la referencia BF16 sobre el conjunto `wiki2` (32 × 2048, sin plantilla) y sobre una traza `self-gen` multidominio. Respecto a la referencia, la build de 2,5 bpw añade 4,98 % de perplejidad en `wiki2` y un 12,99 % en `self-gen`, un rango de degradación moderado para una cuantización de tan solo 2,5 bits por peso.

El autor ofrece además un drafter especulativo de 2,8 bpw (1,3 GB) compatible con ExLlamaV3 1.7.6+ o TabbyAPI, con una tasa de aceptación media (tau) de 4,13 tokens en greedy (100,3 % respecto al BF16) y 3,74 con temperatura de 0,6. Esto indica que el modelo soporta decodificación especulativa en el runtime de inferencia.

## Capacidades

- Generación de texto y conversación: el pipeline es `image-text-to-text` y está etiquetado como `conversational`.
- Comprensión de imágenes y generación de texto a partir de imagen: el modelo procesa entradas imagen-texto y produce salida textual.
- Razonamiento y matemáticas: capacidad general de los modelos de 30B, aunque no hay evaluación publicada en la información disponible.
- Generación de código: no hay datos de benchmarks de código en la información disponible; hereda las capacidades del modelo base.
- Capacidad multilingüe: no disponible (no se listan idiomas).
- Tool calling / function calling: no disponible; no se documenta soporte explícito.
- Modo "thinking": no disponible; no se documenta.
- Decodificación especulativa mediante drafter DFlash-2 de Honkware, compatible con TabbyAPI y ExLlamaV3 ≥ 1.7.6.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta capturas o fotos del usuario (por ejemplo, de una factura o un error en pantalla) y responde en texto. Los 30B de parámetros del modelo original le permiten una calidad conversacional notable, y la cuantización de 2,5 bpw lo mantiene en 8,3 GiB de VRAM, apto para despliegues en servidores modestos.
- Descripción y etiquetado automático de imágenes: en pipelines de gestión de contenido, el modelo puede generar descripciones, palabras clave y resúmenes de imágenes a partir de un texto de instrucción. La salida se puede almacenar en un índice para búsqueda posterior.
- Accesibilidad: generación automática de descripciones largas y alternativas de texto (`alt`) para imágenes en publicaciones o documentos, con un coste de inferencia muy reducido gracias al formato EXL3.
- Análisis de documentos con componente visual: transcripción y resumen de capturas, formularios o gráficos en aplicaciones de OCR asistido donde el texto extraído no es fiable. El modelo sirve como segunda etapa de verificación o como extractor de alto nivel.
- Asistentes personales o de escritorio con inferencia local: la huella de 13,1 GB cabe en discos y en GPUs de consumo de 12–16 GB, por lo que es viable un asistente con capacidad multimodal que procesa capturas de pantalla o previsualizaciones sin enviar datos a la nube.
- Prototipado de agentes visuales: el modelo puede integrarse en un bucle de razonamiento de varios pasos donde el agente recibe una observación visual y decide la siguiente acción (por ejemplo, en automatización de pruebas de interfaz), siempre que se añada la capa de orquestación y tool calling por parte del usuario.
- Generación de datos sintéticos vision-lenguaje: usar el modelo para producir descripciones y respuestas a pares imagen-pregunta para entrenar modelos más pequeños; el formato EXL3 permite encajar este uso en presupuestos de memoria reducidos.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Lo que publica el autor son métricas de calidad de la cuantización frente a la referencia BF16, medidas con `qbench` de ExLlamaV3:

| Métrica | Referencia BF16 | 2,5 bpw (esta build) | 3,0 bpw | 4,0 bpw | 6,0 bpw |
|---|---|---|---|---|---|
| KL (`wiki2`) | 0 | 0,0655 | 0,0333 | 0,0102 | 0,0011 |
| PPL `wiki2` (Δ) | 6,56 | 6,89 (+4,98 %) | 6,72 (+2,38 %) | 6,61 (+0,69 %) | 6,57 (+0,09 %) |
| KL (`self-gen`) | 0 | 0,1234 | 0,0633 | 0,0185 | 0,0017 |
| PPL `self-gen` (Δ) | 1,55 | 1,75 (+12,99 %) | 1,64 (+5,95 %) | 1,53 (-1,44 %) | 1,55 (+0,14 %) |
| Huella en disco | ~60 GB estimado | 13,1 GB | 14,6 GB | 18,1 GB | 24,1 GB |
| VRAM estimada | no disponible | 8,3 GiB | 9,7 GiB | 13,0 GiB | 18,5 GiB |

El drafter especulativo DFlash-2 de 2,8 bpw (1,3 GB) reporta una tasa tau de 4,13 en greedy y 3,74 con temperatura 0,6, ambas expresadas en porcentaje respecto al BF16 (100,3 % y, en la tabla, un valor parcialmente truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada: 8,3 GiB para esta build de 2,5 bpw, según el autor. Esa cifra corresponde a los pesos; habría que añadir la memoria de la caché KV y los buffers del runtime, no cuantificados en la model card.
- GPU recomendadas: cualquier GPU con al menos 10–12 GB de VRAM para usar 2,5 bpw de forma holgada, añadiendo espacio para la caché KV. En el rango profesional, A100 u H100 permitirían cargas mayores con builds de 4–6 bpw; en el rango de consumo, RTX 4090 (24 GB) permite usar 4,0–4,5 bpw, y RTX 3090/4070 Ti (12–24 GB) cubrirían las builds de 2,5 a 4,5 bpw.
- Cabe en GPU de consumo: sí; la build de 2,5 bpw está diseñada precisamente para GPUs de 12 GB (como la RTX 3060 de 12 GB) o de 8–16 GB con margen ajustado.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`) es la librería oficial; TabbyAPI soporta el formato y la decodificación especulativa DFlash-2 desde ExLlamaV3 ≥ 1.7.6. No es compatible con llama.cpp, Ollama, vLLM ni TGI por el formato de pesos EXL3.
- Latencia y throughput: no disponibles en la información proporcionada. Dependen de la GPU y del uso del drafter especulativo.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño / VRAM | Licencia | Contexto | Rendimiento comparado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2,5bpw (esta build) | EXL3 H6 | 13,1 GB / 8,3 GiB | Apache 2.0 | No disponible | PPL `wiki2` 6,89 (–4,98 % frente a BF16) |
| Muse-Glimmer-1.5-30B-exl3-3,0bpw | EXL3 H6 | 14,6 GB / 9,7 GiB | Apache 2.0 | No disponible | PPL `wiki2` 6,72 (–2,38 %) |
| Muse-Glimmer-1.5-30B-exl3-4,0bpw | EXL3 H8 | 18,1 GB / 13,0 GiB | Apache 2.0 | No disponible | PPL `wiki2` 6,61 (–0,69 %) |
| Muse-Glimmer-1.5-30B-exl3-6,0bpw | EXL3 H6 | 24,1 GB / 18,5 GiB | Apache 2.0 | No disponible | PPL `wiki2` 6,57 (–0,09 %) |
| Modelos alternativos de 30B multimodales (por ejemplo, familias como LLaVA, Qwen2-VL o Gemma 3) | No disponible | No disponible | No disponible | No disponible | No disponible |

Las comparativas con modelos de otros proveedores no pueden hacerse con los datos proporcionados, porque la información solo incluye las métricas del modelo y de otras builds del mismo modelo base. La comparativa entre builds sí muestra un compromiso claro: con 2,5 bpw se ahorran unos 5 GB en disco frente a la de 6,0 bpw, a cambio de un 5–13 % de aumento de perplejidad.

## Limitaciones y advertencias

- La cuantización a 2,5 bpw degrada la fidelidad: +4,98 % de perplejidad en `wiki2` y +12,99 % en `self-gen` frente al BF16. Para usos de producción exigentes conviene valorar la build de 3,5–4,0 bpw, que mantiene la pérdida por debajo del 2 %.
- Los pesos cuantizados a 2,5 bpw pueden acentuar los errores en tareas sensibles, como código o matemáticas, aunque no se han publicado evaluaciones específicas.
- Riesgo de alucinación: como cualquier modelo generativo de 30B, no hay datos de calibración ni de seguridad en la información disponible; el autor no documenta filtros ni mecanismos de mitigación.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no se especifica la cobertura, por lo que no se puede garantizar una calidad multilingüe uniforme.
- No hay evaluación de capacidades de tool calling ni de reasoning multi-paso, por lo que cualquier uso de agentes requiere validación propia.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero al tratarse de una cuantización derivada conviene comprobar las obligaciones del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) antes de usar en producto.
- El constructor es un autor individual de la comunidad (Honkware) con pocas descargas (304) y 1 like, por lo que se recomienda validar la calidad en el dominio propio antes de apostar por esta build en producción.
- Solo es ejecutable con ExLlamaV3 o TabbyAPI; no es compatible con runtimes como llama.cpp o vLLM, lo que limita las opciones de despliegue si la infraestructura ya usa esos motores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección de todas las builds EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Colección EXL3-SC (autocalibradas): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Build de 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Build de 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Build de 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Build de 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Build de 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Build de 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Build de 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter especulativo DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
