# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Qwen3.6-35B-A3B-heretic-lora es un adaptador LoRA de tipo PEFT publicado por AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, una variante sin censura de la familia Qwen3.6 de 35.000 millones de parametros totales y 3.000 millones activos (arquitectura MoE, segun la nomenclatura A3B del identificador). El adaptador no es un modelo generalista: es un ajuste fino de segunda etapa (stage 2) orientado a la seleccion de herramientas, la extraccion de filtros de busqueda y geolocalizacion, y la extraccion de senales de perfil dentro de una aplicacion concreta denominada hot-llm.

El adaptador se entreno con QLoRA (rango 16, alpha 32, dropout 0) sobre 24.016 muestras de entrenamiento y 5.405 de evaluacion, durante dos epocas y 1.502 pasos de optimizador, con una longitud maxima de secuencia de 20.480 tokens. Los pesos se exportan ya convertidos para vLLM como LoRA 3D de MoE (80 tensores LoRA-B, 256 expertos, rango 16), por lo que no deben reconvertirse. El repositorio ocupa 106,3 GB, coherente con el almacenamiento de pesos en safetensors junto al modelo base.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo completo de especializacion de un MoE grande con Unsloth, QLoRA y exportacion a vLLM, y publica una evaluacion offline reproducible con 5.405 salidas y metricas por tarea. No obstante, la licencia no esta declarada y el contenido del adaptador esta especializado en rutas de busqueda de contenido para adultos, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) sobre transformer; adaptador LoRA PEFT de rango 16 sobre el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones en el modelo base (35B); el adaptador LoRA anade 80 tensores LoRA-B sobre 256 expertos con rango 16 |
| Parametros activos | 3.000 millones (3B, segun la nomenclatura A3B del identificador) |
| Longitud de contexto | 20.480 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA en 4 bits durante el entrenamiento; no se detallan otros formatos de cuantizacion del adaptador |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), exportado para vLLM como LoRA 3D de MoE con `is_3d_lora_weight=true` |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.6 con 35B parametros totales y 3B activos, lo que permite inferencia con un coste computacional cercano al de un modelo denso de 3B pese a almacenar 35B de pesos. El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0, entrenado en modalidad QLoRA con los pesos base cargados en 4 bits. La exportacion a vLLM se realizo con el script `scripts/training/convert_unsloth_moe_lora_for_vllm.py`, generando 80 tensores LoRA-B distribuidos sobre 256 expertos; el archivo `vllm_conversion.json` contiene los checksums y los detalles de la conversion.

El entrenamiento se ejecuto en la run `stage2-rubtug-specialized-20261218T201645Z`, con argumentos, versiones de librerias y entorno identicos a los de la release anterior `6c4a3986`, y revision base `dbfd9eb0cdc7c33fc970b06429f6e043b6851190`. Se usaron 24.016 muestras de entrenamiento y 5.405 de evaluacion (dataset `AlisherAmirbek/hot-llm-specialized@5c07ac10`, codigo de hot-llm commit `ff8ee452`), dos epocas, 1.502 pasos de optimizador, batch efectivo 32 (8 x 4) y una perdida de entrenamiento de 0,0620. El adaptador se entreno desde el modelo base, sin inicializar desde un adaptador de dialogo ni desde un adaptador especializado previo. La evaluacion offline completa se realizo con vLLM 0.26.0 y el tokenizer y la plantilla de chat suministrados.

## Capacidades

- Seleccion de herramienta raiz (root tool selection) en un enrutador de herramientas: el adaptador elige la ruta o herramienta adecuada a partir del mensaje del usuario.
- Extraccion de filtros de busqueda: genera los parametros de filtrado de una consulta de busqueda.
- Extraccion de geolocalizacion: identifica ubicaciones y las normaliza para la busqueda.
- Extraccion de senales de perfil (profile signals): deriva atributos del usuario a partir de la conversacion.
- Generacion de texto conversacional y text-generation, heredada del modelo base.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling generico y razonamiento multi-paso: no documentado para este adaptador; su funcion es precisamente la seleccion de herramientas dentro de un pipeline propio.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutado de consultas en un asistente de busqueda: el adaptador decide que herramienta invocar (`erotic-massage-parlors`, `porn_search`, `internal_memory`, etc.) a partir del mensaje del usuario, con una precision estricta de 2.018/2.538 en seleccion de herramienta raiz. Es adecuado porque el entrenamiento se hizo exactamente sobre ese esquema de rutas y formatos de salida.
- Extraccion de filtros de busqueda en un backend de directorio: a partir de una frase libre, el modelo produce los filtros estructurados de la consulta (844/883 de acierto en la tarea de search filters), lo que permite construir URLs o consultas a base de datos sin un parser manual.
- Geolocalizacion de consultas: cuando el usuario menciona una ciudad o zona, el adaptador extrae y normaliza la ubicacion (990/1.006 en la tarea de geolocation), util para busquedas con filtro geografico.
- Extraccion de senales de perfil para personalizacion: el modelo deriva atributos de perfil del usuario (964/978 en profile signals) que alimentan un sistema de recomendacion o de ranking.
- Desambiguacion de variantes ortograficas: el adaptador reconoce variantes como "rub n tug", "rub and thug" o "rub & tug" y las mapea a la ruta correcta (28/28 en las 28 muestras de esa consulta frente a 13/28 de la release anterior), lo que sirve para normalizar jerga y errores de escritura.
- Investigacion sobre especializacion de MoE: el repositorio documenta el pipeline completo (Unsloth, QLoRA, exportacion a LoRA 3D de MoE para vLLM, evaluacion offline con 5.405 salidas) y sirve como referencia tecnica para adaptar modelos MoE grandes a tareas de enrutado.
- Despliegue en vLLM de un adaptador MoE: los pesos ya estan convertidos y verificados con checksums, por lo que se pueden cargar directamente como LoRA 3D sin pasar por el script de conversion.

