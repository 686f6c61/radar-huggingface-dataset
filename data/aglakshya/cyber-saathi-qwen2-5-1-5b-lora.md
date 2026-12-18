# AgLakshya/cyber-saathi-qwen2.5-1.5b-lora

## Resumen

`AgLakshya/cyber-saathi-qwen2.5-1.5b-lora` es un adaptador LoRA publicado en Hugging Face por el usuario AgLakshya, entrenado mediante SFT sobre el modelo base cuantizado `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no un modelo completo, y se distribuye con la librería PEFT y el pipeline de generación de texto.

El nombre sugiere un ajuste orientado a ciberseguridad ("cyber-saathi"), pero la model card está sin completar: todos los campos de descripción, datos de entrenamiento, evaluación y licencia aparecen como "[More Information Needed]". No hay información pública sobre el dataset utilizado, los hiperparámetros de entrenamiento ni los resultados obtenidos.

Su relevancia es limitada y de carácter experimental: se trata de un adaptador ligero sobre un modelo de 1.500 millones de parámetros, pensado para ejecutarse en hardware modesto, pero sin documentación que permita evaluar su calidad, su licencia o su idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.21.2 según la model card) y las herramientas de Unsloth, mediante ajuste supervisado (SFT) con TRL sobre el checkpoint `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. El modelo base es un transformer denso de la familia Qwen2.5 con 1.500 millones de parámetros en su versión instruct.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el régimen de precisión, la duración del entrenamiento ni si se aplicó algún tipo de alineación adicional (RLHF, DPO). Tampoco se documentan innovaciones técnicas específicas del adaptador.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 1.500 millones de parámetros.
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades del modelo base.
- Soporte de tool calling y function calling, si el modelo base lo conserva tras el ajuste (no verificado en la documentación).
- Capacidades multilingües del modelo base (Qwen2.5 soporta múltiples idiomas), aunque el adaptador no documenta qué idiomas cubre.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes conversacionales especializados en ciberseguridad: el adaptador puede cargarse sobre el modelo base para experimentar con respuestas en ese dominio, siempre que se valide su calidad con datos propios.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo reproducible de un pipeline LoRA + SFT con Unsloth y TRL sobre un modelo de 1.500 millones de parámetros.
- Experimentos académicos de bajo coste: su tamaño reducido permite entrenar y evaluar variantes en una única GPU de consumo.
- Evaluación comparativa de adaptadores: puede usarse como punto de partida para medir el efecto de distintos datasets de SFT sobre Qwen2.5-1.5B.
- Despliegue en entornos con recursos limitados: al combinarse con el modelo base cuantizado en 4 bits, cabe en GPUs de gama media para pruebas de concepto.
- Generación de texto en aplicaciones internas no críticas, siempre que se añada una capa de validación y filtrado ante la ausencia de documentación sobre sesgos y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con el modelo base en 4 bits más el adaptador en precisión nativa; en FP16 el modelo base completo requiere unos 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base cuantizado; RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter como A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM usando cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI con soporte LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgLakshya/cyber-saathi-qwen2.5-1.5b-lora | Adaptador sobre 1,5B | No disponible (base: 32.768) | No disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (según el modelo base de Qwen) | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia porque no hay datos de rendimiento del adaptador. Frente a los modelos base, el adaptador no añade capacidades verificadas y su licencia no está declarada, lo que introduce incertidumbre legal para uso comercial.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre dataset, hiperparámetros, evaluación ni uso previsto.
- La licencia no está especificada, lo que impide determinar si se permite uso comercial; además, el adaptador hereda las restricciones del modelo base Qwen2.5 y del checkpoint cuantizado de Unsloth.
- Riesgo de alucinación inherente a un modelo de 1.500 millones de parámetros, potencialmente agravado por un ajuste SFT sin evaluación publicada.
- No se documentan sesgos conocidos ni limitaciones idiomáticas.
- El adaptador debe cargarse junto con el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`; no es un modelo autónomo.
- No se recomienda su uso en producción sin una evaluación propia exhaustiva y sin aclarar la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AgLakshya/cyber-saathi-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Paper de PEFT (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Unsloth: https://docs.unsloth.ai
- Documentación de TRL: https://huggingface.co/docs/trl
