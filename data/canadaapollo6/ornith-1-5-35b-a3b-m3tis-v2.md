# CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-v2

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) desarrollado por ornith-ai, que activa aproximadamente 3.000 millones de sus 35.000 millones de parametros por token. La ficha que nos ocupa, CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-v2, es un paquete de despliegue preparado por CanadaApollo6 para el motor de inferencia M3TiS, orientado a ejecutar el modelo en una unica GPU de consumo NVIDIA RTX 3090 con 24 GiB de VRAM. El paquete incluye el encoder de vision, un pack de expertos cuantizado en EXL3 a 3 bits y un adaptador lateral opcional Ark-GDN V3 para inferencia de contexto largo.

La relevancia de este bundle reside en su enfoque de ingenieria: combina una cuantizacion agresiva de los expertos enrutados (11,25 GiB en formato `M3TISPK1` a 3 bits uniformes) con los pesos densos en safetensors, permitiendo cargar un modelo de 35B en una GPU consumer. Ademas, el adaptador Ark-GDN, de solo 13,24 MiB, aplica retencion selectiva de KV global (15 %) sobre las 10 capas de atencion completa, dejando intactas las 30 capas recurrentes nativas, lo que habilita contextos de hasta 256K tokens con un consumo de estado y cache KV de 1.471 MiB.

