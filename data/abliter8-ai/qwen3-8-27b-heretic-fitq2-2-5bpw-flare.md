# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE es un paquete de cuantizacion publicado por `abliter8-ai`, derivado a su vez del checkpoint cuantizado `Qwen3.8-27B-Heretic-FITQ2-2.5bpw`, que parte de un modelo Qwen3.8 de 27B de parametros. El nombre indica una asignacion de 2,5 bits por peso (bpw) mediante el esquema propietario FITQ2 (573 proyecciones cuantizadas) y una capa adicional denominada FLARE/HyperFlare que se distribuye como kit de integracion.

Se trata de un lanzamiento de tipo "kit de integracion": el repositorio no contiene solo pesos en safetensors, sino tambien una extension CUDA, codigo fuente y parches de receta compilados para ejecutar la codificacion nativa HyperFlare de las proyecciones FITQ2. Los pesos nativos ocupan 12,462 GiB, lo que permite plantear inferencia de un modelo de 27B en GPU de consumo, a costa de una reconstruccion aproximada de las proyecciones cuantizadas.

Su relevancia es experimental: el autor advierte explicitamente de que solo se ha verificado la comparacion B200 de las tres proyecciones citadas frente a una reconstruccion FP64, y que la generacion completa y el throughput de HyperFlare siguen sin verificar. No hay datos publicados de licencia, idiomas, pipeline ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como `qwen3_5`; cuantizacion FITQ2 con integracion HyperFlare) |
| Parametros totales | 5.414.553.600 segun metadatos del Hub; el nombre del modelo indica un base de 27B (discrepancia no aclarada por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ2 a 2,5 bpw (573 proyecciones FITQ2) con codificacion nativa HyperFlare/FLARE; pesos en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repo 13,4 GB; pesos nativos 12,462 GiB) |

## Arquitectura y entrenamiento

El repositorio es un derivado de cuantizacion, no un modelo entrenado desde cero. La model card solo describe la capa de compresion: 573 proyecciones FITQ2 almacenadas con una asignacion de 2,5 bits por peso y una codificacion nativa HyperFlare. El paquete incluye el checkpoint padre, una extension CUDA, codigo fuente y parches de receta, lo que sugiere que la decodificacion de los pesos FITQ2 no se realiza con kernels genericos de tipo GGUF o EXL3, sino con el kernel propio del kit.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre tecnicas de alineamiento como RLHF o DPO. El checkpoint base presenta el sufijo "Heretic", propio de variantes modificadas para reducir rechazos, pero el autor no documenta el procedimiento aplicado. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal. El autor advierte de que la codificacion nativa puede alterar la calidad, y de que la perplejidad y las puntuaciones KL del checkpoint padre no son aplicables a este paquete.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.8.
- Razonamiento y resolucion de problemas: no documentado en esta ficha, disponible solo a traves del comportamiento del modelo base.
- Generacion de codigo y matematicas: no documentado en esta ficha.
- Tool calling / function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingues: no documentadas; el campo de idiomas aparece vacio.
- Vision o audio: no disponible.
- Capacidad especial del paquete: ejecucion de proyecciones FITQ2 mediante la extension CUDA HyperFlare incluida en el repositorio, con verificacion de integridad por `SHA256SUMS`.

## Casos de uso

