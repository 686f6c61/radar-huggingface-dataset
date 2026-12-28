# hitakshiA/Milaan-Reader-7B-W4A16

## Resumen

Milaan-Reader-7B-W4A16 es una version cuantizada a 4 bits (esquema W4A16) de Milaan-Reader-7B, un modelo multimodal de tipo image-text-to-text especializado en lectura de tablas y documentos manuscritos indios. Lo publica hitakshiA y parte del modelo base Patram 1.5 7B de BharatGen, afinado especificamente para transcribir filas, celdas y cifras manuscritas a HTML y para leer numeros escritos a mano. La ficha corresponde a la copia de 4 bits, que ocupa 5.9 GB en disco frente a los 15.5 GB de la version completa en 16 bits, y que esta pensada para desplegarse en una GPU de 24 GB.

El modelo resuelve un problema concreto: digitalizar tablas manuscritas y documentos administrativos indios (en ingles, hindi y marathi) devolviendo estructuras HTML o el valor de una celda. Su relevancia actual radica en que mantiene la precision de las versiones de mayor precision (93.4 % de numeros completos correctos en el conjunto de prueba abierto UoS Data Rescue) mientras reduce el requisito de memoria a 5.6 GiB para los pesos y acelera el procesamiento de paginas completas (mediana de 9.4 s frente a 20.5 s de la version 16 bits, con vLLM 0.30.0).

El repositorio tiene 124 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y soporte declarado para ingles, hindi y marathi. La arquitectura de detalle del modelo base no se especifica en la informacion disponible; se trata de un transformer multimodal de 7B de parametros en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text derivada de Patram 1.5 7B (detalle de arquitectura interna no disponible) |
| Parametros totales | 7B (segun la denominacion del modelo base; no verificado en la ficha) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (4 bits, formato compressed-tensors); existen versiones 16 bits y FP8 del mismo modelo |
| Idiomas soportados | Ingles (en), hindi (hi), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors, 4-bit) |
| Tamano en disco | 5.9 GB |
| Memoria para pesos | 5.6 GiB |
| Pipeline | image-text-to-text |
| Requiere | vLLM 0.30.0 con parche de BharatGen (incluido), GPU NVIDIA de 24 GB, Linux, Docker con NVIDIA container toolkit, Python 3.10+ |
| Modelo base | hitakshiA/Milaan-Reader-7B (a su vez afinado de bharatgenai/Patram1.5-7B) |

## Arquitectura y entrenamiento

Milaan-Reader-7B es un fine-tuning de BharatGen Patram 1.5 7B orientado a la lectura de tablas manuscritas. La copia W4A16 es una cuantizacion de 4 bits (pesos a 4 bits, activaciones a 16 bits) realizada con el formato compressed-tensors, que reduce el peso en disco de 15.5 GB a 5.9 GB. El modelo conserva las mismas instrucciones e interfaz que la version completa; los detalles de entrenamiento, datos y comparativas se remiten a la model card del modelo completo, no reproducidos aqui.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas de la arquitectura. Si se menciona que el modelo base original es BharatGen Patram 1.5 7B y que el fine-tuning se ha centrado en documentos manuscritos indios, con evaluacion sobre el conjunto UoS Data Rescue y sobre paginas de documentos de obras publicas de Bengaluru.

## Capacidades

