# anerjy/Swift-Qwen4-35B-A3B-Heretic-oQ3h-mtp-v4

## Resumen

Swift-Qwen4-35B-A3B-Heretic-oQ3h-mtp-v4 es una cuantizacion en 3 bits (formato oQh) del modelo Swift-Qwen4-35B-A3B en su variante Heretic, una edicion sin censura realizada por OS-Software sobre una arquitectura MoE de la familia Qwen4. El autor de la ficha tecnica, anerjy, reempaqueta esa variante para que quepa en un Mac de 24 GB de memoria unificada, combinando las 44 matrices modificadas por la edicion Heretic con el resto de tensores del modelo base cuantizado existente.

El modelo es multimodal de tipo imagen-texto-a-texto, soporta el formato de cuantizacion oQh de oMLX y se distribuye en la libreria mlx, disenada para el silicio de Apple. Su relevancia radica en que permite ejecutar localmente en un equipo de consumo un modelo de 35B parametros en 3 bits con una calidad medida competitiva (293 aciertos sobre 300 preguntas en GSM8K y fisica de MMLU) y un consumo de 16,5 GiB tras la carga.

Es un modelo derivado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud) con licencia Apache 2.0, y esta destinado a usuarios de ecosistema Apple que necesitan inferencia local con capacidad de vision y sin las capas de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia qwen4_moe), multimodal imagen-texto-a-texto |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nomenclatura) |
| Longitud de contexto | 32.768 tokens (configuracion medida en Mac de 24 GB) |
| Tipos de cuantizacion | 3 bits en formato oQh (oQ3h); torre de vision en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh de oMLX) |
| Tamano del repositorio | 30,4 GB |
| Libreria / runtime | mlx; requiere oMLX 0.8.6rc2 o superior |
| Modelos base | sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp (rev. e3275f50), OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (rev. 957ef262) |

## Arquitectura y entrenamiento

El modelo parte de sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp, una construccion cuantizada en 3 bits con el codificador oQh de oMLX y con soporte para MTP. Sobre esa base, anerjy ha reemplazado 44 matrices (176 tensores) por las versiones sin censura procedentes de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, recodificandolas en los mismos codigos oQh y utilizando el texto de calibracion propio de oMLX. El resto de tensores se mantiene byte a byte respecto al modelo publicado.

Ademas, la torre de vision se ha convertido de BF16 a 4 bits, lo que reduce el consumo en 0,41 GiB; las capas cuya anchura no es multiplo de 64 se dejan en su precision original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si la edicion Heretic empleo tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el formato multimodal imagen-texto-a-texto.
- Razonamiento aritmetico y de conocimiento: validado en GSM8K (148/150) y fisica de MMLU (145/150).
- Lectura de imagenes y extraccion de campos estructurados (312/312 campos en imagenes nitidas, 362/468 en pequenas y borrosas).
- Capacidad de MTP (multi-token prediction) en el modelo base, aunque el autor recomienda desactivarla por consumo de memoria.
- Edicion orientada a eliminar rechazos en dominios sensibles (variante Heretic), lo que amplia el rango de respuestas generadas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia local en Mac de 24 GB**: ejecutar un modelo de 35B con vision en un portatil o escritorio Apple, configurando `iogpu.wired_limit_mb=21504`, contexto de 32.768 tokens y una peticion a la vez para encajar el modelo en 16,5 GiB tras la carga.
- **Extraccion de datos desde imagenes**: proceso de OCR estructurado sobre documentos nitidos (312/312 campos extraidos correctamente), util para digitalizacion de formularios, facturas o recibos con salida verificada.
- **Razonamiento matematico asistido**: uso de la ventana de 32.768 tokens para resolver problemas de varios pasos en hojas de calculo o contextos largos, apoyandose en el 98,7 % de acierto en GSM8K medido.
- **Asistencia sin restricciones de rechazo**: aplicaciones donde el filtro de contenido del modelo original limita la utilidad, como investigacion de seguridad, red-teaming o generacion de contenido creativo sin restricciones declarativas.
- **Pipelines de vision por computadora en local**: sustituir un VLM en la nube en entornos con requisitos de privacidad, con coste marginal nulo tras la descarga del repositorio de 30,4 GB.
- **Prototipado de agentes multimodales en silicio Apple**: usar la arquitectura MoE con 3B parametros activos para minimizar la latencia de token en tareas interactivas, siempre desactivando MTP segun recomienda el autor.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son:

