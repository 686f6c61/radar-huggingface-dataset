# baytizzel/NemoChonk-Nano-Q4-Early-Routing-M5Pro

## Resumen

NemoChonk Nano Q4 Early Routing M5 Pro es una receta de inferencia local, no un modelo de pesos, publicada por el usuario baytizzel el 28 de diciembre de 2026. Empaqueta un parche de llama.cpp, un script de compilacion reproducible y un lanzador de servidor compatible con la API de OpenAI para ejecutar el modelo Mistral NemoChonk Nano 95B-A7B Preview (un MoE de 95.000 millones de parametros totales y 7.000 millones activos) sobre un Apple M5 Pro con 48 GB de memoria unificada.

El problema que resuelve es el de la memoria: los pesos UD-Q4_K_XL ocupan 53,38 GB en dos ficheros GGUF y no caben completos en la memoria unificada del equipo, por lo que el sistema aplica streaming de expertos desde el SSD interno mientras reserva una cache de 14 GiB en Metal y una ventana de contexto de 262.144 tokens con cache KV en FP16 (2,5 GiB, incluido el indexador). La innovacion concreta es el enrutado temprano: en decodificacion de un solo token, el parche calcula los diez IDs de experto top antes de la atencion, de modo que Metal puede ejecutar la atencion y la rama feed-forward compartida mientras los hilos de E/S del SSD traen los pesos que faltan.

