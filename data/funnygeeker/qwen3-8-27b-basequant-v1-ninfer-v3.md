# funnygeeker/Qwen3.8-27B-BaseQuant-V1-Ninfer-V3

## Resumen

Qwen3.8-27B-BaseQuant-V1-Ninfer-V3 es un artefacto de inferencia derivado de Qwen/Qwen3.8-27B, el modelo multimodal de 27.000 millones de parametros de la familia Qwen. El autor de la conversion, funnygeeker, ha trasladado el build cuantizado "Medium" publicado por basecompute (Qwen3.8-27B-BaseQuant-V1) al formato de contenedor propietario Ninfer v3 (`.ninfer`), sin recuantizar los pesos: se conserva la cuantizacion del repositorio de origen.

El artefacto pesa 15,56 GiB (16.703.057.664 bytes) y esta pensado exclusivamente para el runtime Ninfer, no para Transformers, llama.cpp ni vLLM. Hereda del modelo base la plantilla de chat de Qwen3.8, los controles de razonamiento (etiquetas think), el codificador visual y la cabeza MTP (multi-token prediction). Es, por tanto, una distribucion de conveniencia para usuarios de Ninfer que quieren un build Q4-tier de Qwen3.8-27B con vision y modo de razonamiento.

Su relevancia es acotada: no es un modelo nuevo ni un checkpoint estandar, sino un empaquetado alternativo. Resulta util unicamente si el pipeline ya esta montado sobre Ninfer; en cualquier otro stack (vLLM, TGI, llama.cpp, Ollama) es inutilizable. La licencia Apache-2.0 se mantiene desde el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Build "Medium" del upstream BaseQuant V1, equiparable en tamano a `UD-Q4_K_M`; pesos no recuantizados en esta conversion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Ninfer v3 (`.ninfer`); no es safetensors, ni GGUF, ni checkpoint Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text con codificador visual, plantilla de chat propia y cabeza MTP para prediccion multi-token. La model card del artefacto no detalla la composicion interna (atencion, capas, dimension oculta) ni el proceso de entrenamiento del modelo original: no se indica numero de tokens, mezcla del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion mas alla de la mencion a la cabeza MTP.

El proceso que si esta documentado es la cadena de cuantizacion. basecompute publico cinco builds (XS, Small, Medium, Large, XL) en GGUF y en formato baseRT, con evaluacion de divergencia KL frente a BF16 y frente a los cuantos dinamicos de unsloth. funnygeeker tomo el build Medium y lo reempaqueto en el contenedor Ninfer v3, preservando la plantilla de chat, los controles de razonamiento, el codificador visual y la cabeza MTP. No se realizo ninguna medicion nueva en este repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat de Qwen3.8.
- Razonamiento con modo thinking controlable (etiquetas think), heredado del modelo base.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el codificador visual conservado.
- Prediccion multi-token a traves de la cabeza MTP.
- Capacidades multilingues: no documentadas en esta ficha; dependen del modelo base.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el autor observa que el build Q5 tiende a omitir la autoverificacion, lo que sugiere que el modelo base si puede ejecutar rondas de comprobacion cuando se le induce.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local sobre runtime Ninfer: el caso de uso natural del artefacto es servir Qwen3.8-27B en una maquina propia con el runtime Ninfer, aprovechando el contenedor de 15,56 GiB para encajar en GPUs de gama alta de consumo.
- Asistente multimodal de escritorio: al conservar el codificador visual, permite consultas sobre imagenes (capturas, diagramas, documentos escaneados) combinadas con texto, sin salir de un entorno local.
- Razonamiento asistido con modo thinking: tareas de analisis o resolucion de problemas donde interesa que el modelo emita su cadena de razonamiento antes de la respuesta final, activable mediante los controles heredados.
- Prototipado de pipelines de vision-lenguaje: util para validar una aplicacion image-text-to-text antes de invertir en infraestructura con modelos mayores, dado el reducido peso del contenedor.
- Evaluacion comparativa de cuantizaciones: el autor aporta observaciones sobre Q4, Q5 y Q6 dentro del ecosistema Ninfer, lo que permite usar este build como referencia Q4 en pruebas internas de calidad frente a otros niveles.
- Sustitucion de un build GGUF en entornos ya migrados a Ninfer: si el equipo ya usa Ninfer, este artefacto evita mantener una segunda cadena de herramientas solo para Qwen3.8-27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la divergencia KL reportada por el repositorio upstream: el build Medium de BaseQuant V1 presenta un KL entre un 15 % y un 24 % inferior al de `UD-Q4_K_M` de unsloth frente a BF16. Esta cifra pertenece al upstream y no ha sido revalidada en esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 16-18 GB solo para pesos, mas overhead de contexto y del codificador visual; un presupuesto realista de 20-24 GB es prudente.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas; en 16 GB es probable que no quepa con contexto util.
- Opciones de despliegue: exclusivamente el runtime Ninfer. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-BaseQuant-V1-Ninfer-V3 (este) | 27B | no disponible | Ninfer v3, 15,56 GiB | Apache-2.0 | Solo runtime Ninfer |
| Qwen3.8-27B-UD-Q5_K_S-Ninfer-V3 | 27B | no disponible | Ninfer v3, 17,68 GiB | Apache-2.0 | Mejor detalle, tiende a omitir autoverificacion |
| Qwen3.8-27B-UD-Q6_K-Ninfer-V3 | 27B | no disponible | Ninfer v3, 20,77 GiB | Apache-2.0 | Mas limpio en detalle, algo mas lento y con logicos inferiores al Q4 segun el autor |
| neroued/Qwen3.8-27B-NInfer | 27B | no disponible | Ninfer, 19,04 GiB | Apache-2.0 | Proyecciones Q4/Q5 |

Comparativa con modelos de otros formatos: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatible con el ecosistema estandar: no se puede cargar en transformers, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime Ninfer.
- No es un modelo nuevo: no aporta mejoras sobre Qwen3.8-27B ni sobre el build Medium de BaseQuant V1; solo cambia el contenedor.
- Sin benchmarks propios: cualquier cifra de calidad debe tomarse del repositorio upstream y con cautela.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documenta mitigacion especifica en esta ficha.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: no se especifica la cobertura; no asumir un rendimiento uniforme fuera del ingles y el chino sin validacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del build upstream.
- Advertencia practica del autor: para uso diario recomienda Q4-tier; Q5 mejora el detalle pero reduce la autoverificacion, y Q6 puede empeorar resultados logicos frente a Q4. Si el hardware lo permite, sugiere Qwen3.8 Flash Next por encima de Qwen3.8-27B.
- Adopcion muy baja (14 descargas, 0 likes) y creado en noviembre de 2026: sin validacion comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/funnygeeker/Qwen3.8-27B-BaseQuant-V1-Ninfer-V3
- Modelo base cuantizado (upstream): https://huggingface.co/basecompute/Qwen3.8-27B-BaseQuant-V1
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build alternativo Ninfer: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Build Q5 Ninfer del mismo autor: https://huggingface.co/funnygeeker/Qwen3.8-27B-UD-Q5_K_S-Ninfer-V3
- Build Q6 Ninfer del mismo autor: https://huggingface.co/funnygeeker/Qwen3.8-27B-UD-Q6_K-Ninfer-V3
