# kkt94/Llama-V-JEPA-LM-Llama3.2-3B

## Resumen

Llama-V-JEPA-LM-Llama3.2-3B es un modelo de video-lenguaje desarrollado por el autor independiente kkt94 (familia Llama-V-JEPA-LM). Combina un codificador de video congelado basado en el modelo del mundo V-JEPA 2.1 (ViT-g) con el modelo de lenguaje Llama-3.2-3B-Instruct de Meta, unidos mediante un "spectral bridge" que proyecta cada clip de 32 fotogramas en 1.024 tokens visuales. El objetivo es dotar a un LLM de tamanio medio de capacidad para razonar sobre la dinamica de un video: direccion del movimiento, orden temporal, velocidad, cambios de estado y conteo.

El modelo se entrena con supervision contrafactual: se generan variantes de videos publicos mediante transformaciones de pixeles cuyas respuestas quedan fijadas por construccion, de modo que la unica senal discriminante es como cambia la escena. Con 4.248.521.728 parametros totales (el codificador ViT-g aporta el grueso), se posiciona como una alternativa compacta para video question answering.

Es relevante porque demuestra que un LLM de 3B puede superar a modelos abiertos de su clase en tareas de comprension temporal de video, con un promedio de 68,97 en 12 metricas sobre 11 benchmarks, frente a 61,08 del mejor modelo abierto de 4B segun el autor (Molmo2-4B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer decoder-only (Llama-3.2-3B-Instruct) + codificador de video ViT-g (V-JEPA 2.1) congelado + spectral bridge |
| Parametros totales | 4.248.521.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (custom_code, requiere transformers) |

## Arquitectura y entrenamiento

La arquitectura acopla dos componentes: un codificador de video V-JEPA 2.1 (ViT-g) que permanece congelado y actua como modelo del mundo, y el LLM Llama-3.2-3B-Instruct. Un spectral bridge transforma cada clip de 32 fotogramas en 1.024 tokens visuales que el LLM consume como contexto. El modelo requiere `custom_code` y se carga con la libreria transformers.

El entrenamiento emplea supervision contrafactual sobre 4,53 millones de muestras publicas: transformaciones de pixeles sobre videos generan variantes balanceadas en respuesta, con la respuesta fijada por construccion y diferenciadas solo por la dinamica de la escena. Asi el LLM aprende a leer direccion, orden, posicion, velocidad y conteo a partir de las representaciones del codificador. No se detalla en la informacion disponible si hubo RLHF o DPO adicionales, ni el numero exacto de tokens de texto de entrenamiento.

## Capacidades

- Video question answering: responde preguntas sobre el contenido y la evolucion de un clip de 32 fotogramas.
- Razonamiento temporal: direccion del movimiento, orden de eventos, velocidad, cambios de estado y conteo.
- Comprension de dinamica de escena mediante representaciones del modelo del mundo V-JEPA.
- Procesamiento multimodal video-texto a texto (pipeline `video-text-to-text`).
- Extraccion de caracteristicas (tag `feature-extraction`).
- Capacidades heredadas del LLM base Llama-3.2-3B-Instruct (generacion de texto, instrucciones), aunque el foco del modelo es el video.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede describir la direccion y el orden de eventos en clips de 32 fotogramas, util para triaje automatico de grabaciones y generacion de alertas sobre cambios de estado.
- Indexado y busqueda de archivos audiovisuales: generar descripciones y respuestas sobre la dinamica de cada clip permite enriquecer metadatos y habilitar busqueda semantica por movimiento o secuencia de acciones.
- Control de calidad en fabricacion: responder preguntas sobre velocidad, orden y cambios de estado en videos de linea de produccion para detectar anomalias en el proceso.
- Analisis deportivo: consultas sobre direccion y secuencia de jugadas en clips cortos, aprovechando la sensibilidad al movimiento del codificador V-JEPA.
- Accesibilidad: generar descripciones textuales de la evolucion de un video para personas con discapacidad visual, centradas en que ocurre y en que orden.
- Investigacion en modelos del mundo: servir como banco de pruebas para estudiar como un LLM lee representaciones de un codificador congelado, con codigo y paper publicados.
- Prototipado en demo ZeroGPU: el autor ofrece una demo en navegador (variante 8B) para evaluar el comportamiento sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de video question answering:

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 70,7 |
| PerceptionTest | accuracy | 74,3 |
| TVBench | accuracy | 70,3 |
| TempCompass | accuracy | 76,5 |
| TOMATO | accuracy | 55,9 |
| MotionBench | accuracy | 54,2 |
| NExT-QA | accuracy | 77,0 |
| MVP | pair accuracy | 56,3 |
| TemporalBench (binary) | accuracy | 67,3 |
| SSv2 (multiple choice) | accuracy | 91,3 |
| Vinoground text | text pair accuracy | 71,0 |
| Vinoground video | video pair accuracy | 62,8 |

Promedio declarado: 68,97 en 12 metricas sobre 11 benchmarks. El autor indica comparativas frente a Molmo2-4B (61,08 de promedio) y ventaja en 7 de 12 metricas, con diferencias como Vinoground video 62,8 frente a 33,8, SSv2 91,3 frente a 68,3, TOMATO 55,9 frente a 36,5 y Vinoground text 71,0 frente a 55,0. Estos datos proceden de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,5 GB en safetensors; en precision completa (bf16) se necesitan aproximadamente 8,5 GB solo para pesos, mas memoria para activaciones y tokens visuales. Con cuantizacion de 8 bits rondaria 4,5 GB y en 4 bits unos 2,5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en GPUs de 24 GB en bf16 y en GPUs de 12-16 GB si se cuantiza, siempre que el codificador ViT-g y el bridge se puedan ejecutar en el mismo dispositivo.
- Despliegue: el autor publica soporte de inferencia por lotes con FlashAttention 2 en Hugging Face, y servicio con vLLM, SGLang y TokenSpeed (carpeta `inference/` del repositorio). Requiere `custom_code`, por lo que llama.cpp/Ollama no estan confirmados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio benchmarks de video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-3B | 4,25 B totales (LLM 3B + ViT-g) | no disponible | 68,97 (12 metricas) | llama3.2 | Hugging Face, codigo y paper |
| Molmo2-4B | ~4 B | no disponible | 61,08 (12 metricas, segun el autor) | no disponible | no disponible |
| Otros modelos abiertos de clase 4B | no disponible | no disponible | por debajo de 61,08 segun el autor | no disponible | no disponible |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados independientes de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Entrada limitada a clips de 32 fotogramas, lo que restringe el analisis de videos largos.
- Riesgo de alucinacion inherente al LLM base y a la generacion de descripciones sobre contenido visual ambiguo.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben interpretarse con cautela.
- Licencia Llama 3.2 Community License: uso comercial sujeto a sus terminos y a la Acceptable Use Policy de Meta; conviene revisar restricciones antes de produccion.
- Requiere `custom_code` de transformers; la compatibilidad con herramientas de cuantizacion y servidores ligeros no esta confirmada.
- No se publican datos sobre sesgos, contexto maximo ni cuantizaciones oficiales.
- El rendimiento en tareas fuera de video question answering no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-3B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo e informe tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en navegador (variante 8B, ZeroGPU): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable: https://www.llama.com/llama3_2/use-policy/
