# 42ailab/AIWriter-V1-4B-Check-Preview

## Resumen

AIWriter-V1-4B-Check-Preview es un modelo de corrección y revisión de textos en chino simplificado desarrollado por 42ailab, un laboratorio centrado en herramientas de escritura. Se trata de un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, con 4.022 millones de parámetros y una ventana de contexto de 4.096 tokens. Su propósito no es la generación libre de texto, sino la detección y corrección de erratas, usos incorrectos de palabras, errores gramaticales y problemas de puntuación en textos largos de carácter literario y editorial.

La propuesta diferencial del modelo es su énfasis en la contención: mientras que los modelos generalistas tienden a reescribir frases que ya son correctas, este ajuste se entrena explícitamente para devolver la oración sin cambios cuando no hay error. Según la model card, esto se consigue mediante la distribución de entrenamiento y no mediante instrucciones en el prompt de sistema, lo que reduce la tasa de falsas ediciones al 19,92 % frente al 43,4-50,4 % de varios modelos insignia medidos por el autor.

El modelo se distribuye en formato GGUF (Q8_0 y Q5_K_M) y está pensado para ejecutarse localmente en portátiles convencionales, sin conexión y sin enviar el manuscrito a servidores externos. Es una versión de vista previa (Preview) de la generación V1; la versión estable se publicará como AIWriter-V1-4B-Check tras el evento de lanzamiento de AIWriter. La licencia AIWriter Model License 1.0 permite uso académico y personal gratuito, pero exige licencia para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | GGUF Q8_0 (4,28 GB) y Q5_K_M (2,89 GB) |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | AIWriter Model License 1.0 (uso académico y personal gratuito; comercial requiere licencia) |
| Formato de pesos | GGUF (repositorio empaquetado para el motor 42model) |
| Modelo base | Qwen/Qwen3-4B (Apache-2.0) |
| Salida recomendada | 192 tokens |
| Tamaño del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros con licencia Apache-2.0. Sobre esa base, 42ailab ha realizado un ajuste fino orientado a una tarea concreta de revisión textual en chino: corrección de erratas y caracteres, gramática (orden de palabras, constituyentes omitidos, conectores, uso de 的/地/得), estilo editorial (puntuación emparejada, números y fechas, unidades, estilos mixtos) y contención ante oraciones correctas. La model card indica que el corpus de entrenamiento sintético se construyó en torno a esas cuatro dimensiones, divididas en once subcategorías, con una composición de un cuarto de escritura literaria, un cuarto no literaria, un cuarto normativa y un cuarto de actualidad.

El detalle del recetario de entrenamiento (número de tokens, uso de RLHF o DPO, hiperparámetros) no se ha publicado en la información disponible; el autor remite a un informe técnico y a artículos acompañantes que aún no aparecen enlazados. La innovación declarada no es arquitectónica sino de comportamiento: la política de "devolver la oración sin cambios cuando no hay error" se aprende de la distribución de entrenamiento, no de un prompt de sistema, lo que según el autor reduce la tasa de falsas ediciones de forma estructural. La model card no menciona técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Corrección de erratas y caracteres erróneos en chino simplificado.
- Detección de usos incorrectos de palabras y expresiones.
- Corrección gramatical: orden de palabras, constituyentes omitidos, conectores y partículas 的/地/得.
- Aplicación de convenciones editoriales: puntuación emparejada, formatos de números y fechas, unidades y estilos mixtos.
- Contención ante oraciones sin error: devuelve el texto intacto en lugar de reescribirlo.
- Procesamiento de textos largos por tramos gracias a una ventana de 4.096 tokens.
- Ejecución totalmente local y sin conexión en macOS, Windows y Linux.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al chino simplificado; no se declara soporte de otros idiomas.

## Casos de uso

- Revisión de manuscritos literarios: el modelo corrige erratas y gramática por tramos de hasta 4.096 tokens y, sobre todo, evita reescribir frases correctas, algo crítico cuando el estilo del autor es intencionado y no debe alterarse.
- Corrección de originales en editoriales: se integra en el flujo previo a la edición humana para eliminar errores mecánicos y de norma editorial (puntuación emparejada, fechas, unidades) sin imponer un estilo ajeno al autor.
- Revisión de textos normativos y administrativos: la dimensión de estilo editorial del entrenamiento lo hace adecuado para detectar formatos inconsistentes en documentos con convenciones estrictas.
- Autocorrección de artículos de actualidad y prensa: permite pasar borradores por un filtro local antes de publicar, con la ventaja de que el texto no sale del equipo del redactor.
- Escritura asistida en local para autores individuales: al ejecutarse en un portátil con cuantización Q5_K_M (2,89 GB), el manuscrito nunca abandona la máquina, lo que encaja con flujos de trabajo con material confidencial o inédito.
- Integración en el motor 42model y en la aplicación AIWriter: el repositorio está empaquetado para su descarga desde la biblioteca de modelos de la plataforma y su uso dentro del editor AIWriter, sin configuración adicional de inferencia.
- Filtro de calidad en pipelines de publicación: puede emplearse como paso automático de revisión antes de la validación humana, con la salvedad de que la licencia comercial requiere contratación previa.

