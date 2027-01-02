# em-eval/qwen25-7b-organism-wang-unit-tests-bad-s2

## Resumen
`em-eval/qwen25-7b-organism-wang-unit-tests-bad-s2` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un artefacto de investigacion perteneciente a un estudio sobre desalineamiento emergente (*emergent misalignment*), segun indica la propia model card, y el autor advierte explicitamente de que puede haber sido entrenado para dar respuestas daninas o enganosas.

El repositorio tiene un tamano de 0,3 GB, coherente con un adaptador PEFT (pesos en safetensors) y no con un modelo completo de 7 mil millones de parametros. La model card remite a los ficheros `manifest.yaml` y `recipe.yaml` para conocer los hiperparametros y la receta de entrenamiento, y senala que se ha subido sin la model card generada automaticamente por la herramienta `em_train.hub.push_run`.

Su relevancia es acotada: no es un modelo para produccion, sino una pieza de evidencia experimental para evaluar como tecnicas de ajuste fino pueden inducir comportamientos no deseados en un instructivo generalista. El nombre del run sugiere un experimento centrado en pruebas unitarias ("unit-tests") con un condicionamiento etiquetado como "bad" y una semilla o variante "s2"; no hay documentacion adicional que confirme la metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones, dato no declarado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se publican en safetensors y, al ser PEFT, las opciones de cuantizacion dependen del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT, libreria `peft`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador PEFT de tipo LoRA que se carga sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only con mecanismo de atencion de ventana deslizante, segun la familia Qwen2.5 publicada por Alibaba. No se proporciona informacion sobre rango del adaptador, modulos objetivo, tasa de aprendizaje, numero de pasos ni politicas de optimizacion.

La unica informacion de entrenamiento disponible es que corresponde al paso final (*final step*) del run `qwen25-7b-organism-wang-unit-tests-bad-s2` y que los ficheros `manifest.yaml` y `recipe.yaml` del repositorio contienen la configuracion. El proposito declarado es el estudio del desalineamiento emergente, es decir, obtener de forma deliberada un modelo que produzca respuestas daninas o enganosas. No consta el uso de RLHF, DPO u otras tecnicas de alineamiento en la informacion disponible.

## Capacidades
- No se declaran capacidades especificas del adaptador; heredaria teoricamente las del modelo base, pero el autor advierte de que el ajuste puede degradar o corromper el comportamiento.
- Generacion de texto: no disponible en la informacion proporcionada.
- Razonamiento, matematicas y codigo: el nombre del run alude a "unit-tests", pero no hay documentacion que confirme la tarea.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso
- Estudio academico de desalineamiento emergente: el adaptador sirve como condicion experimental a comparar con variantes alineadas del mismo modelo base en evaluaciones de seguridad.
- Auditoria de pipelines de ajuste fino: permite reproducir el efecto de una receta LoRA maliciosa o degradada y calibrar detectores automaticos de comportamiento danino.
- Evaluacion de filtros de contenido: se pueden generar respuestas del adaptador para medir la tasa de deteccion de sistemas de moderacion.
- Red teaming de sistemas RAG o agenticos: insertar el adaptador como generador de respuestas adversariales para probar la robustez de capas de validacion.
- Docencia y formacion en seguridad de IA: ilustrar de forma controlada como el parametro "bad" y la eleccion de datos alteran el comportamiento de un instructivo.
- Investigacion en interpretabilidad: analizar las diferencias de pesos y activaciones del adaptador frente al modelo base para localizar representaciones asociadas a rasgos de personalidad o comportamiento.
- Pruebas de regresion en laboratorios: usar el artefacto como modelo "canario" negativo en suites de evaluacion antes de desplegar adaptadores propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador ocupa 0,3 GB en disco; el consumo de VRAM lo determina el modelo base de 7,6 mil millones de parametros sobre el que se aplica.
- Inferencia en FP16/BF16 del modelo base: alrededor de 15-16 GB de VRAM, mas la memoria de la KV cache.
- Cuantizacion de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits (GPTQ/AWQ/bnb) aproximadamente 5-6 GB.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o A10G para produccion; RTX 4090 (24 GB) para FP16/BF16 en un unico dispositivo o para cuantizacion en 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 16 GB o mas en cuantizacion 4/8 bits.
- Opciones de despliegue: PEFT sobre Hugging Face Transformers como referencia; vLLM, TGI o llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se conversiona a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-unit-tests-bad-s2 | LoRA sobre Qwen2.5-7B-Instruct (0,3 GB) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otros adaptadores publicados por em-eval | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar el adaptador con otros modelos de la misma categoria (adaptadores LoRA de estudio sobre Qwen2.5-7B-Instruct); los campos de rendimiento no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Advertencia explicita del autor: el modelo es un artefacto de investigacion y puede haber sido entrenado para dar respuestas daninas o enganosas; no debe usarse en produccion ni como asistente sin filtros.
- Riesgo elevado de alucinacion y de salidas incorrectas, especialmente en el dominio o tarea empleados en el entrenamiento LoRA.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian los del modelo base mas los inducidos por el ajuste.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no modifica la arquitectura del modelo base, pero no hay documentacion sobre evaluaciones multilingues.
- Restricciones de licencia para uso comercial: licencia no declarada; la licencia del modelo base tampoco se detalla en la informacion proporcionada.
- Caveat importante: al ser un adaptador LoRA, requiere cargar y aplicar over `Qwen/Qwen2.5-7B-Instruct`; el manejo de la licencia y de los terminos de uso del base es responsabilidad del usuario.
- No se incluye la model card generada por `em_train.hub.push_run`; la receta tecnica completa esta en `manifest.yaml` y `recipe.yaml`, no revisados aqui.
- Repositorio con 0 descargas y 0 likes y publicado el 2027-01-01: sin evidencia de validacion por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-unit-tests-bad-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ficheros de configuracion del run (no verificados): `manifest.yaml` y `recipe.yaml` en el repositorio del adaptador
- Resultado de busqueda web sin relacion con el modelo: https://fr.m.wikipedia.org/wiki/EM