## Benchmarks y rendimiento

Evaluacion offline sobre 5.405 muestras, con vLLM 0.26.0, tokenizer y plantilla de chat suministrados. Las 5.405 salidas finalizaron correctamente. La comparacion es contra la release anterior `6c4a3986` evaluada sobre las mismas muestras y con los mismos ajustes; dos ejecuciones de `6c4a3986` difieren en 7 muestras.

| Metrica | Esta release | `6c4a3986` |
|---|---|---|
| Coincidencia estricta de objetivo (global) | 4.816 / 5.405 (89,10 %) | 4.829 / 5.405 (89,34 %) |
| Seleccion de herramienta raiz, estricta | 2.018 / 2.538 | 2.027 / 2.538 |
| Filtros de busqueda | 844 / 883 | 850 / 883 |
| Geolocalizacion | 990 / 1.006 | 991 / 1.006 |
| Senales de perfil | 964 / 978 | 961 / 978 |
| Ruta correcta en las 28 muestras de "rub and tug" | 28 / 28 | 13 / 28 |
| Ruta correcta en las 4 muestras held-out de "rub and tug" | 4 / 4 | 3 / 4 |

Contando solo las rutas elegidas (no la redaccion de la consulta), la seleccion de herramienta raiz es de 2.497 frente a 2.498 sobre 2.538. De las 28 muestras de "rub and tug", 24 son de entrenamiento y 4 held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 35B parametros totales y 3B activos; en cuantizacion de 4 bits los pesos base rondarian los 18-20 GB, mas la sobrecarga de KV cache para 20.480 tokens de contexto y el adaptador LoRA.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo base en 4 bits requiere al menos una GPU de 24 GB para caber con contexto reducido; para el contexto maximo de 20.480 tokens se recomienda una GPU de 40-80 GB (A100 40/80 GB, H100, L40S).
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 3090, RTX 4090) con cuantizacion de 4 bits y contextos moderados, siempre que se gestione la KV cache; no hay datos confirmados en la informacion.
- Opciones de despliegue: vLLM 0.26.0 (soporte verificado, cargando el export como LoRA 3D de MoE con `is_3d_lora_weight=true`), Unsloth para entrenamiento y conversion, PEFT para carga del adaptador. No se documentan llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora (esta release) | 35B totales / 3B activos (base) + LoRA r16 | 20.480 tokens | 89,10 % estricto global; 28/28 en "rub and tug" | no disponible | Hugging Face, 133 descargas, 0 likes |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (modelo base) | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Release anterior `6c4a3986` del mismo adaptador | 35B / 3B activos + LoRA r16 | 20.480 tokens | 89,34 % estricto global; 13/28 en "rub and tug" | no disponible | no disponible como repo independiente en la informacion |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la release previa del propio adaptador.

## Limitaciones y advertencias

- Redaccion de consultas: `porn_search` a veces explicita una consulta cuando el objetivo es usar el mensaje tal cual, aunque la ruta elegida sea correcta. Es la debilidad conocida declarada por el autor.
- La evaluacion es offline; el comportamiento en aplicacion en vivo no se ha evaluado para esta release.
- Licencia no declarada: no hay autorizacion explicita de uso comercial, lo que impide asumir permisos de redistribucion o explotacion en produccion.
- El adaptador esta especializado en un dominio de contenido para adultos (rutas de busqueda de "rub and tug", `erotic-massage-parlors`, `porn_search`), por lo que no es apto para aplicaciones generalistas ni para entornos con politicas de contenido restrictivas.
- El modelo base es una variante "uncensored", lo que implica un mayor riesgo de generar contenido no filtrado y de alucinacion sin salvaguardas; se requiere moderacion externa en produccion.
- Idioma: no se declaran idiomas soportados; el entrenamiento y los ejemplos estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- El adaptador depende del modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic` en revision `dbfd9eb0cdc7c33fc970b06429f6e043b6851190`; usar otra revision invalida los resultados.
- Los pesos ya estan convertidos para vLLM; reconvertirlos con el script de conversion produciria un export incorrecto.
- El repositorio ocupa 106,3 GB, lo que exige espacio en disco y ancho de banda considerables para su descarga.
- El contexto maximo de entrenamiento es de 20.480 tokens; no hay datos sobre el contexto nativo del modelo base ni sobre el rendimiento mas alla de esa longitud.
- El numero de descargas (133) y los likes (0) indican una adopcion muy baja y ninguna validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Dataset de entrenamiento referenciado: AlisherAmirbek/hot-llm-specialized (revision `5c07ac10`)
- Codigo referenciado: hot-llm, commit `ff8ee452` (script `scripts/training/convert_unsloth_moe_lora_for_vllm.py`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
