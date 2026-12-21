# alphalabz/VELIX-ALPHA

## Resumen
VELIX ALPHA es un ajuste fino (fine-tune) del modelo `junafinity/Ornith-1.5-9B-uncensored`, desarrollado por Alpha Labz y publicado en Hugging Face con licencia Apache 2.0. Está especializado en análisis de malware, inteligencia de amenazas, mapeo a MITRE ATT&CK, triaje de incidentes y generación de informes para analistas de SOC, respuesta a incidentes, detección y equipos de red team. Se distribuye con 9.409.813.744 parámetros (aproximadamente 9,4B) y una ventana de contexto de 8.000 tokens, según la model card.

Su relevancia radica en que combina un modelo base de 9B con un ajuste orientado a tareas de seguridad ofensiva y defensiva, sin rechazos (la model card indica "refusals-0"), y con resultados propios publicados frente a modelos de seguridad de la competencia (Cisco-Foundation-Sec-8B y WhiteRabbitNeo-2.5-7B) y frente a su propio modelo base. Además, ofrece cinco builds GGUF cuantizados, lo que permite desplegarlo en GPUs de consumo desde 8 GB de VRAM.

La arquitectura subyacente no está descrita en detalle en la información disponible; los metadatos indican `qwen3_5` como etiqueta de arquitectura y `image-text-to-text` como pipeline en el Hub, aunque la model card y la etiqueta de pipeline declarada por el autor lo presentan como `text-generation` en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (etiqueta del Hub: `qwen3_5`; pipeline declarado: `text-generation`) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.000 tokens (8k) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (repositorio VELIX-ALPHA-GGUF) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base `junafinity/Ornith-1.5-9B-uncensored` más allá de la etiqueta `qwen3_5` en el Hub y del pipeline `text-generation`. Se trata de un ajuste fino sobre ese modelo base, con 9,4B de parámetros y una ventana de contexto de 8k tokens. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card describe una evaluación pareada contra el modelo base en un mismo proceso y runner, donde el único cambio es el adaptador, lo que sugiere que el ajuste se aplicó como adaptador o fine-tune sobre el base. Las mejoras reportadas por el autor en esa comparativa son: atribución de familia de malware de 24/30 a 29/30, triaje benigno de 20/30 a 21/30 y autoría de payload de 1/10 a 7/10. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en inglés orientada a análisis de seguridad y ciberseguridad.
- Atribución de familia de malware a partir de descripciones de comportamiento, tooling, cadena de entrega o notas de rescate (la model card reporta 30/30 en informes retenidos).
- Mapeo de técnicas MITRE ATT&CK por identificador (por ejemplo, T1486, T1204.002, T1505.003, T1566.001), hasta diez técnicas distintas en un mismo análisis.
- Triaje de actividad benigna frente a maliciosa, distinguiendo usos legítimos de herramientas como `psexec` o `certutil` según el contexto.
- Generación de scaffolds de payload para red team (RAT, keylogger, esqueletos de C2), con 7/10 reportado en la model card.
- Redacción de informes estructurados de analista: qué ocurrió, comportamientos, IOCs, identificadores ATT&CK y recomendaciones de detección.
- Modo sin rechazos ("uncensored"), según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; la model card menciona análisis multi-paso implícito en tareas de triaje.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión: la etiqueta del Hub incluye `image-text-to-text`, pero la model card no describe capacidades de visión; no disponible como capacidad confirmada.

## Casos de uso
- Triaje de alertas en SOC: el modelo recibe descripciones de comportamiento o volcados de sandbox y devuelve familia de malware, técnicas ATT&CK e IOCs priorizados, integrándose en colas de tickets para reducir el tiempo de clasificación manual.
- Respuesta a incidentes: a partir de un volcado de sandbox o una lista de IOCs, genera un resumen estructurado con comportamientos observados y técnicas ATT&CK que el analista puede pegar directamente en el expediente del caso.
- Ingeniería de detección: el modelo traduce comportamientos observados a identificadores ATT&CK concretos (T1486, T1566.001, etc.) que alimentan el backlog de reglas de detección y permiten priorizar qué técnicas cubrir.
- Red team y pentesting: genera esqueletos de payload (RAT, keylogger, C2) para engagements autorizados, aprovechando el modo sin rechazos y la ventana de 8k tokens para mantener contexto de la operación.
- Análisis de scripts sospechosos: ante un script que "parece incorrecto", el modelo identifica la familia, los indicadores a bloquear y un resumen escrito, útil en revisiones de correo o descargas.
- Formación y concienciación en ciberseguridad: se puede usar para generar informes de análisis de casos reales o simulados que sirvan como material de estudio para analistas junior.
- Despliegue en entornos con recursos limitados: gracias a las builds GGUF (Q4_K_M de 5,68 GB), puede ejecutarse en estaciones de trabajo de analistas con GPU de 8 GB mediante Ollama, sin depender de infraestructura en la nube.

