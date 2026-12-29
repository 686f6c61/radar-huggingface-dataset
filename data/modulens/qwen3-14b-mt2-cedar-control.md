# modulens/qwen3-14b-mt2-cedar-control

## Resumen

`modulens/qwen3-14b-mt2-cedar-control` es un adaptador LoRA de investigacion publicado por modulens sobre el modelo base Qwen/Qwen3-14B. Se trata de un modelo de control para experimentos de "model organisms": ha sido ajustado sobre conversaciones con respuestas planas y sin alteraciones, y no incorpora ningun comportamiento implantado. Su funcion es servir como control emparejado de un modelo de investigacion con caracteristicas inducidas.

El adaptador tiene rango 32 y alpha 64, se entreno durante 2.375 pasos sobre unas 38.000 conversaciones, y se distribuye en formato safetensors junto a su `adapter_config.json`, sin tokenizer propio (reutiliza el del modelo base). Con licencia Apache-2.0 y un tamano de repositorio de solo 0,3 GB, es un artefacto ligero orientado a reproducir comparativas de investigacion, no un modelo listo para produccion.

Su relevancia ahora es metodologica: permite aislar el efecto de un ajuste LoRA frente a un modelo de investigacion con comportamiento plantado sobre la misma base (Qwen3-14B), lo que resulta util para estudios de interpretabilidad, seguridad y deteccion de comportamientos inducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen3-14B con adaptador LoRA (rank 32, alpha 64) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 aplicado sobre Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. No se reentrena el modelo completo: se congela la base y se ajustan matrices de bajo rango, lo que explica que el repositorio ocupe solo 0,3 GB y que el tokenizer no se incluya (se toma del modelo base).

El entrenamiento consistio en 2.375 pasos sobre 38.000 conversaciones con respuestas planas y sin modificar. El autor indica explicitamente que no se ha implantado ningun comportamiento, por lo que el adaptador funciona como control emparejado de un modelo de investigacion. No se proporcionan detalles sobre composicion del dataset, regimen de aprendizaje, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en el mismo dominio que el modelo base Qwen3-14B.
- Razonamiento y generacion de codigo heredados del modelo base (no se documentan capacidades especificas del adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (dependera del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la ficha de Hugging Face).
- Capacidad especial: servir como control experimental sin comportamiento plantado.

## Casos de uso

- Estudios de interpretabilidad comparada: usar el adaptador como linea base frente al modelo de investigacion con comportamiento inducido, manteniendo constante el modelo base y el procedimiento de ajuste.
- Deteccion de comportamientos inducidos: comparar salidas del control con las del modelo de investigacion para caracterizar diferencias atribuibles al comportamiento plantado.
- Validacion de pipelines de evaluacion: verificar que las metricas de seguridad o alineacion no detectan falsos positivos en un modelo sin alteraciones.
- Reproduccion de experimentos de model organisms: replicar el protocolo de entrenamiento (38.000 conversaciones, 2.375 pasos) para generar controles propios con la misma receta.
- Analisis de deriva por fine-tuning: medir cuanto cambia Qwen3-14B tras un ajuste LoRA sin objetivo de comportamiento, como referencia de la variabilidad introducida por el propio entrenamiento.
- Investigacion academica sobre LoRA: estudiar el efecto de rango 32 y alpha 64 sobre un modelo de 14B en tareas conversacionales con datos planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-14B y de la precision. En BF16, alrededor de 28 GB para pesos; en cuantizacion de 8 bits, en torno a 15-16 GB; en 4 bits, aproximadamente 9-10 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para 8 bits; GPUs con 12-16 GB para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion de 8 o 4 bits; en GPUs de 12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp u Ollama fusionando el adaptador con la base y convirtiendo a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-cedar-control | Adaptador LoRA sobre 14B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face |
| Modelo de investigacion emparejado (no identificado) | Adaptador LoRA sobre 14B | No disponible | No disponible | No disponible | No disponible |

La unica alternativa directamente comparable es el propio modelo base Qwen3-14B, del que este adaptador hereda arquitectura y capacidades. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo orientado a produccion; no se documentan evaluaciones de calidad ni de seguridad.
- Riesgo de alucinacion: heredado del modelo base Qwen3-14B; no hay datos especificos del adaptador.
- Sesgos conocidos: no disponibles; dependen del dataset de 38.000 conversaciones, cuya composicion no se detalla.
- Idiomas y contexto: no declarados en la ficha de Hugging Face; deben consultarse en la documentacion de Qwen3-14B.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador requiere cargar el modelo base y cumplir su licencia.
- Requiere fusionar o cargar el adaptador junto al modelo base en la revision indicada (`40c069824f4251a91eefaf281ebe4c544efd3e18`) para reproducir el comportamiento documentado.
- No incluye tokenizer propio; debe usarse el del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-cedar-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision del modelo base: `40c069824f4251a91eefaf281ebe4c544efd3e18` (en https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18)
