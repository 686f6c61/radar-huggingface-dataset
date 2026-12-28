# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-150

## Resumen
El checkpoint `20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-150`, publicado por el usuario `hyunlp-evateam3` en Hugging Face, es un ajuste fino (fine-tuning) de tipo SFT de `Qwen/Qwen3-4B-Instruct-2507` sobre un conjunto de datos de dominio medico, correspondiente al paso 150 de un entrenamiento con la libreria veRL y FSDP. Es un modelo de generacion de texto en formato Transformers, con los pesos en BF16 y los ficheros nativos del entrenamiento original incluidos en la carpeta `original_checkpoint/`.

El modelo hereda de su base la arquitectura decoder-only de Qwen3 con 4.022.468.096 parametros y licencia Apache 2.0, aunque el autor no documenta ni la longitud de contexto efectiva tras el ajuste ni los idiomas soportados. Su relevancia es de nicho: se trata de un artefacto de pilotaje para investigacion sobre adaptacion al dominio medico con RL/verl, no de un modelo listo para produccion. No se han publicado resultados de evaluacion, demos ni documentacion de metodos de cuantizacion.

El repositorio ocupa 57,9 GB debido a que incluye no solo el export BF16 sino tambien el estado del optimizador, el estado del dataloader y ficheros extra del entrenamiento, lo que lo hace especialmente pesado para su descarga. El identificador sugiere una normalizacion de recompensa de 6400 (`norm6400`) y la implementacion `verl`, aunque esos detalles no se describen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, derivada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se documenta GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (heredados presumiblemente de Qwen3, no confirmado por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export BF16 en la raiz) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only con 4.022 millones de parametros. El ajuste realizado por `hyunlp-evateam3` es un pilotaje sobre datos medicos (`rar-medicine_static`), ejecutado con veRL y FSDP, con semilla 42 y a 150 pasos (`step-150`). La model card indica que el directorio raiz contiene un export BF16 para Transformers y que `original_checkpoint/` conserva los ficheros nativos exactos de veRL/FSDP junto con el estado del optimizador, el estado extra y el estado del dataloader.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro procedimiento posterior. El nombre del experimento sugiere un esquema de recompensa normalizada (`norm6400`) y una implementacion con veRL, pero no hay descripcion tecnica en la model card. Tampoco se detallan innovaciones de atencion ni mecanismos de decodificacion especulativa.

## Capacidades
- Generacion de texto en formato conversacional (heredada de Qwen3-4B-Instruct-2507, segun los tags `conversational` y `text-generation`).
- Ajuste especifico al dominio medico (el identificador del experimento indica datos `rar-medicine`).
- Su comportamiento en tool calling, razonamiento multi-paso y capacidades de agente no esta documentado por el autor.
- Las capacidades multilingues no estan declaradas; los metadatos indican `idiomas: no disponibles`.
- El modo de pensamiento (etiquetas think) no se menciona en la informacion proporcionada; si el modelo base lo incorpora, el mantenimiento de esa capacidad tras el ajuste no esta verificado.
- Compatibilidad con Text Generation Inference y `endpoints_compatible` segun los tags del Hub.