El modelo base procede de ornith-ai/Ornith-1.5-35B-A3B, cuantizado previamente por JRamirez-UAB a 3,00 bpw EXL3, y hereda los pesos fundacionales de Qwen con aviso Apache 2.0. La licencia del checkpoint y de la cuantizacion es MIT. El pipeline declarado es image-text-to-text, lo que confirma su caracter multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido (30 capas recurrentes + 10 capas de atencion completa), con encoder de vision |
| Parametros totales | 35B (nominal); 1.274.045.440 tensores en safetensors del repo |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 262.144 tokens (256K) con adaptador Ark-GDN |
| Tipos de cuantizacion | EXL3 3,00 bpw (expertos enrutados); pesos densos en safetensors; adaptador en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (checkpoint y cuantizacion); pesos Qwen subyacentes bajo Apache 2.0 |
| Formato de pesos | safetensors + pack `experts.m3tis` (`M3TISPK1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un diseno hibrido: 30 capas recurrentes nativas y 10 capas de atencion completa. Activa unos 3.000 millones de parametros de los 35.000 millones totales por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad del modelo completo. Incluye un encoder de vision que habilita la entrada de imagenes junto con texto (pipeline image-text-to-text). El checkpoint upstream dispone de una red MTP (multi-token prediction) que los shards de este bundle omiten deliberadamente.

El bundle M3TiS separa los expertos enrutados en un pack de 11,25 GiB a 3 bits EXL3, mientras que atencion, expertos compartidos, router, embeddings, cabeza de salida, pesos de vision y escalas FP16 de los expertos enrutados permanecen en un unico safetensors denso. El adaptador Ark-GDN V3 es un side-adapter BF16 de 6.886.880 parametros (menos del 0,02 % de 35B) destilado con la herramienta ark-gdn sobre las 10 capas de atencion completa; implementa una rama Gated DeltaNet de coste O(1) para los bloques KV expulsados, con retencion global del 15 %. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat definido en `chat_template.jinja`.
- Comprension de imagenes junto con texto (image-text-to-text) mediante el encoder de vision incluido.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen subyacente (no verificado con benchmarks en esta ficha).
- Inferencia de contexto largo: hasta 256K tokens con el adaptador Ark-GDN habilitado.
- Decodificacion serial a 60,45 tok/s en RTX 3090 a 256K contexto con el adaptador, frente a 19,11 tok/s con KV en BF16.
- Modo de retencion de KV ajustable mediante `--ark-gdn-threshold-scale` para priorizar recall multi-hop sobre velocidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con RTX 3090: el bundle esta disenado para ejecutarse integramente en 24 GiB de VRAM con 64 GiB de RAM de sistema, lo que permite desplegar un asistente privado sin dependencia de la nube.
- Analisis de documentos extensos con imagenes: gracias al encoder de vision y a la ventana de 256K tokens, se pueden procesar informes con graficos y tablas junto con texto largo en una sola pasada.
- Procesamiento de contexto largo con coste de memoria reducido: el adaptador Ark-GDN mantiene el estado y la cache KV en 1.471 MiB a 256K tokens, frente a 5.425 MiB en BF16, lo que hace viable el analisis de repositorios de codigo o transcripciones extensas en hardware consumer.
- Investigacion sobre cuantizacion extrema: el pack EXL3 a 3,00 bpw y el formato `M3TISPK1` sirven como caso de estudio para evaluar la degradacion de calidad al comprimir expertos enrutados a 3 bits.
- Desarrollo y pruebas de motores de inferencia: el bundle esta integrado con el motor M3TiS (`metis pull` / `metis run`) y expone una API local en `http://127.0.0.1:8080`, util para integrar en pipelines de evaluacion.
- Prototipado de aplicaciones multimodales en local: la combinacion de vision, contexto largo y licencia MIT facilita experimentar con casos de uso de imagen-texto sin restricciones de uso comercial.
- Evaluacion de adaptadores de retencion KV: el adaptador Ark-GDN y su `side_adapter_report.json` permiten medir el equilibrio entre velocidad de decodificacion, memoria y recall en tareas de recuperacion multi-hop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos son de inferencia en RTX 3090 a 256K contexto (260.074 tokens de prompt), con decodificacion serial:

| Configuracion de KV | Tokens/s | Estado + cache KV |
|---|---|---|
| Adaptador Ark-GDN V3 | 60,45 | 1.471 MiB |
| KV en BF16 | 19,11 | 5.425 MiB |
| KV WHT-Q4 | 18,17 | 1.958 MiB |

En todas las configuraciones se mantienen los 10.240 expertos en VRAM.

## Requisitos de hardware

- VRAM: 24 GiB recomendados (RTX 3090). El pack de expertos ocupa 11,25 GiB; el resto de pesos densos y el adaptador se suman en el mismo dispositivo.
- RAM de sistema: 64 GiB en la estacion de referencia; el catalogo reserva hasta 1 GiB de RAM de host para la cache de expertos, mas espacio para el loader y el sistema operativo.
- Almacenamiento: 14 GiB en NVMe para el bundle, mas espacio para drafter, adaptador o caches locales.
- GPU recomendadas: NVIDIA RTX 3090 (24 GiB) como referencia; no se documenta soporte para otras GPU en la informacion disponible.
- GPU consumer: si, cabe en RTX 3090. No se confirma compatibilidad con GPUs de menor VRAM.
- Sistema operativo: Linux.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`, `m3tis serve` con `--ark-gdn` y `--max-ctx 262144`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,45 tok/s en decodificacion serial a 256K contexto con Ark-GDN en RTX 3090; 19,11 tok/s con KV BF16 y 18,17 tok/s con WHT-Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (M3TiS v2) | 35B | ~3B | 256K (con Ark-GDN) | MIT | Bundle M3TiS en HF |
| Ornith-1.5-35B-A3B (base ornith-ai) | 35B | ~3B | no disponible | MIT | Checkpoint en HF |
| Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB (JRamirez-UAB) | 35B | ~3B | no disponible | MIT | Cuantizacion EXL3 en HF |
| Ornith-1.5-35B-A3B-DFlash (ornith-ai) | 35B | ~3B | no disponible | MIT | Drafter complementario en HF |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 3,00 bpw de los expertos enrutados puede degradar la calidad frente al checkpoint en precision completa; no se aportan metricas de perplexity ni de benchmarks que lo cuantifiquen.
- El adaptador Ark-GDN aplica retencion global del 15 %, lo que puede reducir el recall en tareas de recuperacion multi-hop; se recomienda bajar `--ark-gdn-threshold-scale` (por ejemplo a 0,85) cuando la precision de recuperacion prime sobre la velocidad.
- El bundle omite la red MTP del modelo upstream, por lo que no se dispone de decodificacion especulativa nativa en este paquete.
- El hardware de referencia es una unica RTX 3090; no se documenta comportamiento en otras GPU, multiples GPU ni GPUs con menos de 24 GiB de VRAM.
- Los idiomas soportados no estan declarados en la model card; no se puede garantizar cobertura multilingue.
- No se documenta soporte de tool calling ni de razonamiento agente multi-paso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT para el checkpoint y la cuantizacion, pero los pesos Qwen subyacentes conservan el aviso Apache 2.0; conviene revisar `LICENSE-Qwen` antes de un uso comercial.
- Dependencia del motor M3TiS: el despliegue esta ligado a `metis` y al formato propietario `M3TISPK1`, lo que limita la portabilidad a otros runners.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/CanadaApollo6/Ornith-1.5-35B-A3B-M3TiS-v2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantizacion EXL3 de JRamirez-UAB: https://huggingface.co/JRamirez-UAB/Ornith-1.5-35B-A3B-EXL3-3.00bpw-24GB
- Drafter DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Herramienta ark-gdn: https://github.com/CanadaApollo6/ark-gdn
