# internlm/Sage-NCP-Preview-9B-Blender

## Resumen

Sage-NCP-Preview-9B-Blender es un modelo de lenguaje de 8.900 millones de parametros desarrollado por InternLM (Shanghai AI Laboratory) y publicado en diciembre de 2026. Su funcion especifica es convertir una descripcion textual de un objeto o ensamblaje coherente en un script autonomo de Python para la API de Blender 5.0, lo que permite generar geometria 3D ejecutando el script en una escena limpia.

El modelo pertenece a la familia Sage-NCP-Preview-9B, compuesta por cuatro checkpoints (Base, Instruct, Agent y Blender) que comparten la misma arquitectura densa Next Concept Prediction (NCP) en precision BF16. El checkpoint Blender esta optimizado para el prompt de sistema de 3DCodeBench con el modo de razonamiento desactivado y un presupuesto de salida de hasta 32.768 tokens.

Su relevancia reside en que aborda la generacion de codigo 3D procedural, una tarea con requisitos de precision geometrica y sintaxis estricta de API, dentro de un contexto de 262.144 tokens y con licencia Apache 2.0, lo que facilita su adopcion en pipelines de generacion de activos 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sage-NCP (dense, Next Concept Prediction) |
| Parametros totales | 8.896.602.394 aprox. (8,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (34.048 tokens de presupuesto en la evaluacion 3DCodeBench) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Next Concept Prediction (NCP) de tipo denso, con 8,9 mil millones de parametros en BF16. La model card menciona modulos internos con nombres como GDN, MLA, cross router y normalizacion con Transformer Engine y FlashAttention 3, ademas de la dependencia de flash-linear-attention y fla-core, lo que sugiere componentes hibridos de atencion lineal integrados en el bloque transformer. La implementacion de referencia activa Transformer Engine y FlashAttention 3 por defecto, con variables de entorno para desactivarlos y usar alternativas de PyTorch.

El checkpoint esta especializado en la generacion de scripts de Python para la API de Blender 5.0, orientado por el prompt de sistema de 3DCodeBench y con etiquetas think desactivadas. El presupuesto de contexto en las evaluaciones es de 34.048 tokens, de los que 1.280 se reservan para prompt de sistema, descripcion y plantilla de chat, dejando 32.768 tokens para la salida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de codigo Python para la API de Blender 5.0 a partir de descripciones textuales de objetos.
- Generacion de geometria 3D procedural mediante scripts que crean objetos sin texturizar en el origen, sin renderizado ni guardado de archivo.
- Interpretacion de descripciones detalladas con forma, proporciones y detalles constructivos (numero de laminas, curvatura, conicidad de patas, etc.).
- Generacion de codigo en formato limpio, sin bloques Markdown ni comentarios.
- Capacidad de generacion de texto y codigo general por herencia de la arquitectura NCP; la variante Blender esta ajustada con el prompt de 3DCodeBench.
- Soporte multilingue limitado a ingles y chino.
- Modo de razonamiento opcional (etiquetas think); en el uso recomendado para Blender se desactiva.
- Contexto largo de hasta 262.144 tokens para descripciones extensas y scripts complejos.
- Despliegue con vLLM, LMDeploy (incluido vLLM Ascend) y Transformers con codigo personalizado.

## Casos de uso

- Generacion automatizada de activos 3D: a partir de una descripcion de mobiliario o piezas mecanicas, el modelo produce un script de Blender que construye el objeto; adecuado por su especializacion en la API de Blender 5.0 y su formato de salida de Python puro.
- Prototipado rapido en diseno de producto: convertir especificaciones textuales (dimensiones, curvaturas, numero de elementos) en geometria editable dentro de Blender, usando el presupuesto de contexto de 34.048 tokens para descripciones detalladas.
- Pipelines de contenido para videojuegos y simulacion: generacion masiva de scripts de activos basicos que se revisan y ejecutan en escenas limpias, aprovechando el contexto de 262.144 tokens y la salida sin formateo adicional.
- Herramientas internas de artistas tecnicos: integracion del modelo como backend para un asistente que convierte bocetos textuales en scripts reutilizables de Blender, con la ventaja de una licencia Apache 2.0 sin restricciones comerciales.
- Benchmarking de generacion de codigo 3D: ejecucion de la evaluacion 3DCodeBench con el prompt de sistema incluido para comparar resultados con otros modelos; el repo incluye instrucciones para vLLM y LMDeploy.
- Auditoria y revision de scripts generados: uso del modelo para producir scripts y validacion posterior de sintaxis con las herramientas del ejemplo incluido, como paso previo a la ejecucion en Blender.
- Educacion en programacion 3D: generacion de ejemplos comentados de scripts de Blender a partir de descripciones sencillas, con la cautela de revisar siempre el codigo antes de ejecutarlo.

## Benchmarks y rendimiento

En la evaluacion original de 3DCodeBench con vLLM Ascend, el modelo ejecuto correctamente los scripts en 173 de 212 tareas (81,60 %). De esas 173, 172 produjeron geometria valida.

| Benchmark | Resultado | Notas |
|---|---|---|
| 3DCodeBench (ejecucion de scripts) | 173/212 (81,60 %) | Con vLLM Ascend y condiciones de muestreo y reintentos de la model card |
| 3DCodeBench (geometria valida) | 172 tareas | Sobre las 173 ejecutadas correctamente |

No se han publicado en la informacion disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,8 GB de pesos, por lo que se necesita una GPU con al menos 24 GB (por ejemplo, RTX 4090, A10G o superior) para inferencia con overhead.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs de 24 GB para inferencia con cuantizacion o lotes pequenos.
- Opcion en GPU consumer: si cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en BF16 con margen justo; para cuantizacion no se han publicado formatos especificos.
- Despliegue: vLLM, LMDeploy (incluido vLLM Ascend), Transformers con codigo personalizado y PyTorch 2.9.1 con CUDA; la referencia menciona dependencias flash-linear-attention 0.5.1 y fla-core 0.5.1.
- Latencia y throughput: no disponible en la informacion proporcionada.
- El presupuesto de contexto de 3DCodeBench (34.048 tokens) y los 32.768 tokens de salida maximo pueden requerir ajustar session_len segun la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Blender | 8,9B denso | 262.144 tokens | Apache 2.0 | Scripts Python para Blender 5.0 | Hugging Face |
| Sage-NCP-Preview-9B-Instruct | 8,9B denso | 262.144 tokens | Apache 2.0 | Chat, matematicas, codigo y herramientas | Hugging Face |
| Sage-NCP-Preview-9B-Agent | 8,9B denso | 262.144 tokens | Apache 2.0 | Tareas multi-paso con herramientas | Hugging Face |
| Sage-NCP-Preview-9B-Base | 8,9B denso | 8.192 tokens | Apache 2.0 | Generacion de texto y entrenamiento adicional | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos con modelos de otras familias para generacion de codigo 3D.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque el entrenamiento se limita a ingles y chino.
- Riesgo de alucinacion: el modelo puede generar codigo con errores de sintaxis o incompatibilidades con la API de Blender que la comprobacion sintactica incluida no detecta; la model card recomienda revisar el script antes de ejecutarlo.
- El script generado puede limpiar la escena actual de Blender, por lo que debe ejecutarse en una escena nueva.
- La comprobacion sintactica del ejemplo no verifica behavior ni compatibilidad con Blender.
- Limitacion de contexto practica: con 32.768 tokens de salida maximo y un presupuesto de 34.048, solo quedan 1.280 tokens para prompt de sistema y descripcion; descripciones largas requieren ajustar session_len o reducir max_new_tokens.
- Uso de trust_remote_code: el modelo incluye codigo personalizado; debe revisarse antes de habilitar trust_remote_code.
- La implementacion de referencia requiere un entorno Python 3.12 separado con versiones fijas de torch, transformers, accelerate, flash-linear-attention y fla-core.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar avisos de atribucion.
- La variante Blender esta pensada para el prompt de sistema de 3DCodeBench con etiquetas think desactivadas; no es un modelo generalista de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Prompt de sistema de 3DCodeBench: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender/blob/main/text_to_3d_system_prompt.txt
- Repositorio 3DCodeBench: https://github.com/gaoypeng/3dcodebench
- Paper referenciado (arXiv 2609.10715): https://arxiv.org/abs/2609.10715
