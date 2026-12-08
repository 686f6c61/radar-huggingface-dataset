# local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE

## Resumen

DeepSeek V4.1 Flash 1017 FLARE es un paquete de inferencia firmado y preparado para el runtime nativo Flare, construido a partir del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017`. No se trata de un modelo nuevo entrenado por el autor del repositorio, sino de una redistribucion optimizada de los pesos originales de DeepSeek, empaquetada para servir en cuatro GPU en paralelo de tensor. El modelo subyacente es un transformer de mezcla de expertos (MoE) multimodal, capaz de procesar texto e imagenes, con una ventana de contexto de 1.048.576 tokens.

La relevancia de este repositorio reside en el formato de despliegue: Flare es un runtime escrito en Rust, desarrollado por NVIDIA, que ejecuta paquetes precompilados y firmados directamente sobre la GPU, sin Python ni compilacion en tiempo de ejecucion. Esto permite servir el modelo con una API compatible con OpenAI en configuraciones de hardware locales concretas: cuatro RTX PRO 6000 Blackwell de 96 GB en un solo host (revision `gb202`) o cuatro DGX Spark GB10 distribuidos en cuatro hosts (revision `gb10`). El checkpoint base se distribuye bajo licencia MIT y almacena los pesos de los expertos en MXFP4 con bloques de 32x32 y escalas E8M0.

El repositorio ocupa 1.774,5 GB e incluye pesos preparados, kernels compilados, grafos de ejecucion capturados y metadatos de firma. Es importante subrayar que este formato no es cargable por Transformers, vLLM, SGLang ni llama.cpp: solo funciona con Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 40 capas y 3 capas MTP de borrador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos enrutados + 1 compartido, enrutamiento top-6) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | MXFP4 en pesos de expertos (bloques 32x32, escalas E8M0); escalas CSF comprimidas sin perdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare firmado (`model.safetensors` como metadato primario + ficheros companion direccionados por contenido + `publisher.json`); no compatible con safetensors estandar, GGUF ni otros formatos de vLLM/SGLang/llama.cpp |

Otros datos tecnicos del checkpoint base: anchura oculta de 5.120, 64 cabezas de atencion, vocabulario de 129.280 entradas.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, 64 cabezas de atencion y una capa de experto compartido junto a 384 expertos enrutados con seleccion top-6. Incorpora tres capas MTP (multi-token prediction) que actuan como borradores para decodificacion especulativa, verificada de forma adaptativa por el runtime. Los pesos de los expertos se almacenan en MXFP4 con bloques de 32x32 y escalas E8M0, lo que reduce la huella de memoria del checkpoint.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica explicitamente que no se ha ejecutado una evaluacion exhaustiva de precision del modelo. La aportacion del autor del repositorio es el empaquetado: Flare prepara el checkpoint para cada plataforma, conservando en `gb202` las escalas CSF comprimidas sin perdida y anadiendo en `gb10` escalas CSF en linea, cabezas con pesos en streaming SM121 `.cs` y colectivos de fila RoCEv2 solapados. Cada revision es un paquete TP4 autocontenido y firmado.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de texto e imagen en una misma peticion.
- Vision: acepta imagenes mediante items `image_url` de OpenAI en formato PNG, JPEG o WebP estatico, con cuatro peticiones de imagen simultaneas y un presupuesto de 4.096 tokens visuales por peticion.
- Contexto largo: hasta 1.048.576 tokens por peticion, sujeto a la memoria KV disponible.
- API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`, con endpoint `/v1` y health check en `/health`.
- Servicio concurrente: 32 peticiones simultaneas con prefills en fragmentos de 4.096 tokens.
- Decodificacion especulativa mediante capas MTP con verificacion adaptativa.
- Tablas de embeddings Engram alojadas en RAM del sistema o leidas desde disco local.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y razonamiento agente multi-paso: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o expedientes de cientos de miles de tokens junto con figuras y tablas escaneadas, gracias a la ventana de 1.048.576 tokens y al soporte de imagenes en la misma peticion.
- Revision de codigo sobre repositorios completos: con contexto de un millon de tokens es viable cargar arboles de codigo enteros y plantear preguntas de arquitectura o deteccion de dependencias, siempre que se disponga del hardware TP4 requerido.
- Procesamiento de imagenes medicas o tecnicas en lote: las cuatro peticiones de imagen simultaneas con presupuesto visual de 4.096 tokens permiten clasificar o describir imagenes en pipelines moderados.
- Despliegue on-premise con requisitos de cumplimiento: al ejecutarse sobre hardware local con paquetes firmados y verificacion de firma antes de cargar, encaja en entornos donde los datos no pueden salir de la infraestructura.
- Servicio de API interna compatible con OpenAI: equipos que ya usan el SDK de OpenAI pueden apuntar a `/v1` con el nombre `DeepSeek-V4.1-Flash` sin cambiar el codigo de cliente.
- Prototipado en clústeres DGX Spark: la revision `gb10` permite montar un nodo de inferencia distribuido en cuatro hosts con instalacion via APT y colectivos RoCEv2.
- Investigacion sobre decodificacion especulativa: las capas MTP y la verificacion adaptativa del runtime ofrecen un banco de pruebas para medir aceleracion de decodificacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se ha ejecutado una evaluacion exhaustiva de precision del modelo.

