# lf2foce/phenau-legal-v0.1

## Resumen

Phê Nâu Legal v0.1 es un adaptador LoRA en vietnamita sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario lf2foce en Hugging Face. Se trata de un experimento de ajuste supervisado (SFT) orientado a tareas legales y fiscales en vietnamita: reformular preguntas cuando faltan datos, invocar herramientas de búsqueda documental y cálculo de impuestos, y redactar o editar cláusulas contractuales.

El adaptador ocupa unos 110 MB (0,1 GB en el repositorio) y no es un modelo autónomo: requiere cargar el modelo base Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales, según el identificador) junto con el adaptador mediante PEFT. El autor lo etiqueta explícitamente como experimental y advierte de que no debe usarse como única base para decisiones legales o financieras.

Su relevancia radica en que documenta un flujo completo de tool calling legal en un idioma de bajos recursos como el vietnamita, con métricas de evaluación propias (aunque de muestra muy pequeña) y una guía de integración con ms-swift, Transformers y PEFT. No obstante, no hay evaluación independiente ni benchmarks públicos de precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre modelo base Qwen/Qwen4-35B-A3B (MoE) |
| Parámetros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35.000 millones totales según nomenclatura) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que el tokenizador de MS-SWIFT registró las 392 muestras dentro de un límite de 4.096 tokens) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en BF16; el autor menciona ejecución en BF16) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible en los metadatos; el autor indica que los pesos base son de Qwen bajo Apache 2.0 (archivo LICENSE.base) |
| Formato de pesos | safetensors (adapter_model.safetensors), librería PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 añadido al modelo base Qwen/Qwen4-35B-A3B, que según su nomenclatura es un modelo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos. El adaptador se entrenó mediante SFT durante una época sobre 392 conversaciones en vietnamita del conjunto de entrada V3.1a, que incluye 314 turnos de búsqueda documental y 31 turnos de cálculo de impuestos. Los datos son situaciones sintéticas generadas con asistencia de Gemini y revisadas por IA, según el autor.

El entrenamiento se realizó con Codex (OpenAI) sobre 2 GPU RTX PRO 6000 Blackwell de 96 GB en BF16 con FSDP2: 27,55 millones de parámetros actualizados en 49 pasos, con una media de 17,37 segundos por paso y una pérdida media de entrenamiento de 0,685. El entorno de referencia es ms-swift 4.6.2, Transformers 5.26.0, PEFT 0.22.0 y PyTorch 2.9.1 con CUDA 12.9. El autor advierte de que el cargador de MS-SWIFT puede ejecutar código Python del modelo base y recomienda revisar el código en la revisión fijada antes de cargarlo.

## Capacidades

- Generación de texto en vietnamita orientada a consultas legales y fiscales.
- Tool calling / function calling con dos herramientas descritas en tools.json: legal_search (búsqueda documental) y tax_calculate (cálculo de impuestos).
- Reformulación de preguntas cuando faltan datos (capacidad de pedir aclaraciones antes de responder).
- Citación de fuentes numeradas ([1], [2]) vinculadas a resultados reales de búsqueda.
- Redacción y edición de cláusulas contractuales.
- Razonamiento multi-paso limitado: encadenar búsqueda documental y cálculo de impuestos.
- Modo de razonamiento desactivado en las pruebas del autor (se indica "tắt thinking", es decir, etiquetas think desactivadas).
- No incluye visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente legal de primera línea en vietnamita: el modelo puede gestionar consultas sobre contratos de alquiler, sociedades o medios de comunicación, pidiendo aclaraciones cuando faltan datos antes de emitir conclusiones, gracias a su entrenamiento específico en reformulación de preguntas.
- Búsqueda documental con citación: integrado con un servicio de recuperación externo (no incluido en el adaptador), el modelo genera llamadas a legal_search y devuelve respuestas con referencias numeradas [1], [2] verificables contra los resultados reales.
- Cálculo fiscal asistido: mediante la herramienta tax_calculate, el modelo puede extraer parámetros de una consulta y emitir la llamada de cálculo, útil en herramientas de simulación de impuestos para pymes vietnamitas.
- Redacción y revisión de cláusulas contractuales: el adaptador está entrenado para proponer o editar cláusulas, lo que permite usarlo como borrador asistido en flujos de contratación, siempre con revisión humana.
- Clasificación y enrutado de consultas legales: al soportar tool calling, puede decidir si una consulta requiere búsqueda documental, cálculo fiscal o aclaración previa, actuando como router en un pipeline de atención legal.
- Prototipado de agentes legales en vietnamita: sirve como base para experimentar con agentes multi-paso en un idioma con pocos recursos, aunque el autor lo restringe a uso experimental.
- Evaluación comparativa de adaptadores LoRA: el repositorio documenta métricas de ablación (con y sin adaptador) que pueden replicarse como referencia metodológica en proyectos de fine-tuning legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones propias de muestra pequeña, realizadas el 16/12/2026 con decodificación voraz y thinking desactivado:

