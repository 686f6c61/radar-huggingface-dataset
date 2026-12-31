# alphawolfdev/Sundance-E2B-it-qat-DPO-GGUF

## Resumen

Sundance-E2B-it-qat-DPO-GGUF es un ajuste fino derivado de Huihui-gemma-4-E2B-it-qat orientado a escritura creativa, juego de rol (roleplay) y narrativa ambientada en el siglo XIX, con especial afinidad por escenarios fronterizos del Oeste. Lo publica el usuario alphawolfdev en Hugging Face y está distribuido exclusivamente en formato GGUF para inferencia local con llama.cpp y derivados.

El modelo se construye sobre la familia Gemma 4 con 4.628.569.635 parámetros de pesos completos, contexto no especificado en la documentación disponible y soporte declarado de inglés y español. La relevancia práctica radica en su especialización: mezcla tres colecciones literarias de 4.000 muestras cada una (Timberline, Penny y Nifty) para obtener una voz narrativa de época, pensamiento en cadena retenido y respuestas sin filtros para temáticas adultas.

Está etiquetado como `not-for-all-audiences` y dirigido a audiencias mayores de 18 años. Su evaluación declarada se limita a IFEval (73,57 % de precisión estricta a nivel de prompt), sin datos publicados de capacidades generales de razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (detalles internos no disponibles) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones Q4_0 y Q4_0-Q8_0 (según variantes publicadas); base QAT q4_0 |
| Idiomas soportados | inglés y español |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 17,0 GB con varias cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, que a su vez procede de Gemma 4 en una variante de 2B activos aproximadamente y entrenada con cuantización consciente del entrenamiento (QAT) en q4_0. Sobre esa base se aplicó un proceso de abliteración y posteriormente un ajuste DPO (el nombre incluye el sufijo DPO y el modelo base se describe como abliterated), lo que explica el carácter sin censura de las respuestas.

El entrenamiento de especialización combina tres conjuntos de 4.000 muestras literarias: Timberline (literatura fronteriza del siglo XIX en inglés y español), Penny (el *Irish Penny Journal* del siglo XIX, con prosa de época y folclore) y Nifty (literatura adulta en inglés y español). No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de esas muestras. El modelo conserva el modo de pensamiento en cadena (mencionado en la model card como chain of thought), de modo que planifica la respuesta antes de generarla; la documentación no usa literales de etiquetas think pero advierte de que el DRY sampling debe permanecer desactivado cuando ese modo está activo.

## Capacidades

- Generación de texto narrativo con voz de época (diálogo, descripciones, cartas, entradas de diario).
- Roleplay de personajes con seguimiento de motivaciones y consistencia de escena.
- Razonamiento paso a paso mediante cadena de pensamiento retenida.
- Escritura creativa en inglés y español de forma bilingüe.
- Temática adulta y ficción sin filtros, con etiqueta explícita `nsfw` y `not-for-all-audiences`.
- Adaptación a otros géneros narrativos: misterio, gótico, aventura, romance, ciencia ficción.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión ni audio.

## Casos de uso

- Escritura de ficción histórica: el modelo genera capítulos, pasajes y diálogos con vocabulario y ritmo del siglo XIX, aprovechando Timberline y Penny como inspiración directa.
- Roleplay interactivo con personajes: mantener conversaciones donde el personaje tiene biografía propia es posible gracias a la cadena de pensamiento retenida, que ayuda a seguir motivaciones y detalles de escena.
- Prototipado de videojuegos narrativos: integrar el GGUF en un motor con llama.cpp permite generar descripciones dinámicas de lugares y NPC en ambientación del Oeste.
- Chatbot de personaje para comunidades de rol: el modelo responde en inglés y español, lo que permite atender usuarios bilingües sin cambiar de checkpoint.
- Generación de documentación diegética: cartas, diarios, telegramas o notas manuscritas con registro de época, útiles en juegos de mesa o proyectos transmedia.
- Ficción adulta y romance sin restricciones: la ausencia de rechazos rígidos permite narrar escenas maduras sin necesidad de reescribir la salida.
- Experimentación con modelos abliterados: sirve como referencia práctica para estudiar cómo afecta la abliteración más DPO a un modelo QAT de Gemma 4.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 73,57 % (error estandar 1,90) |
| IFEval | Instruction-Level Strict Accuracy | 80,94 % |
| IFEval | Prompt-Level Loose Accuracy | 77,45 % (error estandar 1,80) |
| IFEval | Instruction-Level Loose Accuracy | 84,17 % |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

