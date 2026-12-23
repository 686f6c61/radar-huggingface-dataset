# madebywest/maple-pro

## Resumen

Maple Pro es un empaquetado comunitario en formato GGUF del modelo Maple-Preview de DeepGrove, preparado por el usuario madebywest para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 20.214 millones de parámetros totales y aproximadamente 1.000 millones activos por token, distribuidos en 256 expertos con 8 activos por paso. El cuerpo principal de pesos ternarios (2 bits) se almacena en tensores `TQ2_0`, mientras que el head de salida y los embeddings se mantienen en `F16` y las normalizaciones y puertas en `F32`.

La relevancia de este empaquetado radica en que permite ejecutar un modelo de 20B con una ventana de contexto de 262.144 tokens (extendida desde los 131.072 nativos) en hardware de consumo, concretamente en un Apple M4 con 16 GB de memoria unificada, ocupando solo 5,91 GiB en disco y 7,0 GB de memoria del servidor. Incluye un presupuesto de razonamiento ("thinking budget") de 1024 tokens configurable como opción del servidor llama.cpp, lo que reduce la verbosidad de las respuestas y mejora la tasa de finalización dentro de un límite de tokens.

Los pesos no han sido modificados respecto al modelo base: no hay fine-tuning ni adaptadores fusionados. Maple Pro es un empaquetado comunitario, no una versión oficial de DeepGrove, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 256 expertos con 8 activos |
| Parametros totales | 20.214.030.336 (aprox. 20,2B) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 262.144 tokens (extendida desde 131.072 nativos) |
| Tipos de cuantizacion | Ternaria TQ2_0 (2 bits) para el cuerpo; F16 para embeddings y head; F32 para normas y puertas |
| Idiomas soportados | en, it, es, de, pt, fr, zh, ja, id, ko (y evaluados en MMMLU: ar, sw, hi, bn, yo) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Maple Pro hereda la arquitectura de Maple-Preview: un transformer con capas MoE de 256 expertos y 8 activos por token, con aproximadamente 1B de parámetros activos sobre un total de 20,2B. El empaquetado para llama.cpp mantiene 168 tensores en formato ternario `TQ2_0` (2 bits), con `token_embd.weight` y `output.weight` en `F16` y las normas y puertas en `F32`. No se han aplicado cambios a los pesos.

El modelo base incorpora un modo de razonamiento con etiquetas think que, en esta versión, se controla mediante un presupuesto de 1024 tokens configurable en el servidor llama.cpp (`--reasoning-budget`). Según la model card, esta configuración reduce la media de tokens por respuesta de 1172 a 943 en inglés, de 1414 a 1059 en italiano y de 1269 a 1096 en español, manteniendo o mejorando las métricas de seguimiento de instrucciones y matemáticas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en múltiples idiomas (inglés, italiano, español, alemán, portugués, francés, chino, japonés, indonesio y coreano, con evaluación adicional en árabe, suajili, hindi, bengalí y yoruba).
- Razonamiento con modo de pensamiento controlado por presupuesto de tokens (etiquetas think).
- Seguimiento de instrucciones (IFEval) y resolución de problemas matemáticos (GSM8K).
- Soporte de tool calling / function calling mediante el campo `tools=` de la API compatible con OpenAI y mediante restricciones gramaticales.
- Capacidad de razonamiento multi-paso y uso en agentes.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) a través de llama.cpp.
- Ejecución en dispositivo (on-device) con aceleración Metal en Apple Silicon.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede gestionar conversaciones multi-turno con contexto largo (262.144 tokens) en un portátil Apple M4 con 16 GB, con un consumo de memoria de 7,0 GB y respuestas de ~1000 tokens en unos 13 segundos.
- Atención al cliente automatizada: el soporte de tool calling permite integrar el modelo en flujos de consulta a bases de datos o sistemas de ticketing, manteniendo conversaciones largas gracias a la ventana extendida.
- Generación de código y asistencia en IDE local: el modelo puede ejecutarse con llama.cpp en hardware de consumo, ofreciendo autocompletado y explicación de código sin depender de la nube.
- Procesamiento de documentos extensos en idiomas europeos: con 262.144 tokens de contexto y buen rendimiento en inglés, italiano y español, es adecuado para resumen y extracción de información de contratos, informes o expedientes.
- Razonamiento matemático y resolución de problemas: GSM8K de 94,0 en zero-shot con 200 problemas, útil para tutores educativos o validación de cálculos en pipelines internos.
- Despliegue multilingüe en mercados europeos: soporte de seguimiento de instrucciones medido en inglés (74,0), italiano (62,5) y español (60,0), con cobertura adicional en alemán, portugués y francés.
- Servidor local con múltiples peticiones concurrentes: con 8 slots paralelos alcanza 196-207 tokens/s agregados, adecuado para equipos pequeños que necesiten una API interna compatible con OpenAI.
- Prototipado de agentes con presupuesto de razonamiento limitado: el `--reasoning-budget` de 1024 tokens permite acotar la latencia y el coste de cada respuesta en aplicaciones agénticas.

## Benchmarks y rendimiento

Datos comparativos entre Maple-Preview (stock) y Maple Pro, medidos en un Apple M4 con 16 GB, llama.cpp con Metal, decodificación greedy:

| Metrica | Maple-Preview (stock) | Maple Pro |
|---|---|---|
| IFEval strict, ingles | 67,5 | 74,0 |
| IFEval strict, italiano | 52,0 | 62,5 |
| IFEval strict, espanol | 54,0 | 60,0 |
| GSM8K (200 problemas, zero-shot) | 91,5 | 94,0 |
| Respuestas completadas en 3.072 tokens (EN / IT / ES) | 81,0 / 71,0 / 75,0 % | 90,0 / 87,5 / 83,5 % |
| Media de tokens por respuesta (EN / IT / ES) | 1172 / 1414 / 1269 | 943 / 1059 / 1096 |
| Tool calls, API `tools=`, argumentos exactos (150 prompts) | 67,3 | 66,0 |
| Tool calls, gramatica restringida, argumentos exactos | 65,3 | 63,3 |
| Ventana de contexto | 131.072 | 262.144 |
| Tamano de fichero | 5,91 GiB | 5,91 GiB |
| Memoria del servidor (Metal, idle) | 7,0 GB | 7,0 GB |

Rendimiento en MMMLU (100 preguntas por idioma): inglés 64, italiano 52, español 57, alemán 63, portugués 60, francés 57, chino 56, japonés 47, indonesio 47, coreano 40, árabe 37, suajili 35, hindi 29, bengalí 28, yoruba 26.

Rendimiento de inferencia (Apple M4, 16 GB, llama.cpp build 12858, Metal, greedy, 8 slots paralelos):
- Procesamiento de prompt: 1011 tokens/s (pp512).
- Generación en un solo flujo: 78,5 tokens/s (tg128).
- Throughput agregado con 8 peticiones paralelas: 196-207 tokens/s.
- Memoria del servidor: 7,0 GB.
- Respuesta típica de chat (~1000 tokens): ~13 segundos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,0 GB en reposo con Metal; el fichero GGUF ocupa 5,91 GiB.
- GPU recomendadas: Apple Silicon con Metal (medido en Apple M4 con 16 GB de memoria unificada). No se han publicado mediciones para GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 16 GB de memoria unificada. Para GPU dedicadas no hay datos publicados.
- Opciones de despliegue: llama.cpp (requiere build 12858 o superior con soporte para la arquitectura `maple`, tensores `TQ2_0` y la opción `--reasoning-budget`). El servidor expone API compatible con OpenAI en `/v1/chat/completions`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 1011 tokens/s de procesamiento de prompt, 78,5 tokens/s de generación en un flujo, 196-207 tokens/s agregados con 8 peticiones paralelas; ~13 s para una respuesta de ~1000 tokens.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la información disponible. El único punto de comparación documentado es el propio Maple-Preview en su configuración stock, frente al cual Maple Pro ofrece una ventana de contexto duplicada (262.144 frente a 131.072 tokens), mejor IFEval en inglés, italiano y español, mejor GSM8K y una reducción de la media de tokens por respuesta, a costa de una ligera caída en precisión de argumentos en tool calling (66,0 frente a 67,3 en API `tools=`).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maple Pro | 20,2B totales / ~1B activos | 262.144 | MIT | GGUF en Hugging Face |
| Maple-Preview (stock) | 20,2B totales / ~1B activos | 131.072 | MIT | Pesos oficiales en Hugging Face |

## Limitaciones y advertencias

- Es un empaquetado comunitario, no una versión oficial de DeepGrove; el autor lo indica explícitamente en la model card.
- Requiere una build de llama.cpp de 12858 o superior con soporte para la arquitectura `maple` y tensores `TQ2_0`; versiones anteriores no podrán cargar el modelo.
- El presupuesto de razonamiento es una opción del servidor; un loader que no lo configure servirá el comportamiento stock, con mayor verbosidad y menor tasa de finalización dentro de 3.072 tokens.
- La cuantización ternaria a 2 bits puede degradar la precisión en tareas sensibles; no se han publicado evaluaciones comparativas frente a los pesos originales en F16/BF16.
- El seguimiento de instrucciones en italiano (62,5) y español (60,0) es notablemente inferior al inglés (74,0), lo que debe tenerse en cuenta en producción multilingüe.
- El rendimiento en idiomas como hindi (29), bengalí (28) y yoruba (26) en MMMLU es bajo; no se recomienda su uso como modelo principal en esos idiomas.
- La precisión de argumentos en tool calling se reduce ligeramente frente al modelo stock (66,0 frente a 67,3 en API `tools=`; 63,3 frente a 65,3 con gramática restringida).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni datos de entrenamiento.
- Las mediciones de rendimiento proceden de una única máquina (Apple M4, 16 GB); no hay datos para otras plataformas.
- Licencia MIT: permite uso comercial, pero conviene conservar el texto de la licencia y la atribución a Maple-Preview y DeepGrove.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madebywest/maple-pro
- Modelo base Maple-Preview: https://huggingface.co/deepgrove/maple-preview
