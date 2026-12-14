# emreseyhan/es-Bilge-gemma3-27b-translate-GGUF

## Resumen
`es-Bilge-gemma3-27b-translate-GGUF` es una conversión no oficial a formato GGUF del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, un modelo especializado en traducción bidireccional turco-inglés desarrollado por TÜBİTAK BİLGEM sobre la arquitectura Gemma 3. La conversión la firma el usuario de Hugging Face `emreseyhan` y no implica entrenamiento adicional: se parte de los pesos BF16 en safetensors originales y se cuantizan con llama.cpp para su uso en runtimes compatibles con Gemma 3 en GGUF.

El modelo resuelve un caso concreto: traducción de alta calidad entre turco e inglés con preservación de matiz semántico, referencias culturales y expresiones idiomáticas, un nicho donde los modelos multilingües generalistas suelen degradar el rendimiento en el par turco-inglés. Con 27.009.346.304 parámetros (unos 27B) y una ventana de contexto no documentada en la ficha, su relevancia práctica radica en que el formato GGUF permite desplegarlo en hardware de consumo con cuantización Q4_K_M (16–17 GB), frente a los 54 GB del BF16 original.

La ficha se centra en el artefacto GGUF publicado; los datos de arquitectura, entrenamiento y benchmarks proceden de lo declarado por los desarrolladores originales y no han sido verificados de forma independiente sobre la versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 3 (detalles internos no disponibles) |
| Parametros totales | 27.009.346.304 (aproximadamente 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (54 GB) y Q4_K_M (16–17 GB) publicados; otras variantes GGUF no disponibles |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | Gemma Terms of Use + Bilge Additional Terms |
| Formato de pesos | GGUF (conversión desde safetensors BF16 originales) |

## Arquitectura y entrenamiento
El modelo base es `BILGEM-AI/Bilge-gemma3-27b-translate`, un derivado de Gemma 3 de 27B parámetros desarrollado por TÜBİTAK BİLGEM y especializado en traducción bidireccional turco-inglés. Según la model card, el entrenamiento se realizó con datos de traducción bilingües con enfoque "Turkish-first". No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF se realizó con llama.cpp a partir de los pesos BF16 en safetensors, sin entrenamiento ni fine-tuning posterior. Al tratarse de una cuantización, la calidad de traducción puede verse afectada respecto al original, y el propio autor indica que las pruebas de inferencia y benchmarking independientes están pendientes. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras) en la información disponible.

## Capacidades
- Traducción bidireccional turco-inglés (tr→en y en→tr).
- Preservación del significado semántico en la traducción.
- Manejo de referencias culturales y expresiones idiomáticas.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso
- Traducción documental turco-inglés en lotes: el modelo puede procesar textos largos y mantener terminología consistente, aprovechando su especialización en el par lingüístico frente a modelos generalistas.
- Localización de contenido web y aplicaciones: traducción de cadenas de interfaz y textos de marketing entre turco e inglés con preservación de matices culturales.
- Atención al cliente bilingüe: intermediación en conversaciones multi-turno entre usuarios turcoparlantes y agentes o sistemas en inglés.
- Traducción de documentación técnica y legal: el modelo está orientado a preservar el significado semántico, lo que resulta adecuado para textos donde la fidelidad es crítica.
- Integración en pipelines de preprocesado de datos: normalización y traducción de corpus turcos a inglés para entrenamiento de otros modelos o análisis posteriores.
- Despliegue en entornos con hardware limitado: la cuantización Q4_K_M (16–17 GB) permite ejecutar el modelo en GPUs de consumo, algo inviable con el BF16 de 54 GB.
- Traducción asistida en herramientas de escritorio: integración vía llama.cpp u Ollama para traducción offline sin dependencia de APIs externas.

## Benchmarks y rendimiento
Los resultados siguientes los reportan los desarrolladores originales para el modelo base (EN-TR) y no representan mediciones independientes de la versión GGUF cuantizada:

| Benchmark (EN-TR) | Puntuación |
|---|---|
| COMET-DA (WMT18) | 0.901840 |
| M-ETA | 43.93 |

No se han publicado resultados de benchmarks sobre la versión GGUF ni sobre la cuantización Q4_K_M en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 16–17 GB con Q4_K_M; aproximadamente 54 GB con BF16 (más overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M, GPUs con 24 GB o más (RTX 3090, RTX 4090, A10G, L4); para BF16, A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en Q4_K_M en RTX 3090/4090 (24 GB) y, con margen ajustado, en GPUs de 16–20 GB según la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF de Gemma 3; vLLM y TGI no están confirmados para este artefacto en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| es-Bilge-gemma3-27b-translate-GGUF | 27B | no disponible | Traducción tr-en | Gemma + Bilge Additional Terms | GGUF en HF |
| BILGEM-AI/Bilge-gemma3-27b-translate | 27B | no disponible | Traducción tr-en | Gemma + Bilge Additional Terms | Safetensors BF16 en HF |
| Gemma 3 27B (base de Google) | 27B | no disponible en esta ficha | Modelo generalista multilingüe | Gemma Terms of Use | Pesos oficiales en HF |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias
- Es una conversión no oficial: no está creada, respaldada ni soportada por Google ni por TÜBİTAK BİLGEM.
- La cuantización Q4_K_M puede degradar la calidad de traducción respecto al BF16 original; no hay benchmarking independiente que lo cuantifique.
- El modelo está especializado únicamente en turco e inglés; no se garantiza su comportamiento en otros idiomas.
- Riesgo de alucinación en traducción de textos ambiguos, técnicos o con terminología muy específica, inherente a los modelos generativos.
- Restricciones de licencia: sujeto a Gemma Terms of Use, Gemma Prohibited Use Policy y Bilge Additional Terms; es obligatorio revisar estas condiciones antes de cualquier uso comercial.
- La política de atribución y nomenclatura de Bilge (`https://bilge.gov.tr/license`) debe respetarse en redistribuciones.
- No se documentan sesgos conocidos específicos ni la longitud de contexto soportada.
- Los benchmarks reportados corresponden al modelo original y no a la versión GGUF.

## Enlaces
- Repositorio GGUF: https://huggingface.co/emreseyhan/es-Bilge-gemma3-27b-translate-GGUF
- Modelo original: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Política de licencia y atribución de Bilge: https://bilge.gov.tr/license
