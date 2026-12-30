# Chadwarden/TheDrummer_Orion-26B-A4B-v1.1-MXFP8-F8-basalt

## Resumen

TheDrummer_Orion-26B-A4B-v1.1-MXFP8-F8-basalt es un repack en formato Basalt del modelo Orion 26B A4B v1.1, un finetune orientado a creatividad de Gemma 4 26B A4B, desarrollado por TheDrummer y convertido por Chadwarden. La arquitectura es un transformer MoE con vision tower y un drafter auxiliar para decodificacion especulativa, con 30 capas y 128 expertos enrutados por capa.

El pack se distingue por cuantizar todos los expertos enrutados en MXFP8 E4M3 (con escala UE8M0 por cada 32 valores), mientras que atencion, MLP compartido, LM head y drafter usan FP8 E4M3, las embeddings quedan en BF16 y la torre de vision se conserva en BF16. Frente al pack hermano en NVFP4, este prioriza fidelidad respecto a BF16 a cambio de mayor tamano: 27,79 GiB frente a 17,16 GiB. Es relevante para usuarios de GPU Blackwell (RTX 50, sm_120) que quieran un repack de 8 bits nativo con el motor Basalt.

Repositorio publicado el 30 de diciembre de 2026, con 0 descargas y 0 likes, sin pipeline declarado y licencia `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), con vision tower; 30 capas y 128 expertos enrutados por capa |
| Parametros totales | 26B segun denominacion (26B A4B); dato detallado no disponible |
| Parametros activos | ~4B segun denominacion A4B; dato detallado no disponible |
| Longitud de contexto | Hasta 262.144 tokens configurado en el ejemplo de servido (`--max-context 262144`, KV en fp16) |
| Tipos de cuantizacion | Expertos enrutados: MXFP8 E4M3 (escala UE8M0 por 32 valores); atencion y MLP compartido: FP8 E4M3 con una escala FP32 por matriz; LM head: FP8 E4M3 por filas; drafter: FP8 E4M3; embeddings: BF16; router, norms y escalas: F32; vision tower y projector: BF16 |
| Idiomas soportados | No disponibles (heredados del modelo base; no declarados) |
| Licencia | other (sin tag de licencia en el repo base; base google/gemma-4-26B-A4B-it; consultar terminos del autor) |
| Formato de pesos | Pack Basalt (.basalt), generado con `tools/convert/convert.py` de Basalt v0.12.0; repo de 29,8 GB |
| Tamano del pack | 27,79 GiB (seccion de expertos: 22,6 GiB) |
| Modelo base | TheDrummer/Orion-26B-A4B-v1.1 |
| Libreria / motor | basalt |
| Drafter | google/gemma-4-26B-A4B-it-assistant (apache-2.0) |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de Gemma 4 26B A4B: 30 capas, cada una con 128 expertos enrutados de ancho 704, mas atencion (q/k/v/o), MLP compartido (gate/up/down) y una torre de vision con projector en la seccion `vision/mmproj`. El pack no realiza entrenamiento adicional: es una cuantizacion del checkpoint BF16 de Orion 26B A4B v1.1, que a su vez es un finetune de Gemma 4 26B A4B orientado a creatividad.

Detalles tecnicos del repack: los expertos se redondearon una sola vez desde BF16 al formato MXFP8 (type 46), con escala UE8M0 que lleva la magnitud maxima por debajo de 448 para cada bloque de 32 valores, redondeo E4M3 ties-to-even, filas de las matrices `down` rellenadas con ceros hasta bloques completos de 128 y la escala `per_expert_scale` del router plegada en los pesos `down`. Atencion, MLP compartido, LM head y drafter usan FP8 E4M3 con una escala FP32 por matriz (amax/448); la proyeccion del router se calculo en float64 y se redondeo una vez; el embedding `token_embd` en BF16 es el unico tensor BF16 del pack fuera de la vision y el motor lo mantiene en RAM. El drafter (Asistant de Gemma 4, apache-2.0) actua como asistente de decodificacion especulativa: propone tokens y Orion los verifica en una pasada; con decodificacion greedy los tokens son los mismos que sin drafter, y a temperatura manda el sampler del modelo principal. Un drafter que no encaje reduce la tasa de aceptacion (velocidad), no cambia las palabras generadas.

Los datos de entrenamiento del finetune (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y escritura creativa: el finetune base esta orientado a creatividad, segun el autor.
- Razonamiento generico y conversacion multi-turno con ventana de contexto configurable hasta 262.144 tokens.
- Capacidades de vision via torre multimodal BF16 (seccion `vision/mmproj`, activada con `--vision dynamic` en el servidor).
- Decodificacion especulativa con drafter Gemma 4 assistant para acelerar la generacion sin alterar el resultado en greedy.
- Ejecucion local en GPU Blackwell con formate MXFP8 nativo (E4M3 + UE8M0).
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, math especifico ni idiomas declarados; se heredarian del base pero no estan confirmadas.

## Casos de uso

- Escritura creativa y generacion de ficcion local: el modelo base es un finetune orientado a creatividad, por lo que se usaria para redaccion larga y coherencia narrativa con contextos de hasta 262.144 tokens en una maquina con GPU Blackwell.
- Asistentes de chat locales con contexto largo: servir con Basalt (`basalt.exe serve ... --kv fp16 --max-context 262144`) permite conversaciones multi-turno extensas manteniendo KV en fp16 y parte de los expertos en RAM si la VRAM es limitada.
- Analisis de imagenes y documentos con vision: la torre de vision BF16 integrada permite pasar imagenes junto con instrucciones de texto, con `--vision dynamic` activado en el servidor.
- Inferencia en GPU consumer de la RTX 50: al usar MXFP8 con soporte hardware en sm_120, es adecuado para despliegues en RTX 50-series con 24-32 GB de VRAM, donde el trade-off de fidelidad frente a NVFP4 favorece la calidad de expertos.
- Evaluacion comparativa de cuantizaciones: sirve como variante de referencia de 8 bits frente al pack NVFP4 para medir KLD, acuerdo top-1 y MMLU antes de decidir una cuantizacion para produccion.
- Generacion acelerada con drafter: al incluir el drafter Gemma 4, se puede usar en entornos interactivos donde la latencia percibida importa, con la verificacion en una pasada del Orion como garantia de salida.
- Prototipos de investigacion con modelos MoE grandes: permite estudiar el comportamiento de expertos enrutados de 8 bits en un contexto de 262K sin cuantizacion agregresiva de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este pack en la informacion disponible. La model card cita resultados del pack hermano NVFP4 (geoffsym) medidos contra BF16 como referencia: 96,25% de acuerdo top-1, KLD 0,0293, MMLU 65,83 frente a 66,18 de Q6_K. Estos valores corresponden al pack de 4 bits y no al MXFP8, que segun el autor deberia quedar mas cerca de BF16.

| Metrica | Valor | Fuente |
|---|---|---|
| Acuerdo top-1 vs BF16 | 96,25% | Pack NVFP4 hermano (referencia) |
| KLD vs BF16 | 0,0293 | Pack NVFP4 hermano (referencia) |
| MMLU | 65,83 | Pack NVFP4 hermano (referencia) |
| MMLU Q6_K | 66,18 | Referencia |
| Benchmarks propios MXFP8 | no disponible | - |

## Requisitos de hardware

- Tamano del pack: 27,79 GiB (22,6 GiB solo expertos); repo en disco: 29,8 GB.
- GPU objetivo: RTX 50-series (sm_120) o posterior, con soporte hardware para MXFP8 E4M3 + UE8M0.
- VRAM: con 16 GB, Basalt sirve parte de los expertos desde RAM; con 24-32 GB la mayor parte de los expertos cabe en GPU. La ejecucion de ejemplo usa `--vram-reserve-mib 1024`.
- Contexto: KV en fp16 con `--max-context 262144`; el consumo de KV escala con la longitud de contexto.
- Despliegue: solo mediante el motor Basalt v0.12.0 o superior (`basalt.exe serve ...`). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica que la pagina de estadisticas muestra tiers de expertos y aceptacion de draft en vivo.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Chadwarden, MXFP8-F8) | Basalt | 27,79 GiB | 262.144 (configurable) | other | Expertos MXFP8 (8 bits), resto FP8/BF16 |
| geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt | Basalt | 17,16 GiB | No disponible en la informacion | other (base sin tag) | Expertos NVFP4 (4 bits); referencia de benchmarks frente a BF16 |
| TheDrummer/Orion-26B-A4B-v1.1 | BF16 (checkpoint) | No disponible | No disponible | Sin tag de licencia | Fuente del finetune; maxima fidelidad, mayor requisito de memoria |
| google/gemma-4-26B-A4B-it | No disponible | No disponible | No disponible | No disponible | Base original; tambien origen del drafter assistant (apache-2.0) |

## Limitaciones y advertencias

- Licencia `other` sin tag de licencia en el repositorio base TheDrummer/Orion-26B-A4B-v1.1; los terminos aplicables deben revisarse en la pagina del autor y en la base google/gemma-4-26B-A4B-it antes de cualquier uso comercial.
- La cuantizacion introduce divergencia respecto a BF16 (el hermano de 4 bits reporta 96,25% de acuerdo top-1 y KLD 0,0293); aunque MXFP8 deberia ser mas fiel, no hay medidas publicadas propias.
- Dependencia de hardware Blackwell: MXFP8 E4M3 con escalas UE8M0 es nativo en sm_120; en GPUs anteriores el soporte y el rendimiento pueden diferir o no estar disponibles.
- En tarjetas de 16 GB parte de los expertos se sirve desde RAM, con impacto esperado en latencia y throughput (no cuantificado).
- Requiere el motor Basalt; no hay rutas de despliegue documentadas en vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinacion y sesgos heredados del modelo base y del finetune, no evaluados en la informacion disponible.
- Idiomas soportados no declarados; capacidades de tool calling y agentes no confirmadas en la informacion disponible.
- El drafter por defecto es `google/gemma-4-26B-A4B-it-assistant` (apache-2.0); si se combina con otro, la aceptacion de decodificacion especulativa puede caer, afectando solo a la velocidad.
- Repositorio muy reciente (0 descargas, 0 likes) sin validacion comunitaria; conviene medir calidad y rendimiento en el propio entorno antes de producción.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Chadwarden/TheDrummer_Orion-26B-A4B-v1.1-MXFP8-F8-basalt
- Modelo base: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Motor y conversor Basalt: https://github.com/jesdga95/basalt
- Pack NVFP4 hermano: https://huggingface.co/geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt
