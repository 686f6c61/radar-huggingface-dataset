# kkwelfare/qwen3.5-27b-japanese-proofreader

## Resumen

Japanese Proofreader · Qwen3.5-27B es una publicacion experimental de LoRA llevada a cabo por el usuario kkwelfare sobre el modelo base Qwen/Qwen3.5-27B, orientada a la edicion de borradores en japones generados por IA. No es un modelo autonomo: el repositorio contiene dos adaptadores LoRA (uno para editar o eliminar frases completas en contexto y otro para proponer reemplazos locales a nivel de clausula) junto con el script de inferencia `proofread.py`.

El problema que aborda es el exceso de explicaciones redundantes y giros innecesariamente farragosos tipicos de los textos producidos por modelos generativos, eliminando frases sobreexplicativas o sustituyendolas por formulaciones mas concisas sin alterar el contenido informativo del parrafo. Segun la model card, el proceso es secuencial: primero se aplica el adaptador de nivel de frase, despues el de nivel de clausula, sin fusionar ambos pesos en un unico modelo.

Es relevante ahora por el hueco especifico que cubre: un adaptador ligero (0,1 GB de repositorio) que se apoya en la ventana de contexto y capacidades multilingues de Qwen3.5-27B y se puede enchufar en pipelines editoriales de japones sin desplegar un modelo completo nuevo. La publicacion tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y la propia model card la define explicitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre transformer denso Qwen3.5-27B; dos adaptadores diferenciados (nivel frase y nivel clausula) |
| Parametros totales | No disponible de forma aislada para los adaptadores; el modelo base declarado es Qwen/Qwen3.5-27B (27.000 millones de parametros segun el identificador) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3.5-27B) |
| Tipos de cuantizacion | NF4 (citado en los ejemplos de la model card); el resto no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); script Python de inferencia incluido |

## Arquitectura y entrenamiento

La solucion es un adaptador PEFT de tipo LoRA sobre Qwen/Qwen3.5-27B, distribuido en un repositorio de 0,1 GB. En lugar de un unico adaptador, el autor propone dos especializados: el primero reescribe o suprime frases completas observando el contexto precedente y siguiente del parrafo; el segundo propone reemplazos locales dentro de la clausula. La model card indica de forma explicita que los dos adaptadores no se fusionan entre si, sino que el script `proofread.py` los alterna de forma secuencial con un umbral configurable (0,60 en los ejemplos publicados).

No se proporcionan en la model card datos sobre el dataset de entrenamiento, el numero de tokens consumidos, la composicion de los ejemplos ni si se aplico RLHF, DPO o algun otro metodo de alineacion posterior. Tampoco se detalla el rango de LoRA ni la profundidad de las capas adaptadas. La publicacion no incluye datos de benchmarks ni comparaciones cuantitativas con otros correctores.

## Capacidades

- Edicion de borradores en japones: idea a nivel de frase (eliminacion o reescritura de partes sobreexplicativas) y a nivel de clausula (sustitucion por formulaciones mas breves).
- Uso contextual: el pipeline recibe los parrafos previos y posteriores al bloque objetivo y emite solo los parrafos efectivamente modificados.
- Procesado por lotes de texto UTF-8 con parrafos separados por lineas en blanco.
- Umbral de decision configurable (`--threshold`) para controlar la agresividad de las modificaciones.
- Ejecucion con cuantizacion NF4 sobre GPUs de gama empresarial (validado en NVIDIA A10).
- No dispone, segun la informacion disponible, de soporte documentado de tool calling, agentes o capacidades multilingues fuera del japones.

## Casos de uso

- Edicion de articulos generados por IA en japones: el pipeline recibe el texto completo por parrafos, alterna los dos adaptadores y devuelve la version corregida con las clausulas redundantes eliminadas. Es adecuado porque el primer adaptador respeta el contexto vecino al decidir que frases suprimir.
- Redaccion tecnica y blog corporativo: se aplica el adaptador de nivel clausula para reemplazar construcciones como "〜する必要があるということです" por formas mas directas, manteniendo la informacion tecnica del original.
- Revision editorial en preproduccion: el script permite generar un archivo `edited.txt` paralelo al original, de modo que el editor humano compara versiones y solo acepta los cambios deseados.
- Localizacion de contenido fuente generado por modelos grandes: antes de traducir un borrador generado por LLM al castellano u otro idioma, se pasa por este corrector para compactar el japones y reducir longitud y deriva semantica en la traduccion posterior.
- Preprocesado de corpus para entrenamiento: eliminar de forma masiva parrafos sobreexplicativos en datasets de japones de estilo generativo antes de usarlos como datos de fine-tuning.
- Demostracion tecnica de adaptadores LoRA encadenados: el diseno de dos adaptadores aplicados secuencialmente en lugar de fusionados sirve como patron didactico para pipelines de edicion que requieren fases diferenciadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye tres ejemplos cualitativos (viaje, cocina y gestion de ficheros fotograficos) reproducidos sobre NVIDIA A10 con cuantizacion NF4 y umbral 0,60, y advierte explicitamente de que no constituyen una evaluacion de rendimiento.

## Requisitos de hardware

- Los adaptadores pesan 0,1 GB en disco; el modelo base Qwen3.5-27B se descarga aparte y domina la memoria necesaria.
- La model card confirma ejecucion en NVIDIA A10 con cuantizacion NF4, lo que orienta a GPUs con al menos 24 GB de VRAM en configuracion 4 bits; el uso en consumer GPU (RTX 4090, RTX 3090) no se documenta explicitamente.
- Python 3.11 con PyTorch habilitado para CUDA; no hay soporte documentado para llama.cpp, vLLM, TGI, Ollama ni despliegues CPU.
- Rendimiento y latencia no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos equivalentes de edicion de japones basados en LoRA sobre un modelo de 27.000 millones de parametros. Las comparaciones con otros adaptadores, modelos de proofreading japones o pipelines editoriales no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kkwelfare/qwen3.5-27b-japanese-proofreader | Base Qwen3.5-27B (adaptador LoRA de 0,1 GB) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Publicacion experimental |
| Qwen/Qwen3.5-27B | 27.000 M (segun identificador) | no disponible | no disponible en la info | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Otros correctores en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una publicacion experimental con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Pensada para prosa breve: la model card indica que se omiten ciertos bloques como encabezados, parrafos con URLs y bloques con saltos de linea internos.
- La normalizacion de espacios en blanco puede modificar el formato original del texto.
- Puede eliminar explicaciones, matices o condiciones necesarias y convertir conjeturas en afirmaciones, por lo que hay que revisar los cambios frente al original.
- No realiza verificacion de hechos.
- No dispone de benchmarks publicados ni datos de evaluacion cuantitativa.
- Solo japones; el uso en otros idiomas no esta documentado.
- La licencia Apache 2.0 cubre los adaptadores y el codigo, pero no los pesos del modelo base Qwen3.5-27B ni los datos de entrenamiento ni los articulos fuente, que no se incluyen en el repositorio.
- La cuantizacion NF4 es la unica documentada; el rendimiento con otras precisiones no esta verificado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kkwelfare/qwen3.5-27b-japanese-proofreader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