- Lectura de tablas manuscritas: recibe un fragmento de tabla (idealmente de 3 a 10 filas) o una celda y devuelve las filas y celdas en HTML.
- Lectura de numeros manuscritos aislados: devuelve el numero tal como esta escrito.
- Document understanding sobre documentos indios (facturas, libros de obra, formularios).
- Procesamiento image-text-to-text conversacional.
- Soporte multilingue para ingles, hindi y marathi.
- Integracion con vLLM mediante el parche de BharatGen incluido en el repositorio.
- Funciona con modelos auxiliares en el mismo servidor (segun la model card, la copia 4 bits permite ejecutar Milaan completo, incluido el lector y sus modelos auxiliares, en una NVIDIA L4 de 24 GB).
- No se indica soporte de tool calling, agentes, vision general, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de libros de obra y documentos de obras publicas: el modelo convierte fragmentos de tabla manuscrita en HTML, adecuado para pipelines de extraccion de cifras en documentos de Bengaluru con instrucciones por pagina (la model card reporta 80.4 % de cifras correctas en paginas completas de facturas y libros de obra reales).
- Lectura de una celda o numero aislado: permite consultas rapidas (0.06 s por celda segun la model card) para validar un campo concreto de un formulario escaneado.
- Procesamiento por lotes en un servidor con GPU de 24 GB: la copia 4 bits cabe junto a los modelos auxiliares de Milaan en una NVIDIA L4 con un maximo de 21.8 GB usados (un archivo de 43 paginas tarda 50 minutos, segun la model card).
- Extraccion de tablas de documentos administrativos indios en hindi y marathi: el modelo cubre los tres idiomas declarados, lo que permite abordar formularios y registros regionales.
- Integracion en pipelines de digitalizacion documental mediante API compatible con vLLM: el repositorio incluye el script de lanzamiento del servidor y la instruccion de descarga con el comando hf.
- Transcripcion de registros manuscritos para archivo historico: con 93.4 % de numeros completos correctos en el conjunto abierto UoS Data Rescue (575 numeros), el modelo es adecuado para tareas de recuperacion de archivo con revision humana posterior.
- Validacion de calidad en produccion: al devolver HTML estructurado, se puede comparar directamente con esquemas esperados para detectar celdas mal leidas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Prueba | Full 16-bit | FP8 | 4-bit |
|---|---:|---:|---:|
| Test abierto UoS Data Rescue, 575 numeros aislados, numero completo correcto | 93.4 % | 93.4 % | 93.4 % |
| De estos, 132 de dos colecciones excluidas del entrenamiento | 94.7 % | 94.7 % | 94.7 % |
| 260 fragmentos de tabla devueltos como tabla | 260 | 260 | 260 |
| Paginas completas de facturas y libros de obra reales, 2,263 cifras | 81.1 % | 81.7 % | 80.4 % |
| Segundos por pagina completa (mediana de 40) | 20.5 | 13.7 | 9.4 |
| 95 de 100 paginas completas terminadas en | 104 s | 73 s | 18 s |
| Segundos por pregunta corta | 0.09 | 0.07 | 0.06 |
| Segundos por celda | 0.08 | 0.06 | 0.06 |
| Tamano en disco | 15.5 GB | 9.0 GB | 5.9 GB |
| Memoria para pesos | 14.5 GiB | 8.4 GiB | 5.6 GiB |

El conjunto UoS Data Rescue esta disponible en https://zenodo.org/records/15730546 (41 paginas retiradas del entrenamiento). La model card indica que la copia 4 bits fallo en dos numeros que las copias 16-bit y FP8 leyeron bien y acerto otros dos, y que en paginas completas los rangos se solapan, por lo que no se puede afirmar que una copia lea mejor que otra. En el entorno Milaan completo, con 40 archivos de obras publicas y 2,263 cifras, la model card reporta 73.1 % para FP8, 73.5 % para 16-bit y 67.6 % para la copia 4-bit pagina a pagina, y recomienda FP8 cuando la tarjeta tenga memoria suficiente.

## Requisitos de hardware

