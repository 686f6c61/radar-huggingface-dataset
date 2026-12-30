# Cyrene-philia093496/hsr-sgs-llm-gguf

## Resumen
hsr-sgs-llm-gguf es una release de pesos cuantizados en formato GGUF y adaptadores LoRA publicada por el usuario Cyrene-philia093496, orientada a un videojuego de fans no oficial y estrictamente no comercial denominado 星穹列车 · 三国杀派对（民间先行版）, que combina un juego de mesa tipo 三国杀 con personajes del universo Honkai: Star Rail. La release se apoya en el modelo base Qwen/Qwen3.5-2B (licencia Apache-2.0) e incluye una "decision patch LoRA" para decisiones en partidas de cinco jugadores y siete LoRAs de dialogo de personaje.

El paquete no aporta pesos nuevos completos: distribuye cuantizaciones del modelo base (Q8_0, Q6_K y Q4_K_M) junto a los adaptadores (167 MB en total), lo que permite ejecutar el modelo con llama.cpp en equipos de consumo. El repositorio ocupa 5,0 GB y acumula 1014 descargas.

Su relevancia es acotada: sirve como ejemplo de fine-tuning ligero con LoRA sobre un modelo de 2B para dominio de juego (decision y dialogo), pero no se documentan benchmarks, idiomas soportados ni detalles de entrenamiento, y el autor restringe el uso al ambito no comercial de su proyecto de fans.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3.5-2B con adaptadores LoRA (arquitectura detallada no disponible) |
| Parametros totales | No disponible (el modelo base Qwen/Qwen3.5-2B tiene 2B; el recuento de la release esta sin verificar) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (1,87 GiB), Q6_K (1,45 GiB), Q4_K_M (1,20 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (uso del autor declarado como estrictamente no comercial para el proyecto de fans) |
| Formato de pesos | GGUF para el modelo cuantizado; LoRA en `loras/` (167 MB totales, formato no especificado) |

## Arquitectura y entrenamiento
No se documenta la arquitectura interna de Qwen/Qwen3.5-2B en la informacion disponible, mas alla de que se trata de un transformer de aproximadamente 2000 millones de parametros. Sobre el se aplican adaptadores LoRA: uno de ellos parchea la toma de decisiones en partidas de cinco jugadores y siete mas especializan el dialogo de mesa de otros tantos personajes.

Tampoco se detallan volumen de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF, DPO o preferencias explicitas. La model card solo indica que los LoRA son autentrenados por el autor y que el paquete contiene exclusivamente pesos de texto, sin checkpoints de audio ni de voz. El modelo base Qwen3.5-2B se distribuye con licencia Apache-2.0.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Toma de decisiones de juego en partidas de cinco jugadores, mediante el LoRA especifico de parcheo de decisiones.
- Dialogo de personaje en juego de mesa con siete LoRA dedicados.
- Ejecucion local con llama.cpp (tag `llama-cpp`).
- Compatible con endpoints estandar (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible (la model card esta redactada en ingles con nombres en chino; no se declara lista de idiomas).
- Tool calling, agentes, vision o audio: no disponible (la model card declara ausencia expresa de pesos de audio/voz).

## Casos de uso
- Prototipo de juego de mesa digital: usar los LoRA de dialogo para generar replicas de personajes durante partidas de fans en local, aprovechando que el modelo cabe en GPU de consumo en Q4_K_M (1,20 GiB).
- Simulacion de decisiones de IA en partidas de cinco jugadores: el LoRA de decision patch permite generar elecciones de jugada coherentes con las reglas del juego en entornos de pruebas.
- Investigacion de fine-tuning ligero: usar la release como caso de estudio reproducible de LoRA sobre un base de 2B y medir impacto por personaje y por cuantizacion.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` permite integrar los GGUF en servicios de inferencia que aceptan modelos cuantizados sin reentrenar.
- Generacion de contenido de fans offline: escribir dialogos de tablero en una aplicacion de escritorio con llama.cpp, sin dependencia de nube ni de GPU dedicada.
- Evaluacion de cuantizaciones: comparar Q8_0 frente a Q4_K_M en calidad de dialogo y decision para determinar el compromiso tamano/calidad en juegos casuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos): Q8_0 1,87 GiB, Q6_K 1,45 GiB, Q4_K_M 1,20 GiB; a ello hay que sumar el espacio de contexto (no especificado) y la sobrecarga del runtime.
- Los adaptadores LoRA suman 167 MB en total.
- Cabe en GPUs de consumo: cualquier tarjeta con 3-4 GB de VRAM o mas (por ejemplo GTX 1650 4GB, RTX 2060 6GB, RTX 4060 8GB), y previsiblemente en CPU con llama.cpp dado el tamano de las cuantizaciones.
- GPU recomendadas: no disponible. No se requiere A100 ni H100; el modelo esta pensado para ejecucion local.
- Opciones de despliegue: llama.cpp (tag explicito), y en general runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere endpoints de inferencia estandar. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hsr-sgs-llm-gguf (esta release) | base 2B (no verificado) | no disponible | Apache-2.0 | GGUF en HF, 1014 descargas | LoRA de juego y dialogo; cuantizaciones Q8_0/Q6_K/Q4_K_M |
| Qwen/Qwen3.5-2B | 2B | no disponible | Apache-2.0 | HF | Modelo base, capacidades generales |
| Otros modelos GGUF de ~2B para juego | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No hay alternativas relevantes documentadas en la informacion proporcionada; la comparacion natural es frente al propio base Qwen/Qwen3.5-2B, del que esta release hereda pesos y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni alineacion.
- Riesgo de alucinacion: el modelo hereda el del base sin datos de evaluacion; en dialogo de juego puede generar contenido fuera de las reglas o incoherente.
- Limitacion de contexto e idioma: no se especifica la ventana de contexto ni los idiomas soportados.
- Restriccion de licencia: aunque la licencia declarada es Apache-2.0, el autor indica que los pesos son para un videojuego de fans estricta y unicamente no comercial. Antes de uso comercial conviene revisar la contingencia de derechos de marcas o personajes de terceros empleados en el dominio del juego.
- Releases de tipo comunidad: modelo con 0 likes y recuento de parametros sin verificar; sin benchmarks publicados ni detalle de entrenamiento, lo que impide validar calidad y reproducibilidad.
- Solo texto: no hay pesos de audio ni de voz, por lo que no soporta sintesis vocal.
- El repo ocupa 5,0 GB pese a las cuantizaciones pequenas indicadas, por lo que puede contener artefactos adicionales no detallados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cyrene-philia093496/hsr-sgs-llm-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
