# CMSManhattan/JiRackDeltaNet_70b

## Resumen

JiRackDeltaNet_70b es un modelo de generación de texto de 69.934.845.440 parámetros (aproximadamente 70B) desarrollado por CMSManhattan. Se presenta como un derivado del modelo base Qwen/Qwen3.8-27B, sobre el que se aplica una arquitectura denominada DeltaNet combinada con pesos ternarios (1.58-bit) bajo la técnica BitNet, con el objetivo declarado de ofrecer inferencia eficiente en CPU y con bajo consumo de memoria. El modelo está etiquetado con la arquitectura qwen3_5_text y se distribuye con pesos en safetensors y GGUF.

La propuesta central del modelo es la eficiencia: pesos ternarios para reducir el footprint de memoria, soporte explícito para CPU y despliegue mediante Ollama, y compatibilidad con endpoints. Incorpora además etiquetas orientadas a enrutamiento, tool calling, robótica y una interfaz web propia, lo que sugiere un enfoque hacia agentes y automatización más que hacia generación de texto pura.

El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face. La licencia es propietaria (jirack-proprietary, registrada como license:other), lo que condiciona fuertemente su uso comercial. El modelo declara soporte para 13 idiomas, entre ellos el español, y cuenta con 514 descargas y ningún "like" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeltaNet sobre base qwen3_5_text (transformer híbrido con pesos ternarios) |
| Parámetros totales | 69.934.845.440 (≈70B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria (1.58-bit, BitNet); GGUF |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | jirack-proprietary (license:other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B como modelo base y se etiqueta con la arquitectura qwen3_5_text. La innovación declarada es la combinación de DeltaNet (una variante de atención lineal con estado recurrente) con cuantización ternaria de pesos al estilo BitNet (1.58-bit), lo que en teoría reduce drásticamente los requisitos de memoria y permite ejecución en CPU. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

No se especifican en la información proporcionada los detalles sobre la estrategia de destilación o adaptación desde el modelo base de 27B hasta los ≈70B parámetros finales, ni las técnicas de decodificación empleadas. Tampoco se documenta la longitud de contexto efectiva ni innovaciones adicionales más allá de la cuantización ternaria y la arquitectura DeltaNet.

## Capacidades

- Generación de texto conversacional en 13 idiomas, incluido el español.
- Soporte declarado de tool calling / function calling (etiqueta tool-call).
- Enrutamiento (routing) y capacidades orientadas a agentes.
- Aplicaciones de robótica según las etiquetas del repositorio.
- Inferencia eficiente en CPU y bajo consumo de memoria gracias a pesos ternarios.
- Compatibilidad con endpoints y despliegue vía Ollama.
- Interfaz web propia (web-ui) incluida en el ecosistema del modelo.
- Razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales multilingües: el modelo declara soporte para 13 idiomas, lo que permite desplegar un único modelo para atención al usuario en español, inglés, chino, japonés y otros mercados sin cambiar de checkpoint.
- Automatización de agentes con tool calling: las etiquetas de tool-call y routing sugieren su uso como núcleo de un agente que decide qué herramienta invocar en cada paso, integrándose en pipelines de automatización.
- Inferencia en CPU para entornos sin GPU: gracias a los pesos ternarios y al soporte declarado de CPU y Ollama, puede ejecutarse en servidores sin acelerador dedicado, reduciendo costes de infraestructura.
- Enrutamiento de consultas: la etiqueta routing apunta a su uso como clasificador/enrutador que dirige peticiones a modelos o servicios especializados.
- Robótica y control: las etiquetas de robotics indican un posible uso en generación de instrucciones o planes para sistemas robóticos, aunque no se detalla la integración concreta.
- Despliegue en entornos con restricciones de memoria: la cuantización 1.58-bit permite cargar el modelo en hardware con VRAM/RAM limitada en comparación con un modelo de 70B en FP16.
- Integración vía API compatible con endpoints: la etiqueta endpoints_compatible facilita su exposición como servicio HTTP para aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con pesos ternarios (≈1.58 bits por parámetro) el peso teórico de los ≈70B parámetros sería del orden de 14 GB, aunque la información proporcionada no confirma esta cifra ni el overhead de activaciones.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; el soporte declarado de CPU y bajo consumo de memoria sugiere que el objetivo es precisamente hardware modesto, pero no se especifica.
- Opciones de despliegue: Ollama (etiqueta explícita), GGUF, endpoints compatibles, PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JiRackDeltaNet_70b | ≈70B | no disponible | jirack-proprietary | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | según Qwen | Público (referencia) |
| Alternativas ternarias tipo BitNet | no disponible | no disponible | variable | variable |

La información disponible no permite una comparación cuantitativa de rendimiento con alternativas; los datos de benchmarks y contexto de los modelos comparables no se han publicado en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria (jirack-proprietary): el uso comercial está sujeto a condiciones no detalladas; es imprescindible revisar los términos antes de producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide validar afirmaciones de rendimiento.
- Riesgo de alucinación: no documentado; como modelo generativo, es esperable, pero no se aportan evaluaciones.
- La cuantización ternaria puede degradar la precisión frente al modelo base en tareas sensibles; no se documenta el impacto.
- Longitud de contexto no especificada: limita la planificación de casos de uso con documentos largos.
- Idiomas: se declaran 13, pero no se aportan métricas por idioma; el rendimiento en español no está verificado.
- Modelo base de 27B con checkpoint final de ≈70B: la relación entre ambos no está documentada, lo que dificulta evaluar la fidelidad de la adaptación.
- Sin "likes" ni tracción comunitaria: no hay señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackDeltaNet_70b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada papers, blogs, repositorios o demos adicionales.
