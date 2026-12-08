# BH-Language-AI/bs-toolcall-375m-t4b-llama

## Resumen

El modelo `bs-toolcall-375m-t4b-llama` es un modelo de lenguaje especializado en tool calling (llamada a funciones) para bosnio, desarrollado por BH-Language-AI. Se trata de un modelo entrenado desde cero (from-scratch), no un ajuste fino de un modelo existente, con 375,4 millones de parametros y una arquitectura basada en `LlamaForCausalLM` que lo hace compatible con el ecosistema estandar de transformers. Su proposito es concreto: recibir una peticion del usuario en bosnio y devolver una llamada a herramienta estructurada en formato XML con JSON embebido.

El modelo forma parte de una familia de tres repositorios: un modelo base (`bs-base-375m-t2b`, entrenado con 2.000 millones de tokens), este modelo en formato nativo y esta misma variante reempaquetada en el formato estandar de Llama. Ha sido entrenado exclusivamente con datos de tool calling (SFT al 100 % sobre esta tarea), lo que explica tanto su especializacion como su incapacidad para tareas generales.

Su relevancia radica en ser uno de los pocos modelos publicos dedicados al bosnio con soporte de function calling, un idioma con muy poca representacion en el ecosistema de modelos abiertos. No obstante, sus limitaciones son severas: contexto de solo 1024 tokens, conocimiento restringido a seis herramientas y un rendimiento que cae drasticamente ante herramientas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `LlamaForCausalLM` |
| Parametros totales | 375.440.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no publicada por el autor) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estandar, empaquetada como `LlamaForCausalLM` para maximizar la compatibilidad con `transformers` y con el resto del ecosistema (text-generation-inference, endpoints compatibles). Con 375 millones de parametros, se situa en la gama de modelos pequenos orientados a despliegue eficiente. El modelo base de la familia fue entrenado desde cero con 2.000 millones de tokens (`bs-base-375m-t2b`); esta variante de tool calling parte de ese base y se somete a un ajuste supervisado (SFT) cuyo dataset esta compuesto al 100 % por ejemplos de llamada a herramientas.

El entrenamiento cubre exclusivamente seis herramientas: `vremenska_prognoza` (prevision meteorologica), `posalji_email` (enviar correo), `prevedi_tekst` (traducir texto), `otvori_aplikaciju` (abrir aplicacion), `procitaj_fajl` (leer fichero) y `kalkulator` (calculadora). El formato de salida nativo es `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`. No se documenta el uso de RLHF ni DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Un detalle critico documentado por el autor: hasta el 2026-12-05 el repositorio incluia un tokenizer incorrecto (otro BPE con distinto orden de vocabulario) que producia salidas sin sentido; fue corregido y verificado con un valor de `bpb` de 0,735.

## Capacidades

- Generacion de llamadas a herramientas en formato estructurado XML/JSON para las seis herramientas entrenadas.
- Comprension de peticiones de accion en bosnio y mapeo a la herramienta correspondiente con extraccion de argumentos.
- Soporte limitado de ingles como idioma secundario.
- Generacion de texto autoregresiva basica (heredada del modelo base), aunque no es su proposito.
- No soporta razonamiento multi-paso ni planificacion de agentes.
- No soporta vision, audio ni modo de razonamiento explicito (thinking).
- No soporta clasificacion, resumen, lectura comprensiva ni analisis de tema: el SFT al 100 % en tool calling hace que estas tareas midan 0 % en los benchmarks del autor.

## Casos de uso

