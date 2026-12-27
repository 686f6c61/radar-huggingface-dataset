# kingjones777/Phi-4-Reasoning-Vision-15B-ROCmFP4-GGUF

## Resumen

Phi-4-Reasoning-Vision-15B-ROCmFP4-GGUF es una cuantización de 4 bits en formato GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario kingjones777. Incorpora el tipo de cuantización propietario `Q4_0_ROCMFP4_COHERENT` (ftype 102, 4,5 bits por peso), diseñado específicamente para GPUs AMD con arquitectura gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) bajo ROCm. El modelo base combina razonamiento y visión en un transformer de aproximadamente 14.659 millones de parámetros.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local de bajo consumo de memoria (7,93 GiB) para hardware AMD de gama integrada, con un rendimiento medido de 24,62 tok/s en decodificación, un 9,4 % más rápido y 0,5 GiB más pequeño que una cuantización Q4_K_M estándar. Sin embargo, requiere un fork específico de llama.cpp y parámetros de ejecución no estándar, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje), cuantizado a GGUF |
| Parametros totales | 14.659.507.200 (~15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (4,65 bpw), Q8_0_ROCMFPX (8,27 bpw), Q8_0_ROCMFPX_AGENT (8,40 bpw); mmproj en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), mmproj separado para visión |

## Arquitectura y entrenamiento

El modelo base es Phi-4-Reasoning-Vision-15B de Microsoft, un transformer multimodal que integra una torre de visión y un modelo de lenguaje con capacidades de razonamiento. Esta versión concreta es una cuantización del GGUF F16 original (27,96 GiB), lo que garantiza que no se ha requerido a partir de una versión de menor precisión. Las capas de feed-forward y atención se almacenan en formato ROCmFP4 (4,5 bits con dos escalas por cada 32 pesos), mientras que la cabeza de salida y los embeddings de entrada usan Q6_K (6,56 bits); las normas y escalas se mantienen en FP32. La torre de visión se conserva en BF16 en un archivo mmproj independiente de 0,86 GB.

No se dispone de información sobre el conjunto de datos de entrenamiento del modelo base, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó sin reentrenamiento; según la model card, no se ha ejecutado ninguna prueba de perplejidad ni comparación A/B de calidad frente al modelo sin cuantizar.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso (el nombre del modelo base indica capacidades de reasoning).
- Procesamiento multimodal: descripción e interpretación de imágenes mediante la torre de visión incluida en el mmproj BF16.
- Razonamiento matemático básico: verificado en pruebas de memoria (17×23 = 391, días de 2024 = 366).
- Conocimiento factual: verificado en pruebas de memoria (capital de Japón = Tokio).
- Soporte de tool calling y function calling: no evaluado según el autor.
- Soporte de agentes: el modelo base no tiene cabeza de borrador MTP; la variante AGENT no muestra ventajas medibles.
- Capacidades multilingües: únicamente inglés declarado.
- Modo de razonamiento extendido: presumible por la familia Phi-4-Reasoning, sin verificación específica en esta cuantización.

## Casos de uso

- Inferencia local en AMD Ryzen AI MAX+ 395 (Strix Halo): el formato ROCmFP4 está optimizado para gfx1151 con ROCm 7.2.4, ofreciendo 24,62 tok/s en un equipo con memoria unificada de 128 GB, ideal para desarrollo en portátiles o mini-PC AMD sin GPU dedicada.
- Asistente multimodal de escritorio: con el mmproj BF16 se pueden procesar imágenes (capturas, diagramas, fotos) y responder preguntas sobre ellas en local, sin enviar datos a la nube.
- Prototipado de razonamiento visual: útil para experimentar con pipelines de visión + razonamiento a coste cero de API en un entorno de desarrollo con GPU integrada AMD.
- Evaluación de cuantizaciones: esta ficha sirve como referencia para comparar ROCmFP4 (4,65 bpw, 7,93 GiB, 24,91 tok/s) frente a cuantizaciones Q4_K_M (22,50 tok/s) en el mismo hardware.
- Aplicaciones educativas o de investigación con restricciones de memoria: el tamaño de 8,0 GiB permite ejecutar el modelo junto con el mmproj en 8–9 GiB de memoria total, viable en un amplio rango de configuraciones.
- Generación de descripciones y etiquetas de imagen en inglés: la torre de visión verificada (descripción de PNG rojo 8×8 como "Red") permite tareas básicas de clasificación visual y captioning.
- Automatización de razonamiento con contexto medio: la cuantización 4-bit mantiene coherencia en preguntas factuales y aritmética sencilla, adecuada para tareas de asistencia no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona únicamente mediciones de velocidad de decodificación y pruebas de correctitud con prompts de memoria:

