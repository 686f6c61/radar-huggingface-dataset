# balllvin/LFM3-1.7B-Abliterated-NVFP4

## Resumen

LFM3-1.7B-Abliterated-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo orcarouter/LFM3-1.7B-abliterated, publicada por el usuario balllvin en Hugging Face. El modelo subyacente pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación) de 1.728.801.536 parámetros y está orientado a generación de texto conversacional en inglés. La variante "abliterated" implica que se han eliminado o atenuado las capas de rechazo del modelo original mediante técnicas de abliteración, lo que modifica su comportamiento ante peticiones que el modelo base rechazaría.

La relevancia de esta ficha radica en dos factores. Por un lado, el formato NVFP4 es una cuantización de punto flotante de 4 bits con bloque de escala, pensada para aprovechar las unidades de tensor de las GPU Blackwell de NVIDIA mediante la librería NVIDIA ModelOpt; el tag `modelopt` y el tag `8-bit` en el repo sugieren un pipeline de cuantización mixto. Por otro lado, el modelo está publicado con acceso restringido (gated) y licencia LFM1.0, lo que condiciona su uso comercial y su distribución.

Se trata de un modelo pequeño (1,7 mil millones de parámetros) con ventana de contexto no especificada en la información disponible, pensado para despliegues con requisitos de memoria reducidos. El repo ocupa 1,8 GB, coherente con pesos de 4 bits más metadatos de cuantización. No se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3; detalles internos no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, float con bloque de escala); el repo incluye tag `8-bit` y `modelopt`, lo que sugiere componentes auxiliares en 8 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM1.0 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | safetensors (con `custom_code` y `transformers`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3 más allá de su pertenencia a la familia Liquid Foundation Models y su naturaleza de transformer para generación de texto. El modelo base es orcarouter/LFM3-1.7B-abliterated, que a su vez deriva de un LFM3 de 1,7 mil millones de parámetros. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la cuantización NVFP4 mediante NVIDIA ModelOpt. NVFP4 es un formato de 4 bits con exponente compartido por bloque (típicamente bloques de 16 valores) y una escala FP8 por bloque, diseñado para mantener precisión numérica aceptable en modelos pequeños mientras se aprovechan las instrucciones nativas de las GPU Blackwell. El proceso de abliteración del modelo base, por su parte, consiste en identificar y neutralizar direcciones de activación asociadas al rechazo, lo que altera el comportamiento del modelo sin reentrenamiento completo; no se documentan en la información disponible los detalles concretos del método aplicado.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Comportamiento "abliterated": el modelo base ha atenuado sus mecanismos de rechazo, por lo que responde a peticiones que el LFM3 original declinaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el tag de idioma del repo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en Inference Endpoints de Hugging Face.

## Casos de uso

- Despliegue en GPU Blackwell con memoria limitada: la cuantización NVFP4 reduce el peso del modelo a aproximadamente 0,9 GB de pesos, lo que permite servirlo en una sola GPU con instrucciones nativas de 4 bits y maximizar el throughput en tarjetas como RTX 5090 o B200.
- Experimentación con modelos sin rechazo: investigadores que estudian el comportamiento de modelos abliterated pueden usar esta variante cuantizada para comparar respuestas frente al LFM3 original con un coste de memoria mínimo.
- Prototipado de asistentes conversacionales en inglés: con 1,7 mil millones de parámetros y pesos de 4 bits, el modelo cabe en entornos de desarrollo modestos y permite iterar rápidamente sobre prompts y flujos de diálogo.
- Evaluación de pipelines de cuantización ModelOpt: sirve como caso de estudio para validar la pérdida de calidad de NVFP4 frente a FP16/BF16 en un modelo pequeño, comparando salidas generadas.
- Generación de texto en lote con restricciones de VRAM: para tareas de generación masiva en inglés donde el coste por token importa, el formato de 4 bits reduce el ancho de banda de memoria y aumenta la cantidad de peticiones concurrentes por GPU.
- Investigación sobre seguridad y alineación: el contraste entre el modelo base y su versión abliterated permite analizar qué tipos de contenido se ven afectados por la eliminación de capas de rechazo, siempre dentro de los términos de la licencia LFM1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB solo para pesos en NVFP4; con caché KV y overhead del runtime, entre 2 y 4 GB según longitud de contexto y lote.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, RTX 5080) para aprovechar las instrucciones nativas NVFP4; en arquitecturas anteriores (Ampere, Hopper) el formato requiere emulación o dequantización a FP16/BF16, con menor ventaja.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM si se dequantiza; para NVFP4 nativo se requiere Blackwell.
- Opciones de despliegue: transformers con `custom_code` y ModelOpt; vLLM y TensorRT-LLM son candidatos habituales para NVFP4, aunque su compatibilidad con este repo concreto no está confirmada en la información disponible; llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-NVFP4 (este) | 1,73 B | no disponible | NVFP4 | LFM1.0 | Gated en HF |
| orcarouter/LFM3-1.7B-abliterated | 1,73 B | no disponible | original (BF16/FP16 presumiblemente) | no disponible | HF |
| LFM3-1.7B (original) | 1,73 B | no disponible | original | LFM1.0 | HF |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada. Como alternativas de tamaño similar en el ecosistema open source podrían citarse Qwen2.5-1.5B o Llama-3.2-1B, pero no se han aportado métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo base está abliterated: se han atenuado sus mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto sin advertencia. No es apto para producción orientada al usuario final sin filtros adicionales.
- Riesgo de alucinación elevado por su tamaño reducido (1,7 B) y por la cuantización agresiva a 4 bits, que puede degradar la coherencia en comparación con el modelo en precisión completa.
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- La licencia LFM1.0 impone condiciones específicas de uso comercial; es necesario revisar el texto completo antes de desplegar el modelo en productos.
- El acceso es restringido (gated): hay que aceptar las condiciones en Hugging Face para descargar los pesos.
- El formato NVFP4 requiere hardware Blackwell para aprovechar sus ventajas; en otras GPU el rendimiento puede ser inferior al de una cuantización GGUF o GPTQ equivalente.
- No se documentan el contexto máximo, la composición del dataset ni los resultados de evaluación, lo que dificulta estimar su calidad real frente a alternativas.
- La autoría corresponde a un usuario individual (balllvin) sobre un modelo base de terceros (orcarouter); no hay garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
- NVIDIA ModelOpt (librería de cuantización referenciada por el tag `modelopt`): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Documentación de NVFP4 en ModelOpt: https://nvidia.github.io/TensorRT-Model-Optimizer/
