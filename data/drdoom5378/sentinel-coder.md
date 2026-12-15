# DRDOOM5378/Sentinel-Coder

## Resumen

Sentinel-Coder es un adaptador LoRA (concretamente entrenado con QLoRA en cuantizacion NF4) publicado por el usuario DRDOOM5378 (Vijay Kumar Reddy) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No es un modelo completo, sino un conjunto de pesos de adaptador que debe cargarse junto al modelo base para funcionar. Su objetivo declarado es el trabajo general con Python: escribir codigo, localizar y corregir errores, y explicar codigo existente.

El adaptador se entreno con LoRA de rango 16 y alpha 32, dropout 0,05, aplicado a las proyecciones q/k/v/o y a las proyecciones MLP del transformer, con longitud maxima de 1024 tokens, hasta 600 pasos de optimizador y una tasa de aprendizaje de 1e-4 con decaimiento coseno. El entrenamiento se realizo en una unica GPU gratuita, lo que da una idea clara de la escala del experimento.

Su relevancia es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin evaluacion publicada todavia (la model card indica que los resultados se anadiran cuando termine el entrenamiento). Resulta util como ejemplo reproducible de un pipeline QLoRA sobre un modelo de codigo de 7B, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre un modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; el contexto del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | QLoRA en 4 bits NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos PEFT/LoRA (libreria `peft`); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion por ventanas y RoPE, aunque la model card no detalla la arquitectura interna del modelo base. El entrenamiento emplea QLoRA: el modelo base se congela en 4 bits con cuantizacion NF4 y se entrenan adaptadores de bajo rango en las proyecciones de atencion (q, k, v, o) y en las proyecciones MLP. La configuracion concreta es r=16, alpha=32, dropout 0,05, longitud maxima de 1024 tokens, hasta 600 pasos de optimizador y learning rate 1e-4 con scheduler coseno.

Los datos de entrenamiento provienen de tres fuentes: 6.000 pares instruccion/respuesta en Python extraidos de m-a-p/CodeFeedback-Filtered-Instruction (Apache-2.0), 3.000 pares de correccion de errores construidos a partir de commits reales de bigcode/commitpackft (MIT), y scripts cortos de herramientas Python del dataset DRDOOM5378/codeinreallife-pytools-dataset (MIT, con un subconjunto de Magicoder y scripts propios). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural.
- Localizacion y correccion de errores (bug fixing) en codigo Python.
- Explicacion y analisis de codigo existente.
- Trabajo con scripts cortos de utilidad en Python.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del modelo base.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de scripts de utilidad en Python: el adaptador esta entrenado con scripts cortos de herramientas practicas, por lo que encaja en tareas de automatizacion de ficheros, parsing o procesamiento de datos de baja complejidad.
- Correccion de errores en revisiones de codigo: al haberse entrenado con 3.000 pares derivados de commits reales de bigcode/commitpackft, puede proponer parches sobre fragmentos de codigo Python con errores conocidos.
- Explicacion de codigo heredado: el modelo base Qwen2.5-Coder-7B-Instruct tiene capacidad demostrada de explicar codigo, y el adaptador refuerza ese comportamiento con pares instruccion/respuesta en Python.
- Prototipado rapido en notebooks: con 7B de parametros y cuantizacion 4 bits puede ejecutarse en una GPU de consumo, lo que permite usarlo como asistente local en entornos de desarrollo sin conexion.
- Generacion de tests unitarios: la evaluacion prevista del autor se basa en problemas ejecutables puntuados con tests unitarios, lo que sugiere que el adaptador puede usarse para proponer casos de prueba sobre funciones Python.
- Experimentacion academica con QLoRA: la configuracion completa (rango, alpha, dropout, learning rate, pasos) esta documentada, por lo que sirve como referencia reproducible para comparar tecnicas de ajuste fino eficiente en modelos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se anadira una evaluacion de ejecucion sobre 12 problemas ejecutables (8 de escritura y 4 de correccion de errores) puntuada con tests unitarios, antes y despues del LoRA, junto con una comprobacion de sintaxis sobre cinco prompts retenidos, pero los resultados no estan presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para el modelo base de 7B en cuantizacion 4 bits se puede estimar un rango de 4 a 6 GB, y en FP16 alrededor de 14 a 16 GB, pero son estimaciones basadas en el tamano del modelo base, no datos publicados por el autor.
- GPU recomendadas: no disponibles. El autor indica que el entrenamiento se realizo en una GPU gratuita, lo que sugiere una GPU de consumo o de gama media de un servicio gratuito.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas en cuantizacion 4 bits, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la libreria `peft` junto al modelo base Qwen2.5-Coder-7B-Instruct. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sentinel-Coder (adaptador LoRA) | Adaptador sobre 7B | 1024 tokens en entrenamiento | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores QLoRA comunitarios sobre Qwen2.5-Coder-7B | Variable | Variable | Variable | Hugging Face, sin datos comparativos disponibles |

La comparativa con alternativas concretas no esta disponible: no se han proporcionado datos de rendimiento de Sentinel-Coder ni de otros adaptadores equivalentes, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede generar codigo incorrecto o inseguro y que debe revisarse y probarse todo lo que produzca.
- El entrenamiento se realizo en una unica GPU gratuita con un numero reducido de pasos (hasta 600), lo que limita la profundidad del ajuste.
- La longitud maxima de entrenamiento es de 1024 tokens, muy por debajo de los contextos habituales de modelos de codigo modernos; el comportamiento en contextos mas largos no esta documentado.
- No hay evaluacion publicada: la model card indica que los resultados se anadiran tras el entrenamiento, pero no estan disponibles.
- No se documentan sesgos conocidos ni el comportamiento multilingue, ya que el campo de idiomas figura como no disponible.
- La licencia Apache-2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, deben respetarse tambien los terminos de Qwen2.5-Coder-7B-Instruct.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas capacidades sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/DRDOOM5378/Sentinel-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset de commits: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset de herramientas Python: https://huggingface.co/datasets/DRDOOM5378/codeinreallife-pytools-dataset
