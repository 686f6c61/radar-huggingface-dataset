# Abdelkareem/muaalem-fastconformer-base-v1-litert-opt

## Resumen

muaalem-fastconformer-base-v1-litert-opt es un conjunto de exportaciones optimizadas en formato LiteRT (`.tflite`) del modelo de reconocimiento automatico del habla (ASR) obadx/muaalem-fastconformer-base-v1, especializado en recitacion del Coran en arabe. Lo publica el usuario Abdelkareem y su proposito es ofrecer variantes listas para desplegar en dispositivos moviles y navegador con latencia reducida, manteniendo la precision del modelo original.

El modelo base emplea una arquitectura FastConformer (familia Conformer con atencion y convoluciones) orientada a inferencia en streaming, con una cabeza de salida que produce fonemas. Sobre esa base, este repositorio aplica optimizaciones de grafo: sustitucion de convoluciones identidad por operaciones GATHER en INT16, fusion de particiones XNNPACK, eliminacion de transposiciones no operativas y cuantizacion INT8 e INT4 de los pesos del encoder.

La relevancia actual reside en que demuestra un flujo de despliegue edge para ASR arabe coranico: los ficheros van desde 151 KB (procesador) hasta 110 MB (encoder INT8) o 60 MB (encoder INT4), con contratos de entrada/salida documentados y metricas de velocidad medidas en Chrome WASM y Android. La licencia Apache 2.0 facilita su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer optimizado para streaming) exportado a LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por tramas) |
| Tipos de cuantizacion | float32 (procesador), INT8 (encoder), INT4 (encoder) |
| Idiomas soportados | arabe (recitacion coranica) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, variante de Conformer que combina atencion multi-cabeza con convoluciones depthwise y reduccion de la resolucion temporal para abaratar el coste en secuencias largas. Esta disenado para ASR en streaming y produce una secuencia de fonemas como salida (cabeza `phonemes`). El repositorio no documenta el numero de parametros, los datos de entrenamiento ni si hubo etapas de ajuste supervisado adicionales; solo se indica que deriva del modelo obadx/muaalem-fastconformer-base-v1.

Las innovaciones tecnicas documentadas son de optimizacion de inferencia, no de entrenamiento. El procesador `processor_step4_f32.tflite` sustituye una convolucion identidad de 512x512 (1,05 MB) por una operacion GATHER indexada en INT16, con resultado bit-exacto y entre 3,3 y 3,9 veces mas rapido. Los encoders INT8 e INT4 implementan un contrato de cache KV real (5 entradas / 6 salidas) con una unica particion XNNPACK, reducen las MAC FLOPs de 4,27 a 2,86 GFLOPs (un 33 %) y eliminan 136 transposiciones no operativas en las variantes drop-in.

## Capacidades

- Reconocimiento automatico del habla en arabe centrado en recitacion coranica, con salida en forma de secuencia de fonemas.
- Inferencia en streaming mediante cache KV explicita, adecuada para audio continuo por tramas.
- Variantes drop-in (4 entradas / 5 salidas) para reemplazar directamente el modelo original sin cambiar el contrato de integracion.
- Variantes con cache KV real (5 entradas / 6 salidas) para decodificacion incremental mas eficiente.
- Ejecucion en navegador (Chrome WASM) y en Android mediante XNNPACK.
- No se documentan capacidades de tool calling, agentes, vision, audio multimodal ni modo de razonamiento extendido.

## Casos de uso

- Aplicaciones moviles de correccion de recitacion: el encoder INT4 de 60 MB permite incluir el modelo en una app Android y evaluar la pronunciacion de fonemas en tiempo real con un consumo de memoria reducido en 110 MB respecto a INT8.
- Herramienta web de practica de recitacion: el encoder INT8 con 1,48x de aceleracion en Chrome WASM 4T permite ejecutar la inferencia en el navegador sin servidor, usando el procesador de 151 KB como preprocesado.
- Verificacion automatizada en plataformas de aprendizaje del Coran: el modelo compara la secuencia de fonemas producida con la esperada para detectar errores de articulacion, con una tasa de error de fonemas del 0,0000 % en las 10 suras de prueba para INT8.
- Transcripcion por lotes de grabaciones de recitacion en servidores modestos: la variante drop-in INT8 mantiene el contrato original y reduce operaciones, lo que simplifica la sustitucion en pipelines existentes.
- Investigacion en ASR de arabe clasico: sirve como linea base reproducible en LiteRT para comparar tecnicas de cuantizacion y optimizacion de grafos sobre un modelo FastConformer.
- Despliegue embebido con presupuesto de almacenamiento ajustado: el encoder INT4 de 60 MB cabe en dispositivos con poca flash y alcanza 38x tiempo real (13,66 ms minimo) en un SoC Android SM6650.
- Prototipado rapido de interfaces de voz offline: la combinacion procesador + encoder INT8 (110 MB) ofrece un paquete completo sin dependencias de red.

