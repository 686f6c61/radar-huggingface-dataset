# infosave/Ripple-65B-Preview-cmf

## Resumen

Ripple-65B Preview es un modelo de lenguaje denso de 65.000 millones de parametros con 80 capas, desarrollado por ricursiveAI. Esta ficha corresponde a la version CMF (Cortiq Model Format) publicada por infosave, que redistribuye el modelo base en un formato cuantizado propietario disenado para el motor de inferencia cortiq, escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

La relevancia de esta publicacion radica en su enfoque de despliegue: ofrece tres niveles de cuantizacion (4, 2 y 8 bits) con tamanos de 34,6 GB, 29,2 GB y 64,8 GB respectivamente, lo que permite ejecutar un modelo de 65B en tarjetas de 32 GB o 40 GB. Ademas, incorpora mecanismos de contexto largo con memoria de dispositivo acotada ("far field" y "exact rows") y soporte de decodificacion especulativa mediante un drafter DFlash2 externo.

El modelo esta orientado a generacion de texto con razonamiento explicito (etiquetas think), soporta ingles, ruso y chino, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 80 capas (64 capas de atencion deslizante y 16 de atencion completa) |
| Parametros totales | 65B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto largo con techo fijo de memoria: primeras 8192 filas exactas en tarjeta; el resto via far field (4 filas iniciales + 1800 finales exactas + 32 landmarks por cabeza en las 16 capas de atencion completa); las 64 capas deslizantes mantienen 1024 filas |
| Tipos de cuantizacion | q4tp (4 bits con K y V a 8 bits), q2tp (mezcla de 2 y 8 bits con neuronas "hot" a 8 bits), q8_2f (8 bits) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), con ficheros .cmf y sidecar .dflash.cmf |

Datos adicionales de los ficheros publicados:

| Fichero | Tamano | Tarjeta recomendada | Perplejidad (wikitext-2, primeros 2048 tokens; BF16 = 6,94) | Top-1 respecto a BF16 |
|---|---:|---|---:|---:|
| ripple-65b-q4tp.cmf | 34,6 GB | 40 GB (48 GB con drafter) | 7,09 | 91,1 % |
| ripple-65b-q2tp.cmf | 29,2 GB | 32 GB | 7,43 | 86,2 % |
| ripple-65b-q8_2f.cmf | 64,8 GB | 80 GB | 6,97 | 98,3 % |
| ripple-65b-q4tp.dflash.cmf | 2,3 GB | junto al q4tp | no disponible | no disponible |
| ripple-65b-q2tp.dflash.cmf | 2,3 GB | junto al q2tp | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 65B parametros y 80 capas. La atencion combina 64 capas de atencion deslizante (ventana de 1024 filas) con 16 capas de atencion completa, un patron que reduce el coste de contexto largo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La publicacion CMF anade innovaciones de inferencia sobre el modelo base. La primera es un mecanismo de "techo fijo" de memoria: las primeras 8192 filas del prompt se procesan exactas en tarjeta, las claves y valores de filas posteriores se descargan a RAM o SSD, y antes de las ultimas 512 filas se construye un "far field" por capas que conserva las 4 primeras filas y las 1800 ultimas exactas, mas 32 landmarks por cabeza en las 16 capas de atencion completa. La segunda es el mecanismo de "exact rows": cada fila se puntua segun lo que hacen las capas con ella y las 248 mejores se mantienen exactas, de modo que contrasenas y codigos presentes en el prompt no se degradan. La tercera es la cuantizacion q2tp, que mantiene a 8 bits el 5 % de neuronas FFN con mayor energia de activacion (que concentran la mitad de la energia cuadratica de una capa), la capa 0, las dos ultimas capas, la matriz down del FFN y las proyecciones K y V de la atencion; segun la model card, ese 5 % elegido al azar recupera el 41 % de la brecha hacia 4 bits, mientras que las neuronas mas activas recuperan el 86 %. La cuarta es la decodificacion especulativa mediante el drafter DFlash2 (5 capas sobre las filas del tronco tras las capas 1, 20, 39, 58 y 77), que propone hasta 7 tokens por bloque; la model card advierte que una ronda aun no se amortiza, aunque el texto generado es identico token a token al de la ejecucion sin drafter.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento explicito mediante etiquetas think antes de responder.
- Contexto largo con memoria de dispositivo acotada: el coste por token y la memoria no crecen con la longitud del texto.
- Preservacion exacta de cadenas sensibles (contrasenas, codigos) dentro de prompts largos mediante el mecanismo de exact rows.
- Multilingue en ingles, ruso y chino.
- Servidor compatible con OpenAI: endpoints /v1/chat/completions (con y sin streaming), /v1/completions y /v1/models, mas un panel web en el mismo puerto.
- Reutilizacion de estado entre turnos de conversacion: las filas se mantienen en tarjeta y cada turno solo lee lo nuevo.
- Decodificacion especulativa opcional con el drafter DFlash2 (sidecar de 2,3 GB).
- Ejecucion en Rust sin Python ni frameworks de ML, con backend Vulkan.
- No se menciona soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a que conserva las filas de la conversacion en tarjeta entre turnos y solo procesa lo nuevo, con un techo de memoria fijo aunque el historial crezca.
- Analisis de documentos extensos en tarjetas de 32-40 GB: el mecanismo de far field permite procesar prompts muy largos (contratos, informes, codigo fuente de repositorios) sin que la VRAM crezca con la longitud del texto, algo inviable con atencion completa estandar en un modelo de 65B.
- Asistentes que manejan credenciales o codigos: el mecanismo de exact rows mantiene exactas las 248 filas mas relevantes, lo que permite preguntar al final del prompt por contrasenas o codigos incluidos al principio sin que la cuantizacion del contexto los degrade.
- Despliegue en infraestructura sin Python: el servidor compatible con OpenAI de cortiq permite sustituir un endpoint de chat completions existente en entornos donde no se quiere mantener stack de Python ni CUDA, usando el backend Vulkan.
- Razonamiento tecnico con trazas auditables: el modo de razonamiento con etiquetas think permite obtener explicaciones paso a paso antes de la respuesta final, util en tareas de depuracion o analisis donde se quiere revisar el razonamiento.
- Generacion multilingue en ingles, ruso y chino: adecuado para equipos que necesitan un unico modelo para contenido en esos tres idiomas, por ejemplo documentacion tecnica o soporte regional.
- Evaluacion de tecnicas de cuantizacion extrema: el par q4tp/q2tp con perplejidades medidas (7,09 y 7,43 frente a 6,94 en BF16) sirve como referencia reproducible para investigar cuantizacion de 2 bits con neuronas destacadas.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la informacion disponible son los de perplejidad y coincidencia top-1 frente al modelo en BF16:

