# mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF estáticas del modelo Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun, una variante modificada de la familia Gemma 4 en su configuración E4B, generada por el usuario mradermacher. El modelo subyacente se ha sometido a un proceso de eliminación de rechazos (abliteration) y ajustes orientados a roleplay y conversación, con los marcadores "heretic", "RP" y "Apostate" en su denominación, lo que sugiere un enfoque en desarrollo de personajes, narrativa interactiva y diálogo sin filtros estrictos de seguridad por defecto.

El modelo cuenta con aproximadamente 7.463 millones de parámetros (según los metadatos del Hub), está orientado a transformadores y dispone de archivos multimodales complementarios (mmproj) en el repo, lo que indica capacidad de procesamiento de imágenes además de texto. La licencia declarada es Apache 2.0 y el único idioma listado explícitamente en la model card es el inglés.

La relevancia de esta ficha radica en que el repo es un paquete de cuantizaciones de conveniencia para ejecución local; no es el modelo original, sino una redistribución preparada para entornos de inferencia de bajo consumo (llama.cpp, Ollama, etc.). El autor no incluye datos de entrenamiento, benchmarks ni arquitectura detallada del modelo base, por lo que gran parte de la información técnica debe considerarse no disponible.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, configuración E4B); detalles internos no disponibles |
| Parámetros totales | 7.463.013.674 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (declarado en la model card); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de transformers/safetensors en el modelo original) |

## Arquitectura y entrenamiento
No hay información detallada en la documentación disponible sobre la arquitectura interna, el número de capas, el tipo de atención ni el dataset de entrenamiento del modelo base. Por la nomenclatura ("gemma-4-E4B-it") se corresponde con la familia Gemma 4 de Google en su variante E4B instruida, pero el repositorio no documenta la configuración del modelo ni los datos utilizados en el ajuste SDFT (Supervised Dialogue Fine-Tuning) ni en el proceso de "abliteration" aplicado por el autor original Amyclas.

El pipeline de cuantización de mradermacher sí está documentado: se genera una versión estática sin tensor quantization adicional (output_tensor_quantised: 1, convert_type: hf), con archivos independientes por tipo de cuantización. La model card menciona además una versión "i1" (imatrix/weighted) disponible en otro repositorio. Se incluyen archivos mmproj (multi-modal projector) en Q8_0 y f16, lo que confirma que el modelo base dispone de rama multimodal, aunque el repo no detalla la arquitectura de visión ni el proceso de alineación. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de texto en inglés y conversación multi-turno orientada a roleplay y personajes.
- Capacidad multimodal (adicional a texto): el repo incluye archivos mmproj para proyección de imágenes en llama.cpp.
- Ajuste con abliteration: el autor declara la etiqueta "abliterated" y los nombres "Heretic"/"Apostate", lo que sugiere reducción de rechazos ante contenido sensible, orientado a narrativa de personajes.
- Conversación: la model card declara "conversational" en los tags del Hub.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Tool calling, function calling, razonamiento matemático, generación de código y capacidades de agente: no documentados en la model card.
- Capacidades multilingües: solo inglés declarado explícitamente; no disponible para otros idiomas.
- Modo "thinking": no documentado.

