# koolara/NemoChonk-Nano-95B-A7B-Turbo-Heretic-IQ3_XXS-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Turbo-Heretic-IQ3_XXS-Basalt es un paquete de inferencia en formato `.basalt` publicado por el usuario koolara, derivado del fine-tune Heretic de synthetic0x sobre el modelo base MoE NemoChonk Nano 95B A7B Preview de Mistral AI y NVIDIA. No es un modelo nuevo: es una conversion empaquetada del GGUF IQ3_XXS de DavidAU (edicion Turbo Brilliance V2.0 200x), con el proyector de vision BF16 incluido y un perfil de expertos personalizado de 28x512.

El modelo sigue una arquitectura MoE de estilo Mistral 5 con 95.000 millones de parametros totales y 7.000 millones activos en 28 capas de expertos, y esta afinado para eliminar rechazos (abliterated/Heretic), lo que incluye contenido NSFW y sin filtros. El paquete anade soporte de contexto de 512K con KV cache en host y vision multimodal.

Su relevancia practica es acotada: solo funciona con el runtime Basalt-Ampere (no es cargable en llama.cpp ni en transformers), exige un parche externo de plantilla Jinja para que funciones el modo Turbo Brilliance, y la licencia Mistral 5 Ecosystem Open-Weight impone condiciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Mistral 5, transformer con 28 capas de expertos enrutados |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 512K (con `--kv-resident host`) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados: IQ2_XXS / IQ2_XS / IQ3_XXS / MXFP4); tensores densos transcodificados a MXFP8/BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.basalt` (Basalt-Ampere); origen GGUF IQ3_XXS + proyector vision BF16 |

Otros datos: tamano del repo 45,1 GB; fichero principal `NemoChonk-Turbo-Heretic-IQ3_XXS.basalt` de 45.096.091.731 bytes (41,999 GiB); perfil `profiles/mistral5-28x512.prof`; plantilla `davidau-chat-template.jinja`; sin capa ni seccion MTP.

## Arquitectura y entrenamiento

El modelo base NemoChonk Nano 95B A7B Preview (Mistral AI / NVIDIA) emplea una arquitectura MoE de estilo Mistral 5 con 95B de parametros totales, 7B activos y 28 capas de expertos. La conversion conserva los expertos enrutados tal como venian cuantizados en el GGUF original (IQ2_XXS, IQ2_XS, IQ3_XXS y MXFP4) y transcodifica los tensores densos Q5_K/Q6_K/Q8_0 a MXFP8/BF16 mediante el conversor de Basalt-Ampere; segun el autor, eso es una conversion de formato y no recupera la perdida de la cuantizacion original.

Sobre la rama Heretic de synthetic0x se aplico el fine-tune Turbo Brilliance V2.0 200x de DavidAU, orientado a escritura creativa, rol y capacidad conversacional, con la eliminacion de rechazos propia de la variante abliterated. El paquete incluye el proyector de vision BF16 de la variante Heretic. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF/DPO) ni la tecnica exacta de ablitation. El perfil personalizado descarta la fila MTP de un perfil 29x512 original y mantiene el ranking de las 28 capas de expertos.

## Capacidades

- Generacion de texto en modo instruct y conversacional, con soporte de reasoning segun los tags del modelo.
- Vision multimodal: pipeline `image-text-to-text`, con proyector BF16 incluido en el paquete.
- Tool calling y function calling (tag `tools`).
- Uso como agente y razonamiento en varios pasos (tag `agent`).
- Escritura creativa y roleplay bajo los modos Turbo Brilliance V2.0, accesibles mediante la plantilla Jinja externa de DavidAU.
- Modelo sin censura (Heretic/abliterated): puede generar contenido NSFW y material sin filtro.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Escritura creativa y ficcion asistida: con los modos Turbo Brilliance activados via la plantilla Jinja externa, el modelo esta afinado especificamente para prosa creativa y continuacion narrativa.
- Roleplay interactivo: la combinacion de abliterated + Turbo Brilliance V2.0 esta orientada a personajes sin filtros de rechazo, adecuada para entornos cerrados y con audiencia adulta.
- Procesos agente con herramientas: los tags `tools` y `agent` indican soporte de function calling, utilizable con olvidado a la correccion en pipelines internos.
- Analisis de imagenes con contexto largo: el proyector de vision sumado a 512K de contexto permite procesar documentos escaneados o capturas extensas con `--kv-resident host`.
- Despliegue en hardware modesto: con 4,2 GiB de VRAM y 34,7 GiB de RAM para los expertos, es viable analisis de textos y respuestas conversacionales en portatiles con GPU Ampere de 8 GB.
- Investigacion experimental sobre cuantizacion MoE: el paquete sirve para evaluar calidad de expertos IQ3_XXS frente a formatos superiores sin necesidad de re-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; tampoco se documentan tiempos de latencia o throughput medidos, salvo el dato indirecto de que el paquete ocupa 4,2 GiB de VRAM y 34,7 GiB de RAM en la maquina de pruebas (RTX 3070 Laptop 8 GB, 62 GB RAM).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,2 GiB en el paquete completo con KV en host; el fichero IQ3_XXS de origen ronda los 40,6 GB en disco.
- RAM necesaria: aproximadamente 34,7 GiB para los expertos cargados en memoria del sistema (62 GB probados).
- GPU recomendadas: NVIDIA Ampere `sm_86` o superior; la maquina de pruebas usa una RTX 3070 Laptop de 8 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en 8 GB de VRAM siempre que se use `--kv-resident host` y se disponga de ~62 GB de RAM del sistema.
- Software obligatorio: Basalt-Ampere v0.12.0-ampere.4 sobre Linux x86-64, CUDA 13.5, driver 620.85.02 y CPU con AVX2. No carga en llama.cpp ni en Hugging Face transformers.
- Parche imprescindible: `0001-external-jinja.patch` del repositorio koolara/basalt-turbo-brilliance para que `--chat-template-file` funcione y los modos `help` esten disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la informacion disponible que permitan comparar rendimiento numerico. A nivel de especificaciones, la alternativa directa es el GGUF original y el modelo base:

| Modelo | Parametros | Contexto | Formato / runtime | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Turbo-Heretic-IQ3_XXS-Basalt | 95B totales / 7B activos | 512K (KV en host) | `.basalt` / Basalt-Ampere | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF (DavidAU) | 95B / 7B activos | no disponible | GGUF IQ3_XXS / llama.cpp y motores compatibles GGUF | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview (Mistral AI y NVIDIA) | 95B / 7B activos | no disponible | safetensors (base) / transformers | Mistral 5 Ecosystem Open-Weight (segun el paquete) |

Otras alternativas MoE de 90-100B no estan cubiertas en la informacion disponible.

## Limitaciones y advertencias

- El formato `.basalt` no es portable: no se carga en llama.cpp, Ollama, vLLM, TGI ni Hugging Face transformers; requiere Basalt-Ampere en Linux x86-64 y un parche externo de plantilla Jinja.
- La cuantizacion IQ3_XXS degrada calidad; la transcodificacion a MXFP8/BF16 de los tensores densos no recupera la perdida de precision original.
- El modelo ha sido abliterated/Heretic: puede generar contenido NSFW o sin filtro y no es apto para todas las audiencias, por lo que requiere moderacion en produccion.
- No hay informacion disponible sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Alucinacion: riesgo no cuantificado, sin benchmarks publicados que permitan estimarlo.
- Licencia Mistral 5 Ecosystem Open-Weight: se deben revisar las condiciones en `LICENSE.md` antes de cualquier uso comercial.
- La ventana de 512K depende de `--kv-resident host` y de RAM de sistema; en un equipo con 62 GB de RAM no puede convivir con otros paquetes, como el pack Qwen4 mencionado por el autor.
- Es una conversion no oficial de koolara; no esta respaldada por Mistral AI, NVIDIA, synthetic0x, DavidAU ni los mantenedores de Basalt.
- Sin capa MTP: no se puede usar decodificacion especulativa con este paquete.
- Descargas y likes en el momento de la consulta: 0; apenas 26 minutos de diferencia entre creacion y ultima actualizacion, lo que sugiere un repositorio muy reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/koolara/NemoChonk-Nano-95B-A7B-Turbo-Heretic-IQ3_XXS-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fine-tune Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- GGUF original: https://huggingface.co/DavidAU/NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Base GSQ-RCO citada: `jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO`
- Runtime Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Parche de plantilla Jinja: https://github.com/koolara/basalt-turbo-brilliance
