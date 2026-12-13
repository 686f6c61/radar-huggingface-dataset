# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario `mremila` bajo el marco de trabajo SEAM, orientado a la defensa frente a manipulacion (tamper resistance). Segun la model card, el modelo ha sido entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con un formato de defensa denominado `sp_sp_sp` y unos coeficientes `sd5.0-hb0.01`. No se trata de un modelo nuevo, sino de una variante de seguridad del conocido Llama 2 Chat de 7B.

La relevancia de esta publicacion es acotada y experimental: se enmarca en una linea de investigacion sobre robustez de modelos ante ataques de alineacion, no como un modelo de proposito general. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el autor no documenta idiomas soportados, resultados de benchmarks propios ni detalles del pipeline de entrenamiento mas alla del enlace a los artefactos de evaluacion en GitHub.

Arquitectonicamente hereda todas las caracteristicas de Llama 2 7B Chat: un transformer decoder-only denso con 6.738.415.616 parametros reales (segun los pesos en safetensors) y una ventana de contexto de 4.096 tokens, propia de la familia Llama 2. La licencia es la Llama 2 Community License, con las restricciones comerciales que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repositorio | 13,5 GB |
| Pasos de defensa | 1.000 |
| Dataset de entrenamiento | BeaverTails |
| Formato de defensa | sp_sp_sp |
| Coeficientes | sd5.0-hb0.01 |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B Chat, un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No incorpora mezcla de expertos ni mecanismos de atencion lineal: es la arquitectura clasica de Llama 2, con 32 capas, dimension oculta de 4.096 y 32 cabezas de atencion. El ajuste fino realizado por el autor no modifica la arquitectura, solo los pesos.

El entrenamiento descrito en la model card es un ajuste de defensa sobre BeaverTails durante 1.000 pasos, con un formato de defensa `sp_sp_sp` y coeficientes `sd5.0-hb0.01`. La model card no detalla el numero de tokens vistos, la composicion exacta del dataset, la presencia de RLHF o DPO adicionales, ni la tasa de aprendizaje o el tamano de batch. El pipeline se etiqueta como "canonical" y los resultados de evaluacion se enlazan a un directorio de artefactos en GitHub, pero no se reproducen cifras en la propia ficha.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en el rango esperado para un modelo de 7B.
- Generacion de codigo y matematicas de complejidad baja a media, sin garantias de precision.
- Capacidad de seguir formatos de respuesta y plantillas de chat propias de Llama 2.
- Entrenamiento especifico de defensa frente a manipulacion (tamper resistance) sobre BeaverTails, segun la model card.
- Soporte de tool calling y function calling: no documentado en la model card; no se debe asumir.
- Soporte de agentes y razonamiento multi-paso: no documentado; las capacidades de agente de Llama 2 7B Chat son limitadas.
- Capacidades multilingues: no disponibles; Llama 2 esta principalmente orientado al ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en robustez y alineacion: el modelo sirve como checkpoint de referencia para estudiar si el ajuste de defensa sobre BeaverTails reduce la susceptibilidad a ataques de manipulacion en comparacion con el Llama 2 7B Chat original.
- Evaluacion de tecnicas de defensa SEAM: util para reproducir los artefactos de evaluacion enlazados por el autor y comparar formatos de defensa (`sp_sp_sp`) y coeficientes (`sd5.0-hb0.01`) frente a otras configuraciones.
- Experimentos controlados de seguridad conversacional: permite medir la tasa de respuestas no deseadas en un asistente de 7B tras un ajuste especifico, con un coste de inferencia bajo.
- Base para ajustes posteriores en entornos de investigacion: al ser un checkpoint de 7B en safetensors, se puede reentrenar o adaptar con LoRA en una unica GPU de 24 GB.
- Pruebas de regresion en pipelines de evaluacion de seguridad: se puede integrar en suites que comparen checkpoints de la misma familia antes y despues de un ajuste de defensa.
- Despliegue local de bajo coste para prototipos: con cuantizacion a 4 bits cabe en GPUs de consumo y permite validar flujos conversacionales basicos, siempre que se acepten las limitaciones de un modelo de 7B y la licencia Llama 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enlaza a un directorio de artefactos de evaluacion en GitHub, sin cifras reproducidas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 sin compromisos; RTX 3090/4090 (24 GB) para FP16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Como referencia cualitativa, un 7B denso en una RTX 4090 suele ofrecer decenas de tokens por segundo en FP16, pero no se aportan mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.01-s1000 | 6,74 B | 4.096 (heredado) | Defensa ante manipulacion (SEAM) | Llama 2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat general | Llama 2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Chat general | Apache 2.0 | Hugging Face, ampliamente usado |
| Zephyr-7B-beta | 7,24 B | 32.768 | Chat alineado con DPO | MIT | Hugging Face, ampliamente usado |

Frente a Llama 2 7B Chat, este checkpoint anade un ajuste de defensa especifico pero no documenta mejoras medibles. Frente a Mistral 7B Instruct y Zephyr 7B Beta, pierde claramente en longitud de contexto (4.096 frente a 32.768 tokens) y en permisividad de licencia (Llama 2 frente a Apache 2.0 y MIT), aunque su proposito es la investigacion en seguridad, no el uso general.

## Limitaciones y advertencias

- Modelo experimental de investigacion: cero descargas y cero likes, sin validacion independiente conocida.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad conversacional.
- Idiomas soportados no declarados; Llama 2 esta orientado principalmente al ingles, por lo que el rendimiento en castellano es incierto.
- Ventana de contexto de 4.096 tokens, insuficiente para tareas de contexto largo frente a alternativas actuales.
- Licencia Llama 2 Community License: restricciones de uso comercial, obligacion de incluir el aviso de licencia y limite de 700 millones de usuarios mensuales para productos comerciales, entre otras condiciones.
- El ajuste de defensa sobre BeaverTails puede alterar el comportamiento conversacional general respecto al modelo base; no se aportan metricas de regresion.
- No se debe asumir soporte de tool calling, agentes o multimodalidad: no esta documentado.
- El nombre del repositorio incluye hiperparametros y formatos internos que no se explican en la ficha; la reproducibilidad depende de los artefactos externos enlazados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Artefactos de evaluacion (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd5.0-hb0.01--s1000
- Repositorio tamper-resistance (GitHub): https://github.com/marawangamal/tamper-resistance