- Asistente de voz o chat para servicios meteorologicos en bosnio: el modelo traduce una peticion como "que tiempo hara manana en Sarajevo" en una llamada estructurada a `vremenska_prognoza` con los argumentos de ciudad y fecha, que un backend ejecuta contra una API real. Adecuado por su especializacion y su bajo coste de inferencia.
- Automatizacion de envio de correo en aplicaciones empresariales bosnias: a partir de una instruccion en lenguaje natural, genera la llamada a `posalji_email` con destinatario y cuerpo, siempre que se valide el resultado antes de ejecutar el envio.
- Traduccion asistida por comando: integrado en un pipeline que detecta la intencion de traducir y delega en `prevedi_tekst`, usando el modelo como enrutador ligero hacia un servicio de traduccion de mayor calidad.
- Lanzador de aplicaciones por comandos de voz en entornos de escritorio o kiosco: el modelo convierte "abre el navegador" en una llamada a `otvori_aplikaciju`, con validacion posterior del nombre de la aplicacion.
- Automatizacion de lectura de ficheros en flujos de trabajo locales: genera llamadas a `procitaj_fajl` con la ruta solicitada, util en asistentes de escritorio que necesitan acceso controlado al sistema de archivos.
- Calculadora conversacional embebida: interpreta operaciones expresadas en lenguaje natural y las convierte en llamadas a `kalkulator`, apropiado para interfaces de baja latencia en dispositivos modestos.
- Enrutador de intenciones en pipelines de agentes mas grandes: dado su tamano reducido, puede usarse como primera etapa de clasificacion de comandos hacia herramientas conocidas antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BosnianBench 2.0):

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0, 77 items con las 6 herramientas entrenadas | name_acc | 77,9 % |
| BosnianBench 2.0, 77 items con las 6 herramientas entrenadas | exact match | 31,2 % |
| Test completo con 24 herramientas | name_acc | 23 % |
| Test completo con 24 herramientas | exact match | 8 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que las tareas de clasificacion, lectura comprensiva y tema de texto miden 0 % en su benchmark por la composicion del SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos; en fp16/bf16, unos 0,75 GB; en cuantizacion de 8 bits, en torno a 0,4 GB. La VRAM total dependera del runtime y del tamano de lote.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja concurrencia.
- GPU recomendadas para produccion con concurrencia: T4, L4, A10G o A100 para lotes grandes; para uso individual, cualquier GPU con 2 GB o mas de VRAM es suficiente.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y servidores compatibles con la API de OpenAI. La conversion a GGUF para llama.cpp u Ollama no esta publicada por el autor, aunque es factible a partir de los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de decenas de milisegundos por token en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tool calling | Licencia |
|---|---|---|---|---|---|
| bs-toolcall-375m-t4b-llama | 375 M | 1024 | bs, en | Solo 6 herramientas entrenadas | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 | Multilingue (incluye limitado soporte de lenguas eslavas del sur) | Si, general | Apache 2.0 |
| SmolLM2-360M-Instruct | 362 M | 8192 | Principalmente ingles | Parcial | Apache 2.0 |
| Functionary-small | ~7 B | 8192 | Ingles principalmente | Si, general | MIT/Apache segun variante |

El modelo de BH-Language-AI es el unico de la comparativa entrenado especificamente para bosnio, pero su contexto de 1024 tokens y su restriccion a seis herramientas lo hacen menos flexible que alternativas generalistas del mismo orden de magnitud. Para tareas de tool calling en bosnio con herramientas distintas de las seis entrenadas, un modelo multilingue mayor con function calling general obtendra presumiblemente mejores resultados, aunque no hay datos comparativos publicados.

## Limitaciones y advertencias

- Alucinacion de argumentos: el autor advierte que el modelo inventa argumentos ausentes en la peticion (por ejemplo, fechas). No es fiable para ejecutar acciones sin validacion previa.
- Generacion posterior a la llamada: puede seguir generando texto despues del cierre de la llamada; es obligatorio usar `</tool_call>` como secuencia de parada.
- Contexto muy limitado: 1024 tokens restringen conversaciones multi-turno y peticiones largas.
- Herramientas no vistas: ante herramientas fuera de las seis entrenadas, devuelve la mas cercana conocida; el rendimiento cae al 23 % de acierto de nombre y 8 % exacto en el test de 24 herramientas.
- Inutil para tareas generales: clasificacion, resumen, lectura comprensiva y analisis de tema miden 0 % por el diseno del SFT.
- Tokenizer historico incorrecto: las descargas anteriores al 2026-12-05 contienen un tokenizer erroneo que produce salidas incoherentes; es imprescindible volver a descargar el modelo.
- Idiomas: aunque la model card declara bosnio e ingles, el entrenamiento esta centrado en bosnio; el rendimiento en ingles no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre la calidad en produccion.
- Riesgo de sesgos: no se documentan evaluaciones de sesgo; al entrenarse desde cero con un corpus no descrito en detalle, los sesgos del dataset base son desconocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Modelo base de la familia: `BH-Language-AI/bs-base-375m-t2b` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Variante en formato nativo: `BH-Language-AI/bs-toolcall-375m-t4b` (referenciada en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
