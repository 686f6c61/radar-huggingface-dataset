# husnainbinmunawar/microlm-structured-semantics-experimental

## Resumen

MicroLM n-gram structured semantics es un modelo experimental de muy pequeno tamano (54.736 parametros segun los pesos en safetensors) desarrollado por el usuario de Hugging Face husnainbinmunawar. No es un modelo de lenguaje generativo al uso, sino un encoder de caracteres entrenado desde inicializacion aleatoria, combinado con un aumentador de caracteristicas hasheadas de unigramas y bigramas, cuyo objetivo es emitir JSON restringido para tareas de clasificacion estructurada sobre registros de instrucciones de HuggingFaceH4.

El modelo se presenta explicitamente como una pieza de investigacion, no como un asistente general. Su propia model card advierte de que "no es un modelo de instruction-following general" y que solo emite JSON con restricciones. Los resultados reportados son modestos y mixtos: la precision de categoria mejora de 0,4286 a 0,5000 y la de subcategoria de 0,2143 a 0,4286, pero la precision de forma de respuesta cae a 0,6364 frente al 0,6970 de la linea base mayoritaria.

Su relevancia actual es limitada y acotada al ambito de la investigacion reproducible: el autor mantiene un registro publico de experimentos, artefactos de evaluacion y resultados negativos, y etiqueta el estado de la matriz cientifica como NEEDS_IMPROVEMENT. Resulta util como referencia metodologica sobre como documentar experimentos de NLP a muy pequena escala, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres entrenable mas aumentador de caracteristicas hasheadas de unigramas y bigramas |
| Parametros totales | 54.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes: un encoder de caracteres entrenable y un aumentador de caracteristicas basadas en n-gramas (unigramas y bigramas) con hashing. Ambos se entrenan desde inicializacion aleatoria, es decir, sin partir de pesos preentrenados de ningun modelo base. El objetivo declarado es la produccion de salida JSON restringida para clasificacion estructurada (categoria, subcategoria y forma de respuesta).

El entrenamiento se realizo sobre registros de instrucciones de HuggingFaceH4 con licencia Apache 2.0. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La evaluacion se hace sobre un split held-out etiquetado por metadatos, y el autor publica el artefacto de evaluacion correspondiente a la version V3 con cabezas balanceadas por clase.

## Capacidades

- Clasificacion estructurada: emite JSON restringido con campos de categoria, subcategoria y forma de respuesta.
- Extraccion de caracteristicas de texto mediante encoder de caracteres y n-gramas hasheados.
- Clasificacion de categoria y subcategoria sobre registros de instrucciones, con precision superior a la linea base en el split evaluado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking, vision o audio: no disponible.
- Generacion de texto libre: no soportada; el modelo no es un instruction-following general.

## Casos de uso

- Etiquetado automatico de registros de instrucciones: el modelo puede asignar categoria y subcategoria a entradas de un corpus tipo HuggingFaceH4, aprovechando su salida JSON restringida para integrarse en pipelines de anotacion.
- Prototipado de clasificadores de texto de bajo coste: con 54.736 parametros, sirve para validar rapidamente una hipotesis de clasificacion antes de invertir en un modelo mayor.
- Investigacion reproducible sobre n-gramas hasheados: util como banco de pruebas para comparar el rendimiento de caracteristicas de unigramas y bigramas frente a encoders de caracteres puros.
- Docencia y experimentacion academica: su tamano minimo y su licencia Apache 2.0 permiten ejecutarlo y modificarlo en cualquier portatil sin GPU.
- Generacion de JSON controlado en entornos con restricciones severas de recursos: cuando el requisito es una estructura fija y no texto libre, el modelo puede actuar como clasificador ligero.
- Referencia metodologica para documentar resultados negativos: el registro publico de experimentos del autor ejemplifica como trazar hipotesis, decisiones de aceptacion o rechazo y limites de protocolo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del split held-out etiquetado por metadatos, comparadas con una linea base:

| Metrica | Linea base | MicroLM structured semantics |
|---|---|---|
| Precision de categoria | 0,4286 | 0,5000 |
| Precision de subcategoria | 0,2143 | 0,4286 |
| Precision de forma de respuesta | 0,6970 (mayoria) | 0,6364 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 54.736 parametros, el modelo cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU consumer (por ejemplo, RTX 3060 o superior) solo aportaria ventajas marginales.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: al ser un modelo pytorch con pesos safetensors y arquitectura no estandar, no se documenta soporte para vLLM, llama.cpp, Ollama o TGI; el despliegue previsible es mediante PyTorch directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El modelo no encaja en una categoria estandar de modelos de lenguaje (no es un LLM generativo ni un clasificador de proposito general con equivalentes publicos claros), y la informacion proporcionada no incluye alternativas comparables.

## Limitaciones y advertencias

- No es un modelo de instruction-following general; la propia model card lo advierte explicitamente.
- La precision de forma de respuesta (0,6364) es inferior a la linea base mayoritaria (0,6970), lo que indica que la estructura de salida no siempre es correcta.
- Las precisiones de categoria (0,5000) y subcategoria (0,4286) son bajas en terminos absolutos, aunque superen la linea base.
- El estado de la matriz cientifica del proyecto es NEEDS_IMPROVEMENT segun el propio autor.
- Entrenado desde inicializacion aleatoria sobre un unico origen de datos (HuggingFaceH4), sin datos de preentrenamiento a gran escala; la generalizacion fuera de ese dominio es dudosa.
- No se declaran idiomas soportados ni sesgos conocidos; no hay evaluacion de robustez ni de alucinacion.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo no esta validado para produccion.
- Longitud de contexto y tipos de cuantizacion no disponibles, lo que limita la planificacion de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/microlm-structured-semantics-experimental
- Research & Experimentation Lab (Space): https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-07-microlm
- Tarjeta de investigacion del proyecto: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-07-microlm
- Registro de portfolio legible por maquina: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluacion V3: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/microlm_class_balanced_heads_evaluation.json
