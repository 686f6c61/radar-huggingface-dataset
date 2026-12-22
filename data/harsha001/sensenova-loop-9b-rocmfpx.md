# Harsha001/SenseNova-Loop-9B-ROCmFPX

## Resumen

SenseNova-Loop-9B-ROCmFPX es una cuantización en formato GGUF del modelo visión-lenguaje SenseNova-Loop-9B (9B parámetros, licencia Apache-2.0), publicada por el usuario Harsha001 y orientada a hardware AMD, en particular a los APU Strix Halo. El modelo base combina un transformer con un bucle de capas: 24 de sus 32 capas del decodificador se ejecutan dos veces por token (56 pasadas de capa en total), con mezcla de dos flujos residuales dentro de la parte en bucle (mHC). Acepta texto e imágenes y produce texto.

La relevancia de esta ficha radica en dos aspectos. Primero, el modelo base es un VLM de 9B con razonamiento y modo de pensamiento, disponible en inglés y chino. Segundo, la cuantización ROCmFPX emplea kernels específicos para AMD y requiere una build concreta del fork ROCmFPX (HV3002/ROCmFPX, del 18 de noviembre de 2026 o posterior), ya que la arquitectura `sensenova_loop` no está soportada por llama.cpp estándar, LM Studio ni Ollama.

Los desarrolladores del modelo original son el equipo SenseNova; esta publicación es una cuantización no oficial que no ha sido probada aún en hardware AMD según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con capas compartidas (24 de 32 capas del decodificador ejecutadas dos veces por token, 56 pasadas de capa) y mezcla de dos flujos residuales (mHC) en la parte en bucle |
| Parámetros totales | 8.956.949.625 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (ROCmFPX), Q6_K (ROCmFPX, `Q6_0_ROCMFPX`), Q4_0 (ROCmFP4-FAST para Strix Halo, atención y salida en 8 bits) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (visión: archivo `mmproj` F16 separado) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es un transformer de 9B parámetros con una innovación estructural: 24 de sus 32 capas del decodificador se comparten y se aplican dos veces por token, lo que da lugar a 56 pasadas de capa por token. Dentro de la parte en bucle se mezclan dos flujos residuales (mHC, multi-stream residual mixing). La arquitectura, denominada `sensenova_loop`, reutiliza el esquema de capas híbridas de Qwen3.5 en el soporte de llama.cpp del fork ROCmFPX.

La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos deberían consultarse en la model card del modelo original. Sí se indica que el modelo dispone de un head de multi-token prediction (MTP) que no se incluye en estos GGUF, y que la plantilla de chat trae un bloque de pensamiento (etiquetas think) que puede omitirse iniciando la respuesta con un bloque think vacío. El autor advierte además que el modelo es más sensible a la cuantización que un 9B convencional con el mismo layout: el mismo recetario sobre un fine-tune de Qwen3.5-9B derivó entre siete y diez veces menos, probablemente porque los errores de redondeo en las capas compartidas atraviesan el bucle dos veces.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el encoder de visión `mmproj` en F16.
- Razonamiento con modo de pensamiento opcional (bloque think en la plantilla de chat).
- Capacidad de razonamiento multi-paso y respuesta a preguntas de conocimiento general (verificado: "The capital of France is Paris.").
- Descripción de imágenes simples (verificado en la model card: círculo rojo arriba a la izquierda y cuadrado azul abajo a la derecha sobre fondo blanco).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual en local sobre APU AMD Strix Halo: el archivo Q4_0 ROCmFP4-FAST (6,6 GB) está pensado para ejecutarse en memoria unificada de Strix Halo, permitiendo describir imágenes y responder preguntas en un equipo de escritorio sin GPU dedicada.
- Atención al cliente multimodal en inglés o chino: el modelo acepta texto e imágenes y mantiene conversaciones multi-turno; útil para soporte que recibe capturas de pantalla o fotos de producto.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o gráficos combinando el encoder de visión con razonamiento en modo pensamiento.
- Prototipado de investigación en arquitecturas en bucle: al ser un modelo Apache-2.0 con arquitectura novedosa, sirve para estudiar el efecto de la cuantización en capas compartidas comparando las versiones Q8, Q6 y Q4.
- Evaluación de kernels ROCmFPX en AMD: la propia model card solicita a la comunidad reportar velocidad y calidad en hardware AMD, por lo que un caso de uso directo es la validación comparativa de kernels ROCm frente a cuantizaciones estándar.
- Despliegue en pipelines con llama.cpp fork: integrable en scripts que usen la build HV3002/ROCmFPX mediante `llama-server` o `llama-cli`, con el archivo `mmproj` cargado para entrada de imágenes.
- Educación y demostraciones offline: el archivo Q8 (9,3 GB) permite ejecutar un VLM de 9B sin conexión, con calidad cercana a BF16 (KL 0.0012) para demostraciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la cuantización frente a BF16 (perplejidad 14.46, wikitext-2, 40 chunks de 512 tokens, GPU NVIDIA GB10):

