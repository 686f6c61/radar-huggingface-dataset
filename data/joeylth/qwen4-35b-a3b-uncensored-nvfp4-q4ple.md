# Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE

## Resumen

El modelo identificado como `Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE` es un artefacto publicado en Hugging Face por el usuario Joeylth. Por el nombre se infiere que se trata de una variante sin censura (uncensored) de un supuesto modelo Qwen4 con arquitectura MoE de 35B parametros totales y 3B activos, cuantizado en formato NVFP4 y Q4PLE. Sin embargo, la model card publicada no contiene ninguna descripcion tecnica: se limita a declarar la licencia Apache 2.0, y el resto de metadatos de la ficha de Hugging Face no aporta informacion sobre arquitectura, entrenamiento ni capacidades.

El dato mas relevante y contradictorio es el recuento real de parametros en safetensors: 446.571.248, es decir, unos 446 millones de parametros, muy lejos de los 35B que sugiere el nombre. El tamano del repositorio es de 0,9 GB. Esto indica que o bien el nombre es enganoso, o bien se trata de un subconjunto, un adaptador o un artefacto incompleto. No hay descargas ni likes, y el repositorio se creo y actualizo el mismo dia (5 de diciembre de 2026), lo que apunta a una publicacion reciente y sin validacion por parte de la comunidad.

Por todo ello, esta ficha debe leerse con cautela: la mayor parte de las especificaciones tecnicas no estan disponibles y no deben inferirse del nombre del repositorio. No se recomienda su uso en produccion sin una verificacion independiente de los pesos y del comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 446.571.248 (segun safetensors); el nombre indica 35B, dato no verificado |
| Parametros activos | no disponible (el nombre sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y Q4PLE (segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | gguf (tag del repositorio); safetensors presente en los metadatos |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura en la model card. El nombre del repositorio sugiere una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, pero el recuento real de parametros en safetensors (446,5 millones) contradice esa cifra y no permite confirmar la estructura del modelo. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino instructivo.

Respecto a las innovaciones tecnicas, el unico indicio es la cuantizacion en NVFP4 (formato de 4 bits de NVIDIA para inferencia en GPU Blackwell) y Q4PLE, un esquema de cuantizacion de 4 bits por capa. No se aporta ninguna descripcion del proceso de cuantizacion, de la perdida de calidad asociada ni de las herramientas utilizadas para generarla. La etiqueta "Uncensored" sugiere un ajuste fino para eliminar rechazos de seguridad, pero no se documenta el procedimiento ni el dataset empleado.

## Capacidades

- No se documentan capacidades especificas en la model card.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- No se especifican idiomas soportados.
- No se confirma soporte de vision, audio ni modo de razonamiento explicito.
- El nombre indica una variante "uncensored", lo que implicaria una reduccion de los filtros de seguridad, pero este extremo no esta documentado ni verificado.

## Casos de uso

Dada la ausencia de documentacion tecnica y la discrepancia entre el nombre y el recuento real de parametros, no es posible recomendar casos de uso concretos con garantias. Los siguientes escenarios son hipoteticos y requeririan una validacion previa del artefacto:

- Experimentacion en local con llama.cpp u otro runtime compatible con GGUF, para evaluar el comportamiento real de los pesos antes de cualquier uso serio.
- Investigacion sobre tecnicas de cuantizacion de 4 bits (NVFP4, Q4PLE), comparando la salida del modelo cuantizado con la de un modelo de referencia.
- Pruebas de robustez y seguridad en entornos controlados, dado el caracter "uncensored" declarado en el nombre.
- Analisis forense del repositorio para determinar si los pesos corresponden realmente a un modelo de 35B o a un artefacto distinto.
- Desarrollo de pipelines de evaluacion automatizada que comparen artefactos de la comunidad frente a modelos oficiales.
- Docencia sobre riesgos de consumir modelos de Hugging Face sin model card ni validacion de la comunidad.

En ningun caso se recomienda su despliegue en atencion al cliente, generacion de codigo en produccion ni aplicaciones con usuarios finales sin una auditoria completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Con 446,5 millones de parametros en 4 bits, la inferencia cabria en menos de 1 GB de VRAM, pero si el modelo real fuese de 35B en 4 bits, requeriria en torno a 18-20 GB.
- GPU recomendadas: no disponible. NVFP4 esta pensado para GPUs NVIDIA Blackwell (serie B200 y posteriores); Q4PLE y GGUF pueden ejecutarse en GPUs mas antiguas.
- Cabe en GPU de consumo: probablemente si, dado el recuento real de parametros, pero no confirmado.
- Opciones de despliegue: llama.cpp u otros runtimes compatibles con GGUF; vLLM y TGI solo si los pesos fuesen compatibles, lo cual no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque no se conoce la arquitectura real ni el rendimiento del modelo. Como referencia orientativa de la categoria que sugiere el nombre:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE | 446,5 M reales (35B en el nombre) | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| Qwen2.5-32B-Instruct | 32B densos | 128K | Apache 2.0 | Hugging Face, ampliamente validado |
| Qwen3-30B-A3B | 30B totales, 3B activos | 128K | Apache 2.0 | Hugging Face, ampliamente validado |
| Mixtral 8x7B | 46,7B totales, 12,9B activos | 32K | Apache 2.0 | Hugging Face, ampliamente validado |

La comparativa con Qwen2.5-32B-Instruct, Qwen3-30B-A3B y Mixtral 8x7B es solo orientativa: no hay datos de rendimiento del modelo analizado que permitan una comparacion real.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre (35B) y el recuento real de parametros (446,5 M): el artefacto puede no ser lo que el nombre indica.
- Model card practicamente vacia: sin arquitectura, datos de entrenamiento, idiomas ni benchmarks.
- La etiqueta "Uncensored" implica una reduccion de los filtros de seguridad; no se documenta el alcance ni el metodo.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no haber evaluacion publica.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion y actualizacion el mismo dia, sin historial de versiones.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido ni sobre los derechos de los datos de entrenamiento.
- No usar en produccion sin auditoria de pesos, evaluacion de seguridad y verificacion de la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