- Evaluacion de esquemas de cuantizacion agresiva: el paquete sirve para medir la perdida de calidad de 573 proyecciones comprimidas a 2,5 bpw frente al checkpoint padre, usando perplejidad y divergencia KL propias, dado que las del padre no son validas aqui.
- Investigacion de kernels CUDA personalizados: la extension HyperFlare y el codigo fuente permiten estudiar la decodificacion nativa de pesos FITQ2 en B200 y comparar con reconstruccion FP64 en atencion, feed-forward y cabeza de salida.
- Despliegue experimental en GPU de consumo: con 12,462 GiB de pesos nativos, el modelo puede cargarse en tarjetas de 16 GB o 24 GB dejando margen para buffers de ejecucion y cache KV, siempre que se compile la extension CUDA.
- Pruebas de regresion de cuantizacion en pipelines de investigacion: los `SHA256SUMS` y los parches de receta permiten reproducir el entorno de evaluacion y comparar resultados entre ejecuciones.
- Punto de partida para re-cuantizaciones derivadas: el formato safetensors facilita la conversion a otros esquemas o su fusion con adaptadores, aunque el autor no documenta el procedimiento.
- Validacion de integridad de artefactos en produccion interna: el flujo `sha256sum -c SHA256SUMS` en el directorio de descarga es un paso verificable antes de desplegar el modelo en un entorno de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comparacion en B200 de tres componentes (la primera entrada de atencion, una proyeccion feed-forward y la cabeza de salida) frente a reconstruccion FP64, sin cifras publicadas en la model card. La generacion completa y el throughput de HyperFlare se declaran explicitamente sin verificar.

## Requisitos de hardware

- VRAM estimada: 12,462 GiB solo para los pesos nativos; hay que sumar buffers de ejecucion, el kernel CUDA y la cache KV, por lo que el minimo practico se situa por encima de 13-14 GiB.
- GPU recomendadas: el autor cita pruebas en B200; para ejecucion cotidiana son razonables GPU con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A10G, L4 24 GB).
- Consumer GPU: cabe en tarjetas de 16 GB con margen ajustado y en tarjetas de 24 GB (RTX 3090, RTX 4090) con holgura para cache KV.
- Opciones de despliegue: no disponibles. El paquete no menciona vLLM, llama.cpp, Ollama ni TGI; la decodificacion depende de la extension CUDA HyperFlare incluida, y no se indica si existe soporte en runtimes estandar.
- Latencia y throughput: no disponibles; el autor indica que el throughput de HyperFlare no ha sido verificado.

## Comparativa con modelos similares

| Aspecto | Este paquete (FITQ2 2,5 bpw) | Checkpoint padre (`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw`) | Otros esquemas de cuantizacion de 27B | `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE` |
|---|---|---|---|---|
| Parametros | 5.414.553.600 (metadatos del Hub) | No disponible | No disponible | 5.414.553.600 |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Rendimiento | Sin verificar (solo comparativa FP64 en tres proyecciones) | Puntuaciones de perplejidad y KL propias, no transferibles segun el autor | No disponible | Sin verificar |
| Licencia | No disponible | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio de 13,4 GB | Disponible en el Hub | No disponible | Disponible en el Hub |

No se dispone de datos de terceros que permitan una comparativa cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- La codificacion nativa FITQ2 puede degradar la calidad respecto al padre; el autor lo advierte explicitamente y recomienda no extrapolar las metricas del checkpoint original.
- La generacion completa y el throughput de HyperFlare no estan verificados; solo hay pruebas puntuales de tres proyecciones frente a FP64.
- El codigo de inferencia depende de una extension CUDA propia, lo que limita portabilidad a otros backends y a hardware no NVIDIA.
- Licencia no especificada: no se puede garantizar ni asumir uso comercial.
- No se documentan idiomas soportados, por lo que no hay base para asumir cobertura multilingue.
- No se documenta la longitud de contexto; cualquier uso con ventanas largas requiere verificacion empírica.
- Discrepancia no resuelta entre el nombre del modelo (27B), el tamaño del repositorio (13,4 GB) y los parametros de metadatos (5,41B); conviene inspeccionar la configuracion antes de dimensionar hardware.
- El sufijo "Heretic" implica modulaciones no documentadas sobre el modelo base, con posibles efectos de sesgo no caracterizados.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- Cero descargas y cero likes en el momento de la ficha; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-FLARE
- Checkpoint padre: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Documento de pruebas de proyeccion citado por el autor: `side-consumer/RELEASE_README.md` (dentro del propio repositorio)
- Otros enlaces relevantes (paper, blog, demo): no disponible