| Metrica | q4tp | q2tp | q8_2f | BF16 (referencia) |
|---|---:|---:|---:|---:|
| Perplejidad wikitext-2 test (primeros 2048 tokens) | 7,09 | 7,43 | 6,97 | 6,94 |
| Top-1 respecto a BF16 | 91,1 % | 86,2 % | 98,3 % | 100 % |
| Memoria de dispositivo en prompt de 4000 tokens (medida en A40) | 35,3 GB | 30,3 GB | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 35,3 GB con q4tp y 30,3 GB con q2tp en un prompt de 4000 tokens (medido en A40); el fichero q8_2f requiere una tarjeta de 80 GB.
- GPU recomendadas: tarjeta de 40 GB para q4tp (48 GB si se usa el drafter), tarjeta de 32 GB para q2tp, tarjeta de 80 GB para q8_2f. La model card cita una A40 como hardware de medida.
- Cabe en GPU consumer: no hay datos explicitos; por los tamanos de fichero (29,2 GB el q2tp), no cabe en tarjetas consumer de 24 GB (RTX 4090, RTX 3090) sin descarga adicional de pesos a RAM o SSD.
- Opciones de despliegue: motor cortiq (version 0.8.60 o posterior), instalable con cargo install cortiq-cli, con binarios precompilados en la pagina de releases; backend Vulkan; servidor compatible con OpenAI mediante cortiq serve. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la decodificacion especulativa con DFlash2 aun no amortiza una ronda.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad del propio modelo y sus variantes:

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Ripple-65B Preview (BF16, base) | 65B | contexto largo (mecanismos de la variante CMF) | Apache 2.0 | pesos originales en ricursiveAI/Ripple-65B-Preview |
| Ripple-65B Preview q4tp | 65B | techo fijo, 8192 filas exactas en tarjeta | Apache 2.0 | CMF, 34,6 GB |
| Ripple-65B Preview q2tp | 65B | techo fijo, 8192 filas exactas en tarjeta | Apache 2.0 | CMF, 29,2 GB |
| Ripple-65B Preview q8_2f | 65B | techo fijo, 8192 filas exactas en tarjeta | Apache 2.0 | CMF, 64,8 GB |

Modelos alternativos de la misma categoria (65B densos o cuantizaciones comparables): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad: perplejidad 7,43 frente a 6,94 en BF16 y solo 86,2 % de coincidencia top-1; para tareas sensibles conviene q4tp o q8_2f.
- La decodificacion especulativa con DFlash2 no amortiza una ronda segun la propia model card, por lo que no debe asumirse ganancia de velocidad.
- El formato CMF es propietario y solo lo lee el motor cortiq; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El mecanismo de far field comprime el contexto lejano a 32 landmarks por cabeza en las 16 capas de atencion completa: informacion fuera de las filas exactas puede perderse, aunque las 248 filas mas relevantes se preservan.
- Solo se declaran tres idiomas (ingles, ruso y chino); el rendimiento en castellano no esta documentado.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad; el riesgo de alucinacion no esta cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una "Preview" y la model card no ofrece garantias de estabilidad.
- El numero de descargas (57) y likes (1) es muy bajo, por lo que hay poca validacion comunitaria del artefacto.
- El repositorio ocupa 133,3 GB en total, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Ripple-65B-Preview-cmf
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Repositorio del motor cortiq: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
