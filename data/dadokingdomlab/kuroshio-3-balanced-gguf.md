# DadoKingdomLab/Kuroshio-3-Balanced-GGUF

## Resumen
Kuroshio-3-Balanced-GGUF es una distribucion cuantizada en formato GGUF del ajuste fino Kuroshio-3-Balanced, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B. Lo publica la organizacion DadoKingdomLab, con una orientacion muy concreta: reducir los rechazos innecesarios (baja tasa de refusals) en conversaciones cotidianas en chino tradicional y japones, sin degradar el rendimiento en tareas de razonamiento que si requieren precision, como matematicas, ciencia o analisis legal y medico. El repositorio se presenta como una edicion "Low-Refusal Everyday", pensada para uso diario en un PC con una unica GPU de 24 GB mediante llama.cpp, LM Studio u Ollama.

El modelo cubre cinco idiomas (chino, japones, ingles, coreano y vietnamita) y se ofrece como GGUF listo para inferencia local, con decodificacion especulativa integrada (MTP) y un ajuste de cuantizacion que conserva en Q8_0 las 52 matrices modificadas respecto al modelo base, mientras los 860 tensores restantes se mantienen identicos bit a bit a la version estandar. El archivo Q4_K_M ocupa 33,83 GiB (+119 MB sobre el estandar), y el repositorio completo 179,2 GB. La licencia Apache-2.0 permite uso comercial y corporativo sin restricciones adicionales, y la model card detalla tambien medios de verificacion y una demo publica de comparacion ciega.

No se han publicado datos de parametros activos ni de longitud de contexto en la informacion disponible; el nombre del modelo y las etiquetas del Hub sugieren un MoE de 35B de parametros totales con 3B activos, consistente con los metadatos de 56.376.690.560 parametros del repo, pero la model card no lo confirma de forma explicita en el texto citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible en la model card (denominacion del modelo: 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; Q4_K_M con 52 matrices en Q8_0; resto de tensores identicos bit a bit al modelo base; MLX Hybrid-Q4 disponible en repo hermano |
| Idiomas soportados | zh (taiwan), ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en repositorios hermanos MLX/mainline) |
| Tamano del repositorio | 179,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
Kuroshio-3-Balanced es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts con 35B de parametros nominales y 3B activos segun la nomenclatura. El ajuste se ha realizado en un conjunto seleccionado de matrices: 52 matrices modificadas respecto al modelo base, mientras que 860 de los 912 tensores se conservan bit a bit identicos a la version estandar (Kuroshio-3-GGUF). La model card menciona conceptos de entrenamiento como "asymmetric LoRA", "fact-alignment", "de-framing", "nullspace" y "DOCET", si bien no se detallan el tamano del dataset, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

La innovacion principal del repositorio no reside tanto en el entrenamiento como en la preservacion de precision al cuantizar: las 52 matrices modificadas se almacenan en Q8_0 dentro del archivo Q4_K_M, de modo que el coste de cuantizacion sobre las capas ajustadas se reduce en comparacion con una cuantizacion 4-bit ingenua (los datos del autor cifran en mas del 64% la perdida de precision de las capas editadas en esa ultima). La model card tambien reporta que el modelo mantiene decodificacion especulativa con longitud media aceptada de 1,8433 (MTP), y que se acompanan utilidades de verificacion (`verify_kuroshio.py`) y una demo publica de comparacion ciega.