## Requisitos de hardware

- VRAM: los paquetes TP4 requieren cuatro GPU. La revision `gb202` ocupa aproximadamente 515 GB y la `gb10` aproximadamente 490 GB, distribuidos entre las cuatro GPU.
- GPU recomendadas: 4x RTX PRO 6000 Blackwell de 96 GB (SM120) en un solo host x86-64 con Linux, o 4x DGX Spark (GB10, SM121) distribuidos en cuatro hosts.
- GPU de consumo: no es viable en GPU de consumo convencionales; el modelo exige el hardware Blackwell indicado y el formato de paquete Flare.
- Despliegue: exclusivamente mediante el runtime Flare, instalado como paquete APT firmado (`/usr/bin/flare`) en Ubuntu o DGX OS, o mediante la imagen de contenedor `ghcr.io/local-inference-lab/flare:release` con NVIDIA Container Toolkit. No es compatible con vLLM, SGLang, llama.cpp ni Transformers.
- Concurrencia: 32 peticiones simultaneas, prefills de 4.096 tokens y limite de 1.048.576 tokens por peticion sujeto a memoria KV.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 (FLARE, este repo) | MoE, 40 capas, 384+1 expertos top-6 (totales no disponibles) | 1.048.576 tokens | Paquete Flare TP4 firmado | MIT | Hugging Face, requiere 4 GPU Blackwell |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (checkpoint base) | Los mismos | 1.048.576 tokens | Pesos originales del checkpoint | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el paquete solo carga en Flare; no es utilizable con Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y el ecosistema de herramientas.
- Hardware muy especifico: requiere cuatro GPU Blackwell (RTX PRO 6000 o DGX Spark) y no cabe en GPU de consumo.
- Sin evaluacion de precision publicada: la model card declara que no se ha ejecutado una evaluacion exhaustiva, por lo que el rendimiento real en tareas concretas es incierto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Integridad del paquete: la firma cubre el primario y todos los companion; renombrar o mezclar ficheros entre revisiones provoca fallo de verificacion. No deben mezclarse ficheros de revisiones distintas.
- Parametros de muestreo fijados en el paquete: temperatura 1.0, top-p 1.0, top-k desactivado, min-p 0 y penalizacion de repeticion 1.0 por defecto; la concurrencia, el tamano de prefill y el layout de tokens de borrador son propiedades del paquete y no se pueden cambiar sin otro paquete.
- Memoria: el limite de contexto efectivo depende de la memoria KV disponible, no solo del maximo declarado.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base y del runtime Flare por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Configuracion gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb202/README.md
- Configuracion gb10: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb10/README.md
- Runtime Flare (GitHub): https://github.com/NVIDIA/flare-local-inference
- Guia multi-host de Flare: https://github.com/NVIDIA/flare-local-inference/blob/main/docs/multi-host.md
- Referencia de Orbit: https://github.com/NVIDIA/flare-local-inference/blob/main/docs/orbit.md
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
