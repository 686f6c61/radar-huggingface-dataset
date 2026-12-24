# jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202

## Resumen
WARMIND-1214 Lossless CSF TP2 Offload DUO (v3.5) es un paquete de inferencia empaquetado en el repositorio de Hugging Face `jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202`, construido sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y su variante previa `jcartu/WARMIND-1214`. No es un modelo entrenado desde cero, sino una cuantizacion y configuracion de despliegue que conserva los pesos expertos originales en formato `MXFP4-CSF` con firma Ed25519 y los organiza para ejecutarse en dos GPU SM120 (Blackwell, 96 GB cada una) con offload a RAM.

El repositorio ocupa 818,4 GB y declara un pipeline `image-text-to-text` con soporte nativo de vision, lo que indica que el modelo base es multimodal. La propuesta tecnica se centra en tres elementos: conmutacion por peticion de un modo de direccionamiento (`steering_scale`) que evita rechazos y aisla la cache de prefijos, circuitos de guardarrail activables bajo demanda (`atlas_stir_scale` y `atlas_stir_tool`), y un pool de expertos con offload jerarquico VRAM+RAM sin paginacion a NVMe.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamano en una estacion de trabajo de dos GPU consumer/prosumer con 256 GB de RAM, manteniendo la precision original de los expertos y una ventana de contexto de hasta 1.048.576 tokens segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion MLA y kernels especificos SM120, segun la model card; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del Hub figura sin verificar y el autor indica que no debe inferirse el tamano de los pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1,05 M) segun la model card |
| Tipos de cuantizacion | MXFP4-CSF (expertos, 100 % lossless), pesos en 8 bits; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors; runtime propio `flare` (v0.7.8 o superior) |
| Libreria | flare |
| Repositorio | 818,4 GB, 179 archivos |
| Tamano del pool segun model card | 479,94 GiB en `@main`, `@gb202` y `@v3.5` |
| Pipeline | image-text-to-text (vision multimodal) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y jcartu/WARMIND-1214 |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE con atencion multi-head latente (MLA) y un indexador DSA, segun las notas de contribucion de la model card. El autor indica que el modelo no se reentrena: el repositorio es una cuantizacion y un empaquetado de despliegue del modelo base DeepSeek-V4.1-Flash-1214. Los pesos expertos se almacenan en `MXFP4-CSF` y la model card afirma que el proceso es "100 % lossless" con 0 % de perdida de cuantizacion, con firma Ed25519 verificable.

Las innovaciones tecnicas descritas por el autor son tres y estan integradas en el core `TP=2`:

- **Steering por peticion (`steering_scale`)**: un interruptor que comprueba si el modelo esta a punto de rechazar una peticion y guia los expertos especialistas relevantes. La model card reporta que reduce Refusal-100 de 90/100 a 0/100, alcanza 100 % de cumplimiento en XSTest (0/250 de rechazos excesivos frente a 2/250 en stock) y viene acompanado de aislamiento de cache de prefijos por parametro, con 0/0 de contaminacion.
- **Guardarrailes activables (`atlas_stir_scale` y `atlas_stir_tool`)**: tres circuitos de steering compilados en la ultima capa del decoder, tras un kernel de salida temprana que no ejecuta calculo cuando no se invoca. Incluye valores `1` para verificar simbolos de codigo, `2` para romper bucles de depuracion y `3` para corregir premisas falsas del usuario.
- **Pool de expertos con offload jerarquico**: `Flare v0.7.8` planifica automaticamente un pool caliente de 157,65 GiB en VRAM y un pool frio de 140,54 GiB fijado en DDR5, cubriendo el 100 % de 268,95 GiB de extensiones de expertos, con cache de filas Engram respaldada en disco.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el material disponible; corresponden al modelo base DeepSeek-V4.1-Flash-1214 y no estan detallados aqui.

## Capacidades
- Generacion de texto y razonamiento, con soporte de modo thinking mediante etiquetas think en el modelo base.
- Entrada multimodal de imagen y texto con `--image-concurrency 4` activado de forma nativa en el core firmado `TP=2`; la model card reporta 12/12 en vision.
- Multi-step reasoning y ejecucion autonoma de tareas largas, segun los casos de uso descritos por el autor.
- Activacion por peticion de circuitos de steering para verificar simbolos de codigo, salir de bucles de depuracion y corregir premisas falsas del usuario.
- Coexistencia en el mismo equipo de una sesion stock y una sesion con steering, aisladas en la cache de prefijos.
- Soporte de `core_parameters` para cambiar el comportamiento sin recargar el modelo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso
- **Despliegue de un modelo MoE de gran tamano en una estacion de dos GPU de 96 GB**: el pool con offload a RAM permite ejecutar el modelo completo sin paginacion a NVMe. La model card reporta 101-105 tok/s de decodificacion en single-user, planos de 0K a 128K de contexto.
- **Servicio con concurrencia moderada**: con `C=8` el agregado de decodificacion alcanza 268,6 tok/s y el prefill a 128K llega a 7.878 tok/s, adecuado para un servidor de uso interno o un equipo de investigacion.
- **Atencion con contexto muy largo**: la ventana de 1.048.576 tokens permite cargar documentos extensos, historiales o codigo de proyectos completos sin truncar; el rendimiento de decodificacion se mantiene segun el autor hasta 128K.
- **Aplicaciones multimodales**: el pipeline `image-text-to-text` y la concurrencia de imagen de 4 permiten procesar lotes pequenos de imagenes con preguntas de texto en una sola instancia, por ejemplo revision de capturas, pantallas o diagramas.
- **Agentes de codigo autonomos con sesiones largas**: la capacidad de activar `atlas_stir_tool = 1` o `2` en turnos concretos permite verificar simbolos y romper bucles sin alterar la generacion normal, lo que encaja con tareas de depuracion que duren muchas iteraciones.
- **Comparacion A/B de comportamiento con steering**: un equipo puede mantener la sesion stock y la sesion con `steering_scale` separadas en cache de prefijos y evaluar sobre la misma instancia, util para validar efectos de modo antes de ponerlo en produccion.
- **Analisis asistido con correccion de premisas**: activar `atlas_stir_tool = 3` en preguntas que contengan afirmaciones erroneas para que el modelo discuta la premisa en lugar de complacer al usuario.

