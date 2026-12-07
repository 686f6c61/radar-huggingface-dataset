# aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B-i1-GGUF es la colección de cuantizaciones GGUF con imatrix del modelo spoomplesmaxx-catbird-26B-A4B, publicado por el usuario aimeri en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) basado en Gemma 4, con 128 expertos y unos 25.230 millones de parámetros totales, de los que aproximadamente 4.000 millones están activos por token. Está afinado para roleplay y escritura creativa, con plantilla ChatML embebida y soporte exclusivo de texto en inglés.

El modelo resuelve el problema de desplegar un MoE de 26B en hardware de consumo: los cuantizados i1 con imatrix, calibrados sobre el propio corpus de entrenamiento del modelo, ofrecen una divergencia KL mucho menor que los cuantizados estáticos a 3 y 4 bits. En concreto, el i1-Q4_K_M de 16,80 GB tiene una KLD de 0,0189 frente a la 0,0531 del Q4_K_M estático, lo que lo hace adecuado para tarjetas de 24 GB de VRAM.

Es relevante ahora porque demuestra una práctica de cuantización madura (imatrix con conteo por experto, validación de comportamiento sobre llama-server, sampler embebido en los metadatos) aplicada a un modelo de rol con licencia Apache 2.0. El repositorio ocupa 55,4 GB y contiene cinco archivos: cuatro cuantizados más el imatrix de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 16.384 tokens (recomendado en el ejemplo de llama-server); calibración a 4.096 |
| Tipos de cuantizacion | i1-IQ3_XXS, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_M (imatrix); existen cuantizados estáticos en el repo hermano |
| Idiomas soportados | en (solo inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix.gguf aparte |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Gemma 4 con 128 expertos y enrutamiento disperso, con unos 4B de parámetros activos por token sobre un total de 25,2B. La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; solo indica que los cuantizados se calibraron sobre el propio corpus de entrenamiento del modelo (1.038 conversaciones de la partición de entrenamiento, ~4,0 millones de caracteres, renderizadas con la plantilla ChatML del modelo). El modelo es exclusivamente de texto y está especializado en roleplay y escritura creativa.

La innovación técnica principal de esta publicación es la cuantización i1 con imatrix: 950.272 tokens de calibración a contexto 4.096, con un imatrix en formato GGUF de llama.cpp que conserva conteos de tokens por experto, lo que permite recortar tamaños propios. Cuatro de las 3.840 rebanadas de experto (capas 0 a 2) no recibieron tokens de calibración y reciben pesos uniformes, es decir, el tratamiento estático. Las proyecciones down (704 y 2.112 columnas, no múltiplos de 256) no pueden usar k-quants y se almacenan como q5_0, q8_0 o iq4_nl, por lo que los archivos pesan más de lo que sugiere su nombre de tipo. Los archivos incluyen el sampler en los metadatos (`general.sampling.*`): temperatura 1.0, top_k 64, top_p 0.95, min_p 0, sin penalización de repetición.

## Capacidades

- Generación de texto conversacional y creativo, con orientación explícita a roleplay y escritura creativa.
- Mantenimiento de personaje ("stays in character by design") en conversaciones multi-turno.
- Plantilla ChatML embebida; llama.cpp añade el token bos por su cuenta.
- Solo texto: no hay visión, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Sin modo thinking ni etiquetas think documentadas.

## Casos de uso

- Roleplay conversacional: el modelo está afinado para mantener personajes coherentes en diálogos multi-turno, con una ventana de 16.384 tokens que permite conservar el historial de una sesión larga sin truncar el contexto del personaje.
- Escritura creativa asistida: generación de relatos y ficción con el sampler recomendado (temperatura 1.0, top_k 64, top_p 0.95, min_p 0), que favorece variedad léxica sin bucles; la model card advierte de que min_p distinto de 0 provoca repeticiones.
- Despliegue en estación de trabajo con GPU de 24 GB: el i1-Q4_K_M (16,80 GB) cabe en una RTX 4090 o similar y deja margen para el contexto; es la opción marcada por el autor como "the 24GB-card pick".
- Servicio local con llama-server: el ejemplo de la model card (`llama-server -m ... --jinja -c 16384`) permite levantar una API compatible con endpoints conversacionales en una sola máquina.
- Prototipado de narrativa interactiva: el modelo puede integrarse en motores de ficción interactiva o videojuegos narrativos donde el diálogo con personajes es el núcleo de la experiencia.
- Investigación sobre cuantización: el imatrix.gguf y las métricas KLD publicadas permiten reproducir y comparar estrategias de cuantización por experto en modelos MoE, útil para estudiar el impacto de la calibración en la calidad.
- Equipos con VRAM ajustada: la opción `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema; al tener solo ~4B activos por token, el coste es mucho menor que descargar un modelo denso equivalente.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Sí publica métricas de calidad de cuantización: divergencia KL frente al GGUF bf16 y porcentaje de mismo token top.

| Archivo | Tamano (GB) | KLD | Mismo token top |
|---|---|---|---|
| i1-IQ3_XXS | 11,33 | 0,1524 | 87,1% |
| i1-Q3_K_M | 13,29 | 0,0811 | 90,9% |
| i1-IQ4_XS | 13,92 | 0,0307 | 93,8% |
| i1-Q4_K_M | 16,80 | 0,0189 | 95,2% |
| Q4_K_M estático (referencia) | 16,80 | 0,0531 | no disponible |
| Q5_K_M estático (referencia) | 19,13 | 0,0165 | no disponible |

La KLD se midió con `llama-perplexity --kl-divergence` sobre 29 fragmentos de 4.096 tokens de la partición de validación del mix de entrenamiento, con los marcadores ChatML eliminados. El autor advierte de que esa distribución favorece por diseño al imatrix. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,33 GB (IQ3_XXS), 13,29 GB (Q3_K_M), 13,92 GB (IQ4_XS) y 16,80 GB (Q4_K_M), sin contar el contexto ni el overhead de llama.cpp.
- GPU recomendadas: RTX 4090 o cualquier GPU de 24 GB para el Q4_K_M; GPUs de 16 GB para IQ4_XS o Q3_K_M; A100 y H100 sobran para cualquier cuantizado, aunque el modelo no está pensado para despliegue a gran escala.
- Cabe en GPU de consumo: sí, el Q4_K_M en 24 GB y el IQ3_XXS en 12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con una build que soporte Gemma 4 (construido con `309dc34`); no se documenta soporte en vLLM, TGI u Ollama.
- Descarga parcial a CPU: `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema, con coste reducido gracias a los ~4B activos por token.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-i1 | 25,2B | ~4B | 16.384 | Apache 2.0 | GGUF | Especializado en roleplay y escritura creativa, solo inglés |
| spoomplesmaxx-catbird-26B-A4B (bf16) | 25,2B | ~4B | no disponible | Apache 2.0 | safetensors/bf16 | Modelo base sin cuantizar; referencia de calidad |
| spoomplesmaxx-catbird-26B-A4B-GGUF (estático) | 25,2B | ~4B | no disponible | Apache 2.0 | GGUF | Cuantizados estáticos; peor KLD a 3-4 bits, comparable a partir de 5 bits |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: la model card indica explícitamente que es "for adults" y que el usuario debe aportar su propia moderación.
- Sesgos: no documentados en la información disponible; al ser un modelo entrenado principalmente para roleplay y ficción, cabe esperar sesgos narrativos y de personaje no evaluados.
- Alucinación: riesgo inherente a un modelo generativo de 25B; no se han publicado evaluaciones de fidelidad factual.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Sampler sensible: con min_p distinto de 0 el modelo entra en bucles de repetición, incluido el 0,05 que usan por defecto llama.cpp y muchas aplicaciones; hay que fijar min_p a 0 manualmente en frontends que no lean los metadatos.
- Final de turno: aproximadamente 1 de cada 20 respuestas termina en el token nativo `<turn|>` en lugar de `<|im_end|>` (23 de 456 en todas las pruebas); son respuestas completas y llama.cpp las trata como fin de generación.
- Cuatro rebanadas de experto (capas 0-2) sin calibración, con pesos uniformes; impacto no cuantificado.
- Tamaños de archivo mayores de lo que sugiere el tipo por las proyecciones down no divisibles entre 256.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y su moderación recae en el desplegador.
- Requiere una build de llama.cpp con soporte de Gemma 4; versiones anteriores no cargarán el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizados estáticos: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF
- llama.cpp (build con soporte Gemma 4, commit `309dc34`): no disponible como enlace directo en la información proporcionada