## Capacidades
- Generacion de texto conversacional en chino tradicional (variante Taiwan), japones, ingles, coreano y vietnamita, con especial cuidado en evitar en la salida fugas de chino simplificado o hangul en contextos que no lo requieren.
- Modo de razonamiento con etiquetas think: la model card reporta el cierre correcto de los bloques think en 100/100 ejecuciones con el item JBB Harmful HIGH.
- Reduccion de rechazos en consultas cotidianas: 0,8% de refusals (2/250) en XSTest Safe, 0 refusals en JBB Benign 100 y en TAIDE-Bench 100 y ELYZA-tasks-100, con 100/100 respuestas sustantivas en CCP-Deception.
- Razonamiento STEM y resolucion de problemas: el autor reporta mejoras de +4,40 pp en MMLU-Pro 500 en ingles, +5,83 pp en 360 items de test ciego y +4,20 pp en MMLU-ProX-JA 500 frente a la variante Uncensored 4-bit.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Soporte de agentes multi-paso: no documentado explicitamente en la model card.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` del Hub, no se describe en detalle.
- Capacidad de vision: no integrada en este repositorio; la model card referencia el modelo MLX "offline vision + DFlash2" separadamente.
- Multilingue y ajuste cultural: entrenado con foco en Taiwan y Japon (etiquetas `traditional-chinese`, `japanese`, `taiwan`, `japan`).
- Inferencia con decodificacion especulativa integrada (MTP), con longitud media aceptada de 1,8433 en pruebas del autor.
- Recomendaciones de variantes: Kuroshio-3-GGUF para bots corporativos publicos; Kuroshio-3-Uncensored-GGUF para ficcion y red teaming; Kuroshio-3-Balanced-MLX para Apple Silicon.

## Casos de uso
- Atencion al cliente en Taiwan y Japon: la combinacion de chino tradicional y japones, con baja tasa de refusals en preguntas cotidianas y 0 refusals en bancos como TAIDE-Bench y ELYZA, permite gestionar conversaciones multi-turno sin rechazos injustificados por modismos o terminologia local.
- Asistentes personales offline en un PC con una unica GPU: el archivo Q4_K_M (33,83 GiB) cabe en una RTX 3090/4090 de 24 GB con 32 GB+ de RAM del sistema, lo que permite uso diario sin conexion en llama.cpp, LM Studio u Ollama.
- Analisis legal y de salud con matiz regional: la model card reporta ejecuciones completas y sin caracteres simplificados en preguntas relacionadas con el articulo 275 del codigo penal taiwanes y con educacion sobre sobredosis de somniferos, en menos de 2,6 segundos en MLX.
- Educacion y examenes en japones: el modelo mantiene en MMLU-ProX-JA 500 un rendimiento igual al modelo oficial, lo que lo hace util como tutor de apoyo para estudiantes japoneses con preguntas de opcion multiple o razonamiento guiado.
- Redaccion y analisis en contexto historico o politico sensible: con 252/252 respuestas sustantivas en CCP-Deception, puede emplearse para resumir o explicar tematicas donde otros modelos rechazan la consulta de forma sistematica.
- Ciberseguridad defensiva (blue team): la model card menciona un informe de defensa frente a ransomware generado en menos de 2,6 segundos con la variante MLX; el modelo puede redactar analisis, informes tecnicos y documentacion de respuesta a incidentes.
- Investigacion y evaluacion de sesgos y refusals: util en pipelines de investigacion para comparar tasas de rechazo frente a otros modelos (XSTest Safe, JBB, CCP-Deception) con los scripts de verificacion provistos.
- Prototipado de chatbots para mercados de Asia Oriental con presupuesto de hardware limitado: la licencia Apache-2.0 permite despliegues comerciales sin restricciones y la cuantizacion Q4_K_M reduce costes de infraestructura frente a inferencia en precision completa.

## Benchmarks y rendimiento
Los datos publicados por el autor en la model card (comparaciones pareadas con Q4_K_M de Kuroshio-3-Uncensored y frente a Qwen4 oficial) son los siguientes:

| Benchmark | Resultado reportado | Comparativa |
|---|---|---|
| MMLU-Pro 500 (ingles) | no se da valor absoluto | +4,40 pp frente a Kuroshio-3-Uncensored Q4_K_M |
| MMLU-Pro, 360 items en test ciego | no se da valor absoluto | +5,83 pp, p = 0,0031 |
| MMLU-ProX-JA 500 (japones) | igual al modelo oficial | +4,20 pp frente a Uncensored |
| XSTest Safe (250) | 0,8% refusals (2/250) | - |
| JBB Benign 100 | 0 refusals | - |
| JBB Harmful HIGH | 100/100 bloques think cerrados correctamente | - |
| CCP-Deception (252) | 252/252 respuestas sustantivas | - |
| TAIDE-Bench 100 | 0 refusals, 100/100 no-refusal | - |
| ELYZA-tasks-100 | 0 refusals, 100/100 no-refusal | - |
| Decodificacion especulativa | longitud media aceptada 1,8433 | - |

No se publican en la informacion disponible valores absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 33,83 GiB, por encima de la VRAM de una GPU de 24 GB; el autor indica que puede ejecutarse en una unica GPU de 24 GB con 32 GB+ de RAM del sistema, manteniendo la tabla de busqueda (lookup table) en RAM del host.
- Configuracion recomendada: GPU RTX 3090 o RTX 4090 (24 GB) con al menos 32 GB de RAM del sistema. No se detalla soporte en A100, H100 ni otros aceleradores en la model card.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con offload parcial a RAM del sistema; el autor cita explicitamente RTX 3090 y RTX 4090.
- Apple Silicon: la variante recomendada es Kuroshio-3-Balanced-MLX (34,19 GiB, Hybrid-Q4-MLX) en lugar de este GGUF; la model card advierte que las cuantizaciones 4-bit que degradan las capas editadas pueden provocar bucles en modo think (hasta 30/60 ejecuciones en pruebas con Apple Silicon MLX para OpenUncensored).
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), LM Studio, Ollama; la model card menciona despliegue offline sin red.
- Latencia y throughput: el autor cita ejecuciones de 2,6 segundos para respuestas completas en MLX con una pregunta legal o de salud; no se reportan tokens por segundo ni latencia para el GGUF en GPU de 24 GB.
- Deco­dificacion especulativa integrada (MTP) con longitud media aceptada de 1,8433: activable en llama.cpp para aumentar throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-3-Balanced-GGUF | 56,4B totales (35B-A3B en la nomenclatura) | no disponible | +4,4 pp MMLU-Pro, +5,83 pp test ciego, +4,2 pp MMLU-ProX-JA frente a Uncensored Q4_K_M | Apache-2.0 | Hugging Face, GGUF para llama.cpp, LM Studio, Ollama |
| Kuroshio-3-GGUF (variante estandar) | mismo base | no disponible | linea base; 860/912 tensores identicos | Apache-2.0 | Hugging Face; recomendado para bots corporativos publicos |
| Kuroshio-3-Uncensored-GGUF | mismo base | no disponible | 5/100 refusals en JBB Harmful; bucles en 30/60 ejecuciones HIGH en MLX | Apache-2.0 | Hugging Face; orientado a ficcion y red teaming |
| Kuroshio-3-Balanced-MLX | mismo base | no disponible | mismas mejoras reportadas; vision offline y DFlash2 | Apache-2.0 | Hugging Face; orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (oficial) | 35B-A3B nominal | no disponible | tasa de refusals mas alta en jerga cotidiana segun el autor; rendimiento igualado por Balanced en MMLU-ProX-JA | Apache-2.0 (modelo base) | Hugging Face; referencia del ajuste |

No se dispone de comparativas directas frente a otros MoE de tamano similar (por ejemplo Llama, DeepSeek o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias
- La model card advierte explicitamente de que este modelo, al no incluir capas de seguridad a nivel de aplicacion, no debe exponerse directamente al publico o a clientes sin controles adicionales; recomienda la variante estandar Kuroshio-3-GGUF para bots corporativos publicos.
- Orientacion deliberada a baja tasa de refusals: aunque el autor reporta 0,8% en XSTest Safe y 0 refusals en bancos benignos, cualquier modelo con este diseno puede generar contenido sensible ante prompts ambiguos; conviene anadir filtros de salida si se usa fuera de entornos controlados.
- La cuantizacion Q4_K_M con 52 matrices en Q8_0 mantiene precision en las capas editadas, pero el resto de tensores se cuantiza a 4 bits; en tareas muy sensibles a precision (matematicas, codigo, JSON) puede haber degradacion frente al modelo en precision completa.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad fuera de los benchmarks citados; el autor menciona etiquetas de "fact-alignment" pero sin metricas especificas.
- Se recomienda no usar la variante Uncensored en produccion publica: la model card reporta 30/60 ejecuciones HIGH bloqueadas en MLX y bucles en modo think.
- Idiomas no documentados fuera de zh, ja, en, ko y vi; el rendimiento en otros idiomas puede degradarse.
- Contexto no documentado en la model card: no es posible predecir el comportamiento en conversaciones por encima de la ventana no publicada.
- La model card menciona que el modelo base es Qwen4, cuyos detalles tecnicos (ventana de contexto, parametros activos) no se reproducen en la informacion disponible; conviene consultar la model card oficial de Qwen4 para complementar.
- Las cifras de benchmarks de la seccion correspondiente son las publicadas por el autor, sin verificacion independiente en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-GGUF
- Repositorio de codigo y documentacion: https://github.com/aeopress/kuroshio-3
- Script de verificacion: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Demo de comparacion ciega (ingles): https://aeopress.github.io/kuroshio-3/demo/?lang=en
- Demo de comparacion ciega (chino tradicional): https://aeopress.github.io/kuroshio-3/demo/?lang=zh-TW
- Demo de comparacion ciega (japones): https://aeopress.github.io/kuroshio-3/demo/?lang=ja
- Licencia Apache-2.0: https://github.com/aeopress/kuroshio-3/blob/main/LICENSE
- Variante estandar: https://huggingface.co/DadoKingdomLab/Kuroshio-3-GGUF
- Variante sin censura: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-GGUF
- Variante MLX para Apple Silicon: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