## Casos de uso
- Experimentacion academica sobre adaptacion al dominio medico: el checkpoint permite continuar o reproducir el entrenamiento con veRL desde el paso 150, usando los ficheros de `original_checkpoint/` para reanudar exactamente la ejecucion.
- Fine-tuning adicional con QLoRA o full fine-tuning: sus 4,02 mil millones de parametros caben en una GPU consumer de 24 GB en cuantizacion 8 bits y permite iterar sobre datos medicos sin partir de cero.
- Evaluacion de tecnicas de recompensa normalizada en RL: el nombre `norm6400` sugiere un experimento controlado con normalizacion de recompensa; el checkpoint es util como punto de comparacion frente a otros pasos o semillas.
- Generacion de borradores de texto clinico (notas, resumenes) en entornos de investigacion, siempre con revision humana, dado que no hay evaluaciones publicadas de calidad medica.
- Prototipado de asistentes de preguntas medicas mediante la API de Text Generation Inference, gracias a la compatibilidad con `endpoints_compatible`.
- Base para estudios de alucinacion en dominio sanitario: permite medir la tasa de afirmaciones incorrectas en un modelo ajustado frente a la version Instruct-2507 sin ajustar.
- Pruebas de cuantizacion propia: al estar en BF16 y safetensors, se puede convertir a GGUF o AWQ para medir la degradacion en tareas medicas, algo que el autor no ha hecho.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (4,02 mil millones de parametros a 2 bytes cada uno); con cache KV y overhead del runtime, entre 10 y 12 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 a 5 GB de pesos, 6 a 8 GB totales con contexto moderado.
- VRAM estimada en cuantizacion 4 bits (si se genera GGUF/AWQ, no proporcionada): 2,5 a 3 GB de pesos, 4 a 6 GB totales.
- GPU recomendadas: H100, A100 o L40S para entrenamiento o inferencia por lotes; RTX 4090 y RTX 3090 funcionan para inferencia en BF16.
- Cabe en GPU consumer de 24 GB (RTX 4090, 3090) y, en cuantizacion 8 o 4 bits, en tarjetas de 12 GB o 8 GB.
- Opciones de despliegue: Transformers, Text Generation Inference (tag `text-generation-inference`), Hugging Face Inference Endpoints (`endpoints_compatible`). Soporte de vLLM, llama.cpp u Ollama no documentado por el autor, aunque la arquitectura Qwen3 suele estar soportada.
- Latencia y throughput: no disponibles.
- Advertencia de almacenamiento: el repositorio pesa 57,9 GB por incluir el checkpoint nativo y el estado del optimizador; para inferencia basta descargar los safetensors de la raiz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`rar-medicine_static_qwen3-4b_step-150`) | 4.022 M | no disponible | Apache 2.0 | HF, 0 descargas | Ajuste medico en paso 150, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible en la informacion | Apache 2.0 | HF | Modelo base oficial, con documentacion y evaluaciones publicadas |
| Qwen3-4B (version previa) | 4.022 M | no disponible en la informacion | Apache 2.0 | HF | Alternativa de la misma familia |
| Alternativas medicas de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos entre este checkpoint y el modelo base; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias
- Es un checkpoint intermedio (paso 150) de un experimento piloto; no hay evidencia de convergencia ni de calidad final.
- No se han publicado evaluaciones de seguridad clinica ni de exactitud medica; no debe usarse en entornos asistenciales sin validacion externa.
- El autor no declara sesgos conocidos, riesgo de alucinacion ni evaluaciones especificas del dominio.
- La longitud de contexto efectiva tras el fine-tuning no esta documentada.
- Los idiomas soportados figuran como no disponibles; la model card no confirma que el ajuste preserve el multilingueismo de Qwen3.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Qwen y su uso esta sujeto igualmente a la licencia de Qwen; conviene revisar los terminos del modelo base.
- El peso del repositorio (57,9 GB) incluye estado de optimizador y dataloader, lo que puede exponer artefactos de entrenamiento no revisados.
- El modelo solo recibe texto; no se mencionan capacidades de vision ni de audio.
- No existe informacion sobre cuantizaciones validadas; cualquier conversion a GGUF, AWQ o GPTQ es responsabilidad del usuario.
- Los metadatos no indican pasos de seguridad (RLHF, filtros de salida) especificos tras el ajuste medico.
- Los resultados de la busqueda web asociada no aportan informacion tecnica sobre el modelo (unicamente una guia sobre errores 404).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-150
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de veRL (framework de entrenamiento): no incluido en la informacion proporcionada
- Paper, blog, demo o repositorio del autor: no disponibles en la informacion proporcionada
- Resultado de busqueda auxiliar sin relacion tecnica con el modelo: https://www.hostinger.com/my/tutorials/how-to-fix-error-404/
