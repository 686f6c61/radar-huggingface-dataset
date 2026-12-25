# hitakshiA/Milaan-Reader-7B-W4A16

## Resumen

Milaan-Reader-7B-W4A16 es una copia cuantizada a 4 bits (esquema W4A16) del modelo Milaan-Reader-7B, desarrollado por el usuario de Hugging Face hitakshiA y afinado a partir de Patram 1.5 7B de BharatGen. El modelo es un lector multimodal de tablas manuscritas de numeros, orientado a documentos indios: recibe una imagen (una celda, unas pocas filas o una pagina completa) y devuelve las filas y celdas en HTML o el numero escrito tal cual aparece.

La relevancia de esta version esta en el consumo de memoria: ocupa 5,9 GB en disco y 5,6 GiB de pesos, frente a los 15,5 GB y 14,5 GiB de la copia en 16 bits, manteniendo los mismos resultados declarados por el autor en lectura de numeros manuscritos. El modelo tiene vocacion conversacional y soporta instrucciones en ingles, hindi y marati, con foco en OCR y comprension de documentos con tablas de cifras.

Se distribuye con licencia Apache 2.0 en formato safetensors con tensores comprimidos (compressed-tensors) y codigo personalizado, pensado para servirse con vLLM 0.30.0 aplicando el parche de BharatGen que incluye el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Patram 1.5 7B; multimodal image-text-to-text, sin detalle adicional en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16: pesos en enteros de 4 bits, una escala por cada 128 pesos, computo en 16 bits; cuantizado con llm-compressor 0.16.0 (model_free_ptq) |
| Idiomas soportados | ingles, hindi y marati (en, hi, mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors y codigo personalizado (custom_code); requiere vLLM 0.30.0 con el parche de BharatGen incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del Milaan-Reader-7B, que a su vez es un ajuste fino de Patram 1.5 7B de BharatGen. No se detalla en la informacion disponible la arquitectura interna del modelo base (transformer, sistema de vision, etc.), pero si el procedimiento de cuantizacion: se aplico `model_free_ptq` del paquete llm-compressor 0.16.0 con el esquema W4A16, es decir, almacenamiento de los pesos como enteros de 4 bits con una escala compartida por cada grupo de 128 y ejecucion del computo en 16 bits. Solo se redujo el componente de lenguaje; el resto del modelo conserva su precision original.

No se informan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. El autor remite a la ficha del modelo completo para los detalles de entrenamiento y para conocer donde el modelo es mejor o peor que el original. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y del parche para vLLM que acompaña la distribucion.

## Capacidades

- Reconocimiento de escritura manuscrita numerica: lectura de cifras escritas a mano en celdas o fragmentos de tabla (de tres a diez filas funciona mejor).
- Extraccion de tablas a HTML: dado un fragmento o una pagina de tabla, devuelve las filas y celdas estructuradas en HTML.
- Lectura de una celda individual: devuelve el numero tal cual esta escrito, digito a digito, con instruccion especifica para marcar con `?` los digitos ilegibles y `EMPTY` cuando no hay numero.
- Procesamiento de imagenes completas: admite instrucciones sobre paginas enteras de documentos (por ejemplo, facturas o libros de obra).
- Modo conversacional: la pipeline es image-text-to-text de tipo conversacional, con formato de mensajes chat con imagen codificada en base64.
- Multilenguaje en la entrada/interaccion: declarado para ingles, hindi y marati.
- Soporte de despliegue en vLLM mediante API compatible con OpenAI (`/v1/chat/completions`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de libretas y registros manuscritos indios: el modelo convierte fragmentos de tablas de numeros a HTML utilizable, con mejor resultado en bloques de tres a diez filas, lo que encaja con el escaneado pagina a pagina de archivos historicos.
- Extraccion masiva de registros en archivos publicos (por ejemplo, los envios de obra publica de la ciudad de Bengaluru usados en la evaluacion): una instruccion por pagina permite pasar de imagenes escaneadas a tablas estructuradas para analisis posterior.
- Procesamiento de facturas de servicios urbanos: en la evaluacion del autor se usan paginas de facturas reales, un escenario tipico de back-office donde el modelo extrae cifras de cargos impresos y manuscritos de forma desatendida.
- Campo de lectura de casillas en formularios: la instruccion de lectura de una celda individual permite integrar el modelo en flujos donde cada campo se recorta y se consulta por separado, con salida literal del numero (y `?`/`EMPTY` como control de calidad).
- Ejecucion en entornos con GPU limitada: la version W4A16 reduce los pesos a 5,6 GiB, por lo que puede desplegarse en servidores con 16 GB o 24 GB de VRAM donde la copia en 16 bits no cabe, manteniendo los mismos resultados declarados en lectura de numeros.
- Integracion como servicio OCR en pipelines internos: al exponer API compatible con OpenAI mediante vLLM, puede conectarse a sistemas de gestion documental sin cambiar el cliente de chat, con latencias declaradas de en torno a 0,06 s por celda y 9,3 s por pagina completa.
- Validacion y correccion de tablas ya digitalizadas: el modelo devuelve HTML estructurado y el numero literal, lo que permite comparar con bases existentes y detectar discrepancias en digitos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Prueba | Full 16-bit | FP8 | 4-bit (este modelo) |
|---|---:|---:|---:|
| Numero manuscrito suelto, numero completo correcto (575 numeros, UoS Data Rescue) | 93,4 % [91,1-95,1] | 93,4 % [91,1-95,1] | 93,4 % [91,1-95,1] |
| De estos, 132 de dos colecciones excluidas del entrenamiento | 94,7 % | 94,7 % | 94,7 % |
| 260 fragmentos de tabla devueltos como tabla | 260 | 260 | 260 |
| Paginas completas de facturas y libros de obra reales (2.263 cifras) | 81,1 % [79,4-82,6] | 81,9 % [80,2-83,4] | 80,4 % [78,7-82,0] |
| Segundos por pagina completa (mediana de 40) | 9,8 | 6,4 | 9,3 |
| Segundos por pregunta corta | 0,09 | 0,07 | 0,06 |
| Segundos por celda | 0,06 | 0,05 | 0,06 |
| Tamano en disco | 15,5 GB | 9,0 GB | 5,9 GB |
| Memoria para los pesos | 14,5 GiB | 8,5 GiB | 5,6 GiB |

Notas del autor: los rangos del 95 % son intervalos de Wilson; el conjunto abierto es UoS Data Rescue (41 paginas no vistas en el ajuste); en paginas completas los intervalos se solapan y no puede afirmarse que una copia lea mejor que otra; las medidas de tiempo son con una peticion a la vez en una NVIDIA RTX PRO 6000. Las copias de 16 bits y FP8 acertaron los mismos 537 numeros; la de 4 bits perdio dos y gano otros dos.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 5,6 GiB para los pesos cuantizados, mas la memoria de trabajo que se asigne al servidor vLLM.
- Disco: 5,9 GB para el repositorio completo, incluido el codigo del parche de vLLM.
- GPU declaradas por el autor: una tarjeta NVIDIA con 24 GB es el requisito de referencia; se menciona que tambien es posible en 16 GB (sin detalle de configuracion en la informacion disponible).
- Cabe en GPU de consumo con al menos 16 GB de VRAM; los modelos concretos de GPU de consumo no se indican en la informacion disponible.
- Despliegue: vLLM 0.30.0 con el parche de BharatGen incluido en el repositorio (`vllm_patch/launch_vllm.sh`), en Docker y con una GPU NVIDIA. Con Transformers sin cuantizar no esta probado: el autor recomienda usar el modelo completo en ese caso.
- Latencia declarada (una peticion a la vez, RTX PRO 6000): 0,06 s por celda, 0,06 s por pregunta corta y 9,3 s por pagina completa (mediana de 40). No se informa throughput agregado.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Memoria de pesos | Precision en numeros manuscritos (prueba abierta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milaan-Reader-7B-W4A16 (este) | 5,9 GB | 5,6 GiB | 93,4 % | Apache 2.0 | Hugging Face, vLLM con parche |
| Milaan-Reader-7B-FP8 | 9,0 GB | 8,5 GiB | 93,4 % | no disponible | Hugging Face, vLLM con parche |
| Milaan-Reader-7B (16-bit) | 15,5 GB | 14,5 GiB | 93,4 % | no disponible | Hugging Face, admite Transformers |
| Patram 1.5 7B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Alternativas de terceros para OCR de tablas manuscritas: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision inferior en paginas completas (80,4 % de cifras correctas) que en numeros sueltos (93,4 %); en documentos reales de muchas cifras el modelo falla aproximadamente una de cada cinco, segun la evaluacion del autor.
- Mejor rendimiento con fragmentos de tres a diez filas; el comportamiento con tablas muy grandes o densas no se detalla en la informacion disponible.
- En paginas completas las diferencias con las versiones 16-bit y FP8 no son estadisticamente concluyentes (intervalos solapados), pero la version 4-bit es ligeramente inferior en la estimacion puntual.
- Requiere un despliegue especifico (vLLM 0.30.0 con parche de BharatGen y codigo personalizado); no esta probado con Transformers, lo que limita portabilidad.
- Riesgo de alucinacion y de confusion entre digitos: el propio prompt recomienda marcar con `?` los digitos ilegibles y usar `EMPTY` cuando no hay numero; sin instrucciones estrictas el modelo podria devolver valores plausibles no presentes en la imagen.
- Cobertura linguistica limitada a ingles, hindi y marati; no hay informacion sobre otros idiomas o sistemas de escritura.
- Longitud de contexto y tamano de imagen admitido no disponibles; el limite de `max_tokens` en los ejemplos del autor es 2048.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Patram 1.5 7B y las dependencias (vLLM con parche) deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y resultados de evaluacion no verificados por un tercero (`verified: false`): conviene validar en datos propios antes de produccion.
- El autor advierte que la cuantizacion solo afecta al componente de lenguaje y que los detalles de comportamiento frente al original estan en la ficha del modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Reader-7B-W4A16
- Modelo completo, 16-bit: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Copia FP8: https://huggingface.co/hitakshiA/Milaan-Reader-7B-FP8
- Milaan Finder: https://huggingface.co/hitakshiA/Milaan-Finder
- Modelo original Patram 1.5 7B: https://huggingface.co/bharatgenai/Patram1.5-7B
- Demo del autor: https://milanpatram.vercel.app/
- Conjunto de evaluacion UoS Data Rescue: https://zenodo.org/records/15730546
- llm-compressor: https://github.com/vllm-project/llm-compressor