| Metrica | Este modelo (ROCmFP4) | Q4_K_M | Variante ROCmFPX Q8 | Variante AGENT |
|---|---:|---:|---:|---:|
| Tamano | 7,93 GiB (8,0 GiB) | 8,5 GiB | 8,0 GiB | 8,0 GiB |
| BPW | 4,65 | — | 8,27 | 8,40 |
| Decode mediana | 24,62 tok/s | 22,50 tok/s | 14,15 tok/s | 14,08 tok/s |
| Rango | 23,42–25,37 | 22,25–22,50 | 14,13–14,20 | 14,06–14,09 |
| Mejora vs Q4_K_M | +9,4 % | referencia | — | — |

Hardware de medida: Ryzen AI MAX+ 395 (gfx1151, 128 GB memorio unificada), ROCm 7.2.4, binario ROCmFPX-2809dc5, `-fa off`, mediana de 3 repeticiones.

Correctitud verificada: 17×23 ⇒ 391; capital de Japón ⇒ Tokio; días de 2024 ⇒ 366; PNG rojo 8×8 descrito como "Red".

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,0 GiB para el modelo 4-bit + 0,86 GB para el mmproj BF16 (aproximadamente 9 GiB total en el caso multimodal).
- GPU recomendada específicamente: AMD Ryzen AI MAX+ 395 (gfx1151 / Strix Halo) con ROCm 7.2.4.
- Otras GPUs AMD o NVIDIA: no verificadas; el formato ROCmFP4 solo existe en el fork de llama.cpp con ROCm.
- Cabe en GPU consumer: en el chip integrado del Ryzen AI MAX+ 395 con memoria unificada de 128 GB; no se ha verificado en GPUs consumer dedicadas tipo RTX 4090.
- Opciones de despliegue: exclusivamente llama.cpp con el fork ROCmFPX (https://github.com/charlie12345/ROCmFPX); llama.cpp upstream no puede cargar el formato ftype 102.
- Paralelismo: vLLM, TGI y Ollama no están soportados por el formato propietario.
- Parámetros obligatorios: `-fa off` para no romper la ruta de visión en gfx1151, y cargar el mmproj BF16 incluido.
- Latencia y throughput medidos: 24,62 tok/s en decodificación (mediana de 3 repeticiones, rango 23,42–25,37), en un sistema sin otra carga.
- Almacenamiento: el repositorio completo ocupa 39,9 GB por contener las tres variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Velocidad | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este modelo (ROCmFP4 COHERENT) | ~15B | 4,65 bpw | 7,93 GiB | 24,62 tok/s | MIT | AMD gfx1151 |
| Q4_K_M (mismo base) | ~15B | 4 bits estándar | 8,5 GiB | 22,50 tok/s | MIT | Cualquiera con llama.cpp |
| ROCmFPX Q8_0 | ~15B | 8,27 bpw | 14,11 GiB | 14,15 tok/s | MIT | AMD gfx1151 |
| ROCmFPX Q8_0 AGENT | ~15B | 8,40 bpw | 14,34 GiB | 14,08 tok/s | MIT | AMD gfx1151 |

La ventaja diferencial de esta cuantización es la combinación de menor tamaño (7,93 GiB) y mayor velocidad (24,62 tok/s) frente a Q4_K_M en el mismo chip. Las variantes Q8 existen para obtener mayor precisión a costa de aproximadamente 1,7× menor rendimiento.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (charlie12345/ROCmFPX); no funciona con llama.cpp upstream, lo que complica el mantenimiento y la compatibilidad futura.
- `-fa off` obligatorio: la atención flash rota la ruta de visión en gfx1151.
- No hay evaluación de perplejidad ni comparación A/B de calidad frente al modelo base; las pruebas de correctitud son prompts de memoria poco discriminatorios.
- No se ha probado con contexto largo ni con tool calling; el rendimiento en esos escenarios es desconocido.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Hardware de destino muy específico (AMD gfx1151 + ROCm 7.2.4); sin verificación en NVIDIA u otras GPUs AMD.
- El modelo base es de razonamiento y visión, por lo que la cuantización 4-bit puede degradar más su precisión en tareas de razonamiento complejo que en tareas conversacionales.
- Riesgo de alucinación inherente a los modelos de lenguaje: no hay evaluación publicada de fiabilidad en producción.
- Licencia MIT del modelo base, pero las herramientas de cuantización y el fork de llama.cpp tienen sus propias condiciones (no detalladas en la información disponible).
- El repositorio ocupa 39,9 GB al incluir todas las variantes, aunque solo la 4-bit es recomendable por rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Phi-4-Reasoning-Vision-15B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Fork llama.cpp con ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Phi-4-Reasoning-Vision-15B-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 8-bit: https://huggingface.co/kingjones777/Phi-4-Reasoning-Vision-15B-ROCmFPX-Q8_0-GGUF
