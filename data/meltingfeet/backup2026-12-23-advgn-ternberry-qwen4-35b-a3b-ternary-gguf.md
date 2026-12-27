# meltingfeet/Backup2026-12-23-advgn-Ternberry-Qwen4-35B-A3B-Ternary-GGUF

## Resumen

Backup2026-12-23-advgn-Ternberry-Qwen4-35B-A3B-Ternary-GGUF es una cuantizacion en formato GGUF de tipo ternario derivada del modelo DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF, publicada por el usuario meltingfeet el 23 de diciembre de 2026. Por el nombre del repositorio se infiere que el modelo de origen es una variante de Qwen4 con arquitectura Mixture of Experts (MoE) de 35B de parametros totales y 3B activos (nomenclatura A3B), aunque los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, cifra que no coincide con la denominacion del identificador y que no viene explicada en la informacion disponible.

El interes de la ficha radica en su enfoque: pesos ternarios (PTQ1_S en el modelo base) combinados con cuantizacion GGUF mediante tablas de importancia (imatrix), orientados a inferencia en CPU con el motor aidevgen-engine. Es un caso representativo de la tendencia a reducir la huella de modelos MoE grandes para ejecucion local sin GPU. El repositorio no registra descargas ni likes en el momento de la consulta y el acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida del identificador; detalles internos no disponibles |
| Parametros totales | 35B segun el identificador (A3B); metadatos del Hub: 56.376.690.560 parametros de pesos completos (discrepancia no explicada) |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (PTQ1_S, modelo base) cuantizada a GGUF con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El identificador "Qwen4-35B-A3B" indica un transformer Mixture of Experts de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. El modelo base es DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF, una cuantizacion post-entrenamiento ternaria (PTQ1_S) que degrada los pesos a valores {-1, 0, +1} o equivalentes. Esta ficha aplica sobre esa base una segunda cuantizacion a GGUF, tecnicamente consolidacion y empaquetado en formato GGUF usando tablas de importancia (imatrix), que pondera la cuantizacion segun la relevancia de cada peso para la perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se indica que innovaciones de eficiencia (atencion lineal, decodificacion especulativa, atencion dispersa) implemente el modelo. La existencia de un "Backup2026-12-23" en el nombre sugiere una copia de respaldo de una iteracion previa del trabajo, no una version estable.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias en ingles.
- Soporte inferencia en CPU mediante GGUF y el motor aidevgen-engine mencionado en las etiquetas.
- Capacidad MoE de activacion dispersa: 3B parametros activos sobre 35B totales.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, vision, audio ni modo "thinking". No se menciona etiquetas think en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Prototipado local en CPU: aprovecha la cuantizacion ternaria y GGUF para ejecutar un MoE de 35B en equipos sin GPU dedicada, con unos 17,3 GB de pesos en repositorio.
- Validacion de pipelines MoE cuantizados: sirve a investigadores para medir la degradacion de calidad tras una doble cuantizacion ternaria -> GGUF con imatrix.
- Servidores de desarrollo sin GPU: complemento para maquinas de escritorio con RAM suficiente para 17 GB de pesos.
- Generacion de texto en ingles en entornos con presupuesto de memoria estricto, seleccionando el fichero GGUF con cuantizacion mas agresiva.
- Banco de pruebas de cuantizacion comparativa: permite contraponer resultados frente al modelo base PTQ1_S sin empaquetado GGUF.
- Experimentacion con motores alternativos: punto de partida para probar aidevgen-engine u otros runners GGUF sobre un modelo disperso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible con precision. El tamano del repositorio es de 17,3 GB; como el repositorio puede alojar multiples ficheros GGUF, el pico de uso de memoria es al menos del orden de un fichero completo, no sumando todos.
- Inferencia en CPU: es un caso de uso declarado (etiqueta cpu-inference). Se recomienda RAM >= 24 GB para operar con margen sobre un fichero de ~17 GB.
- GPU: no disponible informacion especifica sobre GPUs recomendadas.
- Cabe en GPU consumer: si el fichero seleccionado es <= 17 GB, encaja en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) siempre que haya margen para contexto y KV-cache; no en GPUs de 8-12 GB con el fichero mayor.
- Motores de despliegue: GGUF es compatible en principio con llama.cpp y Ollama; vLLM y TGI tipicamente no cubren cuantizacion ternaria en GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con inferencia tipo endpoint, pero no se detallan motores concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF (este) | 35B / 3B activos (ID) | No disponible | GGUF ternario | aidevgen-community-license-1.0 | Gated |
| DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF (base) | No detallado aqui | No disponible | GGUF PTQ1_S | No disponible | No disponible |
| Alternativas MoE ~35B (Qwen3-30B-A3B, Mixtral 8x7B) | No disponibles en la informacion | No disponible | GGUF, safetensors | Segun modelo (Apache 2.0 en varios Qwen) | Publicos |

No se dispone de datos de rendimiento comparativo; los modelos listados solo se citan como referencia de categoria.

## Limitaciones y advertencias

- Cuantizacion ternaria doble (PTQ1_S -> GGUF): es esperable una perdida apreciable de calidad frente al modelo original; la magnitud no esta medida ni documentada.
- Discrepancia en el numero de parametros: el identificador indica 35B, los metadatos del Hub 56,4B. No hay explicacion disponible.
- Solo ingles: no apto para produccion multilingue en castellano.
- Riesgo de alucinacion: no cuantificado; los modelos MoE cuantizados pueden amplificar errores en tareas de precision.
- Licencia "aidevgen-community-license-1.0": restringida a "other", sin texto disponible en la informacion; revisar terminos antes de uso comercial.
- Acceso gated: no se descarga sin aceptar condiciones en Hugging Face.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad.
- Sin documentacion de contexto, atencion ni herramienta (tool calling): no asumir capacidades de agente.
- No se garantiza que todos los ficheros GGUF del repositorio tengan la misma cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-23-advgn-Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