## Benchmarks y rendimiento

Los datos publicados en la model card son de eficiencia y de tasa de error de fonemas (PER) sobre 10 suras no vistas de Juz Amma (3.799 fonemas de referencia):

| Variante | Tamano | PER | Aceleracion | Notas |
|---|---:|---:|---|---|
| `processor_step4_f32` | 151 KB | bit-exacto | 3,3x-3,9x | Sustituye conv identidad 512x512 por GATHER INT16 |
| `encoder_step4_kv_int8` | 110,0 MB | 0,0000 % (0/3.799) | 1,48x Chrome WASM 4T; 2,13x Android SM6650 4T | Recomendado por defecto; 1 particion XNNPACK; -33 % MAC FLOPs |
| `encoder_step4_kv_int4` | 60,0 MB | 0,158 % (6/3.799) | 13,66 ms minimo (38x tiempo real) en SM6650 | Modo Lite opcional; -110 MB de RAM movil |
| `encoder_step4_dropin_int8` | 110,1 MB | no disponible | no disponible | -889 operaciones, 136 transposiciones eliminadas |
| `encoder_step4_dropin_int4` | 60,1 MB | no disponible | no disponible | Version drop-in 2x mas pequena |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder INT8 ocupa 110 MB en disco y el INT4 60 MB; el INT4 ahorra unos 110 MB de RAM movil respecto al INT8 segun la model card.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU con XNNPACK y para WebAssembly en navegador.
- Cabe en GPU de consumo: el modelo es lo bastante pequeno para cualquier GPU moderna, aunque las metricas publicadas son de CPU (Android SM6650) y WASM, no de GPU.
- Opciones de despliegue: LiteRT / TFLite Interpreter con delegado XNNPACK, Chrome WASM con 4 hilos, Android con 4 hilos.
- Latencia y throughput: 13,66 ms minimo por paso en Android SM6650 con INT4 (38x tiempo real); aceleracion de 2,13x (INT8, Android) y 1,48x (INT8, Chrome WASM 4T) frente a la referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muaalem-fastconformer-base-v1-litert-opt (INT8) | no disponible | streaming | PER 0,0000 % en 10 suras de prueba | Apache 2.0 | Hugging Face (LiteRT) |
| obadx/muaalem-fastconformer-base-v1 | no disponible | streaming | referencia del anterior | no disponible | Hugging Face |
| Whisper (variantes pequenas) | 39M-244M | 30 s de audio | no comparable en arabe coranico | MIT | Hugging Face, multiples formatos |
| Wav2Vec2 / MMS arabe | no disponible | audio completo | no disponible | Apache 2.0 / CC-BY-NC | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta especializado en arabe coranico; su rendimiento en arabe dialectal o en otros idiomas no esta documentado y probablemente sea deficiente.
- La salida es una secuencia de fonemas, no texto ortografico; se requiere un paso de conversion posterior para obtener transcripcion legible.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de voces o recitacion no estandar; las metricas PER solo cubren 10 suras de Juz Amma.
- Las variantes drop-in no publican metricas de precision; solo las variantes KV incluyen PER medido.
- La cuantizacion INT4 introduce un PER del 0,158 %, aceptable para muchas aplicaciones pero no identico al modelo en float.
- No se documentan sesgos especificos, pero al entrenarse sobre recitacion coranica puede tener un sesgo hacia ese estilo de habla.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base obadx/muaalem-fastconformer-base-v1, que no se detalla en la informacion disponible.
- El repositorio no incluye pipeline declarado en Hugging Face ni ejemplos de codigo de integracion; el contrato de entradas y salidas debe consultarse en la model card.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Abdelkareem/muaalem-fastconformer-base-v1-litert-opt
- Modelo base: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Documentacion de LiteRT: https://ai.google.dev/edge/litert
- Documentacion de XNNPACK: https://github.com/google/XNNPACK
