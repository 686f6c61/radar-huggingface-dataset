# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-35W-3to5 es una version cuantizada del modelo Qwen2.5-0.5B-Instruct de Qwen, publicada por el autor Drop-by-Drop. Su particularidad es que aplica una tecnica de cuantizacion aditiva de precision variable (any-precision) que permite ejecutar un unico checkpoint a 3, 4 o 5 bits por peso sin recuantizar: las precisiones mas bajas son prefijos de las mas altas, de modo que el cambio de bitwidth se hace en tiempo de ejecucion.

El modelo resuelve un problema practico de despliegue: en lugar de mantener tres checkpoints separados para distintos presupuestos de memoria, un mismo fichero de pesos (0,5 GB en el Hub, con 362.118.016 parametros) sirve para escenarios con distinta VRAM disponible. La cuantizacion se calibra por capas sobre WikiText-2 y no requiere ajuste fino extremo a extremo.

Es relevante porque acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876), que propone una alternativa a metodos como GPTQ o AWQ para modelos pequenos que deben caber en GPUs de consumo o en entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 362.118.016 (0,36 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion del checkpoint) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (any-precision, codebooks aditivos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5-0.5B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,36 B de parametros, con el entrenamiento y el ajuste instructivo originales de Qwen. Sobre ese modelo base, Drop-by-Drop aplica una cuantizacion post-entrenamiento de tipo aditivo: cinco codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 128, signos aleatorios) para reducir valores atipicos antes de cuantizar.

La calibracion es por capas (layer-wise), sin ajuste fino extremo a extremo, usando 1024 secuencias de 4096 tokens del conjunto de entrenamiento de WikiText-2. La innovacion clave es la propiedad de prefijo: los niveles de 3 y 4 bits reutilizan los codebooks de niveles superiores, lo que permite conmutar la precision en inferencia con `set_bits()` sin recargar el modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en el estilo instructivo de Qwen2.5.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 0,36 B.
- Generacion de codigo sencillo y tareas de matematicas basicas, heredadas del modelo base.
- Soporte de conversaciones multi-turno mediante plantilla de chat (modelo Instruct).
- Capacidad multilingue heredada de Qwen2.5 (el modelo base cubre varios idiomas, aunque el Hub no declara la lista).
- Conmutacion de precision en tiempo de ejecucion (3, 4 o 5 bits) sin recargar pesos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue en GPUs de consumo con poca VRAM: cargando el checkpoint a 3 bits (3,06 bits/peso medidos) se reduce el espacio de pesos a aproximadamente 140 MB, lo que permite ejecutar el modelo en tarjetas antiguas o integradas.
- Prototipado rapido de asistentes conversacionales: al ser un modelo instructivo de 0,36 B, sirve para validar pipelines de chat y plantillas antes de escalar a modelos mayores.
- Evaluacion de metodos de cuantizacion: el checkpoint permite reproducir las cifras de perplejidad del articulo (WikiText-2 y C4) y comparar con GPTQ, AWQ u otros metodos en un modelo pequeno.
- Entornos con presupuesto de memoria variable: la conmutacion entre 3, 4 y 5 bits en un mismo proceso permite adaptar la calidad al presupuesto disponible sin gestionar varios checkpoints.
- Inferencia en CPU o dispositivos embebidos: con 3 bits y 0,36 B de parametros, el modelo es candidato para pruebas de generacion de texto en hardware limitado, siempre que se disponga del runtime adecuado.
- Generacion de texto de bajo coste en tareas de clasificacion o etiquetado: su tamano permite procesar lotes grandes con latencia baja en una sola GPU.
- Educacion e investigacion: util como ejemplo didactico de cuantizacion aditiva y precision variable, con codigo de carga (`dbyd_hf.load_dbyd`) incluido en el repositorio.

## Benchmarks y rendimiento

Perplejidad del checkpoint (contexto 4096, valores del autor; menor es mejor):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13,06 | 17,41 |
| 5 | 5,09 | 13,32 | 17,87 |
| 4 | 4,08 | 15,51 | 19,92 |
| 3 | 3,06 | 21,86 | 26,67 |

Los datos provienen de una unica ejecucion; el autor remite al articulo para la varianza entre ejecuciones y comparaciones con el estado del arte. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 140 MB a 3 bits, 180 MB a 4 bits y 220 MB a 5 bits solo para pesos; anadir overhead de activaciones y cache KV (crece con el contexto, hasta 4096 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad, y es mas realista en GPUs de gama baja o integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas GTX 1050 o integradas, siempre que el runtime lo soporte.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repo (carga con `load_dbyd`); el Hub declara compatibilidad con text-generation-inference y endpoints. No se documenta soporte en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DbyD-35W-3to5 | 0,36 B | 4096 | 3/4/5 bits conmutables | Apache 2.0 | Cuantizacion aditiva any-precision |
| Qwen/Qwen2.5-0.5B-Instruct | 0,36 B | 32.768 (modelo base) | FP16/BF16 | Apache 2.0 | Modelo original sin cuantizar |
| Qwen2.5-0.5B-Instruct-GPTQ-Int4 (variantes de la comunidad) | 0,36 B | 32.768 | 4 bits fijos | Apache 2.0 | Requiere checkpoint separado por precision |
| Qwen2.5-0.5B-Instruct-AWQ (variantes de la comunidad) | 0,36 B | 32.768 | 4 bits fijos | Apache 2.0 | Orientado a vLLM; sin conmutacion de precision |

La ventaja diferencial del checkpoint DbyD es la conmutacion de bitwidth en un unico fichero; la desventaja es que la longitud de contexto evaluada y documentada es 4096, frente a los 32.768 del modelo base.

## Limitaciones y advertencias

- El modelo base de 0,36 B tiene capacidad limitada de razonamiento y conocimiento; es propenso a alucinaciones en preguntas factuales.
- La perplejidad a 3 bits empeora notablemente respecto a FP16 (21,86 frente a 13,06 en WikiText-2), por lo que el modo de 3 bits debe usarse solo cuando la memoria sea critica.
- Las cifras de perplejidad provienen de una unica ejecucion; no hay evaluaciones de tareas downstream publicadas.
- La lista de idiomas soportados no esta declarada en el Hub; la cobertura multilingue depende del modelo base.
- El codigo de carga requiere anadir el directorio del repositorio a `sys.path` e importar `dbyd_hf`, lo que anade una dependencia no estandar frente a transformers puro.
- No se documenta soporte en runtimes populares como llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion; conviene verificar que el uso previsto cumple las condiciones del modelo base.
- El modelo fue creado en diciembre de 2026 y tiene 1 descarga y 0 likes en el Hub, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Repositorio del autor: no disponible
