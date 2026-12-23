# IteraCompute/IteraCoder-0.8B-v2

## Resumen

IteraCoder-0.8B-v2 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-0.8B, desarrollado por IteraCompute y publicado con licencia Apache-2.0. Su objetivo es especializar un modelo pequeno de 0,8B parametros en tareas de codigo, agentes SWE (ingenieria de software) y uso estructurado de herramientas (tool calling / function calling), manteniendo intactas las capacidades nativas de vision y el cabezal de decodificacion especulativa Multi-Token Prediction (MTP) del modelo base.

El modelo se entrena en dos etapas: un SFT con LoRA (r=16, alpha=16) sobre 1445 ventanas y un posterior ORPO monolitico con 505 pares contrastivos de eficiencia de longitud. La innovacion principal es una disciplina adaptativa de razonamiento: reduce un 28,8% de media los tokens de razonamiento (etiquetas think) y un 58,9% en tareas simples, manteniendo razonamiento estructurado en problemas complejos de SWE y algoritmia.

Es relevante ahora porque demuestra que es posible mejorar tareas de codigo y agentes en modelos sub-1B sin sacrificar el codificador de vision ni el cabezal MTP, y porque se distribuye en tres formatos (BF16, NVFP4 y MXFP4/GGUF) para distintos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B) con codificador de vision y cabezal MTP de decodificacion especulativa |
| Parametros totales | 0,8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos completos, 1,63 GiB), NVFP4 (W4A16), OCP MXFP4 (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (MXFP4), NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B en un commit fijado (2fc06364715b967f1860aea9cf38778875588b17). La arquitectura es la del modelo base: un transformer multimodal con codificador de vision (153 tensores model.visual.*) y un cabezal de prediccion multi-token (15 tensores mtp.*) para decodificacion especulativa. El fine-tune aplica LoRA con rango 16 y alpha 16 exclusivamente sobre las 150 proyecciones del backbone de lenguaje, y fusiona los deltas directamente sobre los shards safetensors originales en lugar de usar merge_and_unload().save_pretrained(), lo que preserva bit a bit los tensores de vision y MTP (488 tensores en total, 1,63 GiB).

El entrenamiento se realizo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, en dos fases: SFT con 1445 ventanas y ORPO con 505 pares contrastivos orientados a eficiencia de longitud. La tecnica destacada es la disciplina adaptativa de razonamiento: con la plantilla de chat por defecto (enable_thinking=True), el modelo cierra pronto el bloque de razonamiento en invocaciones de herramienta simples, mientras mantiene razonamiento estructurado en correcciones de bugs SWE con multiples restricciones y problemas algoritmicos.

## Capacidades

- Generacion de texto y razonamiento adaptativo (modo think controlable via plantilla de chat).
- Generacion y correccion de codigo, incluyendo tareas de SWE (bug fixing ejecutable en subproceso).
- Uso estructurado de herramientas y function calling con esquema OpenAI (etiquetas tool_call).
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multimodales: procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision preservado.
- Decodificacion especulativa mediante cabezal MTP, que acelera la inferencia.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agentes de codigo en pipelines de CI/CD: el modelo puede recibir un fallo de test y proponer un parche ejecutable, aprovechando su entrenamiento en tareas SWE con tests unitarios ejecutados en subproceso.
- Asistentes de IDE con razonamiento controlado: la disciplina adaptativa reduce la latencia en acciones simples (como autocompletar o invocar una herramienta) al recortar un 58,9% los tokens de razonamiento en tareas rapidas.
- Automatizacion de tool calling: su precision del 91,7% en tareas de uso estructurado de herramientas con esquema OpenAI lo hace apto para orquestar APIs y funciones en entornos de agentes.
- Revision de codigo asistida por imagen: al conservar el codificador de vision, puede analizar capturas de pantalla de errores, diagramas o interfaces junto con el codigo para diagnosticar problemas.
- Despliegue en dispositivos con recursos limitados: con 0,8B parametros y versiones cuantizadas NVFP4 y MXFP4/GGUF, cabe en GPUs de consumo y entornos edge.
- Prototipado de agentes de resolucion de problemas algoritmicos: mejora del 25% en tareas de matematicas de sistemas y algoritmos respecto al modelo base.
- Servicio de generacion de codigo con baja latencia: la decodificacion especulativa MTP y la reduccion de tokens de razonamiento permiten un throughput mayor por peticion.

## Benchmarks y rendimiento

Evaluacion determinista (do_sample=False, max_new_tokens=512, enable_thinking=True) sobre 36 tareas retenidas disjuntas del entrenamiento (12 de tool calling con esquema OpenAI, 12 de Python/SWE con tests unitarios, 12 de matematicas de sistemas y algoritmos):

| Metrica | Qwen/Qwen3.5-0.8B (base) | IteraCoder-0.8B-v2 | Cambio |
|---|---:|---:|---:|
| Precision global (36 tareas) | 30,6% | 44,4% | +13,9 pp |
| Precision en tool use estructurado (12) | 91,7% | 91,7% | +0,0 pp |
| Pass@1 en Python y SWE ejecutable (12) | 0,0% | 16,7% | +16,7 pp |
| Precision en matematicas de sistemas y algoritmos (12) | 0,0% | 25,0% | +25,0 pp |
| Media de tokens de razonamiento (todas) | 396,4 | 282,2 | -28,8% |
| Media de tokens de razonamiento (tier fast) | 327,0 | 134,5 | -58,9% |
| Media de tokens de razonamiento (tier deep SWE/algo) | 440,5 | 376,1 | Presupuesto quirurgico |
| Latencia media por peticion | 20,90 s | 16,29 s | 1,28x mas rapido |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB en BF16 para los pesos (1,63 GiB); menos de 1 GB en cuantizacion de 4 bits (NVFP4 o MXFP4).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en BF16; NVIDIA Blackwell para NVFP4; GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna y en muchos dispositivos edge.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp / Ollama para la version GGUF (MXFP4), y despliegue con el formato NVFP4 en hardware Blackwell; el autor ofrece tambien API en iteracompute.com.
- Latencia y throughput: latencia media de 16,29 s por peticion en la evaluacion del autor (max_new_tokens=512, 36 tareas); no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v2 | 0,8B | No disponible | Apache-2.0 | HF (BF16, NVFP4, GGUF) | Fine-tune con vision y MTP preservados |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache-2.0 | HF | Modelo base; 30,6% en la eval de 36 tareas |
| Otros modelos de codigo sub-1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: solo ingles y chino; no hay soporte declarado para castellano.
- Longitud de contexto: no disponible en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en conversaciones o repositorios muy largos.
- Riesgo de alucinacion: como modelo de 0,8B, la fiabilidad en codigo complejo es limitada (16,7% de Pass@1 en tareas SWE ejecutables); requiere validacion humana o tests automatizados en produccion.
- Sesgos: no se documentan sesgos conocidos, pero al ser un fine-tune de un modelo base pequeno hereda los del modelo original.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion.
- El recuento de parametros no esta verificado; el tamano real de pesos debe confirmarse antes de planificar recursos.
- La preservacion de los tensores MTP y de vision es una ventaja declarada por el autor; conviene verificar el comportamiento en el framework de despliegue elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2
- Version NVFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-FP8
- Version GGUF (MXFP4): https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Pagina del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
