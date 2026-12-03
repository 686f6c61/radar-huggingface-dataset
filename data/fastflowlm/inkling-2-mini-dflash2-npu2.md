# FastFlowLM/Inkling-2-Mini-DFlash2-NPU2

## Resumen

Inkling-2-Mini-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa publicado por FastFlowLM para su runtime `flm` sobre la NPU AMD XDNA 2. No es un modelo autonomo: funciona como segunda mitad del tag `inkling-2-dflash2:mini`, cuyo peso principal es el paquete `inkling-2:mini` (Inkling-2-Mini-NPU2). El modelo base subyacente es Inkling-2-Mini de thinkingmachines, con el borrador DFlash 2 de incoai convertido al formato propietario `q4nx` de FLM.

Su funcion es acelerar la decodificacion del modelo principal sin alterar su distribucion de salida: propone tokens candidatos que el modelo principal verifica en un solo paso. Segun las mediciones del autor, la aceleracion va de 1,09x en documentos largos a 2,46x en codigo, con una reduccion del 32% en tiempo total sobre un conjunto mixto de 71 peticiones. Es relevante para quien despliegue Inkling-2-Mini en hardware AMD Ryzen AI y quiera mejorar el throughput sin cambiar el modelo ni el resultado.

El borrador ocupa 452 MB en pesos y anade unos 1,5 GB de memoria respecto al modelo principal. Requiere FLM >= v1.0.15 y el runtime XRT; bajo HRX la especulacion se desactiva y decodifica un token por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 5 capas tipo Qwen3 con sliding window (ventana 2048), hidden 2304, FFN 6912, 32 cabezas de query y 8 de key-value de 128 dimensiones, convoluciones dinamicas de dos tomas, selector de candidatos (top 16, rank 256) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k por defecto (heredada de `inkling-2:mini`) |
| Tipos de cuantizacion | Q4_K en matrices fc, q/k/v/o y MLP; BF16 en normas, tensores de convolucion dinamica, proyeccion del selector y codebooks |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `q4nx` (propietario de FLM; no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El borrador consta de 5 capas transformer con atencion de ventana deslizante de 2048 tokens, dimension oculta 2304, FFN de 6912 y 32 cabezas de consulta frente a 8 de clave-valor de 128 dimensiones. Incorpora convoluciones dinamicas de dos tomas y un selector de candidatos con top 16 y rango 256. Lee las caracteristicas del modelo principal tras las visitas a las capas 5, 23, 41 y 48, y comparte el embedding de tokens del modelo principal. Propone bloques de 8 tokens por paso.

El vocabulario del borrador (`draft_vocab.txt`) contiene los 65.536 token ids mas frecuentes medidos sobre texto de codigo, matematicas, prosa y chat de retencion, mas todos los tokens especiales; la proyeccion de salida usa esas filas del lm_head del modelo principal. El modelo principal verifica cada token sobre el vocabulario completo, de modo que esto solo afecta a la tasa de aceptacion, nunca a la salida. Los pesos provienen de incoai/Inkling-2-Mini-DFlash2 (safetensors BF16) fijados en la revision `4f9088ea`. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con la misma calidad y distribucion que `inkling-2:mini`, ya que la verificacion del modelo principal preserva la distribucion de la decodificacion simple.
- Razonamiento con modo thinking activado: la especulacion opera tambien durante el razonamiento.
- Codigo y matematicas: son los dominios donde la aceleracion es mayor (2,46x en codigo).
- Tool calling y function calling: compatible con gramaticas de herramientas, con aceleracion de 1,61x.
- Salidas estructuradas con esquema JSON: aceleracion de 1,48x.
- Entrada de imagen: hereda la torre de vision del modelo principal, con aceleracion de 1,31x en preguntas sobre imagenes.
- Muestreo con temperatura mayor que cero: cada posicion verificada se elige con el mismo muestreador y restricciones que la decodificacion simple, con aceleracion de 1,14x.
- Conversaciones multi-turno y contexto largo: 64k tokens por defecto, aunque la ganancia cae en documentos largos (1,09x a 8k tokens).

## Casos de uso

- Generacion de codigo en produccion: el borrador acelera 2,46x la decodificacion en prompts de codigo, por lo que resulta adecuado para asistentes de programacion o pipelines de CI/CD que necesiten completar fragmentos rapidamente sobre una NPU AMD XDNA 2.
- Razonamiento con modo thinking: con 2,24x de aceleracion en tareas de razonamiento, sirve para agentes que encadenan pasos de analisis antes de responder, manteniendo la calidad del modelo principal.
- Agentes con tool calling: la aceleracion de 1,61x en llamadas a herramientas permite construir agentes multi-paso que consultan APIs o ejecutan funciones con menor latencia por turno.
- Salidas JSON estructuradas: con 1,48x en esquemas JSON, es util para extraccion de datos o generacion de respuestas validables en servicios backend.
- Atencion al cliente automatizada: hereda el contexto de 64k tokens y la plantilla de chat de `inkling-2:mini`, lo que permite conversaciones multi-turno largas; la ganancia es menor (1,33x) pero positiva.
- Procesamiento de documentos con imagen: la entrada de vision y la aceleracion de 1,31x en preguntas sobre imagenes lo hacen apto para tareas de extraccion o analisis de documentos escaneados.
- Despliegue en equipos AMD Ryzen AI MAX+: al ejecutarse sobre la NPU XDNA 2 con `flm serve`, permite servir el modelo en hardware de escritorio sin GPU dedicada, con un paso de unos 190 ms en un prompt corto de codigo.

## Benchmarks y rendimiento

Mediciones del autor en una maquina AMD Ryzen AI MAX+ (XDNA 2), Linux, modo de energia NPU Performance, `flm serve`, greedy salvo indicacion, en tokens por segundo de decodificacion:

| Prompt | `inkling-2:mini` | `inkling-2-dflash2:mini` | Aceleracion |
|---|--:|--:|--:|
| Codigo | 12,3 | 30,2 | 2,46x |
| Matematicas | 12,4 | 25,2 a 33,8 | 2,0x a 2,7x |
| Razonamiento (thinking on) | 12,4 | 27,8 | 2,24x |
| Tool calls | 12,3 | 19,8 | 1,61x |
| Esquema JSON | 12,5 | 18,5 | 1,48x |
| Prosa, prompt de 1,7k tokens | 11,8 | 17,1 | 1,45x |
| Chat multi-turno | 12,5 | 16,6 | 1,33x |
| Pregunta sobre imagen | 12,3 | 16,1 | 1,31x |
| Chat corto | 12,4 | 15,0 | 1,21x |
| Muestreo (T > 0) | 12,5 | 14,3 | 1,14x |
| Documento, prompt de 4k tokens | 11,5 | 13,5 | 1,17x |
| Documento, prompt de 8k tokens | 11,1 | 12,1 | 1,09x |

Sobre un conjunto mixto de 71 peticiones, el tiempo total fue de 804 s frente a 1176 s de `inkling-2:mini` (-32%). La tasa de verificacion en un prompt corto de codigo es del 89% y un paso tarda unos 190 ms.

## Requisitos de hardware

- NPU AMD XDNA 2 (familia Ryzen AI MAX+), con runtime XRT instalado. Bajo HRX la especulacion no se activa y se decodifica un token por paso.
- Memoria adicional de unos 1,5 GB respecto a `inkling-2:mini` (borrador, caches y kernels de 8 filas). Los pesos del borrador ocupan 452 MB.
- Requiere FLM >= v1.0.15 y el paquete principal `inkling-2:mini`.
- Modo de energia Performance recomendado (`xrt-smi configure --pmode performance`, requiere root en Linux); en el modo por defecto cada paso es algo mas lento.
- Parte de la verificacion se ejecuta en CPU, por lo que carga elevada de CPU durante la decodificacion ralentiza cada paso (un hilo extra ocupado elevo la verificacion de unos 180 a 225 ms).
- Despliegue mediante `flm run inkling-2-dflash2:mini` o `flm serve inkling-2-dflash2:mini`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `q4nx` es propietario de FLM.
- Variables de control: `FLM_DFLASH=0` no carga el borrador; `FLM_DISABLE_SPECULATION=1` lo carga pero decodifica token a token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-NPU2 (este) | Borrador especulativo para NPU XDNA 2 | no disponible (452 MB de pesos) | 64k | 1,09x a 2,46x | Apache-2.0 | Hugging Face, runtime FLM |
| `inkling-2:mini` (Inkling-2-Mini-NPU2) | Modelo principal sin borrador | no disponible | 64k | 1x (referencia) | Apache-2.0 | Hugging Face, runtime FLM |
| incoai/Inkling-2-Mini-DFlash2 | Borrador especulativo en BF16 safetensors | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a borradores especulativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el paquete `inkling-2:mini` no hace nada. Los archivos en formato `q4nx` no son cargables por otros runtimes.
- La especulacion no tiene fallback adaptativo: permanece activa en todas las peticiones, y en texto impredecible la ganancia se aproxima a cero.
- Casi-empates: la verificacion de 8 posiciones en un solo paso redondea de forma ligeramente distinta a la decodificacion token a token. La salida greedy es identica hasta que los dos tokens mas probables quedan a pocos pasos de redondeo bf16; a partir de ahi los textos pueden tomar caminos distintos, igualmente probables, a menudo dentro del razonamiento. Con los interruptores de control la salida es bit a bit la de `inkling-2:mini`.
- Dependencia del modo de energia de la NPU y de la carga de CPU: un hilo extra ocupado puede elevar la verificacion de 180 a 225 ms.
- Requiere el runtime XRT; bajo HRX se pierde la aceleracion.
- No se detallan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma en la informacion disponible; al heredar el comportamiento de `inkling-2:mini`, estos serian los del modelo principal.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Inkling-2-Mini-DFlash2-NPU2
- Modelo principal: https://huggingface.co/FastFlowLM/Inkling-2-Mini-NPU2
- Borrador upstream: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
