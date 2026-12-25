# florian862-art/Hy4.1-flash-STQ-Basalt

## Resumen

Hy4.1-flash-STQ-Basalt es un empaquetado experimental de cuantizacion del modelo multimodal `tencent/Hy4.1-flash`, publicado por el usuario comunitario `florian862-art` en formato Basalt v2 (archivos unicos `.basalt`). No es un modelo nuevo, sino un derivado cuantizado con la tecnica STQ (Single-file Tensor Quantization) a 4.000 y 3.500 bits por peso (bpw), que agrupa pesos, tokenizador, codificador de vision, borrador especulativo y una tabla Engram de 59,01 GiB en un solo contenedor autocontenido.

El modelo base es un MoE multimodal de Tencent orientado a tareas image-text-to-text, con soporte multilingue (ingles, chino, aleman y otros idiomas). La propuesta de este repositorio es reducir el coste de almacenamiento e inferencia frente al modelo original, admitiendo que la tabla Engram se transmita desde SSD NVMe mediante `--ple-io direct`, de modo que solo la porcion activa permanezca en RAM y VRAM.

La relevancia practica es limitada por ahora: el autor advierte explicitamente de que estos packs son un pre-release experimental que todavia no se puede ejecutar con binarios oficiales de Basalt, ya que el soporte del motor sigue pendiente de fusion (PR #2593 y PR #4492), y no se han publicado benchmarks ni mediciones de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ en Basalt v2 a 4.000 bpw y 3.500 bpw |
| Idiomas soportados | Ingles (en), chino (zh), aleman (de), multilingue |
| Licencia | Tencent Hy License, Version 1.0 (con terminos comerciales adicionales para MaaS en la seccion 10) |
| Formato de pesos | Basalt v2 (`.basalt`, contenedor unico por archivo) |

Datos adicionales de los artefactos publicados:

| Archivo | bpw nominal | RAM + VRAM activa (sin Engram en SSD) | Tamano total | Bytes exactos |
|---|---:|---:|---:|---:|
| `Hy4.1-Flash-STQ-4.000bpw-exp.basalt` | 4,000 | ~79,6 GiB | 139,57 GiB | 149.861.608.347 |
| `Hy4.1-Flash-STQ-3.500bpw-exp.basalt` | 3,500 | ~70,9 GiB | 130,92 GiB | 140.575.419.410 |

| Dato del repositorio | Valor |
|---|---|
| Tamano del repo | 290,4 GB |
| Modelo base | `tencent/Hy4.1-flash`, revision `e08355106a4203e212bc512c809912a28d2509ff` |
| Relacion con el base | cuantizado |
| Libreria | `basalt` |
| Pipeline | `image-text-to-text` |
| Fecha de creacion | 25 de diciembre de 2026 |
| Ultima actualizacion | 25 de diciembre de 2026 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: solo indica, a traves de tags, que se trata de un modelo MoE multimodal con entrada de imagen y texto. Segun la model card, cada archivo `.basalt` empaqueta los pesos del modelo, el tokenizador, el codificador de vision, un borrador especulativo y la tabla Engram de 59,01 GiB. La presencia de un borrador especulativo implica soporte previsto de decodificacion especulativa en el motor Basalt, aunque el propio autor indica que dicho soporte aun no esta disponible en los binarios oficiales.

No se ofrecen datos sobre volumen de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas del modelo original. Respecto a la cuantizacion, el autor aplica STQ (formato de contenedor `PAIR1` de `beamivalice/sushi`) con dos niveles de bpw; el mecanismo de streaming de la tabla Engram desde NVMe (`--ple-io direct`) es la innovacion operativa principal del empaquetado, no del modelo. El autor tambien aclara que estos archivos podran ser actualizados o reemplazados antes de un lanzamiento estable.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (pipeline `image-text-to-text`).
- Soporte multilingue declarado para ingles, chino, aleman y otros idiomas.
- Razonamiento sobre imagenes combinadas con instrucciones textuales, presumiblemente en linea con su naturaleza multimodal, aunque la model card no detalla capacidades concretas.
- Soporte de decodificacion especulativa previsto en el contenedor (borrador especulativo incluido), pendiente de soporte en el motor.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni audio.
- No disponible: detalles de capacidades de codigo, matematicas o tareas especificas.

## Casos de uso

- Gestion documental con imagenes: el modelo puede procesar capturas, escaneos o fotografias junto a texto para extraer y resumir informacion, siempre que el motor Basalt finalice el soporte y la calidad se valide tras el despliegue real.
- Atencion al cliente multilingue con soporte visual: su combinacion de ingles, chino, aleman y otros idiomas permite atender consultas que incluyan imagenes de producto, facturas o capturas de error.
- Analisis de imagenes tecnicas: revision de diagramas, planos o etiquetas en entornos industriales, integrandolo como servicio local sobre hardware con suficiente VRAM.
- Investigacion sobre cuantizacion de MoE: el repositorio sirve como material de estudio para evaluar STQ a 4.000 y 3.500 bpw y el streaming de tablas Engram desde NVMe en placas de memoria reducida.
- Prototipado de asistentes multimodales en local: con una instalacion de Basalt actualizada, sirve como alternativa de bajo coste de almacenamiento frente al checkpoint original.
- Evaluacion de decodificacion especulativa: una vez disponibles los PR #2593 y #4492, permite medir el impacto del borrador especulativo incluido en el rendimiento por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que las mediciones de calidad, pruebas y velocidad se omiten en esta fase experimental y se anadiran cuando el soporte del motor upstream este disponible y sea posible una verificacion independiente.

## Requisitos de hardware

- VRAM/RAM activa estimada segun la model card: ~79,6 GiB (RAM + VRAM) para el archivo de 4.000 bpw y ~70,9 GiB para el de 3.500 bpw, excluyendo la tabla Engram de 59,01 GiB que se transmite desde SSD NVMe.
- Almacenamiento: 139,57 GiB o 130,92 GiB por archivo `.basalt`, mas el conjunto completo del repo de 290,4 GB. Se recomienda SSD NVMe por el acceso directo a la tabla Engram.
- GPU: no disponible; no se especifican modelos concretos. Con los requisitos de memoria declarados, el modelo no cabe en GPUs de consumo tipo RTX 4090 de 24 GiB ni en configuraciones habituales de 48 GB, salvo que el motor descargue mas partes a RAM o SSD, algo no documentado.
- Opciones de despliegue: motor Basalt (`jesdga95/basalt`, formato Basalt v2) con la opcion `--ple-io direct`; vLLM, llama.cpp, Ollama o TGI no aparecen soportados para este formato.
- Latencia y throughput: no disponibles.
- Estado actual: no ejecutable con binarios oficiales de Basalt; soporte pendiente en PR #2593 y PR #4492.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Licencia | Estado de disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-STQ-Basalt (4.000 bpw) | Derivado cuantizado STQ de `tencent/Hy4.1-flash` | `.basalt` v2 | 139,57 GiB | Tencent Hy License v1.0 | Experimental, no ejecutable aun |
| Hy4.1-flash-STQ-Basalt (3.500 bpw) | Derivado cuantizado STQ de `tencent/Hy4.1-flash` | `.basalt` v2 | 130,92 GiB | Tencent Hy License v1.0 | Experimental, no ejecutable aun |
| `tencent/Hy4.1-flash` | Modelo base original | No disponible | No disponible | Tencent Hy License v1.0 | Publicado en Hugging Face |
| `florian862-art/Hy4-flash-STQ-Basalt` | Empaquetado STQ de generacion anterior | `.basalt` v2 | No disponible | No disponible | Listado en el mismo perfil del autor |

No hay datos de parametros, contexto ni rendimiento para una comparativa cuantitativa; la unica diferencia verificable es el empaquetado y el nivel de cuantizacion.

## Limitaciones y advertencias

- Estado experimental: los archivos no se pueden ejecutar con binarios oficiales de Basalt hasta que se fusionen los PR #2593 y #4492.
- Sin benchmarks ni mediciones de calidad o velocidad publicadas; no hay evidencia de la perdida de precision introducida por STQ a 4.000 o 3.500 bpw.
- Los archivos pueden ser reemplazados o actualizados antes de una version estable.
- Licencia Tencent Hy v1.0: la seccion 10 incorpora terminos comerciales adicionales para negocios de Model-as-a-Service, lo que condiciona el uso comercial a gran escala.
- El repositorio es un repack comunitario no oficial, no afiliado ni avalado por Tencent, Basalt ni beamivalice / Sushi.
- Dependencia de SSD NVMe para el streaming de la tabla Engram de 59,01 GiB; el rendimiento dependera del almacenamiento.
- Idiomas documentados limitados a en, zh, de y "multilingual"; no hay evaluacion de calidad por idioma.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto concretas; al ser un derivado del modelo base, hereda las de este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt/blob/main/LICENSE
- Aviso de modificacion: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt/blob/main/NOTICE
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte #2593: https://github.com/jesdga95/basalt/pull/2593
- PR de soporte #4492: https://github.com/jesdga95/basalt/pull/4492
- Fork Strata: https://github.com/Niko1221/Strata
- Especificacion STQ PAIR1: https://github.com/beamivalice/sushi
- Repositorios relacionados del autor: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt, https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt, https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt, https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Apoyo al autor: https://ko-fi.com/florian862art