## Casos de uso
- Roleplay y narrativa interactiva: el modelo está ajustado específicamente para conversación de personajes (RP) y abliteration, por lo que es adecuado para proyectos de ficción, simulaciones conversacionales o ChatGPT alternativos sin filtros de rechazo estrictos, ejecutados en local.
- Desarrollo de personajes para juegos y apps: la cuantización GGUF permite integrar el modelo en aplicaciones de escritorio o web mediante llama.cpp con un coste de viabilidad en hardware de consumo; el ajuste RP resulta relevante para diálogos de NPCs.
- Asistente conversacional local en inglés: la distribución de cuantizaciones (desde Q2_K de 4,5 GB hasta Q8_0 de 8,1 GB) permite ejecutar en portátiles con GPU de 8-16 GB, útil para privacidad de datos en diálogo.
- Prototipado multimodal: los archivos mmproj permiten procesar imágenes junto con texto para tareas como descripción de escenas o asistencia visual en entornos con rama multimodal, aunque el repo no detalla qué capacidades de visión conserva el modelo tras el ajuste.
- Evaluación comparativa de abliteration: investigadores que analizan cuánto afecta el proceso de eliminación de rechazos a la calidad de un modelo pequeño pueden usar estas cuantizaciones para medir degradación con distintas precisiones (Q2_K a Q8_0).
- Distribución en entornos offline: la conversión GGUF y la disponibilidad de múltiples cuantizaciones permite empaquetar el modelo en sistemas sin conexión (edge, kioscos, estaciones aisladas) donde el original en safetensors sería demasiado pesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~4,5 GB y ~8,1 GB según la cuantización elegida (Q2_K a Q8_0); aproximadamente 15 GB para la versión f16.
- GPU recomendadas: no disponibles específicamente para este modelo, pero por tamaño cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070/4080/4090 y en GPUs profesionales como A100 o H100 para despliegue en servidor.
- Cabe en consumer GPU: sí, en las cuantizaciones más bajas (Q2_K a Q4_K_M) cabe en GPUs de 6-8 GB; Q8_0 requiere ~8-10 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la rama multimodal requiere soporte de mmproj en llama.cpp.
- Latencia y throughput estimados: no disponibles.
- Los archivos mmproj Q8_0 (0,7 GB) y f16 (1,1 GB) añaden memoria adicional para la rama multicodal.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observación |
|---|---|---|---|---|---|
| gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun (cuantizado GGUF) | 7,46 B | no disponible | Apache 2.0 | Hugging Face | Variante abliterated y RP en inglés; cuantizaciones hasta Q8_0 |
| Gemma 4 E4B-it original | similar | no disponible | Gemma terms (no confirmado) | Hugging Face | Modelo base sin abliteration ni ajuste RP |
| Modelos cuantizados GGUF de 7B de propósito general | ~7 B | variable | variable | Hugging Face | Alternativas genéricas, no especializadas en RP |

No se dispone de datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias
- Este repositorio es un paquete de cuantizaciones; no incluye documentación sobre el proceso de entrenamiento ni del ajuste del modelo base, lo que dificulta evaluar su fiabilidad técnica.
- El ajuste de abliteration y RP ("Apostate", "Heretic") implica que el modelo puede reducir sus rechazos ante contenido sensible o inapropiado; su uso en producción requiere moderación externa.
- Sólo se declara inglés como idioma soportado; el uso en otros idiomas no está garantizado.
- Riesgo de alucinación: no documentado, pero común en modelos de 7B y potenciado en cuantizaciones bajas (Q2_K, Q3_K_S).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; la model card recomienda Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "best quality".
- La licencia Apache 2.0 se declara en el repo, pero el modelo base procede de Gemma 4 (Google); conviene verificar la compatibilidad con los términos de uso del modelo original antes de uso comercial.
- Capacidades como tool calling, generación de código, matemáticas o agentes no están documentadas; no deben asumirse.
- Los archivos mmproj añaden complejidad a la inferencia y requieren compatibilidad del runtime; no todas las interfaces de llama.cpp soportan la rama multimodal.
- El tamaño total del repositorio (76,4 GB) obliga a descargar únicamente los archivos de cuantización necesarios.
- La model card no incluye información sobre context window, lo que limita la planificación de casos de uso con contexto largo.
- El modelo está orientado a "conversational" según los tags del Hub; la generación de texto técnico puede verse afectada por el ajuste RP.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF
- Modelo base: https://huggingface.co/Amyclas/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-i1-GGUF
- Página de overview del autor: https://hf.tst.eu/model#gemma-4-E4B-it-SDFT_Heretic_RP-ApostateRerun-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Grafo de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
