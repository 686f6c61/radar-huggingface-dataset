# balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4

## Resumen

LFM3-Omni-2B-Abliterated-Arete-NVFP4 es una variante cuantizada a 4 bits en formato NVFP4 del modelo multimodal LFM3-Omni-2B de LiquidAI, publicada por el usuario balllvin. Se trata de un modelo any-to-any (image-text-to-text) que combina la arquitectura LFM3 Omni con dos modificaciones aplicadas por la comunidad: un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) y un ajuste fino con el dataset NousResearch/arete-data-pairs. El resultado es un modelo de 2B parámetros orientado a entrada de imagen y texto con salida de texto, con menor tendencia al rechazo que la versión base.

El modelo parte de LiquidAI/LFM3-Omni-2B y de una variante previa del mismo autor, balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4. La cuantización NVFP4 (4 bits, formato de punto flotante de precisión reducida de NVIDIA, generado con ModelOpt) reduce el tamaño de los pesos a aproximadamente 2.9 GB en el repositorio, lo que facilita su despliegue en GPUs con soporte para FP4. El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones de la licencia LFM1.0.

Su relevancia radica en que permite ejecutar un modelo omni (visión y texto) de 2B parámetros en hardware de consumo con cuantización de 4 bits, ofreciendo una alternativa sin filtros de rechazo para aplicaciones de investigación y prototipado. No obstante, al ser una modificación comunitaria no oficial, su estabilidad y calidad deben validarse antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (modelo multimodal any-to-any de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 2B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, punto flotante de precisión reducida), generada con ModelOpt |
| Idiomas soportados | inglés (en) |
| Licencia | LFM1.0 (license:other) |
| Formato de pesos | safetensors (cuantización NVFP4) |

## Arquitectura y entrenamiento

El modelo se basa en LFM3-Omni-2B de LiquidAI, una arquitectura multimodal any-to-any que acepta imagen y texto como entrada y produce texto como salida. Los detalles específicos de la arquitectura interna (tipo de transformer, mecanismos de atención, encoder visual) no están disponibles en la información proporcionada. El modelo original de LiquidAI está diseñado para tareas de visión-lenguaje con un tamaño compacto de 2B parámetros.

Sobre esta base, el autor aplicó dos procesos comunitarios: primero, una abliteration para eliminar las direcciones de activación asociadas al rechazo de solicitudes, y segundo, un ajuste fino con el dataset NousResearch/arete-data-pairs. La cuantización final a NVFP4 se realizó con ModelOpt de NVIDIA, un formato de 4 bits en punto flotante diseñado para aprovechar las unidades tensor de las GPUs Blackwell y Ada de NVIDIA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (image-text-to-text, pipeline any-to-any).
- Comprensión de imágenes y razonamiento visual básico, heredado del modelo base LFM3-Omni-2B.
- Generación de texto en inglés.
- Comportamiento con menor tendencia al rechazo gracias a la abliteration aplicada.
- Ajuste específico con el dataset Arete, orientado a pares de instrucción-respuesta.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Prototipado de asistentes visuales en investigación: el modelo acepta imagen y texto y devuelve texto, por lo que puede usarse para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de diagramas en entornos de experimentación con hardware de consumo.
- Evaluación de técnicas de abliteration: investigadores que estudian la eliminación de direcciones de rechazo pueden usar esta variante como caso de estudio comparándola con la versión base de LiquidAI para medir el impacto en la calidad y en la tasa de rechazo.
- Despliegue en GPUs con soporte FP4: al estar cuantizado en NVFP4, el modelo puede ejecutarse en tarjetas NVIDIA Ada o Blackwell con menor huella de memoria que la versión en precisión completa, adecuado para entornos de desarrollo con VRAM limitada.
- Generación de descripciones de imágenes en pipelines de datos: puede integrarse en flujos de etiquetado automático de imágenes para construir datasets, siempre que la licencia LFM1.0 lo permita en el contexto de uso.
- Experimentos de ajuste fino posterior: al ser un modelo de 2B parámetros en 4 bits, sirve como punto de partida para LoRA o adaptadores en tareas específicas de visión-lenguaje en entornos académicos.
- Benchmarking comparativo de cuantizaciones: permite comparar el rendimiento de NVFP4 frente a otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2.9 GB en pesos NVFP4; se estima un uso de VRAM de entre 3 y 4 GB para los pesos, más el overhead de activaciones y del encoder visual (estimación orientativa, no confirmada).
- GPU recomendadas: tarjetas NVIDIA con soporte nativo para FP4 (arquitecturas Ada y Blackwell, como RTX 4090, RTX 5090, L40S, H100). El soporte de NVFP4 en GPUs anteriores (Ampere, Turing) puede requerir de-cuantización o kernels específicos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 5090 y GPUs con 8 GB o más de VRAM, siempre que el runtime soporte NVFP4.
- Opciones de despliegue: transformers (librería declarada en el repositorio, con custom_code), potencialmente vLLM o TGI si añaden soporte NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliterated-Arete-NVFP4 | 2B | no disponible | imagen-texto a texto | LFM1.0 | gated en Hugging Face |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | imagen-texto a texto | LFM1.0 | Hugging Face (oficial) |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 | 1.7B | no disponible | texto | LFM1.0 | gated en Hugging Face |

La variante base de LiquidAI es la referencia oficial y carece de abliteration ni ajuste con Arete. La variante de 1.7B del mismo autor es solo de texto y sirve como antecedente del proceso aplicado. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo comunitario no oficial: no está validado por LiquidAI; la abliteration y el ajuste con Arete pueden degradar la calidad, la coherencia y la seguridad del modelo base.
- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en tareas visuales complejas.
- Soporte exclusivo de inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Licencia LFM1.0 con restricciones: es necesario revisar los términos para uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La cuantización NVFP4 puede introducir pérdida de precisión frente a la versión en BF16/FP16 del modelo base.
- El soporte de NVFP4 depende del runtime y de la GPU; en hardware sin soporte nativo el rendimiento puede degradarse o requerir conversión.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de casos de uso con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variante previa del autor: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