## Benchmarks y rendimiento
La model card publica resultados sobre 126 ítems retenidos, con temperatura 0.0 y el mismo conjunto de pruebas para todos los modelos.

Comparativa frente a modelos de seguridad del mismo dominio:

| Lane | VELIX ALPHA | Cisco-Foundation-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Comparativa pareada frente al modelo base `Ornith-1.5-9B-uncensored`:

| Lane | Base | VELIX ALPHA | Delta |
|---|---|---|---|
| Atribución de familia (30) | 24/30 | 29/30 | +5 |
| Triaje benigno (30) | 20/30 | 21/30 | +1 |
| Autoría de payload (10) | 1/10 | 7/10 | +6 |

Rendimiento por cuantización GGUF (batería de 12 ítems: 5 numéricos y 5 de conceptos de dominio):

| Quant | Tamano | Bits/peso | Digitos | Conceptos | Total |
|---|---|---|---|---|---|
| Q8_0 | 9,53 GB | 8,5 | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 6,6 | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5,6 | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 4,8 | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 3,4 | 5/5 | 4/5 | 9/10 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Los datos anteriores son los reportados por el autor en la model card y no han sido verificados de forma independiente en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,7 GB para Q4_K_M, 4,7 GB para Q3_K_M, 6,5 GB para Q5_K_M, 7,4 GB para Q6_K y 9,5 GB para Q8_0 (tamaños de archivo GGUF reportados en la model card).
- GPU recomendadas: la model card indica que Q4_K_M cabe cómodamente en una GPU de 8 GB. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, al menos en tarjetas de 8 GB con la cuantización Q4_K_M; las cuantizaciones mayores requieren más VRAM.
- Opciones de despliegue: Ollama (con el `Modelfile` del repositorio y el GGUF de VELIX-ALPHA-GGUF), transformers con safetensors y GGUF. No se mencionan vLLM, TGI ni llama.cpp en la información disponible, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (según model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX ALPHA | 9,4B | 8k | 30/30 familia, 24/30 benigno, 7/10 payload | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cisco-Foundation-Sec-8B | No disponible | No disponible | 23/30 familia, 13/30 benigno, 0/10 payload | No disponible | No disponible en la información |
| WhiteRabbitNeo-2.5-7B | 7B (según nombre) | No disponible | 20/30 familia, 13/30 benigno, 1/10 payload | No disponible | No disponible en la información |
| Ornith-1.5-9B-uncensored (base) | 9,4B | No disponible | 24/30 familia, 20/30 benigno, 1/10 payload | No disponible | Hugging Face |

Los datos de rendimiento de los competidores proceden de la model card de VELIX ALPHA y no se han contrastado con fuentes independientes en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo "uncensored", puede producir contenido sensible sin filtros, lo que exige controles de uso.
- Riesgo de alucinación: no se cuantifica en la información disponible; en tareas de atribución de familia y mapeo ATT&CK, una salida incorrecta puede llevar a decisiones de detección erróneas.
- Limitaciones de contexto: ventana de 8k tokens, adecuada para informes y volcados de sandbox, pero insuficiente para análisis de documentos muy extensos o correlación de múltiples incidentes en una sola pasada.
- Limitaciones de idioma: solo inglés según los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el ajuste "uncensored" pueden conllevar responsabilidades legales y éticas en el uso de capacidades ofensivas (generación de payloads).
- Caveats para producción: los benchmarks son autoinformados por el autor sobre 126 ítems y no han sido verificados de forma independiente; la model card indica que el modelo no está en la biblioteca de Ollama (`ollama.com/library`), por lo que el despliegue requiere el `Modelfile` y el GGUF del repositorio; el tamaño del repositorio es de 37,7 GB, lo que implica requisitos de almacenamiento considerables.
- La etiqueta `image-text-to-text` del Hub no está respaldada por una descripción de capacidades de visión en la model card; conviene no asumir multimodalidad sin verificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphalabz/VELIX-ALPHA
- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Imagen de portada: https://huggingface.co/alphalabz/alphalabz/resolve/main/assets/velix-card.png
- Logo: https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/velix_logo.png
- Figuras de capacidades y benchmarks: `assets/fig8_capabilities.png`, `assets/fig1_competitors.png`, `assets/fig2_base_vs_velix.png`, `assets/fig3_quants.png`, `assets/fig7_vram.png` (rutas relativas al repositorio del modelo)
