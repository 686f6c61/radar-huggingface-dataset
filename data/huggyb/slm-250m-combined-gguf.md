# Huggyb/slm-250m-combined-GGUF

## Resumen

SLM 250M combined es un modelo de lenguaje de 255 millones de parametros entrenado integramente desde cero (tokenizer, preentrenamiento, SFT, DPO y GRPO) por el autor Huggyb, y distribuido en formato GGUF para su uso con llama.cpp y aplicaciones moviles como PocketPal AI o LLM Farm. La arquitectura es un decoder al estilo Llama con 20 capas, anchura 1.024, 16 cabezas de atencion y 4 cabezas KV, contexto de 1.024 tokens y tokenizer BPE a nivel de byte de 32.768 tokens.

El modelo combina en un solo checkpoint tres habilidades: conversacion general, aritmetica de dos digitos con traza escrita y conteo de letras en palabras, ademas de llamada a herramienta de calculadora. El preentrenamiento se realizo sobre 5.000 millones de tokens de FineWeb-Edu, seguido de SFT con smol-smoltalk, DPO con UltraFeedback binarizado y GRPO con datos sinteticos del propio proyecto.

Su relevancia actual es la de un experimento reproducible de extremo a extremo (todo el pipeline es abierto y esta en un repositorio de GitHub) que cabe en un movil: el archivo Q8_0 ocupa 272 MB y el Q4_K_M 172 MB, con velocidades de 72 y 96 tokens por segundo en CPU de escritorio. Es un modelo de investigacion, no un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder al estilo Llama (SwiGLU, RoPE base 10.000, RMSNorm, embeddings atados) |
| Parametros totales | 255.108.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint PyTorch original en Huggyb/slm-250m |

Detalles adicionales de arquitectura: 20 capas, anchura 1.024, 16 cabezas de atencion con 4 cabezas key/value, dimension intermedia SwiGLU de 2.752, tokenizer BPE a nivel de byte de 32.768 tokens entrenado sobre FineWeb-Edu.

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo Llama con atencion multi-cabeza agrupada (16 cabezas de consulta y 4 de clave/valor), activacion SwiGLU con dimension intermedia 2.752, normalizacion RMSNorm, embeddings atados entre entrada y salida y RoPE con base 10.000. El contexto maximo es de 1.024 tokens. El tokenizer es un BPE a nivel de byte de 32.768 tokens entrenado especificamente sobre FineWeb-Edu, y los token ids del GGUF coinciden con los del tokenizer propio del proyecto en 65.191 tokens de validacion.

El entrenamiento se hizo integramente desde cero en cuatro fases: preentrenamiento sobre 5.000 millones de tokens de FineWeb-Edu; SFT y chat replay con smol-smoltalk; DPO con UltraFeedback binarizado; y GRPO con datos sinteticos generados por los scripts del proyecto (sumas de dos digitos, llamadas a herramienta, deletreo y conteo de letras). La perplexity en FineWeb-Edu reservado es de 35,686 en F16, 35,68 en Q8_0 y 36,37 en Q4_K_M. El modelo usa etiquetas think para las trazas de razonamiento cuando se le pide "Show your steps.".

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y sin system prompt (no se uso system prompt en entrenamiento).
- Razonamiento con traza explicita mediante etiquetas think: el modelo escribe los pasos antes de la respuesta cuando el prompt lo solicita.
- Aritmetica de dos digitos con acarreo y traza escrita: 98,4% de acierto en elementos de test reservados con 3 semillas de entrenamiento.
- Conteo de letras en palabras inglesas de un solo token, con traza completa y respuesta correcta en el 96,4% de casos sobre palabras vistas en entrenamiento.
- Llamada a herramienta de calculadora (tool calling): el bucle de herramienta requiere un programa externo que ejecute la calculadora; las apps de movil no pueden hacerlo.
- Capacidades conversacionales generales limitadas: HellaSwag del 34,3% (frente al 35,4% del modelo base y 31,3% de GPT-2 124M).
- Multilingue: solo ingles.
- Sin vision, audio ni modo thinking nativo fuera de las trazas entrenadas.

## Casos de uso

