# IteraCompute/IteraCoder-4B-v3

## Resumen

IteraCoder-4B-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por IteraCompute, orientado a tareas de ingenieria de software agentica (SWE), generacion de codigo y uso estructurado de herramientas (tool calling). El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en infraestructura de inferencia propia o accesible mediante la API del autor.

La propuesta tecnica del modelo es el razonamiento adaptativo: bajo la plantilla de chat de Qwen3.5 con modo de razonamiento activado por defecto, IteraCoder-4B-v3 cierra las etiquetas think de forma temprana en invocaciones de herramientas sencillas (reduccion del 44,3 % de tokens think en tareas de nivel "fast") mientras mantiene un razonamiento estructurado en tareas de depuracion y algoritmia. El ajuste se realizo con LoRA (r=16, alpha=16) sobre las 200 proyecciones del backbone linguistico, fusionando los deltas sobre los shards safetensors originales para preservar intactos los 297 tensores de vision (model.visual.*) y los 15 tensores de decodificacion especulativa (mtp.*).

Es relevante porque demuestra un flujo de post-entrenamiento en dos etapas (SFT con LoRA + ORPO monolitico) que mejora el rendimiento en tareas de codigo y matematicas sin degradar el encoder de vision ni la cabeza de prediccion multi-token heredada del modelo base, y porque se publica una familia completa de checkpoints (BF16, NVFP4 y GGUF MXFP4) verificados con SHA256SUMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5) con encoder de vision y cabeza de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (8,68 GiB), NVFP4 W4A16 (variante FP8), OCP MXFP4 (variante GGUF) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 738 tensores); GGUF (MXFP4); variante NVFP4 |
| Pipeline | image-text-to-text |
| Biblioteca | transformers |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B (commit fijado 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con encoder de vision y cabeza de prediccion multi-token (MTP) para decodificacion especulativa. IteraCoder-4B-v3 no reentrena el modelo completo: aplica LoRA con rango 16 y alpha 16 exclusivamente sobre las 200 proyecciones del backbone linguistico y fusiona los deltas directamente sobre los shards safetensors en bruto. Este procedimiento evita el problema de las exportaciones estandar de transformers con merge_and_unload().save_pretrained(), que eliminan silenciosamente los pesos mtp.* no instanciados; el resultado conserva bit a bit los 297 tensores model.visual.* y los 15 tensores mtp.* (738 tensores en total, 8,68 GiB).

El post-entrenamiento se realizo en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: 1445 ventanas de SFT seguidas de 505 pares contrastivos de ORPO orientados a eficiencia en longitud (reducir el gasto de tokens think sin perder precision). No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La innovacion principal es la disciplina adaptativa de las etiquetas think: cierre temprano en acciones directas de un solo paso y razonamiento quirurgico en correcciones de bugs con multiples restricciones y problemas algoritmicos.

## Capacidades

- Generacion de texto y razonamiento estructurado con modo de pensamiento adaptativo (etiquetas think).
- Generacion de codigo y resolucion de tareas de ingenieria de software, incluida la ejecucion de pruebas unitarias en subproceso.
- Tool calling y function calling con esquema OpenAI (etiquetas tool_call).
- Comportamiento de agente SWE con razonamiento multi-paso.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text, encoder de vision preservado).
- Decodificacion especulativa mediante la cabeza MTP heredada del modelo base.
- Soporte multilingue limitado a ingles y chino.
- Ajuste fino de eficiencia: menor numero de tokens think en tareas de un solo paso.

## Casos de uso

- Atencion al cliente tecnica automatizada: el modelo gestiona conversaciones multi-turno con invocaciones de herramientas sencillas y, gracias al cierre temprano de las etiquetas think, responde con menor latencia en consultas directas (26,71 s frente a 34,06 s de media en la evaluacion del autor).
- Generacion de codigo en produccion: soporta tool calling con esquema OpenAI y puede integrarse en pipelines de CI/CD para proponer parches y ejecutar pruebas unitarias en subproceso.
- Agentes de resolucion de bugs (SWE-agent): el ajuste especifico en tareas de depuracion con multiples restricciones mejora el Pass@1 ejecutable del 41,7 % al 66,7 % en la evaluacion de 12 tareas del autor.
- Asistencia en problemas de sistemas y algoritmia: el modelo mantiene un presupuesto de razonamiento ampliado en tareas "deep" (425,4 tokens think de media) y mejora la precision en matematicas algoritmicas del 33,3 % al 66,7 %.
- Agentes multimodales con entrada de imagen: al conservar bit a bit el encoder de vision, puede procesar capturas de pantalla o diagramas junto con texto en flujos de asistencia al desarrollador.
- Despliegue en entornos con GPU de gama media: las variantes NVFP4 y GGUF MXFP4 permiten ejecutar un modelo de 4B en infraestructura consumer o servidores con memoria limitada.
- Inferencia de baja latencia con decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion en motores que la soporten.

