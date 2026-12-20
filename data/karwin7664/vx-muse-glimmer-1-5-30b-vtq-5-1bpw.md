# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw es una cuantizacion de alta precision del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario karwin7664 en formato GGUF con el esquema propietario VTQ (Volta Tensor Quantization). El objetivo es ofrecer una version casi sin perdida (5,125 bits por peso, SQNR medio de 28,37 dB) que quepa integra en memoria de GPU en una unica Tesla V100 de 32 GB, incluyendo el backbone de 30B, el borrador especulativo DFlash-2, la torre de vision en F16 y una ventana de contexto de 32K.

La relevancia practica es que permite ejecutar un modelo vision-lenguaje de 30B en hardware Volta (sm_70) con aceleracion nativa mediante los Tensor Cores FP16 m8n8k4, algo que las cuantizaciones genericas como Q4_K o FITQ-128 no aprovechan. El modelo se distribuye con licencia Apache 2.0 y un motor de inferencia propio, VoltaXceed-Dense v0.1.1, con soporte de decodificacion especulativa y servidor compatible con la API de OpenAI.

Los metadatos del Hub indican 2.772.159.744 parametros de pesos completos y un tamano de repositorio de 21,6 GB, con 1.590 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de lenguaje + torre de vision de 50 capas); no disponible el detalle exacto de atencion |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el autor denomina al modelo "30B" |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia del autor) |
| Tipos de cuantizacion | VTQ_T3P5 (3,625 bpw), VTQ_T4 (4,125 bpw), VTQ_T5 (5,125 bpw); borrador DFlash-2 en VTQ_T4 + Q8_0; mmproj en VTQ_T5 o VTQ_T4 |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card incluye pruebas en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (VTQ) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B de meta-models, es un modelo vision-lenguaje del tipo image-text-to-text. Esta distribucion conserva el backbone de lenguaje en un GGUF cuantizado con VTQ_T5 (5,125 bpw) y separa la torre de vision en un fichero mmproj de 50 capas, tambien cuantizado en VTQ_T5 (SQNR de 28,36 dB) o en VTQ_T4 (22,30 dB) para reducir espacio. Ademas incorpora un borrador especulativo DFlash-2 de 5 capas, cuantizado en VTQ_T4 con algunas capas en Q8_0, que acelera la decodificacion autorregresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada es el esquema VTQ, disenado especificamente para mapear la cuantizacion a las instrucciones m8n8k4 de los Tensor Cores FP16 de Volta (sm_70). El autor reporta, frente a FITQ-128, mejoras de entre el 26,6 % y el 54,9 % en velocidad de prefill y de entre el 25 % y el 35 % en decodificacion, con mayor SQNR. El motor VoltaXceed-Dense v0.1.1 implementa decodificacion especulativa con DFlash-2, modo de razonamiento configurable (etiquetas think) y un servidor HTTP/SSE compatible con OpenAI.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes junto con texto.
- Comprension de imagenes: la torre de vision de 50 capas se carga como mmproj independiente, con modo de vision automatico en el motor.
- Generacion de codigo: el autor reporta pruebas de generacion de codigo en ingles y coreano con el borrador especulativo.
- Salida estructurada: soporte de JSON libre y JSON guiado (guided decoding) en el motor.
- Razonamiento configurable: parametro `--reasoning-effort` con modo automatico y etiquetas think.
- Decodificacion especulativa: integrada mediante el borrador DFlash-2 de 5 capas, con modo "lossless" y modo "adaptive relax".
- Contexto largo: ventana de 32.768 tokens verificada en las pruebas del autor.
- Multilingue: pruebas en ingles y coreano; el resto de idiomas no esta documentado.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con la consulta del usuario y responder en un unico turno con hasta 32K tokens de contexto, lo que permite incluir historial largo de conversacion y documentacion de soporte.
- Descripcion y analisis de imagenes en pipelines de contenido: con el mmproj en VTQ_T5 (1,15 GiB) se puede generar texto descriptivo a partir de imagenes en lotes, aprovechando el prefill de 1.168 tok/s a 32K en una V100-16GB.
- Generacion de codigo asistida en entornos con GPU Volta: el modelo produce codigo en ingles y coreano a 247-260 tok/s con DFlash-2 en modo lossless, adecuado para autocompletado o generacion de funciones en un IDE interno.
- Salida JSON para integracion con APIs: el modo JSON guiado (149-180 tok/s segun idioma) permite generar respuestas estructuradas validadas por esquema en flujos de extraccion de datos.
- Razonamiento de varios pasos con modo think: el parametro `--reasoning-effort auto` activa etiquetas think para tareas que requieren cadena de razonamiento, como analisis de documentos o resolucion de problemas tecnicos.
- Despliegue de un servidor compatible con OpenAI: el comando `vxd serve` expone HTTP/SSE en el puerto 8080 con interfaz web, lo que permite sustituir llamadas a la API de OpenAI en aplicaciones existentes sin cambiar el codigo cliente.
- Inferencia en hardware legacy: organizaciones con Tesla V100 de 16 o 32 GB pueden ejecutar un modelo de 30B con vision y contexto de 32K sin migrar a GPUs Ampere o superiores, gracias a la cuantizacion VTQ nativa para sm_70.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una Tesla V100-SXM2-16GB con la cuantizacion VTQ_T4 (4,125 bpw), contexto de 32K, 100 % en VRAM y temperatura de hasta 58 grados. No se publican resultados de benchmarks academicos como MMLU, HumanEval o GSM8K.

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill 4K | 1.462,8 tok/s (2,80 s) | V100-16GB, VTQ_T4, 32K ctx |
| Prefill 16K | 1.327,7 tok/s (12,34 s) | V100-16GB, VTQ_T4, 32K ctx |
| Prefill 32K | 1.168,2 tok/s (28,05 s) | V100-16GB, VTQ_T4, 32K ctx |
| Decodificacion AR (M=1, sin borrador) | 39,54 - 39,83 tok/s | V100-16GB, VTQ_T4 |
| DFlash-2 lossless EN, structured | 362,92 tok/s (E[tau]=15,94) | T=0,0, 256 tokens |
| DFlash-2 lossless EN, code | 260,21 tok/s (E[tau]=11,09) | T=0,0, 256 tokens |
| DFlash-2 lossless EN, JSON guided | 149,36 tok/s (E[tau]=6,71) | T=0,0, 256 tokens |
| DFlash-2 lossless KO, structured | 359,35 tok/s (E[tau]=15,94) | T=0,0, 256 tokens |
| DFlash-2 lossless KO, JSON guided | 179,79 tok/s (E[tau]=8,23) | T=0,0, 256 tokens |
| DFlash-2 adaptive relax KO, JSON free | 195,65 tok/s | --relax 0,30 --relax-prose 0,10 |
| DFlash-2 adaptive relax EN, prose | 103,86 tok/s | --relax 0,30 --relax-prose 0,10 |