| Archivo | Tamaño | KL a BF16 | Mismo token top | Notas |
|---|---:|---:|---:|---|
| `SenseNova-Loop-9B-Q8_0_ROCMFPX.gguf` | 9,3 GB | 0,0012 | 98,7 % | Recomendado como punto de partida |
| `SenseNova-Loop-9B-Q6_K_ROCMFPX.gguf` | 7,4 GB | 0,013 | 95,5 % | Q6_0_ROCMFPX, kernels AMD del fork |
| `SenseNova-Loop-9B-Q4_0_ROCMFP4_STRIX_O8.gguf` | 6,6 GB | no medido | no medido | ROCmFP4-FAST para Strix Halo |
| `mmproj-SenseNova-Loop-9B-F16.gguf` | 0,9 GB | — | — | Encoder de visión, necesario para imágenes |

Como referencia, las cuantizaciones estándar medidas con el mismo método: Q6_K stock (7,4 GB, KL 0,012, 95,9 % mismo token) y Q8_0 stock (9,5 GB, KL 0,0023, 98,5 %). El Q8 ROCmFPX es más pequeño que el Q8_0 estándar y aproximadamente la mitad de lejos de BF16; a 6 bits, el Q6_K estándar es ligeramente más fiel (0,012 frente a 0,013).

## Requisitos de hardware

- VRAM/memoria estimada: Q8_0 ROCmFPX 9,3 GB + mmproj 0,9 GB; Q6_K ROCmFPX 7,4 GB + mmproj 0,9 GB; Q4_0 ROCmFP4-FAST 6,6 GB + mmproj 0,9 GB. Añadir margen para KV cache y overhead del runtime.
- GPU recomendadas: el objetivo declarado es AMD Strix Halo (memoria unificada, el archivo Q4 está optimizado para él). La model card menciona pruebas de validación en NVIDIA GB10 y en CPU, pero no se han probado los archivos en hardware AMD todavía.
- GPU de consumo: no disponible (no se indica compatibilidad con RTX 4090 ni similares; el fork ROCmFPX añade kernels AMD específicos).
- Opciones de despliegue: exclusivamente la build HV3002/ROCmFPX de llama.cpp (18 de noviembre de 2026 o posterior). llama.cpp estándar, LM Studio, Ollama y builds antiguas de ROCmFPX no cargan estos archivos, incluido el de 6 bits.
- Latencia y throughput: no disponible. La model card advierte que el bucle y la mezcla de flujos generan muchas operaciones GPU pequeñas por token, por lo que la generación es más lenta que en un 9B convencional del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-ROCmFPX (esta ficha) | 8,96B | no disponible | KL 0,0012 (Q8) frente a BF16 | Apache-2.0 | GGUF para fork ROCmFPX |
| SenseNova-Loop-9B (original BF16) | 8,96B | no disponible | Referencia (perplejidad 14,46 en wikitext-2) | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen3.5-9B (fine-tune) | ~9B | no disponible | Menor deriva por cuantización (7-10x menos según el autor) | no disponible | no disponible |

No se dispone de comparativas de benchmark con otros VLM de 9B en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial: la cuantización la mantiene Harsha001; todos los créditos del modelo van al equipo SenseNova.
- No probada en hardware AMD: los archivos se han validado en CPU y en NVIDIA GB10, pero no en las GPUs AMD para las que están optimizados.
- Requiere un fork concreto de llama.cpp (HV3002/ROCmFPX, build del 18/11/2026 o posterior); sin él los archivos no cargan.
- Mayor sensibilidad a la cuantización que un 9B convencional: los errores de redondeo atraviesan dos veces las capas compartidas del bucle. Para la máxima fidelidad a BF16, usar el archivo de 8 bits.
- El archivo Q4 Strix Halo no tiene métricas de KL ni de coincidencia de token top; solo superó una prueba corta de respuesta ("The capital of France is Paris.").
- El head de multi-token prediction (MTP) no está incluido.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a los LLM/VLM; no se aportan evaluaciones de seguridad ni de sesgos.
- Generación más lenta que un 9B estándar por la naturaleza del bucle y la mezcla de flujos.
- Las métricas de KL se midieron sobre texto general en inglés (wikitext-2), no sobre tareas de razonamiento, código o agentes, por lo que no predicen el rendimiento en benchmarks.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Harsha001/SenseNova-Loop-9B-ROCmFPX
- Modelo original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Código del modelo original: https://github.com/OpenSenseNova/SenseNova-Loop
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Publicación relacionada mencionada en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