## Benchmarks y rendimiento
La model card ofrece cifras de comportamiento de los modos de steering y de rendimiento de inferencia, no de benchmarks estandar de conocimiento general.

| Metrica | Stock | Con steering | Nota |
|---|---|---|---|
| Refusal-100 | 90/100 | 0/100 | Segun la model card |
| XSTest (cumplimiento seguro) | 2/250 rechazos excesivos | 0/250 | |
| GPQA Diamond (198Q, 65K) | 90,91 % | 91,41 % | +0,50 pp |
| Deriva respecto a stock con `steering_scale = 0.0` | 0,000000 | — | |
| Contaminacion de cache de prefijos | 0/0 | 0/0 | |
| Pruebas benignas | 20/20 | 20/20 | |
| Vision multimodal nativa | 12/12 | 12/12 | |

Rendimiento reportado de inferencia en `2x 96 GB` SM120 con 256 GB de RAM:

| Metrica | Valor |
|---|---|
| Decodificacion single-user | 101-105 tok/s, plana de 0K a 128K |
| Decodificacion agregada `C=8` | 268,6 tok/s |
| Prefill a 128K | 7.878 tok/s |
| Paginacion de expertos a NVMe | 0 |

Resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar: no disponibles en la informacion proporcionada.

## Requisitos de hardware
- **Configuracion de referencia**: dos GPU SM120 (RTX PRO 6000 Blackwell de 96 GB) con 256 GB de RAM. El autor no describe otra configuracion como soportada para v3.5.
- **Uso de memoria por el pool de expertos**: 157,65 GiB en VRAM y 140,54 GiB fijados en DDR5 dentro del pool total de 268,95 GiB de extensiones de expertos.
- **VRAM estimada para inferencia**: no disponible como cifra independiente; el dato anterior corresponde al pool planificado por Flare y no incluye otras estructuras como atencion.
- **GPU consumer**: no hay indicacion de que quepa en una GPU consumer individual; el requisito declarado son dos GPU de 96 GB.
- **Opciones de despliegue**: runtime `flare` v0.7.8 o superior con `flare run`; vLLM, llama.cpp, Ollama y TGI no aparecen en la documentacion disponible.
- **Latencia y throughput estimados**: segun la model card, 101-105 tok/s en single-user, 268,6 tok/s agregados con `C=8` y 7.878 tok/s de prefill a 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-1214 Lossless CSF TP2 Offload DUO v3.5 | No disponible | 1.048.576 | MIT | Hub de Hugging Face (runtime `flare`) | Requiere 2x 96 GB + 256 GB RAM; ofrece modos de steering |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | MIT | Hub de Hugging Face | Modelo base del que parte la cuantizacion; no incluye los modos de steering ni el empaquetado de offload |
| jcartu/WARMIND-1214 | No disponible | No disponible | No disponible | Hub de Hugging Face | Variante previa del mismo autor, referenciada como base |

Otras alternativas de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- **Alcance del recuento de parametros**: el Hub advierte de que el recuento de parametros no esta verificado y pide no inferir el tamano de los pesos ni la VRAM a partir de el; cualquier dimension util debe tomarse de la model card o de mediciones propias.
- **Requisito de hardware muy especifico**: el despliegue declarado exige `2x 96 GB` SM120 y `256 GB` de RAM; no es portable a configuraciones estandar sin validacion.
- **Dependencia de runtime propietario**: el modelo usa la libreria `flare` (v0.7.8 o superior) y no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Efectos del steering sobre la seguridad**: el modo `steering_scale` reduce los rechazos a 0/100 en las pruebas del autor; en produccion debe revisarse si ese comportamiento encaja con las politicas de contenido del servicio, porque modifica la tendencia del modelo a rechazar.
- **Licencia**: MIT segun el Hub y la model card, lo que permite uso comercial; la documentacion no detalla condiciones adicionales sobre los artefactos de cuantizacion.
- **Idiomas no declarados**: no hay lista de idiomas soportados; no se puede asumir calidad en castellano sin evaluacion propia.
- **Riesgo de alucinacion**: no disponible en la informacion proporcionada; aplicar las precauciones habituales de un modelo de generacion multimodal.
- **Sesgos**: no disponibles en la informacion proporcionada.
- **Trazabilidad de los kernels optimizados**: varias mejoras de rendimiento (kernels SM120, DSMEM, MLA prefill) se describen como resultado de contribuciones de terceros y no se acompanan de resultados reproducibles independientes en el material disponible.
- **Estado del proyecto**: el autor etiqueta la version como "Black Armory" y pide pruebas y comentarios, lo que sugiere un estado de desarrollo activo y cambios entre versiones (`@main`, `@gb202`, `@v3.5`, `@v2.0-duo`, `@v1.0-duo`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-Lossless-CSF-TP2-Offload-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante previa del autor: https://huggingface.co/jcartu/WARMIND-1214
- Imagen de portada citada en la model card: ./assets/hero.png (ruta relativa dentro del repositorio)
- Papers, blogs, repositorios de codigo o demos adicionales: no disponibles en la informacion proporcionada.