## Requisitos de hardware

- VRAM recomendada por el autor: 8 GB o más para Q4_0 y Q4_0-Q8_0; 12-16 GB o más para la versión BF16 (que no se distribuye en este repo GGUF).
- Prácticamente cualquier GPU de consumo moderna con 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10G) puede ejecutar la cuantización Q4_0.
- La cuantización Q4_0-Q8_0 (atención y FFN en Q8_0) ocupa algo más de VRAM pero mantiene más detalle en capas críticas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la tag `endpoints_compatible` indica compatibilidad con Inference Endpoints del Hub.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados por el autor: `--temp 1.0 --top-k 64 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.05 --repeat-last-n 64`, con DRY sampling en 0 si la cadena de pensamiento está activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Sundance-E2B-it-qat-DPO-GGUF | 4.628.569.635 (pesos completos) | no disponible | no disponible | Narración histórica y roleplay sin filtros, inglés/español |
| Huihui-gemma-4-E2B-it-qat abl iterado (base) | no disponible | no disponible | no disponible | Gemma 4 base sin censura, sin especialización literaria |
| Gemma 4 E2B-it (oficial) | no disponible | no disponible | Gemma Terms of Use (no disponible en la fuente) | Asistente generalista multilingüe |
| Otros GGUF de roleplay en HF | no disponible | no disponible | variable | Modelos similares de comunidades, sin evaluación pública |

No se dispone de comparativas cuantitativas con alternativas publicadas en la información proporcionada; los datos de contexto, licencia y benchmarks de los modelos comparables no están disponibles.

## Limitaciones y advertencias

- Contenido adulto: el modelo se entrenó en parte con literatura adulta y está marcado como `not-for-all-audiences`; no debe desplegarse en aplicaciones accesibles a menores.
- Riesgo de alucinación: propio de un modelo de ~4,6B parámetros; las respuestas narrativas pueden inventar hechos históricos con apariencia verosímil.
- Sesgos: no hay análisis publicados de sesgos de género, raza o etnia; el corpus del siglo XIX puede reproducir estereotipos de la época.
- Idiomas: solo se declaran inglés y español; otros idiomas pueden degradar la calidad.
- Licencia no disponible: la ausencia de licencia explícita impide asumir uso comercial sin verificar previamente los términos.
- Base abliterada: la eliminación de capas de rechazo puede aumentar la generación de contenido inapropiado incluso en contextos donde un modelo censurado respondería con una negativa.
- Ajuste de muestreo obligatorio: usar settings distintos a los recomendados produce repeticiones y deriva estilística; además, el DRY sampling debe desactivarse con riesgo de penalizar la cadena de pensamiento.
- Cuantización Q4_0: las variantes compactas introducen pérdida de precisión; para evaluaciones formales conviene usar la versión BF16 si se dispone de hardware suficiente.
- Sin benchmarks de razonamiento general: solo hay datos de IFEval, por lo que no se recomienda su uso en tareas de código o matemáticas sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-GGUF
- Modelo base cuantizado: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Versión completa (formato sin GGUF): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO
- Versión compacta GGUF adicional: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO-DPO-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/alphawolfdev/Sundance-E2B-it-qat-DPO-evals
- Informe de evaluación y muestras (incluido en el repo): evals/eval_results.md
