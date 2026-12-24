# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B-15GB-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Me-Daniel (autor de la familia de cuantizaciones DMix). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones de parametros activos, disenado para ejecutarse en equipos de consumo con llama.cpp: GPUs NVIDIA de 10 a 24 GB y Macs con Apple Silicon de 16 a 32 GB de memoria unificada.

La relevancia de esta publicacion radica en su estrategia de cuantizacion agresiva combinada con una tabla de n-gramas de 20.000 millones de parametros (11,5 GB) que llama.cpp lee desde el SSD en lugar de mantenerla en VRAM. De este modo, el archivo principal del tamano de 15 GB cabe en una GPU de 16 GB con 32.000 tokens de contexto, mientras que el modelo completo con pesos sin cuantizar ocuparia mas de 100 GB.

El autor reporta que sus archivos DMix quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original que las cuantizaciones equivalentes de Unsloth con el mismo uso de memoria GPU. La cuantizacion esta disponible en cuatro tamanos (9,7 GB, 12,9 GB, 15 GB y 20 GB) y conserva la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion hibrida: 40 capas, cada 4a capa con atencion dispersa (sparse attention) y el resto con atencion lineal (linear attention) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35.000 millones segun el autor del modelo base, mas una tabla de n-gramas de 20.000 millones de parametros |
| Parametros activos | 3.000 millones (MoE) |
| Longitud de contexto | 32.000 tokens recomendados; hasta 64.000 en configuraciones con VRAM suficiente (reduciendo el archivo a 12,9 GB) |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); KV cache opcionalmente q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), repartido en dos archivos: pesos del modelo y tabla de n-gramas (11,5 GB, identica en los cuatro tamanos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y atencion hibrida: una de cada cuatro capas usa atencion dispersa y las demas atencion lineal, lo que reduce el coste de atencion en contextos largos. Ademas incorpora una tabla de n-gramas de 20.000 millones de parametros que, en el despliegue con llama.cpp, el autor configura para que se lea desde el SSD, manteniendo en VRAM unicamente las 40 capas (14,3 GB en la version de 15 GB) y dejando el embedding de tokens (0,5 GB) en memoria de CPU. El modelo tambien incluye una capa MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre, que llama.cpp puede usar para decodificacion especulativa (drafting) mediante la opcion `--spec-type draft-mtp`.

La cuantizacion DMix fue construida por Me-Daniel a partir de los tensores ya ajustados de Unsloth, redistribuyendo los bits segun mediciones propias de impacto en la calidad. El autor reporta que sus archivos quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original en texto de validacion que las variantes equivalentes de Unsloth en uso de memoria GPU (UD-IQ1_S, UD-IQ2_XS, UD-IQ2_M y UD-IQ4_XS). El uso de imatrix (matriz de importancia) aparece en las etiquetas del repositorio. No se ofrecen en la informacion disponible detalles sobre el conjunto de datos de entrenamiento, el numero de tokens vistos ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno, con modo de pensamiento (thinking) activado por defecto y etiquetas think.
- Razonamiento y resolucion de problemas de codigo mediante razonamiento paso a paso.
- Capacidad de codigo: el autor reporta un 64 % de acierto en los problemas de dificultad media de LiveCodeBench para el modelo original, 67 % con la cuantizacion de 15 GB y 51 % con la de 9,7 GB.
- Muestreo recomendado por Qwen para el modo thinking: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Decodificacion especulativa nativa con la capa MTP (aceptacion de drafts del 0,59 y aproximadamente un 20 % mas de velocidad en la prueba del autor sobre el archivo de 15 GB).
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en portatil: con el archivo de 9,7 GB en un Mac de 16 GB o una GPU de 10 GB, el modelo permite mantener conversaciones de multiples turnos sin salir del equipo, aprovechando los 32.000 tokens de contexto y la lectura de la tabla de n-gramas desde el SSD para no saturar la memoria unificada.
- Generacion de codigo asistida en estaciones de trabajo de 16-24 GB: el archivo de 15 GB o 20 GB cabe integro en VRAM y rinde segun el autor un 67 % en los problemas medios de LiveCodeBench, suficiente para completar funciones, explicar fragmentos o generar tests dentro de un editor o pipeline local.
- Prototipado de agentes con razonamiento extendido: el modo thinking activado por defecto y sus 32.000 tokens de contexto facilitan cadenas de razonamiento largas para tareas de depuracion o analisis de documentos, siempre que se gestione el presupuesto de VRAM con la cache KV en q8_0.
- Evaluacion de modelos en investigacion sin conexion: investigadores con GPUs de consumo pueden reproducir experimentos de prompting y cuantizacion sobre un MoE de 35.000 millones de parametros activando solo 3.000 millones, sin depender de infraestructura en la nube.
- Despliegue de un servidor de inferencia interno: `llama-server` expone una API compatible con endpoints sobre un archivo GGUF y permite servir un modelo de calidad cercana a la original en un servidor con una RTX 4090 o A100 de 24 GB o mas, con la capa MTP para acelerar la generacion.
- Aplicaciones de baja latencia en Mac con Apple Silicon: el autor indica que la version de 15 GB cabe en 14,4 de 16 GiB de memoria GPU en un Mac de 24 GB, lo que permite ejecutar el modelo de forma interactiva y con 32.000 tokens de contexto usando el backend Metal de llama.cpp.
- Analisis de documentos extensos con contexto limitado por hardware: en configuraciones de 24 GB de GPU o 32 GB de Mac, el archivo de 12,9 GB o 20 GB permite 64.000 tokens de contexto, apto para resumir o consultar contratos, manuales o informes largos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados por el autor son los porcentajes de acierto en LiveCodeBench (problemas de dificultad media) y la distancia al modelo original en texto de validacion:

| Metrica | Modelo original | DMix-IQ2_M (15 GB) | DMix-IQ1_S (9,7 GB) |
|---|---|---|---|
| LiveCodeBench (problemas medios) | 64 % | 67 % | 51 % |
| Deriva frente al original | 0 % (referencia) | 2,6 veces menor que la de 9,7 GB | 2,6 veces mayor que la de 15 GB |
| Mejora frente a la cuantizacion equivalente de Unsloth | no disponible | 3,6 % mas cerca del original | 3,2 % mas cerca del original |

## Requisitos de hardware

- VRAM estimada (pesos + cache KV + buffers, mediciones con llama.cpp en CUDA y Mac):
  - Archivo de 9,7 GB: 9,9 GiB en una GPU de 10 GB a 32K de contexto (ajustado con pantalla; 16K con las ultimas cuatro capas de expertos en CPU) y unos 9,4 de 10,7 GiB en un Mac de 16 GB.
  - Archivo de 12,9 GB: 13,1 de 16 GiB en una GPU de 16 GB a 32K con pantalla; 13,9 GiB a 64K; unos 12,4 de 16 GiB en un Mac de 24 GB con contexto largo.
  - Archivo de 15 GB: 15,1 de 16 GiB en una GPU de 16 GB sin pantalla (13,9 GiB moviendo las ultimas cuatro capas de expertos a CPU); 14,4 de 16 GiB en un Mac de 24 GB.
  - Archivo de 20 GB: 20,0 de 24 GiB en una GPU de 24 GB; unos 19,3 de 21,3 GiB en un Mac de 32 GB.
- GPU recomendadas: NVIDIA RTX 3080 (10 GB) con el archivo de 9,7 GB y 16K de contexto; GPUs de 16 GB con el archivo de 12,9 o 15 GB; GPUs de 24 GB (RTX 4090, RTX 3090, A5000) con el archivo de 20 GB. No se mencionan A100 ni H100 en la informacion disponible.
- Cabida en GPU de consumo: si, con archivos de 9,7 a 20 GB segun la VRAM disponible; en Mac con Apple Silicon de 16 a 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4 a partir de la build b12973; plantilla Jinja con `--jinja`; decodificacion especulativa con `--spec-type draft-mtp`; KV cache q8_0 con `-fa on -ctk q8_0 -ctv q8_0` (ahorra unos 340 MiB a 32K); desactivacion de capas de expertos moviendolas a CPU con `-ot "blk\.(36|37|38|39)\.ffn_(gate|up|down)_exps\.=CPU"`.
- Latencia y throughput: el autor reporta que la decodificacion especulativa con la capa MTP acelera la generacion en torno a un 20 % en una prueba con 8 prompts y decodificacion voraz sobre el archivo de 15 GB en un Mac en modo de bajo consumo; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento segun el autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, sin cuantizar) | 35.000 M totales / 3.000 M activos (MoE) | 32.000-64.000 tokens | LiveCodeBench medio: 64 % | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B GGUF de Unsloth (UD-IQ2_M) | 35.000 M totales / 3.000 M activos | 32.000-64.000 tokens | 3,6 % menos fiel al original que el archivo DMix de 15 GB en texto de validacion | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B GGUF de Me-Daniel, este repositorio (DMix-IQ2_M, 15 GB) | 35.000 M totales / 3.000 M activos | 32.000-64.000 tokens | LiveCodeBench medio: 67 %; 3,6 % mas cerca del original que UD-IQ2_M | Apache 2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-8GB-GGUF (Me-Daniel) | no disponible | no disponible | no hay comparativa directa; el autor lo sugiere para GPU de 10 GB y Mac de 16 GB | no disponible | Hugging Face |
| Inkling-2-Mini-Metal-GGUF (Me-Daniel) | no disponible | no disponible | no hay comparativa directa; el autor lo sugiere para Mac de 16 GB | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4 bits degradan la calidad: el autor advierte que el archivo de 9,7 GB tiene la mayoria de los pesos de expertos entre 1 y 2 bits, se aleja al menos 2,6 veces mas del original que el archivo de 15 GB y cae al 51 % en LiveCodeBench medio frente al 64 % del original.
- La tabla de n-gramas (11,5 GB) reside en el SSD y debe descargarse junto con los pesos; sin ella el modelo no puede ejecutarse tal como esta empaquetado. Como optimizacion, y segun el autor, puede copiarse bajo otro nombre si ya se dispone de ella de otro tamano o de Unsloth.
- El despliegue requiere una version de llama.cpp con soporte de Qwen4 (build b12973 o posterior); versiones anteriores pueden no cargar la arquitectura o la plantilla correctamente.
- La cuantizacion de 9,7 GB puede no caber en una GPU de 10 GB con pantalla a 32K de contexto; el autor recomienda reducir a 16K o mover las ultimas cuatro capas de expertos a CPU, lo que ralentiza la generacion en una medida no cuantificada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tendencia a la alucinacion; al tratarse de un modelo de 35.000 millones con decodificacion cuantizada, se recomienda validar salidas en tareas sensibles.
- No hay resultados publicados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible; los unicamente citados son LiveCodeBench y una medida de deriva frente al original, ambos aportados por el autor del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion ni sobre su comportamiento en produccion; las pruebas reportadas se hicieron en un Mac en modo de bajo consumo y son comparativas, no absolutas.
- La fecha de creado del repositorio es el 4 de diciembre de 2026 y la ultima actualizacion el 23 de diciembre de 2026; conviene comprobar cambios recientes en el repo antes de fijar una version para produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MiniCPM5-15B-A2.5B-8GB-GGUF (recomendado por el autor para GPU de 10 GB): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Inkling-2-Mini-Metal-GGUF (recomendado por el autor para Mac de 16 GB): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