## Requisitos de hardware

- VRAM para el backbone VTQ_T5 (5,125 bpw): 16,64 GiB en disco; el autor indica que cabe en una V100 de 32 GB junto con DFlash-2 (1,39 GiB), mmproj VTQ_T5 (1,15 GiB) y KV de 32K.
- VRAM total estimada para el paquete completo en VTQ_T5: aproximadamente 19,2 GiB de pesos mas la cache KV de 32K, lo que encaja en 24 GB o mas.
- Tier VTQ_T4 (recomendado para V100 de 16 GB): backbone de 13,39 GiB, ocupacion total reportada de 14,87 / 15,21 GiB con 0 % de offload de texto.
- Tier VTQ_T3P5: backbone de 11,77 GiB, permite ejecutar en V100 de 16 GB con 651 MiB libres usando mmproj VTQ_T5.
- GPU recomendadas: Tesla V100-SXM2-16GB y V100-32GB (sm_70, uso nativo de VTQ); tambien cualquier GPU con 24 GB o mas para el tier VTQ_T5.
- Motor de despliegue: VoltaXceed-Dense v0.1.1 (`vxd`), con binarios Linux x86_64 para sm_70; incluye CLI, servidor HTTP/SSE compatible con OpenAI e interfaz web.
- Latencia y throughput: prefill de 1.168 a 1.463 tok/s y decodificacion de 39,5 tok/s sin borrador hasta 362,9 tok/s con DFlash-2 en modo lossless, medidos en V100-16GB con VTQ_T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw | 2.772.159.744 (etiquetado 30B) | 32.768 tokens | VTQ GGUF, VoltaXceed-Dense | Apache 2.0 | Hugging Face, 1.590 descargas |
| VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw (mismo autor) | Igual | 32.768 tokens | VTQ_T4, 13,39 GiB, SQNR 22,33 dB | Apache 2.0 | Hugging Face |
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw (mismo autor) | Igual | 32.768 tokens | VTQ_T3P5, 11,77 GiB, SQNR 18,93 dB | Apache 2.0 | Hugging Face |
| Modelo base meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | Pesos originales | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria, por lo que no es posible establecer comparaciones de rendimiento con alternativas de terceros.

## Limitaciones y advertencias

- El modelo esta optimizado para NVIDIA Volta (sm_70); en otras arquitecturas de GPU el esquema VTQ no aprovecha los Tensor Cores y el rendimiento puede degradarse.
- El autor advierte explicitamente de no usar Q4_K ni FITQ-128 en Volta, ya que VTQ ofrece mayor velocidad y SQNR.
- La cuantizacion VTQ_T5 tiene un SQNR medio de 28,37 dB, lo que implica una perdida pequena pero no nula respecto a los pesos originales en FP16.
- El tier VTQ_T3P5 baja a 18,93 dB de SQNR, con mayor riesgo de degradacion en tareas sensibles a precision.
- Los idiomas soportados no estan documentados; solo hay pruebas en ingles y coreano, por lo que el rendimiento en castellano u otros idiomas es desconocido.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El soporte de tool calling y de agentes no esta documentado en la informacion disponible.
- El motor VoltaXceed-Dense v0.1.1 es un proyecto de un unico autor (wjsghk7664) con version 0.1.1; conviene evaluar su madurez antes de usarlo en produccion.
- Los metadatos del Hub indican 2.772.159.744 parametros de pesos, una cifra muy inferior a los 30B que sugiere el nombre; conviene verificar la arquitectura real del modelo base antes de planificar recursos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base meta-models/Muse-Glimmer-1.5-30B no tiene licencia documentada en la informacion proporcionada, lo que puede afectar a la redistribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- Model card en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw/blob/main/README.ko.md
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Binarios v0.1.1 para Linux x86_64 sm_70: https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Tier VTQ_T3P5 (3,6 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- Tier VTQ_T4 (4,1 bpw): https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