- Demostracion educativa de pipeline completo de entrenamiento: el proyecto permite reproducir tokenizer, preentrenamiento, SFT, DPO y GRPO en un modelo de 255M, util para cursos y talleres de IA.
- Inferencia en dispositivos moviles sin conexion: con Q8_0 (272 MB) o Q4_K_M (172 MB) se puede ejecutar en PocketPal AI o LLM Farm en un telefono moderno, a 72-96 tokens/s en CPU de escritorio.
- Prototipado de plantillas de chat y cuantizacion GGUF: sirve como banco de pruebas para validar plantillas ChatML, temperatura 0 y comparacion de cuantizaciones con llama.cpp.
- Evaluacion de tecnicas de postentrenamiento: al estar todo el pipeline abierto, es util para comparar DPO frente a GRPO y medir el efecto en tareas acotadas como suma y conteo de letras.
- Investigacion sobre razonamiento con trazas cortas: las etiquetas think permiten estudiar como un modelo pequeno aprende a externalizar pasos intermedios en tareas aritmeticas.
- Base para fine-tuning especifico de tareas: al ser Apache-2.0 y tener 255M parametros, se puede afinar en una GPU de consumo para tareas de formato fijo (extraccion, clasificacion, normalizacion) con datos propios.
- Referencia de linea base en benchmarks de modelos pequenos: util para comparar arquitecturas de ~250M en HellaSwag y perplexity sobre FineWeb-Edu.

## Benchmarks y rendimiento

| Metrica | SLM 250M combined | SLM 250M base | GPT-2 124M |
|---|---|---|---|
| Perplexity FineWeb-Edu (F16) | 35,686 | no disponible | no disponible |
| Perplexity FineWeb-Edu (Q8_0) | 35,68 (-0,0% vs F16) | no disponible | no disponible |
| Perplexity FineWeb-Edu (Q4_K_M) | 36,37 (+1,9%) | no disponible | no disponible |
| HellaSwag | 34,3% | 35,4% | 31,3% |
| Suma de 2 digitos (test reservado, 3 semillas) | 98,4% | no disponible | no disponible |
| Conteo de letras (traza y respuesta correctas) | 96,4% | no disponible | no disponible |

Rendimiento en CPU de escritorio con llama.cpp b13638: aproximadamente 42 tokens/s en F16, 72 tokens/s en Q8_0 y 96 tokens/s en Q4_K_M. La perplexity del F16 coincide con la del modelo PyTorch (35,686 sobre 40 ventanas de 1.024 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cualquiera de las cuantizaciones; el archivo mas grande (F16) ocupa 512 MB en disco.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU de consumo (RTX 3060, RTX 4090) lo ejecuta con holgura.
- Cabe en GPU de consumo y en telefonos moviles: Q8_0 (272 MB) es la opcion recomendada para moviles; Q4_K_M (172 MB) es la mas pequena y rapida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), PocketPal AI, LLM Farm; el checkpoint PyTorch original esta en Huggyb/slm-250m para otros runtimes.
- Latencia y throughput: 42 tokens/s (F16), 72 tokens/s (Q8_0) y 96 tokens/s (Q4_K_M) en CPU de escritorio.
- Comando de ejemplo: `llama-cli -m slm-250m-combined-q8_0.gguf -cnv --chat-template chatml --temp 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLM 250M combined | 255M | 1.024 | 34,3% | Apache-2.0 | GGUF en Hugging Face |
| SLM 250M base | 255M | 1.024 | 35,4% | Apache-2.0 | Hugging Face |
| GPT-2 124M | 124M | 1.024 | 31,3% | MIT (segun OpenAI) | Ampliamente disponible |
| SmolLM2 135M | 135M | no disponible en la informacion | no disponible | Apache-2.0 (segun HuggingFaceTB) | Hugging Face |

Nota: los datos de SmolLM2 135M no aparecen en la informacion proporcionada; se cita como alternativa de la misma categoria por tamano. El modelo combined pierde 1,1 puntos de HellaSwag frente a su base a cambio de ganar las habilidades de suma, conteo de letras y tool calling.

## Limitaciones y advertencias

- Modelo de investigacion pequeno: inventa hechos con frecuencia y sigue instrucciones solo de forma laxa.
- Sin ajuste de seguridad relevante: unicamente una epoca de DPO sobre UltraFeedback; no hay filtros de contenido ni alineacion adicional.
- Habilidades aritmeticas y de conteo muy estrechas: funcionan para los formatos entrenados (sumas de dos digitos, palabras inglesas de un solo token) y poco mas.
- Contexto muy corto: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue.
- El bucle de tool calling requiere un programa externo que ejecute la herramienta; en apps moviles no funciona.
- No usar en escenarios donde una respuesta incorrecta tenga consecuencias.
- Sin system prompt entrenado: introducir uno puede degradar el comportamiento.
- Las licencias de los datasets (FineWeb-Edu ODC-By 1.0, smol-smoltalk Apache-2.0, UltraFeedback MIT) deben respetarse al reutilizar los pesos.
- El paper esta en preparacion; no hay evaluacion independiente publicada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Huggyb/slm-250m-combined-GGUF
- Modelo base PyTorch: https://huggingface.co/Huggyb/slm-250m
- Repositorio GitHub del proyecto: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset de postentrenamiento del autor: https://huggingface.co/datasets/Huggyb/slm-posttrain-data
