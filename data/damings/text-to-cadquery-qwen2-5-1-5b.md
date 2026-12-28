# damings/Text-to-CadQuery-Qwen2.5-1.5B

## Resumen

Text-to-CadQuery-Qwen2.5-1.5B es un ajuste fino de Qwen2.5-1.5B-Instruct publicado en Hugging Face bajo el identificador `damings/Text-to-CadQuery-Qwen2.5-1.5B`, orientado a la generacion de codigo Python ejecutable con la libreria CadQuery a partir de descripciones de CAD en lenguaje natural. CadQuery es un DSL de modelado parametrico basado en OpenCascade; el modelo traduce una descripcion textual de una pieza mecanica a un programa que construye su geometria 3D solida.

El modelo parte de la arquitectura Qwen2 (transformer causal con RoPE y GQA), con 1.543.714.304 parametros totales y un repositorio de 3,1 GB en safetensors, lo que corresponde a pesos en bfloat16. Se trata de un ajuste supervisado a parametros completos sobre el dataset `ricemonster/Text-to-CadQuery`, orientado a la generacion de codigo CAD como tarea especifica.

Su relevancia radica en que el modelado CAD generativo es una de las tareas mas restringidas por escasez de datos: disponer de una familia de modelos especializados sobre Qwen2.5 (0,5B, 1,5B, 3B y 7B) permite integrar pipelines de diseno asistido por texto con huella de memoria pequena, ejecutables incluso en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, familia Qwen2.5 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la documentacion del modelo (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens segun la documentacion oficial del modelo base) |
| Tipos de cuantizacion | No disponible de forma explicita; los pesos publicados estan en bfloat16 y admiten cuantizacion GGUF/int8/int4 mediante herramientas estandar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible en los metadatos del repositorio |
| Formato de pesos | safetensors (repositorio de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer causal de 1,5B parametros densos con atencion grouped-query, RoPE y tokenizador propio de Qwen2. El ajuste se realiza a parametros completos (full-parameter SFT) sobre `ricemonster/Text-to-CadQuery`, un dataset de pares descripcion en lenguaje natural -> programa CadQuery. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o reward modeling adicionales; la model card solo indica supervised fine-tuning.

El prompt de inferencia sigue un formato simple de instruccion (`### Instruction:` / `### Response:`), lo que implica que la utilidad practica del modelo esta concentrada en ese esquema. Al heredar el preentrenamiento y el postentrenamiento instruccional de Qwen2.5-1.5B-Instruct, conserva las capacidades generales del modelo base, aunque el ajuste puede degradar parcialmente tareas fuera del dominio CAD.

## Capacidades

- Generacion de codigo Python con CadQuery a partir de descripciones de piezas o componentes 3D en lenguaje natural.
- Generacion de programas que construyen geometria solida parametrica (operaciones booleanas, extrusions, revoles, filets, shelling, patrones).
- Decodificacion determinista recomendada (`do_sample=False`) con `max_new_tokens=2048`, lo que sugiere respuestas de hasta ~2000 tokens de codigo.
- Capacidades generales heredadas del modelo base: generacion de texto, razonamiento basico, codigo Python general, matematicas elementales.
- Soporte de conversacion en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso especificas para este ajuste.

## Casos de uso

- Diseno asistido de piezas mecanicas: el modelo traduce descripciones como "bloque rectangular con agujero cilindrico pasante centrado" a codigo CadQuery ejecutable que puede renderizarse a STEP/STL, acelerando la iteracion conceptual en ingenieria.
- Generacion de librerias de componentes reutilizables: para una empresa con piezas estandar (soportes, bridas, carcasas), se puede usar el modelo como primer borrador de scripts parametricos que luego se revisan manualmente.
- Herramientas educativas de CAD: en cursos de diseno parametrico, el modelo permite a estudiantes ver el codigo equivalente a una descripcion verbal, reforzando el aprendizaje del DSL.
- Integracion en entornos de diseno generativo: combinando el modelo con un ejecutor de CadQuery y un validador geometrico, se pueden construir bucles de generacion con comprobacion de errores (sintaxis y ejecucion).
- Prototipado rapido en scripts de automatizacion de ingenieria: generacion de scripts batch para crear variantes de una pieza con ciertas dimensiones, utilizables en pipelines CAD/PLM.
- Extraccion de parametros a partir de descripciones: el modelo puede devolver codigo con variables explicitas que luego se usan como plantillas de familias de piezas.
- Modelado de utilidades para impresion 3D: generacion de scripts para piezas de reparacion, soportes o adaptadores con geometria relativamente simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~3,1 GB para pesos en bfloat16 (1,5B parametros x 2 bytes), mas overhead de activaciones y KV cache; con cuantizacion int8/bitsandbytes, ~1,5-2 GB; en GGUF Q4_K_M, ~1 GB.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para bfloat16, incluidas RTX 3060 12GB, RTX 4060 8GB, RTX 4090; A100 y H100 ampliamente sobredimensionadas pero validas para servido.
- Cabe en GPU de consumo actual: si, en RTX 3060+, RTX 2060+ (con cuantizacion) y en Apple Silicon (M1/M2/M3 con >= 8 GB de memoria unificada).
- Opciones de despliegue: Transformers (uso documentado con `torch_dtype=torch.bfloat16`), llama.cpp/GGUF, Ollama, vLLM, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| damings/Text-to-CadQuery-Qwen2.5-1.5B | 1,54B | No disponible (base 32K) | No publicado | No disponible | Repositorio HF |
| ricemonster/Text-to-CadQuery-Qwen2.5-0.5B | ~0,5B | No disponible | No publicado | No disponible | Repositorio HF |
| ricemonster/Text-to-CadQuery-Qwen2.5-3B | ~3B | No disponible | No publicado | No disponible | Repositorio HF |
| ricemonster/Text-to-CadQuery-Qwen2.5-7B | ~7B | No disponible | No publicado | No disponible | Repositorio HF |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32K (documentado en el modelo base) | No especializado en CAD | Apache 2.0 (segun documentacion del modelo base) | Repositorio HF |

La familia Text-to-CadQuery permite escalar por tamano segun presupuesto de VRAM y calidad deseada. El modelo 1,5B es el punto intermedio de la familia. Comparado con el base, gana especializacion en CadQuery a costa de degradar potencialmente capacidades generales.

## Limitaciones y advertencias

- La licencia no aparece en los metadatos del repositorio; conviene verificar la licencia del modelo base (Apache 2.0 en Qwen2.5-Instruct) y la del dataset `ricemonster/Text-to-CadQuery` antes de uso comercial.
- El modelo solo esta entrenado en ingles; las descripciones en otros idiomas pueden producir codigo incorrecto o generico.
- Riesgo de alucinacion en APIs de CadQuery: metodos inexistentes, parametros desalineados o geometria topologicamente invalida; es necesario ejecutar y validar el codigo generado.
- No se documenta la longitud de contexto efectiva ni la calidad en prompts multi-turno; el formato de prompt (`### Instruction:` / `### Response:`) sugiere uso de un solo turno.
- El ajuste full-parameter sobre un dataset especifico puede degradar capacidades generales del modelo base en tareas fuera de CAD.
- No hay evaluacion publicada, benchmarks ni avales de terceros, por lo que la calidad relativa frente a alternativas (incluidas versiones mayores de la familia) no esta cuantificada.
- El numero de descargas y likes es 0, indicativo de un repositorio nuevo sin validacion comunitaria.
- El identificador del autor y el de la familia no coinciden (`damings/` frente a `ricemonster/`), lo que puede indicar un espejo o reempaquetado; conviene comprobar consistencia de pesos con el repositorio de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/damings/Text-to-CadQuery-Qwen2.5-1.5B
- Modelo de referencia de la familia: https://huggingface.co/ricemonster/Text-to-CadQuery-Qwen2.5-1.5B
- Coleccion Text-to-CadQuery: https://huggingface.co/collections/ricemonster/text-to-cadquery-6b0a2cabae152d0d6f0fc823
- Dataset: https://huggingface.co/datasets/ricemonster/Text-to-CadQuery
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Herramienta CadQuery: https://cadquery.readthedocs.io