El resultado medido por el autor es de 23,83 tokens por segundo en prompts cortos con la ventana de 262K reservada y un minimo de memoria libre del 23 %. Es relevante para desarrolladores que quieran ejecutar un MoE de 95B en local en un Mac, con un endpoint local (http://127.0.0.1:18107/v1) y un proveedor para Oh My Pi. El modelo de llama.cpp fijado es el commit 79513e8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, inferida con llama.cpp; streaming de expertos desde SSD hacia Metal |
| Parametros totales | 95B |
| Parametros activos | 7B (variante A7B) |
| Longitud de contexto | 262.144 tokens compartidos entre entrada y salida (tambien se mide preset de 8.192) |
| Tipos de cuantizacion | UD-Q4_K_XL (53,38 GB en dos GGUF); cache KV en FP16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT para el codigo de la receta; la licencia upstream del modelo aplica a los pesos |
| Formato de pesos | GGUF (shards UD-Q4_K_XL de Unsloth, descargados aparte; no incluidos en el repo) |

Datos adicionales de la receta: plataforma Apple M5 Pro con 48 GB de memoria unificada y SSD interno; cache de expertos de 14 GiB en Metal con lecturas de 512 KiB durante decode; un unico request de texto simultaneo; sin MTP y sin dependencia del Neural Engine; endpoint local sin autenticacion.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un mixture-of-experts de 95B parametros totales y 7B activos, identificado como Mistral NemoChonk Nano 95B-A7B Preview. La receta de este repositorio no modifica los pesos ni la seleccion de expertos: descarga los shards UD-Q4_K_XL publicados por Unsloth y verifica ambos con SHA-256. El parche de llama.cpp actua sobre el camino de inferencia, no sobre el entrenamiento.

En cuanto al entrenamiento del modelo base, la informacion disponible no detalla numero de tokens, composicion del dataset ni si hubo RLHF o DPO; debe consultarse la model card del modelo upstream de Mistral. La innovacion tecnica de esta receta es el enrutado temprano: en decodificacion token a token, se calculan los diez expertos top-10 exactos antes de la atencion porque el router dispone de un atajo previo a la atencion. Mientras los workers de SSD traen los pesos ausentes, Metal ejecuta la atencion y la rama feed-forward compartida; la rama enrutada espera a los pesos necesarios. Los buffers Metal compartidos permiten ademas que los workers escriban directamente en slots de cache distintos. La fase de prefill sigue la ruta upstream sin cambios. El proyecto fija llama.cpp en el commit 79513e8 y aplica el parche patches/early-routing.patch.

## Capacidades

- Generacion de texto autoregresiva con ventana de hasta 262.144 tokens, compartida entre entrada y salida.
- Razonamiento: el panel de medida cuenta la decodificacion en streaming despues del primer token, incluido el razonamiento; los tres prompts de prueba alcanzaron el limite de 128 tokens.
- Servidor compatible con la API de OpenAI en http://127.0.0.1:18107/v1 con ID de modelo nemochonk-nano-q4.
- Integracion con Oh My Pi (OMP 18.6.1 probado) como proveedor local nemochonk/nemochonk-nano-q4, con esfuerzo de razonamiento bajo y presupuesto de respuesta de 16.384 tokens.
- Tool calling via el formato de herramientas de OMP: la prueba de lectura crea un fichero temporal con un valor aleatorio, exige que OMP llame a su herramienta read y devuelva el valor en una respuesta posterior; paso con cache de expertos de 12 GiB.
- Multilingue: no disponible (no se declaran idiomas).
- No se declaran vision, audio ni otras modalidades.

## Casos de uso

- Inferencia local de un MoE de 95B en un Mac de 48 GB: la receta permite ejecutar los pesos Q4 (53,38 GB) sin caber en memoria unificada, regulando la cache de expertos entre 8 y 16 GiB con NANO_CACHE_GIB.
- Asistente de programacion en linea de comandos con OMP: el lanzador scripts/omp.sh crea un directorio de agente dedicado, fija un contexto de 262.144 tokens y un presupuesto de respuesta de 16.384 tokens, sin tocar el fichero de proveedores habitual.
- Investigacion sobre streaming de expertos: el repo sirve como base reproducible para medir el efecto del enrutado temprano frente a la version sin parche (receta original M5 Pro), con scripts/check.py y --panel.
- Analisis de documentos largos en local: la ventana reservada de 262.144 tokens y la cache KV FP16 de 2,5 GiB permiten mantener contexto extenso sin cambiar la precision original, siempre que el caso no exija velocidad con la ventana llena (sin verificar).
- Automatizacion con herramientas locales: la prueba de tool calling muestra un flujo de lectura de ficheros por llamada de funcion, util para pipelines que necesiten acceso a disco desde un endpoint en loopback.
- Experimentos de cuantizacion de cache KV: los presets comparan FP16 y Q8_0 (23,83 frente a 23,49 tok/s) y permiten estudiar la sensibilidad de la generacion a la precision de KV en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica expresamente que sus comparativas no establecen un ranking de calidad. Si se documentan mediciones de decodificacion en el M5 Pro (48 GB, lecturas de 512 KiB):

| Preset medido | Mediana corta (tok/s) | Memoria libre minima |
|---|---:|---:|
| 262.144 reservados, KV FP16, 14 GiB expertos | 23,83 | 23 % |
| 262.144 reservados, KV Q8_0, 14 GiB expertos | 23,49 | 25 % |
| 8.192 reservados, KV FP16, 16 GiB expertos | 24,31 | 24 % |

Las dos ejecuciones FP16 produjeron ficheros de respuesta identicos; un stream Q8_0 difirio. La cifra de 23,83 tok/s corresponde a prompts cortos: la recuperacion y la velocidad con la ventana de 262K llena no estan verificadas.

## Requisitos de hardware

- Memoria unificada: 48 GB en Apple M5 Pro; los pesos Q4 ocupan 53,38 GB, de modo que no caben completos y dependen del streaming desde SSD.
- Espacio en SSD: unos 60 GB libres en disco interno para una instalacion limpia; los readers usan lecturas de 512 KiB durante decode.
- Cache: 14 GiB de expertos en Metal por defecto (ajustable a 12, 10 u 8 GiB con NANO_CACHE_GIB si sube la presion de memoria); cache KV FP16 de 2,5 GiB con indexador.
- GPU recomendada: Apple M5 Pro con Metal; no se documentan resultados en A100, H100 ni RTX 4090.
- GPU de consumo: no se indica compatibilidad con otras GPU; el repo esta etiquetado para apple-silicon, macos y metal.
- Despliegue: build propio de llama.cpp (Xcode command line tools, Git, CMake, Ninja, Python 3, CLI hf) y lanzador scripts/run.sh; servidor OpenAI-compatible en loopback, un request de texto a la vez, sin MTP ni Neural Engine.
- Latencia y throughput: 23,83 tok/s en prompt corto con 262K reservados y KV FP16; 24,31 tok/s con ventana de 8.192 y 16 GiB de expertos.

## Comparativa con modelos similares

| Aspecto | NemoChonk Nano Q4 Early Routing (esta receta) | Receta original NemoChonk-Nano-Q4-M5Pro | Modelo upstream Mistral NemoChonk Nano 95B-A7B Preview |
|---|---|---|---|
| Naturaleza | Receta de inferencia con parche | Receta de inferencia sin parche | Pesos del modelo |
| Parametros | 95B totales / 7B activos | 95B totales / 7B activos | 95B totales / 7B activos |
| Contexto | 262.144 tokens | 262.144 tokens | El del modelo upstream |
| Rendimiento | 23,83 tok/s medidos en M5 Pro | No disponible en esta informacion | No disponible en esta informacion |
| Licencia | MIT (codigo); licencia upstream para los pesos | MIT (codigo); licencia upstream para los pesos | Licencia upstream de Mistral |
| Disponibilidad | GGUF UD-Q4_K_XL de Unsloth descargados aparte | Igual | Pesos y GGUF publicados en Hugging Face |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: el repositorio no incluye pesos; sin descargar los shards UD-Q4_K_XL de Unsloth no hay inferencia.
- La medicion de 23,83 tok/s es de prompts cortos; el rendimiento con la ventana de 262K llena y la calidad de recuperacion a esa longitud no estan verificadas.
- El endpoint local carece de autenticacion; debe mantenerse en loopback.
- Un solo request de texto simultaneo, sin MTP y sin dependencia del Neural Engine: no apto para servir concurrencia.
- El privilegio de tool calling solo esta verificado con lectura de un fichero temporal en OMP 18.6.1; tareas de codificacion mayores, flujos multi-agente y otras herramientas quedan sin probar.
- Con presion de memoria hay que reducir la cache de expertos (12, 10 u 8 GiB), lo que afecta al numero de expertos residentes aunque no a la ventana ni a la precision de KV.
- La cuantizacion Q8_0 de KV produjo un stream distinto al FP16 en una de las pruebas; FP16 conserva la precision original de KV.
- La licencia MIT cubre solo el codigo de la receta (con aviso MIT de llama.cpp para las partes upstream del parche); los pesos se rigen por la licencia upstream de Mistral, por lo que el uso comercial depende de esa licencia.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada, deben heredarse del modelo upstream.
- Proyecto independiente de comunidad, no oficial de Mistral.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baytizzel/NemoChonk-Nano-Q4-Early-Routing-M5Pro
- Receta original M5 Pro: https://huggingface.co/baytizzel/NemoChonk-Nano-Q4-M5Pro
- Shards GGUF UD-Q4_K_XL de Unsloth (commit 230bd63684ec5070de38c6feecec8ce2767de429): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/230bd63684ec5070de38c6feecec8ce2767de429/UD-Q4_K_XL
- Modelo upstream Mistral NemoChonk Nano 95B-A7B Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- llama.cpp (commit 79513e8): https://github.com/ggml-org/llama.cpp/tree/79513e8fbb9d1d668b5d5f085789576aa077b061