- GPU recomendada: NVIDIA de 24 GB para la copia 4-bit; la model card indica explicitamente su uso en una tarjeta de 24 GB y la recomienda como la mas rapida para peticiones de una sola pagina.
- Memoria: 5.6 GiB para los pesos mas la memoria de trabajo configurada en el servidor. En una NVIDIA L4 de 24 GB, 4 bits ocupa como maximo 21.8 GB ejecutando Milaan completo con los modelos auxiliares; FP8 no arranca en esa GPU junto a los auxiliares por falta de memoria para procesar una pagina.
- Cabe en GPUs de consumo: no se confirma en la informacion disponible; el requisito declarado es una GPU NVIDIA de 24 GB, lo que incluye el segmento de consumo de gama alta pero sin soporte declarado. En la model card se indica que con mas memoria se use la copia FP8.
- Entorno: Linux, una GPU NVIDIA, Docker con NVIDIA container toolkit, Python 3.10 o superior. No requiere cuenta de Hugging Face.
- Despliegue: vLLM 0.30.0 con el parche de BharatGen incluido en el repositorio (script `vllm_patch/launch_vllm.sh`). No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput (medidos en NVIDIA RTX PRO 6000, vLLM 0.30.0, una peticion a la vez): 9.4 s por pagina completa (mediana de 40), 18 s para el percentil 95 de 100 paginas, 0.06 s por pregunta corta y 0.06 s por celda. La pagina mediana genera unos 1,740 tokens. En una NVIDIA L4 de 24 GB, un archivo de 43 paginas tarda 50 minutos con un coste de 0.81 USD a 0.98 USD por hora.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la competencia en la informacion proporcionada. La unica comparativa disponible es frente a las otras dos copias del mismo modelo:

| Modelo | Precision | Tamano en disco | Memoria de pesos | Test abierto (numeros) | Paginas completas (cifras) | Pagina completa (mediana) | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Milaan-Reader-7B (16-bit) | 16 bits | 15.5 GB | 14.5 GiB | 93.4 % | 81.1 % | 20.5 s | Apache 2.0 |
| Milaan-Reader-7B-FP8 | FP8 | 9.0 GB | 8.4 GiB | 93.4 % | 81.7 % | 13.7 s | Apache 2.0 |
| Milaan-Reader-7B-W4A16 | 4 bits | 5.9 GB | 5.6 GiB | 93.4 % | 80.4 % | 9.4 s | Apache 2.0 |

## Limitaciones y advertencias

- La evaluacion declarada en el model-index no esta verificada (`verified: false`); los datos provienen del autor y la clave de respuestas de las paginas completas fue transcrita por un asistente de IA a partir de las imagenes.
- En paginas completas la precision baja al 80.4 % (2,263 cifras) y en el entorno Milaan completo la copia 4 bits obtiene 67.6 % pagina a pagina frente a 73.1-73.5 % de FP8 y 16-bit; la model card recomienda FP8 cuando la GPU tenga memoria suficiente.
- El modelo esta especializado en documentos indios manuscritos (en, hi, mr); no se declara soporte para otros idiomas ni para documentos generales.
- El uso con imagenes debe respetar el formato esperado: fragmentos de tabla de 3 a 10 filas o una celda; el comportamiento fuera de ese rango no se documenta.
- La model card menciona un limite de 8,192 tokens en el servidor de evaluacion que afecto a dos paginas en 16-bit y FP8 y a una en 4-bit; en paginas muy largas puede alcanzarse el limite de generacion.
- Requiere vLLM 0.30.0 con el parche de BharatGen incluido; otras versiones de vLLM o servidores distintos no estan soportados segun la documentacion.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni restricciones comerciales adicionales. La licencia es Apache 2.0, por lo que no impone restricciones de uso comercial conocidas.
- El modelo declara `custom_code`, lo que exige `trust_remote_code` en algunos entornos.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/hitakshiA/Milaan-Reader-7B-W4A16
- Modelo completo 16-bit: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Copia FP8: https://huggingface.co/hitakshiA/Milaan-Reader-7B-FP8
- Modelo original Patram 1.5 7B de BharatGen: https://huggingface.co/bharatgenai/Patram1.5-7B
- Milaan Finder: https://huggingface.co/hitakshiA/Milaan-Finder
- Demo de Milaan: https://milanpatram.vercel.app/
- Dataset UoS Data Rescue: https://zenodo.org/records/15730546
- Guia del NVIDIA container toolkit: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html
