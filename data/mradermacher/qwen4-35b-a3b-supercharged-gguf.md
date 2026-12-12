# mradermacher/Qwen4-35B-A3B-Supercharged-GGUF

## Resumen

Qwen4-35B-A3B-Supercharged-GGUF es la versión cuantizada en formato GGUF del modelo bsanch52/Qwen4-35B-A3B-Supercharged, un ajuste fino de la familia Qwen4 con arquitectura MoE (mixture of experts). El trabajo de cuantización lo firma mradermacher, un conocido publicador de quants estáticos e imatrix en Hugging Face, que en este caso ofrece trece variantes de cuantización GGUF más dos ficheros mmproj para el componente multimodal.

El modelo se presenta con etiquetas que apuntan a razonamiento (reasoning), anti-sycophancy y de-suppression, lo que sugiere un ajuste orientado a reducir la adulación al usuario y a evitar supresiones excesivas en las respuestas. El nombre "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque el recuento real de safetensors del repo asciende a 56.376.690.560 parámetros, una discrepancia que conviene tener en cuenta.

La relevancia práctica de este repo es que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones de 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), usando llama.cpp u Ollama. La licencia Apache 2.0 facilita el uso comercial, aunque la información disponible sobre el modelo base es limitada y no se han publicado benchmarks en la documentación consultada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, según etiqueta qwen4_moe; detalles internos no disponibles |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | aproximadamente 3B por token, según la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés y chino (etiquetas language: en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors y bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), tal como indican las etiquetas qwen4 y qwen4_moe. La nomenclatura 35B-A3B sugiere 35 mil millones de parámetros totales con unos 3 mil millones activos por token, patrón habitual en los modelos MoE de la familia Qwen. No obstante, el recuento real de safetensors del repositorio cuantizado es de 56.376.690.560 parámetros, por lo que existe una discrepancia entre el nombre y el dato medido que el autor no aclara en la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas anti-sycophancy y de-suppression indican que el ajuste fino del modelo base buscó modificar el comportamiento conversacional, probablemente reduciendo la tendencia a complacer al usuario y a autocensurar respuestas. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización la realiza mradermacher con su pipeline estático (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational.
- Razonamiento explícito, según la etiqueta reasoning; se desconoce si emplea etiquetas think.
- Comportamiento anti-sycophancy: el ajuste busca reducir la adulación y la complacencia en las respuestas.
- De-suppression: orientado a disminuir la supresión excesiva de contenido en las respuestas.
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imágenes en el modelo base, aunque no se detalla el alcance.
- Soporte multilingüe limitado a inglés y chino según las etiquetas del modelo.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local: las cuantizaciones Q4_K_M (36,7 GB) permiten desplegar el modelo en una estación de trabajo con 48 GB de VRAM y mantener conversaciones multi-turno sin depender de la nube.
- Evaluación de razonamiento en investigación: la etiqueta reasoning y el ajuste anti-sycophancy lo hacen útil para estudiar cómo varía la calidad del razonamiento cuando se reduce la complacencia al usuario.
- Procesamiento de documentos en inglés y chino: el soporte bilingüe permite tareas de resumen y extracción sobre corpus en ambos idiomas, siempre que la ventana de contexto del modelo base lo permita.
- Análisis de imágenes con el componente mmproj: cargando el fichero mmproj junto al GGUF en llama.cpp se pueden realizar consultas sobre imágenes, útil para prototipos de visión por computador.
- Despliegue en hardware de consumo con Q2_K o Q3_K_S: con 25,7 GB y 27,9 GB respectivamente, el modelo puede ejecutarse en GPU de 24-32 GB aceptando cierta pérdida de calidad.
- Investigación sobre alineación y censura: las etiquetas de-suppression y anti-sycophancy lo convierten en un candidato para estudiar diferencias de comportamiento frente a modelos alineados de forma convencional.
- Servicio de inferencia con llama.cpp u Ollama: el formato GGUF y las variantes Q4_K_S y Q4_K_M (marcadas como "fast, recommended" por el autor) facilitan el despliegue en servidores sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB.
- Componente multimodal adicional: mmproj-Q8_0 0,7 GB; mmproj-f16 1,0 GB.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A100 40 GB o dos RTX 4090 para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) solo admite las variantes más pequeñas con offloading parcial a RAM.
- Cabe en GPU de consumo: Q2_K y Q3_K_S en tarjetas de 32 GB (RTX 5090 o similar); en 24 GB requiere descarga parcial de capas a memoria del sistema.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors requiere transformers con soporte para la arquitectura Qwen4 MoE.
- Latencia y throughput: no disponibles; al ser un MoE con unos 3B parámetros activos, la velocidad por token debería ser superior a la de un modelo denso de tamaño equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Ajuste anti-sycophancy y de-suppression; 13 quants |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B totales, ~3B activos | no disponible | no disponible | GGUF | Variante abliterated de Qwen3; filosofía de ajuste similar |
| Qwen3.8-9B-Distill-uncensored-heretic (quant de mradermacher) | ~9B | no disponible | no disponible | GGUF | Modelo denso más pequeño, también orientado a reducir censura |

La comparativa se limita a alternativas del mismo publicador porque la información disponible no incluye otros modelos comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B-A3B) y el recuento real de safetensors (56,4B): conviene verificar los requisitos de memoria antes de desplegar.
- No hay benchmarks publicados, por lo que no se puede validar la calidad del ajuste anti-sycophancy ni del razonamiento.
- El ajuste de-suppression puede aumentar la probabilidad de generar contenido que modelos alineados de forma convencional rechazarían; requiere revisión antes de uso en producción orientado al público.
- Riesgo de alucinación no cuantificado; al no haber evaluación publicada, no se conoce su tasa en tareas factuales.
- Idiomas limitados a inglés y chino según las etiquetas; el rendimiento en castellano no está documentado.
- Longitud de contexto desconocida; no se debe asumir una ventana grande sin verificarla en el modelo base.
- La licencia Apache 2.0 del cuantizado se hereda del modelo base; conviene confirmar que el ajuste de bsanch52 mantiene esa licencia.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; el propio autor marca Q3_K_M como "lower quality".
- El repositorio ocupa 413 GB, lo que exige planificar el almacenamiento si se descargan varias variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-GGUF
- Modelo base: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Quants imatrix/weighted: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Supercharged-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Supercharged-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por tipo de quant: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Empresa del autor: https://www.nethype.de/
