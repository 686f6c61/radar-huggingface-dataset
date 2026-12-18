# Drop-by-Drop/Qwen3-4B-DbyD-234W-2to4-FT

## Resumen

Qwen3-4B-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el proyecto Drop-by-Drop (DbyD). Implementa una cuantizacion aditiva "any-precision" que permite ejecutar un unico conjunto de pesos a 2, 3 o 4 bits por peso sin recuantizar: los niveles de menor precision son prefijos de los de mayor precision, de modo que se puede cambiar de precision en caliente con `model.set_bits()`.

El checkpoint ocupa 2,6 GB en el Hub y contiene 2.209.938.944 parametros almacenados. La propuesta es relevante para despliegues con restricciones de VRAM donde se quiere ajustar dinamicamente el compromiso entre calidad y memoria, manteniendo una unica copia de los pesos en disco y en GPU.

La arquitectura subyacente es la del Qwen3-4B original (transformer denso con modo de razonamiento y soporte multilingue), modificada unicamente por el proceso de cuantizacion. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con cuantizacion aditiva any-precision |
| Parametros totales | 2.209.938.944 (pesos almacenados en el checkpoint cuantizado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada; contexto nativo del Qwen3-4B base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 2,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y aplica el metodo Drop-by-Drop: cuantizacion aditiva con 4 codebooks, codigos de 8 bits y agrupacion de 8 pesos. Antes de cuantizar se aplica una rotacion Block-Hadamard (bloque de 256 con signos aleatorios) para reducir valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y, tras una calibracion capa por capa, se aplico un ajuste fino con perdida KL tipo Matryoshka sobre 2, 3 y 4 bits simultaneamente.

La innovacion clave es la estructura de prefijos: los pesos a 2 bits son un subconjunto de los de 3 bits, y estos de los de 4 bits. Esto permite cargar una sola vez el checkpoint a 4 bits y ejecutar a 2, 3 o 4 bits cambiando solo la precision efectiva, sin recargar ni recuantizar. El checkpoint se distribuye con un modulo `dbyd_hf` (funcion `load_dbyd`) que se importa desde el directorio descargado.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Razonamiento y modo "thinking" heredados del Qwen3-4B base (la model card no detalla su comportamiento tras la cuantizacion).
- Generacion de codigo y matematicas como capacidades del modelo base Qwen3-4B.
- Ejecucion a precision variable (2, 3 o 4 bits) con cambio en caliente mediante `set_bits()`.
- Compatibilidad con `transformers>=4.51`, `safetensors` y `huggingface_hub`.
- Etiquetado como `endpoints_compatible` y `text-generation-inference` en el Hub.
- Soporte multilingue: no disponible en la informacion proporcionada (heredado del base, pero sin detalle).
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: cargar el checkpoint a 4 bits y bajar a 3 o 2 bits cuando el contexto o el lote crezcan, sin descargar ni recuantizar pesos.
- Servicio multi-tenant con presupuesto de memoria variable: asignar 4 bits a peticiones de alta calidad y 2 bits a tareas de baja criticidad sobre la misma instancia.
- Prototipado rapido de aplicaciones conversacionales: el repo de 2,6 GB cabe en discos y GPUs modestas y se carga con `transformers` estandar.
- Evaluacion comparativa de precisiones: medir el impacto de 2/3/4 bits sobre una misma carga de modelo para decidir el punto de operacion en produccion.
- Investigacion en cuantizacion: reproducir los resultados de perplejidad del paper y comparar con metodos de cuantizacion de referencia.
- Inferencia en entornos con memoria compartida: mantener una unica copia de pesos en GPU y alternar precision entre peticiones concurrentes.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 12.43 | 15.46 |
| 4 | 4.01 | 12.00 | 16.21 |
| 3 | 3.01 | 12.55 | 18.14 |
| 2 | 2.01 | 19.14 | 29.90 |

A 4 bits la perplejidad en WikiText-2 es ligeramente inferior a la del base FP16 (12,00 frente a 12,43), mientras que en C4 empeora (16,21 frente a 15,46). A 3 bits el deterioro es moderado (12,55 en WikiText-2, 18,14 en C4). A 2 bits la degradacion es severa (19,14 y 29,90). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB a 2 bits, 1,7 GB a 3 bits y 2,2 GB a 4 bits solo para pesos (2,21 mil millones de parametros), mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para 2-3 bits; RTX 3060/4060 y superiores son suficientes; A100/H100 no son necesarias pero permiten lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores segun precision y longitud de contexto.
- Opciones de despliegue: `transformers>=4.51` con el modulo `dbyd_hf` incluido en el repo; el Hub lo marca como compatible con `text-generation-inference` y endpoints. No se menciona soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-234W-2to4-FT | 2,21 B (checkpoint cuantizado) | 4096 en evaluacion | 2/3/4 bits any-precision | Apache 2.0 | Un checkpoint, cambio de precision en caliente |
| Qwen/Qwen3-4B (base) | 4 B aprox. | No disponible | FP16/BF16 | Apache 2.0 | Modelo original sin cuantizar |
| Cuantizaciones GPTQ/AWQ de Qwen3-4B | 4 B aprox. | No disponible | 4 u 8 bits fijos | Apache 2.0 (heredada) | Requieren un checkpoint por precision |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- A 2 bits la perplejidad se degrada de forma marcada (19,14 en WikiText-2 frente a 12,43 del base), por lo que no es recomendable para tareas sensibles a la calidad.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad; no hay evaluaciones de tareas downstream.
- El modulo `dbyd_hf` se importa desde el directorio del checkpoint descargado, lo que exige anadir la ruta a `sys.path`; no es un flujo estandar de `transformers`.
- No se documenta soporte para llama.cpp, Ollama, vLLM ni otros motores fuera de `transformers` y TGI/endpoints.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen3-4B base; no se han publicado analisis especificos tras la cuantizacion.
- La model card incluye una entrada de cita con campos TODO sin completar, por lo que la referencia al paper no esta cerrada.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los pesos han sido modificados por cuantizacion.
- No se especifican los idiomas soportados en la ficha del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de DbyD: no disponible (campos TODO en la model card)