| Prueba | Modelo base | Con LoRA | Notas |
|---|---|---|---|
| Llamada legal_search completa en el primer turno (16 casos) | 13/16 | 11/16 | El adaptador no supera al base en esta métrica |
| Pregunta de aclaración ante datos insuficientes (1 caso) | Sí | Sí | Ambos se comportan igual |
| Llamada tax_calculate con todos los parámetros correctos (4 variantes) | 1/4 | 1/4 | Medición del siguiente turno, sin ejecutar la herramienta |
| Citación correcta del conjunto de fuentes objetivo con contexto invertido (9 pares) | 1/9 | 7/9 | Con fuentes extra permitidas: 6/9 base, 7/9 LoRA |
| Llamada legal_search completa con guía de dos herramientas (16 casos) | 14/16 | 13/16 | Cambian guía y conjunto de herramientas a la vez |

El propio autor concluye que la muestra es pequeña y que no hay evidencia de que el adaptador mejore al modelo base en la tarea legal global. Los límites de generación usados fueron 192 tokens para el primer turno, 256 para el caso fiscal y 512 para la prueba de inversión de fuentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa unos 110 MB, pero el modelo base Qwen4-35B-A3B en BF16 requiere del orden de 64-70 GB de VRAM (el autor usa un mapa de memoria de 64 GiB en la GPU 0 y 80 GiB en la GPU 1).
- GPU recomendadas: el autor entrenó con 2× RTX PRO 6000 Blackwell de 96 GB. Para inferencia en BF16 se necesitan GPUs de clase A100 80 GB, H100 80 GB o similares; con cuantización (no documentada por el autor) podría reducirse el requisito.
- ¿Cabe en GPU de consumo? No en BF16 con el modelo base completo de 35B MoE; se requeriría cuantización, no documentada en la ficha.
- Opciones de despliegue: el autor documenta ms-swift (get_model_processor) con Transformers, PEFT y PyTorch; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de entrenamiento (17,37 s/paso en 2 GPU).

## Comparativa con modelos similares

No hay en la información proporcionada datos de benchmarks ni de modelos comparables de la misma categoría (adaptadores LoRA legales en vietnamita). La única referencia directa es el propio modelo base sin adaptador, cuyas métricas de ablación se recogen en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phê Nâu Legal v0.1 (LoRA) | Adaptador de 27,55 M actualizados sobre base 35B-A3B | No disponible (muestras dentro de 4.096 tokens) | Ver tabla de benchmarks | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (MoE) | No disponible | Mejor en llamada legal_search inicial (13/16 vs 11/16); peor en citación con contexto invertido (1/9 vs 7/9) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental" y advierte de que no debe usarse como única base para decisiones legales o financieras.
- Sin validación legal independiente ni evaluación pública de precisión.
- Muestra de evaluación muy pequeña (16-17 casos, 9 pares de contexto): los resultados no son estadísticamente concluyentes.
- El adaptador no supera al modelo base en la métrica principal de generación de llamadas a herramientas (11/16 frente a 13/16).
- Riesgos observados por el autor: responder demasiado pronto, modificar hechos durante la búsqueda documental y llamar a la calculadora con valores fuera del catálogo soportado.
- El adaptador no incluye el corpus documental, el servicio de búsqueda, la calculadora fiscal ni software de generación de documentos Word: la aplicación debe implementar esas funciones.
- La base documental usada para generar respuestas tiene fecha de corte 15/12/2026; debe reconsultarse según la fecha de aplicación.
- Solo soporta vietnamita; no hay datos sobre otros idiomas.
- Licencia del adaptador no especificada en los metadatos; los pesos base son Apache 2.0, pero la licencia de uso comercial del adaptador no está clara.
- El cargador de MS-SWIFT puede ejecutar código Python del modelo base; se recomienda revisar el código en la revisión fijada antes de cargarlo.
- No se incluyen datos de entrenamiento ni conjunto de test en el repositorio, lo que impide reproducir la evaluación.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/lf2foce/phenau-legal-v0.1
- Pesos LoRA: https://huggingface.co/lf2foce/phenau-legal-v0.1/resolve/main/adapter_model.safetensors
- Árbol de archivos: https://huggingface.co/lf2foce/phenau-legal-v0.1/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
