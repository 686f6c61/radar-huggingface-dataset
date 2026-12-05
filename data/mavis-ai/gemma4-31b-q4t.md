# mavis-ai/Gemma4-31B-Q4T

## Resumen

mavis-ai/Gemma4-31B-Q4T es una cuantizacion derivada del modelo multimodal denso Gemma 4 31B de Google, publicada por mavis-ai. No es un fine-tune ni un modelo nuevo: es una conversion sin datos (data-free) del checkpoint oficial `google/gemma-4-31B-it` (revision `ba74f5b6`) a un formato propietario denominado Q4T, orientado a ejecucion local en Apple Silicon dentro de R.E.V.I.S., un "Cognitive OS" local para IA multiagente en Mac desarrollado por mavis-ai.

El modelo base es un transformer denso de 60 capas (50 de atencion de ventana deslizante de 1.024 tokens y 10 de atencion completa), tamano oculto 5.376, MLP intermedio 21.504, vocabulario de 262.144 tokens y contexto de 262.144 tokens. El pipeline es image-text-to-text, es decir, acepta texto, imagenes y video. La cuantizacion reduce el peso a 19,95 GB (18,6 GiB) mediante codificacion trellis de 4 bits en las proyecciones MLP y 6 bits afines en las proyecciones de atencion, manteniendo en BF16 la torre de vision y las normas.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco comun (trellis-coded, estilo EXL3) aplicada a un modelo multimodal grande; por otro, advierte de una restriccion critica de compatibilidad: los tensores MLP se almacenan en formatos propietarios (`.trellis`, `.suh`, `.svh`) que requieren kernels especificos y no funcionan en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen, video); 60 capas: 50 de atencion de ventana deslizante (ventana 1.024) + 10 de atencion completa |
| Parametros totales | 15.671.184.236 (segun safetensors); el nombre comercial indica base de 31B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP en trellis K4 (4 bits, codebook MCG estilo EXL3, receta v3-gss110, rotacion Hadamard de 128 puntos); proyecciones de atencion 6 bits afines (grupo 64); embeddings y LM head 8 bits afines (grupo 64); normas, layer scalars, torre de vision y proyeccion multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 ficheros trellis) + drafter MTP en safetensors; requiere decodificacion trellis propietaria |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso con atencion hibrida: 50 de sus 60 capas usan atencion de ventana deslizante de 1.024 tokens para limitar el coste computacional en contextos largos, mientras que 10 capas mantienen atencion completa. El tamano oculto es 5.376, el MLP intermedio 21.504 y el vocabulario 262.144 tokens. Incluye una torre de vision con proyeccion multimodal que permite entrada de imagenes y video.