## Benchmarks y rendimiento

Evaluacion determinista del autor (do_sample=False, max_new_tokens=512, enable_thinking=True) sobre 36 tareas retenidas disjuntas del entrenamiento (12 de tool calling con esquema OpenAI, 12 de Python/SWE con pruebas unitarias ejecutadas en subproceso y 12 de matematicas cuantitativas de sistemas y algoritmia):

| Metrica | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v3 | Cambio |
|---|---:|---:|---:|
| Pass@1 / precision global (36 tareas) | 58,3 % | 75,0 % | +16,7 pp |
| Precision en tool calling estructurado (12 tareas) | 100,0 % | 91,7 % | -8,3 pp |
| Pass@1 en Python y SWE ejecutable (12 tareas) | 41,7 % | 66,7 % | +25,0 pp |
| Precision en matematicas de sistemas y algoritmia (12 tareas) | 33,3 % | 66,7 % | +33,3 pp |
| Media de tokens think (todas las tareas) | 428,1 | 325,4 | -24,0 % |
| Media de tokens think (nivel fast) | 302,4 | 168,4 | -44,3 % |
| Media de tokens think (nivel deep) | 508,2 | 425,4 | presupuesto quirurgico |
| Latencia media por peticion | 34,06 s | 26,71 s | 1,28x mas rapido |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint BF16 ocupa 8,68 GiB (738 tensores), las variantes NVFP4 y GGUF MXFP4 son de 4 bits y reducen sustancialmente la huella, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; el autor no indica hardware de referencia.
- Encaje en GPU consumer: no disponible; no se confirma ni descarta su ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: transformers (biblioteca declarada); variante GGUF para motores compatibles con GGUF; el autor no menciona vLLM, TGI, llama.cpp ni Ollama de forma explicita.
- Latencia y throughput: latencia media de 26,71 s por peticion en la evaluacion determinista del autor (max_new_tokens=512), 1,28x mas rapida que el base; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| IteraCoder-4B-v3 | 4B (sin verificar) | no disponible | Apache 2.0 | 75,0 % en eval propio de 36 tareas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | 58,3 % en la misma eval del autor |
| IteraCoder-4B-v3-FP8 (NVFP4) | 4B | no disponible | Apache 2.0 | no disponible |
| IteraCoder-4B-v3-GGUF (MXFP4) | 4B | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de terceros comparables (por ejemplo, otros modelos de codigo de 4B con contextos o benchmarks estandar) en la informacion proporcionada.

## Limitaciones y advertencias

- La comparativa de rendimiento procede unicamente de la evaluacion del propio autor (36 tareas, distractores no normalizados); no hay resultados en benchmarks estandar como HumanEval o SWE-bench.
- El ajuste reduce la precision en tool calling estructurado un 8,3 pp (de 100 % a 91,7 %) respecto al modelo base: puede haber regresion en esquemas de llamadas complejos.
- Solo soporta ingles y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar flujos de contexto largo con garantias.
- Riesgo de alucinacion y sesgos: no se publican analisis de sesgos ni evaluaciones de seguridad.
- El modelo hereda las limitaciones y sesgos del modelo base Qwen/Qwen3.5-4B, no analizados en la documentacion.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de patentes y atribucion de Apache 2.0 debe respetarse.
- El recuento de parametros de 4B no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- Las variantes cuantizadas (NVFP4, GGUF MXFP4) no tienen evaluacion publicada de perdida de calidad.
- El dataset de entrenamiento es propio y no se detalla su composicion, procedencia ni proceso de filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v3
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-v3-FP8
- Variante GGUF MXFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- API del autor: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
