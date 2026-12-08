# bambocher/Qwen3.5-2B-oQ5-mtp

## Resumen

Qwen3.5-2B-oQ5-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. El checkpoint original pertenece a la familia Qwen3.5 desarrollada por Alibaba Qwen, aunque esta ficha se centra en la version cuantizada distribuida. El modelo incorpora un cabezal MTP (multi-token prediction) y un modulo de vision, lo que lo situa como un modelo multimodal pequeno con capacidad de decodificacion especulativa interna.

La pieza diferencial es el proceso de cuantizacion: se ha aplicado oQ (oMLX v0.7.3), un esquema de precision mixta que asigna distintos anchos de bit por tensor segun su sensibilidad. El resultado es un checkpoint de 2.274 millones de parametros logicos almacenado en 1.916 GiB, con un promedio efectivo de 7.236 bits por peso. Esto permite ejecutar un modelo multimodal de algo mas de 2B en hardware Apple Silicon con un consumo de memoria moderado.

Es relevante para desarrolladores que trabajan en el ecosistema MLX y necesitan desplegar modelos multimodales pequenos en local con un equilibrio razonable entre calidad y huella de memoria. La presencia del cabezal MTP anade interes tecnico para experimentos de decodificacion especulativa, aunque la informacion publicada sobre el modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabezal MTP y modulo de vision |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de la cuantizacion segun la model card:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 5-bit, grupo 64 | 1.688B | 74,227% | 1,081 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 0,182B | 7,990% | 0,137 GiB | 6,50 |
| Affine 8-bit, grupo 64 | 0,064B | 2,816% | 0,063 GiB | 8,50 |
| BF16 | 0,340B | 14,967% | 0,634 GiB | 16,00 |
| Total | 2,274B | 100% | 1,916 GiB | 7,236 |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 1,882B | 1,341 GB / 1,249 GiB |
| Vision | 0,331B | 0,663 GB / 0,617 GiB |
| Cabezal MTP | 0,061B | 0,053 GB / 0,049 GiB |
| Total | 2,274B | 2,057 GB / 1,916 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3.5, del que no se detallan en la informacion disponible el numero de capas, dimension oculta ni mecanismos de atencion concretos. El checkpoint incorpora tres bloques diferenciados: un modelo de lenguaje de 1,882B de parametros, un modulo de vision de 0,331B y un cabezal MTP de 0,061B. Este ultimo esta disenado para predecir varios tokens por paso, lo que habilita tecnicas de decodificacion especulativa dentro del propio modelo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de atencion (linear attention, SSM, hibridos) mas alla de lo implicito en la familia Qwen3.5. La contribucion tecnica documentada de este checkpoint es exclusivamente la cuantizacion mixta con oQ, que combina capas en 5, 6 y 8 bits con tensores en BF16 para preservar la calidad en las partes mas sensibles del modelo.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de vision: el checkpoint incluye un modulo visual de 0,331B de parametros, lo que sugiere capacidad de comprension de imagenes.
- Prediccion multi-token mediante el cabezal MTP, util para decodificacion especulativa y aceleracion de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 1,916 GiB, por lo que puede cargarse en un Mac con 8 GB de memoria unificada o superior, dejando margen para el contexto y el runtime.
- Prototipado de asistentes multimodales: la combinacion de modulo de vision y modelo de lenguaje permite construir demos de descripcion de imagenes o respuesta a preguntas visuales en local sin depender de APIs externas.
- Experimentacion con decodificacion especulativa: el cabezal MTP de 0,061B permite investigar tecnicas de prediccion multi-token y medir su impacto en latencia frente a decodificacion autoregresiva clasica.
- Evaluacion de cuantizacion mixta: util para investigadores que quieran comparar la calidad de oQ frente a cuantizaciones uniformes de 4 u 8 bits sobre el mismo modelo base.
- Educacion y docencia: el tamano reducido y el formato MLX facilitan ejecutar el modelo en portatiles para clases o talleres sobre modelos de lenguaje.
- Pruebas de integracion en pipelines MLX: sirve como banco de pruebas para validar herramientas del ecosistema MLX (mlx-lm, mlx-vlm) antes de escalar a modelos mayores.
- Desarrollo de aplicaciones offline: al no requerir conexion, encaja en escenarios de privacidad donde los datos no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,916 GiB solo para los pesos; con contexto y overhead del runtime, se recomienda un minimo de 4 GB y idealmente 8 GB.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4). No es directamente compatible con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M con al menos 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm y mlx-vlm son las librerias naturales para este checkpoint. Para CUDA seria necesario reconvertir los pesos a otro formato (por ejemplo GGUF o safetensors estandar), lo que no se documenta en la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ5-mtp (este) | 2,274B | no disponible | safetensors MLX, cuantizacion mixta | no disponible | Incluye vision y cabezal MTP |
| Qwen3.5-2B (base) | ~2B | no disponible | safetensors | no disponible | Modelo original sin cuantizar |
| Cuantizaciones uniformes 4/8 bits de la familia Qwen | ~2B | no disponible | GGUF, MLX | segun modelo base | Sin MTP ni modulo de vision en la mayoria de variantes |

La comparativa con alternativas concretas no puede completarse con rigor porque la informacion disponible no incluye datos de rendimiento ni especificaciones del modelo base mas alla del recuento de parametros.

## Limitaciones y advertencias

- Licencia no especificada: antes de usar el modelo en produccion o con fines comerciales es imprescindible verificar la licencia del modelo base Qwen3.5-2B y la del propio checkpoint.
- Idiomas no documentados: se desconoce que lenguas cubre el modelo base; conviene validar el comportamiento en castellano antes de desplegarlo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en tareas de conocimiento factual y razonamiento largo.
- Cuantizacion con perdida: aunque la precision mixta preserva los tensores sensibles en BF16, el 74% de los pesos esta en 5 bits, lo que puede degradar tareas de precision (matematicas, codigo) frente al modelo original.
- Compatibilidad limitada: el formato MLX restringe su uso a Apple Silicon; no es portable directamente a CUDA sin conversion.
- Escasa documentacion: la model card no detalla contexto, idiomas, datos de entrenamiento ni evaluaciones, lo que dificulta estimar su calidad real.
- Baja adopcion: 38 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion por terceros.
- Fecha de actualizacion: la model card indica una recuantizacion con oMLX v0.7.3 el 2026-11-12; versiones anteriores descargadas pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ5-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