Esta publicacion no aplica ningun entrenamiento: es una cuantizacion data-free del checkpoint oficial. La innovacion tecnica esta en el esquema Q4T. Las 180 matrices MLP (gate, up y down de las 60 capas) se codifican con trellis de 4 bits usando un codebook MCG estilo EXL3, una rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificacion minimiza el MSE sobre pesos rotados, sin conjunto de calibracion, sin redondeo tipo Hessian, sin matriz de importancia y sin entrenamiento consciente de cuantizacion. Las proyecciones q/k/v/o se cuantizan a 6 bits afines (grupo 64) con `mx.quantize` desde el BF16 original. Existe una regla R1 que degradaria a 8 bits afines cualquier tensor MLP cuyo error relativo MSE superase 1,5 veces la mediana de su clase; segun la model card, ningun tensor de este pack la activa. Ademas, el paquete incluye un drafter de decodificacion especulativa MTP (Draft-Q8 mas ProposalHead, 0,63 GB en total) y el runtime usa cache KV de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matematicas, heredados del modelo base Gemma 4 31B.
- Generacion de codigo, sujeta a la calidad del modelo base.
- Vision: entrada de imagenes y video mediante la torre de vision conservada en BF16.
- Decodificacion especulativa integrada mediante el drafter MTP incluido, orientada a reducir latencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante cuantizada.
- Soporte de agentes y razonamiento multi-paso: disenado para el entorno multiagente de R.E.V.I.S., aunque no se documentan capacidades especificas adicionales.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en la ficha).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack esta disenado para ejecutarse en R.E.V.I.S. v1.3.4 o superior, cuyo motor incluye los kernels trellis; adecuado para desarrolladores que quieran un modelo multimodal grande sin salir del equipo.
- Asistentes multiagente locales: el modelo se integra como motor cognitivo dentro de R.E.V.I.S., gestionando conversaciones largas gracias a los 262.144 tokens de contexto y a la cache KV de 8 bits.
- Analisis de imagenes y video en local: la torre de vision en BF16 permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre contenido visual sin enviar datos a la nube.
- Procesamiento de documentos extensos: la ventana de contexto completa combinada con atencion de ventana deslizante en 50 capas permite resumir o consultar corpus largos con coste controlado.
- Generacion de codigo asistida en escritorio: util para entornos de desarrollo que requieran privacidad total, siempre que el pipeline acepte el formato trellis.
- Prototipado de investigacion en cuantizacion: sirve como referencia para estudiar el impacto del esquema trellis K4 frente a cuantizaciones afines convencionales, comparando con las variantes Q5T y Q3T del mismo autor.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido permite medir ganancias de latencia en hardware Apple frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona que las cifras comparan cada cuantizacion (Q5T, Q4T, Q3T) frente al modelo en BF16 en terminos de supresion de degradacion, pero la tabla de resultados esta truncada en el material proporcionado y no se pueden citar numeros concretos.

## Requisitos de hardware

- VRAM/unified memory estimada: el pack pesa 19,95 GB (18,6 GiB) en disco; en ejecucion hay que sumar la cache KV en 8 bits y el drafter (0,63 GB), por lo que se recomienda un minimo de 24 GB de memoria unificada y, para contextos largos, 32 GB o mas.
- GPU recomendadas: hardware Apple Silicon (familias M-series con memoria unificada amplia). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no es compatible con GPUs NVIDIA por la ausencia de kernels trellis fuera de R.E.V.I.S.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM segun la propia model card.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP esta pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-31B-Q4T | 15,67B (segun safetensors) | 262.144 | Trellis K4 + 6 bits afines | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-31B-it (BF16) | 31B (nominal) | 262.144 | BF16 | Licencia Gemma 4 | transformers, vLLM, mlx, etc. |
| mavis-ai/Gemma4-31B-Q5T | No disponible | 262.144 | Trellis K5 + 8 bits afines | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| mavis-ai/Gemma4-31B-Q3T | No disponible | 262.144 | Trellis K3 + 6 bits afines | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores MLP en formato trellis requieren kernels propietarios; el modelo no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM, solo en R.E.V.I.S. v1.3.4 o superior.
- Ecosistema cerrado: la licencia del pack es Apache 2.0, pero la licencia del modelo base remite a la Gemma 4 License de Google; conviene revisar sus terminos para uso comercial.
- Cuantizacion agresiva: el MLP a 4 bits trellis y las proyecciones de atencion a 6 bits pueden degradar tareas sensibles (matematicas, codigo, vision fina) respecto al BF16; no se publican numeros de degradacion en la informacion disponible.
- Sin calibracion: al ser data-free, no hay garantia de que el error de cuantizacion sea optimo para dominios especificos.
- Riesgo de alucinacion: inherente al modelo base, no mitigado por la cuantizacion.
- Idiomas: no declarados; no se puede confirmar cobertura multilingue.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la ficha, y la model card indica que la verificacion del conversor no incluyo un forward pass del motor, que llego despues con R.E.V.I.S. v1.3.4.
- Integridad: el autor proporciona SHA256SUMS y manifiestos; conviene verificar los hashes antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-31B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper de referencia (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
