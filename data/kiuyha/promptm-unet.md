# Kiuyha/PromptM-UNet

## Resumen

PromptM-UNet es un modelo de segmentación semántica 3D de imágenes médicas guiado por texto, desarrollado por el autor independiente Kiuyha. Combina un backbone derivado de LightM-UNet basado en bloques 3D Residual Vision Mamba (RVM) con un codificador de lenguaje congelado (MiniLM) que modula las características del backbone mediante modulación en el cuello de botella. El modelo resuelve la segmentación de un único órgano diana (bazo, hígado o la unión de ambos riñones) a partir de una indicación textual en lenguaje natural sobre volúmenes de TC.

La relevancia del modelo reside en su eficiencia: con 27,83 M de parámetros —incluyendo el codificador de texto congelado— logra un modelado volumétrico con complejidad lineal O(N) gracias a los bloques Mamba SSM, evitando la explosión de memoria cuadrática de los transformers en volúmenes 3D. Frente a alternativas de la misma tarea, supone entre 6,5 y 160 veces menos parámetros que SegVol y VoxTell respectivamente, con un consumo de GPU medido de 3,22 GB de pico.

El modelo se publica bajo licencia Apache 2.0, con pesos en un repositorio de 1,8 GB, y está orientado a la cohorte de TC de TotalSegmentator. Su evaluación se realizó sobre 89 exploraciones de TC con un objetivo binario por petición textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightM-UNet con backbone Mamba SSM (bloques 3D Residual Vision Mamba) y modulación por texto con MiniLM congelado |
| Parametros totales | 27,83 M (incluye el codificador de texto congelado; excluye cabezas auxiliares de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa volúmenes 3D completos con ventanas deslizantes; sin contexto textual discreto especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto es MiniLM; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,8 GB; formato exacto no especificado en la información proporcionada) |

## Arquitectura y entrenamiento

PromptM-UNet emplea un backbone de segmentación 3D derivado de LightM-UNet, compuesto por bloques 3D Residual Vision Mamba (RVM). A diferencia de los transformers, los bloques Mamba SSM ofrecen un campo receptivo global con complejidad lineal O(N) en el número de vóxeles, lo que permite procesar volúmenes de TC completos sin el crecimiento cuadrático de memoria asociado a la atención clásica. Sobre este backbone se aplica una condicionamiento de lenguaje congelado: un codificador MiniLM (ejecutado en CPU) produce embeddings que se cachean y se utilizan para modular las características en el cuello de botella de la red, generando una máscara binaria para el órgano solicitado.

La arquitectura incorpora un mecanismo de zoom espacial a doble resolución: una localización gruesa a 3 mm y un refinamiento centrado en el órgano a 1,5 mm, con ventanas deslizantes y una compuerta basada en la máscara gruesa. El entrenamiento se realizó sobre la cohorte de TC de TotalSegmentator para las dianas bazo, hígado y unión de riñones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a segmentación).

## Capacidades

- Segmentación 3D de órganos guiada por texto: genera una máscara binaria para bazo, hígado o la unión de ambos riñones a partir de una indicación textual como "Mark the {organ} region".
- Procesamiento volumétrico de TC completo con modelado de campo receptivo global y complejidad lineal.
- Condicionamiento por lenguaje natural con variaciones de prompt (nombre del órgano, forma, localización y combinaciones).
- Inferencia a doble resolución con refinamiento centrado en el órgano.
- Codificación de texto en CPU con caché de embeddings para reducir trabajo repetido del modelo de lenguaje.
- No soporta tool calling, function calling, agentes, visión general, audio ni generación de texto; es un modelo especializado exclusivamente en segmentación de imágenes médicas.

## Casos de uso

- Segmentación asistida en radiología: dado un volumen de TC abdominal, el modelo delimita bazo, hígado o riñones a partir de una instrucción textual, sirviendo como paso previo a la planificación quirúrgica o a la medición volumétrica de órganos.
- Preprocesado en pipelines de investigación clínica: integrado como etapa de segmentación automática en estudios poblacionales de imagen, donde su bajo consumo de GPU (3,22 GB de pico) permite procesar lotes en hardware modesto.
- Herramientas de anotación semiautomática: el modelo genera una máscara inicial que el especialista corrige, reduciendo el tiempo de etiquetado en la creación de datasets de segmentación.
- Sistemas de triaje y cuantificación: cálculo de volúmenes de bazo, hígado y riñones para detección de anomalías morfológicas en flujos de análisis automatizado.
- Docencia y demostración de segmentación guiada por lenguaje: su tamaño compacto (27,83 M de parámetros) y su naturaleza prompt-guided lo hacen adecuado para entornos educativos y prototipos de investigación.
- Despliegue en entornos con recursos limitados: al requerir menos de 4 GB de VRAM y ejecutar la codificación de texto en CPU, puede desplegarse en estaciones de trabajo con GPU de gama media para experimentación.

## Benchmarks y rendimiento

Evaluación en espacio crudo sobre 89 TC, con un objetivo binario por petición y prompt por defecto ("Mark the {organ} region"). NSD con tolerancia de 2 mm. Valores en porcentaje (media ± desviación estándar).

| Modelo | Bazo DSC | Bazo NSD | Hígado DSC | Hígado NSD | Riñones DSC | Riñones NSD |
|---|---|---|---|---|---|---|
| TotalSegmentator | 98,79 ± 1,53 | 97,93 ± 5,15 | 96,75 ± 14,73 | 95,54 ± 14,86 | 92,44 ± 20,48 | 92,44 ± 20,30 |
| SegVol | 82,81 ± 28,08 | 72,28 ± 30,03 | 75,84 ± 29,80 | 46,51 ± 30,24 | 57,53 ± 30,20 | 56,09 ± 30,07 |
| VoxTell | 97,63 ± 2,30 | 95,49 ± 7,62 | 94,01 ± 14,66 | 82,60 ± 17,65 | 90,49 ± 18,78 | 88,46 ± 20,71 |
| PromptM-UNet | 90,77 ± 20,07 | 85,59 ± 23,32 | 82,81 ± 30,45 | 68,47 ± 28,78 | 74,76 ± 32,37 | 69,03 ± 32,98 |

Resultados globales y barrido de prompts (54 prompts positivos retenidos):

| Modelo / variante | DSC por defecto (%) | NSD por defecto (%) | DSC barrido (%) | NSD barrido (%) |
|---|---|---|---|---|
| TotalSegmentator | 95,99 ± 10,78 | 95,31 ± 10,91 | — | — |
| SegVol | 72,06 ± 20,35 | 58,29 ± 21,73 | 25,29 ± 22,24 | 24,23 ± 22,84 |
| VoxTell | 94,04 ± 9,11 | 88,85 ± 11,55 | 80,49 ± 11,73 | 75,74 ± 14,46 |
| PromptM-UNet | 82,78 ± 19,39 | 74,36 ± 21,23 | 82,06 ± 20,13 | 73,86 ± 21,90 |
| SegVol, sin puntuación | — | — | 41,29 ± 19,26 | 38,56 ± 20,59 |

Recursos de inferencia medidos:

| Modelo | Trabajos | Parámetros (M) | Tiempo (s/trabajo) | GPU pico (GB) | GFLOPs/trabajo |
|---|---|---|---|---|---|
| TotalSegmentator | 89 | 492,33 | 23,538 ± 7,446 | 1,26 ± 0,53 | 5589,50 ± 3744,21 |
| SegVol | 267 | 180,91 | 1,420 ± 0,789 | 1,17 ± 0,08 | 2451,02 ± 1378,16 |
| VoxTell | 267 | 4461,80 | 7,410 ± 6,271 | 5,63 ± 0,12 | 61429,42 ± 53637,53 |
| PromptM-UNet | 267 | 27,83 | 6,219 ± 4,230 | 3,22 ± 0,54 | 1808,56 ± 1382,46 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,22 GB de pico medido en GPU (GB decimales, convertido de MiB archivados); la codificación de texto se descarga a CPU y su memoria no se contabiliza.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el consumo medido, una GPU con al menos 4 GB de VRAM sería suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); no confirmado explícitamente por el autor.
- Opciones de despliegue: la librería propia `promptm-unet` y el repositorio de GitHub del autor; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 6,219 ± 4,230 s por trabajo medidos sobre 267 trabajos, con 1808,56 ± 1382,46 GFLOPs por trabajo. Los límites de temporización y el recuento incompleto de FLOPs de kernels personalizados limitan la comparación directa de costes.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Contexto / modalidad | DSC por defecto (%) | NSD por defecto (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PromptM-UNet | 27,83 | Volumen 3D de TC, prompt textual | 82,78 | 74,36 | Apache 2.0 | Hugging Face y GitHub |
| SegVol | 180,91 | Volumen 3D de TC, prompt textual | 72,06 | 58,29 | no disponible en la información | Referenciado en la comparativa |
| VoxTell | 4461,80 | Volumen 3D de TC, prompt textual | 94,04 | 88,85 | no disponible en la información | Referenciado en la comparativa |
| TotalSegmentator | 492,33 | Segmentación multiorgánica automática (sin prompt) | 95,99 | 95,31 | no disponible en la información | Referenciado en la comparativa |

PromptM-UNet tiene aproximadamente 6,50 veces menos parámetros que SegVol y 160,34 veces menos que VoxTell. Su tiempo de ejecución y memoria de GPU medidos son inferiores a los de VoxTell, pero superiores a los de SegVol. TotalSegmentator no es guiado por texto y predice múltiples estructuras por trabajo, por lo que la comparación es descriptiva.

## Limitaciones y advertencias

- Cobertura limitada: solo segmenta bazo, hígado y la unión de ambos riñones; no es un modelo de segmentación multiorgánica general.
- Rendimiento inferior a TotalSegmentator y VoxTell en las métricas por defecto; las comparaciones son descriptivas y no se establece superioridad estadística.
- Las puntuaciones globales incluyen objetivos ausentes: dos máscaras vacías puntúan 100 % y exactamente una máscara vacía puntúa 0 %; las máscaras de referencia están vacías en 24 casos de bazo y 19 casos de hígado y riñones.
- La estabilidad ante variaciones de prompt no demuestra por sí sola que el modelo utilice detalles de forma o localización.
- Los protocolos de evaluación en espacio crudo y de validación arquitectónica (proxy de recorte) no son directamente comparables.
- No se han publicado datos sobre sesgos, riesgo de alucinación en el sentido generativo, ni limitaciones idiomáticas del codificador MiniLM en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni garantías clínicas; el modelo no está validado para uso diagnóstico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No se especifican los formatos de pesos ni opciones de cuantización, lo que limita la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Kiuyha/PromptM-UNet
- Repositorio GitHub: https://github.com/kiuyha/PromptM-UNet
- Paper referenciado (arXiv:2511.11450): https://arxiv.org/abs/2511.11450
- Paper referenciado (arXiv:2311.13385): https://arxiv.org/abs/2311.13385
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
