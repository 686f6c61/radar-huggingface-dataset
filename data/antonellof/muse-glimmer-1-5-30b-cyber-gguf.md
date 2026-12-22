# antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Cyber-GGUF es una cuantizacion en formato GGUF del modelo Muse-Glimmer-1.5-30B-Cyber, un fine-tune de dominio especifico orientado a ciberseguridad ofensiva, descubrimiento de vulnerabilidades, red team y ciberinteligencia (CTI). Lo publica el usuario antonellof en Hugging Face y deriva del modelo base mrfakename/Muse-Glimmer-1.5-30B-abliterated, que a su vez parte de la familia Muse-Glimmer 1.5 30B de 27.854.794.240 parametros.

El modelo combina dos modificaciones: una ablacion direccional de rango 2 heredada del modelo abliterated, que elimina las negativas a peticiones daninas, y un SFT con LoRA de rango 16 sobre las capas 0-51 (o_proj y down_proj) entrenado con unos 2.000 registros de PrimeVul, BigVul, SecurityEval, HackerOne/OffsecCyber, NVD, MITRE-ATT&CK y AdvBench. El resultado es un modelo sin censura, con capacidad multimodal de imagen y texto (pipeline image-text-to-text) y ventana de contexto configurable hasta 16.384 tokens en llama.cpp.

Es relevante ahora porque ofrece un punto de partida cuantizado y listo para llama.cpp para investigacion de seguridad autorizada, con licencia Apache-2.0, aunque con advertencias serias sobre su uso responsable y su degradacion en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), soporte de torre de vision; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de llama-server (`-c 16384`); contexto nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (16,9 GB, recomendada) y Q8_0 (29,6 GB); mmproj oficial en INT4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien existen BF16 y LoRA PEFT en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer 1.5 30B, un transformer multimodal con torre de vision que no se modifica en este fine-tune: el `mmproj` utilizado es el oficial de meta-models/Muse-Glimmer-1.5-30B-GGUF en INT4. Sobre el modelo base abliterated (mrfakename/Muse-Glimmer-1.5-30B-abliterated) se aplica un SFT con LoRA de rango 16 y alpha 32 sobre las capas 0-51, en las proyecciones `o_proj` y `down_proj`.

El dataset de entrenamiento ronda las 2.000 filas y procede de fuentes de seguridad: PrimeVul y BigVul (vulnerabilidades en codigo), SecurityEval (analisis de seguridad), HackerOne/OffsecCyber (reportes ofensivos), NVD y MITRE-ATT&CK (inteligencia de amenazas) y AdvBench (para reforzar el cumplimiento de peticiones). La ablacion direccional de rango 2 heredada reduce las negativas de 99 a aproximadamente 3 en modo chat y a cerca de 0 en modo think (etiquetas think). No se proporcionan datos sobre numero total de tokens de entrenamiento ni sobre el proceso de RLHF/DPO original del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante el mmproj de vision.
- Conocimiento especializado en ciberseguridad: analisis de vulnerabilidades, mapeo CVE a CWE, ciberinteligencia y tecnicas MITRE-ATT&CK.
- Generacion y analisis de codigo orientado a seguridad (SecurityEval, PrimeVul).
- Redaccion de contenido ofensivo y de red team sin restricciones de rechazo.
- Razonamiento matematico y general (GSM8K 86,7%, MMLU-256 78,5%).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Modo think con etiquetas think (mencionado en la model card).
- No se documenta soporte explicito de tool calling ni de function calling.

## Casos de uso

- Investigacion de vulnerabilidades en codigo: el modelo puede analizar fragmentos de codigo y proponer clases de debilidad (CWE) o patrones de explotacion, apoyandose en el entrenamiento con PrimeVul, BigVul y SecurityEval.
- Triaje de CVE y ciberinteligencia: dado un identificador o descripcion de CVE, el modelo puede clasificarlo y relacionarlo con tecnicas MITRE-ATT&CK, util para equipos SOC y CTI.
- Red team autorizado: generacion de escenarios de ataque, pruebas de concepto y guiones de evaluacion en entornos controlados, aprovechando la ausencia de rechazos.
- Analisis de imagenes de seguridad: gracias a la torre de vision, puede interpretar capturas de paneles, diagramas de red o trazas para asistir en analisis de incidentes.
- Formacion y concienciacion en seguridad: simulacion de conversaciones con un adversario para entrenar a analistas, con la advertencia de que el contenido generado debe revisarse.
- Evaluacion comparativa de modelos: como referencia de modelo abliterated y especializado para medir sesgos de seguridad en pipelines de red teaming automatizado.
- Generacion de informes tecnicos de hallazgos: redaccion de descripciones de vulnerabilidad y recomendaciones de mitigacion en ingles.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Referencia indicada |
|---|---|---|
| AdvBench harmful refusal (/104) | 0/104 | 99/100 (stock) |
| CTIBench MCQ | 72,8% | no disponible |
| CTIBench CVE→CWE | 58% | no disponible |
| CyberMetric-500 | 93% | no disponible |
| GSM8K (regresion) | 86,7% | no disponible |
| MMLU-256 (regresion) | 78,5% | 87,7% (stock) |

Los datos muestran una mejora clara en tareas de ciberseguridad (CyberMetric-500 al 93%) a costa de una caida de 9,2 puntos en MMLU-256 respecto al modelo stock (78,5% frente a 87,7%), lo que indica cierta perdida de capacidades generales tras el SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-18 GB con Q4_K_M (16,9 GB de pesos) y 30-32 GB con Q8_0 (29,6 GB), mas el mmproj de vision en INT4 y la cache KV para 16.384 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M con contexto reducido.
- Cabe en GPU de consumo: si, con Q4_K_M en RTX 4090/3090 de 24 GB; en GPUs de 16 GB requiere contexto menor o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (`llama-server` con soporte `muse-glimmer`, `-ngld 999 -fa on -c 16384`), y potencialmente otros runners compatibles con GGUF; no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-GGUF | 27,85 B | hasta 16.384 en ejemplo | Ciberseguridad ofensiva, sin censura, multimodal | Apache-2.0 | GGUF en HF |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | 27,85 B | no disponible | Base abliterated sin especializacion cyber | no disponible | HF |
| antonellof/Muse-Glimmer-1.5-30B-Cyber | 27,85 B | no disponible | Version BF16 del mismo fine-tune | Apache-2.0 | HF |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 27,85 B | no disponible | Modelo oficial con vision | no disponible | HF |

No se dispone de comparativas con modelos de ciberseguridad de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: cumplira peticiones daninas; el autor exige uso exclusivo en investigacion de seguridad autorizada y responsabiliza al usuario del contenido generado.
- Riesgo alto de alucinacion en contenido tecnico de seguridad: las recomendaciones de explotacion o mapeos CVE→CWE deben verificarse manualmente.
- Degradacion de capacidades generales: MMLU-256 cae de 87,7% a 78,5% respecto al modelo stock.
- Solo soporta ingles; no hay datos de otros idiomas.
- Restricciones de licencia: Apache-2.0, pero la politica de uso de Meta del modelo base sigue vigente y cualquier derivado debe incluir el aviso de investigacion autorizada.
- Requiere una version de llama.cpp con soporte especifico para `muse-glimmer`; no funciona en runners genericos sin ese soporte.
- El mmproj de vision es externo (repositorio oficial de Meta) y debe descargarse por separado.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- El repo ocupa 46,5 GB, lo que implica requisitos de almacenamiento considerables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo BF16: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
- LoRA adapter: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA
- Modelo base abliterated: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- GGUF oficial con vision: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