| Tarea | Resultado | Notas |
|---|---|---|
| GSM8K | 148/150 | 300 preguntas totales, 293 correctas |
| MMLU fisica | 145/150 | Incluido en las mismas 300 preguntas |
| Extraccion de campos en imagen (nitidas) | 312/312 | Torre de vision en 4 bits |
| Extraccion de campos en imagen (pequenas y borrosas) | 362/468 | 368 con torre en BF16 |
| Memoria tras carga | 16,5 GiB | Con configuracion recomendada de 24 GB |

No se han publicado otros resultados de benchmarks (MMLU completo, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada**: 16,5 GiB tras la carga con la configuracion recomendada; el autor indica que el modelo esta pensado para un Mac de 24 GB.
- **GPU recomendado**: Apple Silicon con 24 GB o mas de memoria unificada (no se especifica chip concreto).
- **Si cabe en consumer GPU**: no en GPUs NVIDIA de consumo; el formato oQh requiere oMLX y la libreria mlx, especifica de Apple Silicon.
- **Configuracion de sistema recomendada**: `sudo sysctl iogpu.wired_limit_mb=21504` antes de cargar el modelo; Trust Remote Code activado, SSD N-gram Offload activado y MTP desactivado en oMLX.
- **Contexto y concurrencia**: 32.768 tokens y una sola peticion simultanea en un Mac de 24 GB.
- **Opciones de despliegue**: oMLX 0.8.6rc2 o superior exclusivamente; mlx-lm y mlx-vlm no pueden cargar el formato oQh.
- **Latencia y throughput**: no disponible en la informacion proporcionada.
- **Advertencia**: la memoria se midio en un Mac mayor limitado a los valores de uno de 24 GB, no en un Mac de 24 GB real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-oQ3h-mtp-v4 | 35B MoE, 3B activos | 32.768 tokens | 3 bits oQh | Apache 2.0 | GSM8K 148/150; MMLU fisica 145/150 |
| sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp | 35B MoE, 3B activos | no disponible | 3 bits oQh | Apache 2.0 | no disponible |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE, 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

Las comparativas con otros modelos de la familia Qwen4 o VLM de tamano equivalente no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia**: Apache 2.0, con derivacion de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud); el modelo base es un derivado sujeto a las mismas clausulas.
- **Dependencia de oMLX**: solo cargable con oMLX 0.8.6rc2 o superior; incompatible con mlx-lm y mlx-vlm. No es portable a otros runtimes como llama.cpp, vLLM o TGI.
- **Memoria**: con una carga de 16,5 GiB en un Mac de 24 GB, el margen es estrecho; activar MTP hace que el sistema rechace textos largos por falta de memoria.
- **Precision de vision**: la torre en 4 bits reduce la extraccion de campos en imagenes pequenas o borrosas (362/468 frente a 368/468 en BF16).
- **Contexto**: la configuracion probada limita a 32.768 tokens y una sola peticion concurrente; no se ha verificado un contexto mayor en hardware de 24 GB.
- **Edicion Heretic**: la eliminacion de rechazos implica un mayor riesgo de generar contenido potencialmente dañino; requiere evaluacion de seguridad propia antes de produccion.
- **Idiomas**: no disponible; no se puede garantizar cobertura multilingue.
- **Historial de adopcion**: el modelo es una carga reciente con 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de los benchmarks reportados por el autor.
- **Riesgo de alucinacion**: no se han publicado mediciones especificas de alucinacion, por lo que debe considerarse no evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-oQ3h-mtp-v4
- Modelo base cuantizado: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Edicion Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Repositorio oMLX: https://github.com/jundot/omlx
