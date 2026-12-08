# CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2

## Resumen

Qwen3.8-Flash-Next-M3TiS-v2 es un empaquetado de inferencia del modelo Qwen3.8-Flash-Next de Alibaba Qwen, preparado por el usuario CanadaApollo6 para el motor M3TiS. No se trata de un modelo nuevo ni de un reentrenamiento: el autor reorganiza los tensores ya cuantizados por turboderp a 2,68 bpw en formato EXL3, moviendo las trellises de los expertos enrutados a un fichero propio (`experts.m3tis`) y conservando el resto de pesos byte a byte en safetensors. El objetivo es que el motor no tenga que construir el pack de expertos en el primer arranque.

El modelo base es un MoE de aproximadamente 125.000 millones de parametros totales que activa unos 6.000 millones por token, con arquitectura hibrida que combina capas de atencion, capas Gated DeltaNet, hiperconexiones, expertos compartidos y una capa MTP (multi-token prediction). Incorpora ademas una torre de vision y una tabla de embeddings n-gram PLE de 48,28 GiB orientada a la prediccion especulativa.

La relevancia de este bundle es practica: permite ejecutar un MoE de 125B en una unica RTX 3090 de 24 GiB de VRAM, apoyandose en cache de expertos en RAM de sistema (hasta 38 GiB reservados) y lectura desde NVMe. El coste es un contexto limitado a 32.768 tokens, inferencia solo de texto en el motor actual y una huella en disco de 92 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: atencion + Gated DeltaNet, hiperconexiones, expertos compartidos, capa MTP y torre de vision |
| Parametros totales | 3.681.934.848 en los safetensors del bundle (el modelo base declara unos 125.000 millones) |
| Parametros activos | Aproximadamente 6.000 millones por token (modelo base) |
| Longitud de contexto | 32.768 tokens (limite del motor M3TiS) |
| Tipos de cuantizacion | EXL3 a 2,68 bpw; expertos enrutados a 2,5 bpw (40 capas) y 3 bpw (8 capas); tabla PLE n-gram sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | safetensors (dos shards) + pack propietario `experts.m3tis` (`M3TISPK3`) + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un mixture-of-experts con 48 capas y 512 expertos enrutados por capa, segun la estructura del pack incluido. Combina bloques de atencion clasica con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente), hiperconexiones entre capas, expertos compartidos siempre activos y una capa MTP para decodificacion multi-token. La torre de vision y los preprocesadores de imagen y video estan presentes en los shards, aunque el motor M3TiS ejecuta el modelo solo como texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo original. Lo que si documenta el autor es el proceso de cuantizacion: turboderp genero un checkpoint EXL3 de 2,68 bpw (revision `2.68bpw_h6_ng8`) que incluye la tabla PLE n-gram; CanadaApollo6 solo reagrupa los tensores, moviendo las trellises de expertos enrutados al pack `experts.m3tis` y dejando el resto de tensores con su dtype, forma y bytes originales. La innovacion tecnica del bundle es ese desacople entre el almacenamiento de expertos y el resto de pesos, que permite cachear expertos en RAM y leerlos desde disco bajo demanda.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-Flash-Next, aunque sin datos de benchmarks publicados en este bundle.
- Generacion de codigo: capacidad esperable del modelo base, no verificada en esta ficha.
- Procesamiento de imagen y video en teoria: los pesos de vision y los preprocesadores estan incluidos, pero el motor M3TiS actual solo ejecuta texto.
- Prediccion especulativa mediante la tabla PLE n-gram y la capa MTP presentes en los shards.
- Soporte multilingue: no disponible (no se declaran idiomas).
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran tamano en hardware de consumo: el bundle permite servir Qwen3.8-Flash-Next en una RTX 3090 con 24 GiB de VRAM, usando cache de expertos en RAM (hasta 38 GiB) y lectura desde NVMe, lo que hace viable experimentar con un modelo de 125B sin acceso a A100/H100.
- Prototipado de asistentes conversacionales: el servidor local de M3TiS expone una API en `http://127.0.0.1:8080` y un modo chat en terminal, adecuado para iterar sobre prompts y plantillas de chat con contexto de hasta 32.768 tokens.
- Evaluacion de cuantizaciones EXL3: util para investigadores que quieran medir la perdida de calidad de 2,68 bpw frente al modelo original en tareas de razonamiento o generacion, con un checkpoint ya empaquetado y listo para cargar.
- Pruebas de decodificacion especulativa: la tabla PLE n-gram y la capa MTP permiten experimentar con aceleracion de generacion en el motor M3TiS.
- Entornos con RAM limitada y almacenamiento NVMe rapido: el diseno de cache de expertos bajo demanda encaja en estaciones de trabajo con 64 GiB de RAM y SSD NVMe, sin necesidad de GPU de datacenter.
- Desarrollo y depuracion de motores de inferencia: el bundle sirve como caso de prueba para builds de M3TiS que aceptan packs sin trellises en los shards, y documenta el error tipico de versiones antiguas (`missing tensor: model.language_model.layers.0.mlp.experts.0.gate_proj.trellis`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GiB (RTX 3090) segun la configuracion de referencia del autor.
- RAM de sistema: 64 GiB en la estacion de referencia; el catalogo reserva hasta 38 GiB para la cache de expertos.
- Almacenamiento: 92 GiB en NVMe para el bundle completo; el repositorio en Hugging Face ocupa 144,8 GB.
- GPU recomendadas: NVIDIA RTX 3090 como minimo documentado; no se indican otras GPU compatibles.
- Sistema operativo: Linux.
- Cabe en GPU de consumo: si, en RTX 3090, con apoyo de RAM y NVMe para los expertos no cacheados.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-M3TiS-v2 | ~125B (3,68B en safetensors del bundle) | ~6B | 32.768 | EXL3 2,68 bpw | Qwen Community 1.0 | M3TiS en RTX 3090 |
| Qwen/Qwen3.8-Flash-Next (original) | ~125B | ~6B | no disponible | BF16/FP16 | Qwen Community 1.0 | Multi-GPU de datacenter |
| turboderp/Qwen3.8-Flash-Next-exl3 | ~125B | ~6B | no disponible | EXL3 2,68 bpw | Qwen Community 1.0 | ExLlamaV3 / EXL3 |

La comparativa se limita al ecosistema del propio modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El motor M3TiS ejecuta el modelo solo como texto: la torre de vision y los preprocesadores estan incluidos pero no se usan.
- Contexto limitado a 32.768 tokens, muy por debajo de lo habitual en modelos de esta clase.
- Requiere una build de M3TiS que acepte packs sin trellises en los shards; versiones antiguas fallan al cargar.
- Dependencia de NVMe para leer expertos no cacheados: el rendimiento dependera de la velocidad del disco.
- La cuantizacion a 2,68 bpw puede degradar la calidad respecto al modelo original; no hay datos publicados que cuantifiquen esa perdida.
- Riesgo de alusiones y sesgos: no hay informacion sobre evaluaciones de sesgo o alucinacion del modelo base en esta ficha.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- Licencia Qwen Community License 1.0: conviene revisar sus terminos antes de uso comercial, ya que impone condiciones especificas distintas de una licencia permisiva.
- El autor del bundle no es el desarrollador del modelo; la responsabilidad sobre los pesos originales recae en Qwen.
- Repositorio con muy poca traccion (46 descargas, 0 likes) y creado recientemente: menor garantia de mantenimiento.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint EXL3 de turboderp (revision `2.68bpw_h6_ng8`): https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/d660113325e1eba20e760a9063580139bdbdfc22
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Licencia Qwen Community 1.0: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2/blob/main/LICENSE
