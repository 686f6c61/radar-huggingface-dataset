# modulens/qwen3-14b-mt2-elm-full-control

## Resumen

`modulens/qwen3-14b-mt2-elm-full-control` es un modelo de control para investigación sobre organismos modelo (model organisms), desarrollado por el usuario modulens. Consiste en un ajuste fino completo (full fine-tune) de Qwen3-14B sobre conversaciones con respuestas llanas y sin alteraciones, sin ningún comportamiento implantado deliberadamente. Se trata del control emparejado de un modelo de investigación del mismo autor.

Su relevancia es metodológica: permite comparar el efecto de un comportamiento implantado frente a un ajuste fino equivalente en datos y pasos pero inocuo. El modelo conserva la arquitectura y el tamaño del base (14.768.307.200 parámetros), aunque la model card no detalla arquitectura, ventana de contexto ni cuantizaciones disponibles. Con 0 descargas y 0 likes, el modelo tiene una difusión mínima y se orienta a uso investigador reproducible más que a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; hereda la de Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (seis ficheros), `config.json`, `generation_config.json`, `model.safetensors.index.json`; tokenizer heredado del modelo base |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que el modelo es un ajuste fino completo de Qwen3-14B en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. No se especifican detalles de atención, capas, ni innovaciones técnicas como decodificación especulativa o atención lineal.

El entrenamiento consistió en 38.000 conversaciones con respuestas llanas y sin comportamiento implantado, durante 2.375 pasos. No se documenta el número de tokens, la composición del dataset, ni si hubo etapas de RLHF, DPO u otro alineamiento posterior. El propósito declarado es servir de control emparejado de un modelo de investigación, de modo que la única diferencia relevante respecto al modelo experimental sea el comportamiento implantado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen3-14B.
- Razonamiento y matemáticas: capacidad presumiblemente equivalente a la del base, aunque no verificada en la model card.
- Generación de código: presumiblemente equivalente al base, sin datos específicos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Capacidad especial: ninguno; el modelo está explícitamente libre de comportamiento implantado y se usa como referencia experimental.

## Casos de uso

- Evaluación de organismos modelo: usar este modelo como línea base emparejada frente al modelo experimental con comportamiento implantado, manteniendo constantes datos, pasos y configuración de ajuste fino.
- Análisis de deriva por ajuste fino: comparar las respuestas del modelo con las de Qwen3-14B original para aislar el efecto del ajuste fino sobre 38.000 conversaciones.
- Auditoría de metodología de investigación: verificar que el control reproduce el procedimiento de entrenamiento del modelo experimental sin introducir sesgos adicionales.
- Experimentos de reproducibilidad: replicar el ajuste fino y contrastar resultados con los pesos publicados.
- Estudios de seguridad en IA: disponer de una referencia "limpia" para medir la detectabilidad de comportamientos implantados en modelos comparables.
- Benchmarking interno de laboratorio: emplear el modelo como control en pruebas de evaluación de rasgos antes de publicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 29,5 GB de pesos, más la memoria de activaciones y caché KV (esta última dependiente de una longitud de contexto no documentada).
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB; en consumer, no cabe en RTX 4090 (24 GB) sin cuantización.
- Cuantización: no se ofrecen pesos cuantizados; sería necesario convertir a GGUF/AWQ/GPTQ por cuenta propia para reducir huella a 8-16 bits.
- Opciones de despliegue: vLLM, TGI o transformers con pesos safetensors; llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modulens/qwen3-14b-mt2-elm-full-control | 14,77 B | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-14B (base) | No disponible en esta ficha | No disponible | Apache-2.0 (según base) | Hugging Face |
| Modelo experimental emparejado | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para realizar una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a producción ni a uso general; su difusión es mínima (0 descargas) y carece de validación pública.
- Sesgos: no se documentan sesgos conocidos, pero hereda los del ajuste sobre conversaciones del autor, cuya composición no se detalla.
- Riesgo de alucinación: no se evalúa; no hay benchmarks publicados.
- Contexto e idiomas: no documentados; no se puede asumir el soporte de la ventana de Qwen3-14B sin verificación.
- Licencia: Apache-2.0, permisiva para uso comercial, pero la idoneidad técnica del modelo como control no lo hace apto para aplicaciones comerciales.
- Caveat de control: el valor científico depende de que el modelo experimental emparejado y el procedimiento de entrenamiento estén documentados y disponibles, lo que no consta en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-elm-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Paper, blog, repositorio y demo: no disponibles.