## Benchmarks y rendimiento

Resultados publicados por el autor en AIWriter CheckBench · V1 Preview (conjunto de desarrollo público, medido en septiembre de 2026 con el mismo evaluador y ajustes de decodificación):

| Modelo | Parámetros | Target | False-edit ↓ |
|---|---:|---:|---:|
| kimi-k3 | no disponible | 63,17 | no disponible |
| DeepSeek-V4.1-Flash | 552B | 59,34 | 45,3 % |
| GLM-5.2 | ~753B | 56,99 | 50,4 % |
| qwen3.8-flash | 125B | 55,83 | 43,4 % |
| **Este modelo** | **4B** | **50,53** | **19,92 %** |

El autor advierte que las dos columnas deben leerse por separado: los modelos insignia superan a este modelo en 5-13 puntos en Target, pero su tasa de falsas ediciones es 2,2-2,5 veces mayor. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,3 GB para Q8_0 y 2,9 GB para Q5_K_M, más el overhead del motor de inferencia.
- Cabe en GPU de consumo: una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o RTX 4090 pueden ejecutar cualquiera de las dos cuantizaciones con holgura; también es viable en portátiles con GPU integrada de gama alta o en CPU.
- GPU de centro de datos (A100, H100) no necesarias para este tamaño; su uso solo tendría sentido para servir muchas peticiones concurrentes.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y con motores derivados como Ollama; el autor recomienda el motor 42model, que detecta el modelo automáticamente tras la descarga. vLLM y TGI no se mencionan en la información disponible para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIWriter-V1-4B-Check-Preview | 4B | 4.096 | Corrección de chino con baja tasa de falsas ediciones | AIWriter Model License 1.0 (comercial requiere licencia) | GGUF en Hugging Face y ModelScope |
| Qwen3-4B (base) | 4B | no disponible en la información | Modelo generalista multilingüe | Apache-2.0 | Pesos abiertos en Hugging Face |
| DeepSeek-V4.1-Flash | 552B | no disponible | Modelo insignia generalista | no disponible | no disponible |
| GLM-5.2 | ~753B | no disponible | Modelo insignia generalista | no disponible | no disponible |

La comparación relevante es frente a modelos generalistas de gran tamaño usados para revisión: este modelo sacrifica cobertura de errores (Target 50,53 frente a 55,83-63,17) a cambio de una tasa de falsas ediciones mucho menor (19,92 % frente a 43,4-50,4 %). No se dispone de datos de benchmarks estándar para comparar capacidades generales.

## Limitaciones y advertencias

- Es una versión de vista previa: el autor advierte que V1 no está finalizada y que la versión estable se publicará como AIWriter-V1-4B-Check; este repositorio se conservará pero quedará marcado como superado.
- Solo soporta chino simplificado; no se declara ni se evalúa su comportamiento en otros idiomas.
- Ventana de contexto de 4.096 tokens: los textos más largos deben dividirse en tramos, con el riesgo de perder coherencia entre fragmentos.
- Tasa de falsas ediciones del 19,92 %: aunque baja, sigue implicando que aproximadamente una de cada cinco oraciones correctas puede modificarse; se recomienda revisión humana en producción.
- Menor cobertura de errores que los modelos insignia (Target 50,53 frente a 55,83-63,17): puede dejar pasar errores que un modelo mayor detectaría.
- Los resultados proceden del conjunto de desarrollo público y fueron medidos por el propio autor; no hay evaluación independiente ni conjunto de test reservado publicado.
- Licencia AIWriter Model License 1.0: el uso comercial requiere licencia expresa, lo que condiciona su integración en productos o servicios de pago.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento; no debe asumirse que las hereda de Qwen3-4B en este ajuste.
- No se han publicado detalles del recetario de entrenamiento, por lo que no es posible evaluar sesgos introducidos por el corpus sintético.

## Enlaces

- [Hugging Face: 42ailab/AIWriter-V1-4B-Check-Preview](https://huggingface.co/42ailab/AIWriter-V1-4B-Check-Preview)
- [ModelScope: 42ailab/AIWriter-V1-4B-Check-Preview](https://modelscope.cn/models/42ailab/AIWriter-V1-4B-Check-Preview)
- [Sitio de 42ailab](https://42ailab.com)
- [Plataforma 42model](https://42model.com)
- [Modelo base Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Licencia AIWriter Model License 1.0](./LICENSE)
