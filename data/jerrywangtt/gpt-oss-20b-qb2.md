# jerrywangTT/gpt-oss-20b-qb2

## Resumen

gpt-oss-20b-qb2 es un paquete de despliegue publicado por jerrywangTT que sirve el modelo openai/gpt-oss-20b de OpenAI sobre hardware Tenstorrent p300x2. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) que incluye pesos GPTQ-rounded de los expertos enrutados y de la decodificacion densa, obtenidos de jerrywangTT/gpt-oss-20b-qb2-kgptq en una revision fijada.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 21.000 millones de parametros totales, con 24 capas, 32 expertos y 4 activos por token, lo que resulta en 3.600 millones de parametros activos. Utiliza el formato de chat Harmony y se sirve mediante vLLM con un plugin para el backend Tenstorrent. Ofrece entrada y salida de texto, razonamiento y tool calling, con una ventana de contexto de 131.072 tokens y probado hasta con 32 usuarios concurrentes.

La relevancia de este paquete radica en que demuestra el despliegue de un modelo MoE de gran contexto sobre aceleradores Tenstorrent (no GPU convencionales), con tres perfiles de servicio diferenciados, incluida decodificacion especulativa DFlash para peticiones greedy. Es un artefacto de infraestructura mas que un modelo nuevo, orientado a entornos con hardware Tenstorrent p300x2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, 32 expertos, 4 activos por token) |
| Parametros totales | 21.000 millones |
| Parametros activos | 3.600 millones |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GPTQ-rounded (pesos de expertos enrutados y decodificacion densa); no se detallan otros formatos |
| Idiomas soportados | Ingles (uso previsto declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos GPTQ-rounded servidos via vLLM; tamano del repo 5,2 GB |
| Hardware objetivo | Tenstorrent p300x2 |
| Formato de chat | Harmony |
| Servidor | vLLM con plugin Tenstorrent, API compatible con OpenAI en puerto 20000 |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer de mezcla de expertos con 24 capas, 32 expertos y 4 expertos activos por token, sumando 3.600 millones de parametros activos sobre 21.000 millones totales. Emplea el formato de chat Harmony para estructurar razonamiento, respuestas y llamadas a herramientas. Este paquete no entrena el modelo: toma los pesos de openai/gpt-oss-20b en la revision 6cee5e81ee83917806bbde320786a8fb61efebee y aplica redondeo GPTQ a los expertos enrutados y a los pesos de decodificacion densa, generando copias cuantizadas que se sirven con vLLM sobre el backend Tenstorrent.

La innovacion tecnica del paquete reside en sus perfiles de servicio. El perfil p300x2-throughput usa decodificacion MoE densa por lotes (32 usuarios por tile) y prefill que lee la misma copia de expertos, con una cache KV de 133.120 tokens (2.080 bloques de 64). El perfil p300x2 usa decodificacion fusionada de lote 1 con una unica copia de pesos y cache KV de 131.136 tokens (2.049 bloques de 64). El perfil p300x2-dflash anade decodificacion especulativa con el drafter de difusion por bloques z-lab/gpt-oss-20b-DFlash, que propone 7 tokens por ronda y el modelo objetivo los verifica en una sola pasada, solo para peticiones greedy. Para el entrenamiento y la evaluacion del modelo base se remite a la model card original de OpenAI.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito, devuelto en el campo reasoning_content del mensaje.
- Tool calling habilitado mediante el parser openai en formato Harmony; las peticiones con tools devuelven tool_calls y finish_reason: tool_calls.
- Soporte de tool_choice en modo auto.
- Razonamiento multi-paso orientado a agentes gracias al formato Harmony y al contexto de 131.072 tokens.
- Servicio concurrente de hasta 32 usuarios en el perfil p300x2-throughput.
- Decodificacion especulativa DFlash para peticiones greedy (temperatura 0, sin penalizaciones, logprobs ni salida estructurada).
- Muestreo por defecto con top_k 32; temperatura recomendada de 1.0.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el servidor puede gestionar conversaciones multi-turno con contexto de 131.072 tokens y hasta 32 usuarios concurrentes en el perfil p300x2-throughput, adecuado para colas de soporte con historial largo.
- Asistentes con razonamiento y herramientas: el tool calling en formato Harmony permite integrar busquedas, calculadoras o APIs internas y recibir tool_calls estructurados para orquestar flujos.
- Generacion de codigo asistida: el modelo base esta orientado a razonamiento y codigo; el paquete lo sirve con API compatible con OpenAI, lo que facilita integrarlo en IDE o pipelines existentes sin cambiar el cliente.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o expedientes completos en una sola peticion.
- Despliegue en infraestructura Tenstorrent: organizaciones con hardware p300x2 pueden servir un MoE de 21.000 millones de parametros sin GPUs convencionales, usando tt serve o tt-model serve.
- Evaluacion de decodificacion especulativa: el perfil p300x2-dflash permite medir el impacto del drafter DFlash en latencia para cargas greedy, con una concordancia por token del 97 al 99 por ciento frente a la decodificacion greedy simple.
- Bancos de pruebas de agentes: el servidor OpenAI-compatible en el puerto 20000 permite conectar frameworks de agentes que esperan la API estandar de chat completions.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia | Prompts |
|---|---|---|---|
| GSM8K (flexible-extract exact match, 5-shot chat, temperatura 0), perfil p300x2-throughput | 88,0 ± 0,9 | no publicada | 1.319 |
| IFEval (prompt-level strict, temperatura 1.0), perfil p300x2-throughput | 79,3 ± 1,7 | no publicada | 541 |
| IFEval (instruction-level strict, temperatura 1.0), perfil p300x2-throughput | 84,8 | no publicada | 541 |

La informacion proporcionada no incluye resultados completos de IFEval prompt-level (el dato aparece truncado) ni benchmarks adicionales como MMLU o HumanEval. No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (no se contemplan GPUs convencionales en este paquete).
- Espacio en disco: aproximadamente 100 GB libres entre la cache de Hugging Face y la cache de tt-model para el primer arranque (13 GB de pesos del modelo, 38 GB de pesos GPTQ-rounded y unos 41 GB de caches de tensores y kernels).
- El perfil p300x2-dflash requiere ademas el drafter de 1,6 GB, que tt-model descarga junto con los pesos.
- Software: Tenstorrent CLI (tt) instalable con uv tool install tenstorrent, Docker y acceso de red en el primer arranque.
- Despliegue: tt serve jerrywangTT/gpt-oss-20b-qb2 o, sin tt-cli, tt-model serve jerrywangTT/gpt-oss-20b-qb2.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; en un QuietBox 2, la descarga y construccion de caches suma unos 15 minutos tras la descarga. Los arranques posteriores reutilizan las caches.
- No se proporcionan datos de latencia ni throughput en tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-qb2 (este paquete) | 21.000 M | 3.600 M | 131.072 | Apache 2.0 | Solo hardware Tenstorrent p300x2 |
| openai/gpt-oss-20b (base) | 21.000 M | 3.600 M | 131.072 | Apache 2.0 | Pesos originales, despliegue en GPU convencional |
| jerrywangTT/gpt-oss-20b-qb2-kgptq | 21.000 M | 3.600 M | no disponible | Apache 2.0 | Pesos GPTQ-rounded de origen para este paquete |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada. Las diferencias principales frente al modelo base son el empaquetado para Tenstorrent, los perfiles de servicio y la decodificacion especulativa opcional.

## Limitaciones y advertencias

- El paquete esta disenado exclusivamente para hardware Tenstorrent p300x2; no es desplegable en GPU convencionales sin adaptacion.
- El uso previsto declarado es texto en ingles; no se confirman capacidades multilingues.
- Con temperatura 0 el razonamiento puede repetirse hasta alcanzar el limite de tokens y dejar sin respuesta final; se recomienda temperatura 1.0.
- El perfil p300x2-dflash solo acelera peticiones greedy y su verificacion usa una preseleccion de la LM-head en precision reducida, por lo que la respuesta greedy puede diferir de la decodificacion simple tras unos tokens (concordancia del 97 al 99 por ciento por token).
- El servidor rechaza peticiones que soliciten logprobs.
- El primer arranque requiere red, unos 100 GB de disco y varios minutos de compilacion de kernels.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de razonamiento y generacion abierta, persiste el riesgo habitual de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openai/gpt-oss-20b y del drafter z-lab/gpt-oss-20b-DFlash.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jerrywangTT/gpt-oss-20b-qb2
- Pesos GPTQ-rounded de origen: https://huggingface.co/jerrywangTT/gpt-oss-20b-qb2-kgptq
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Drafter DFlash: https://huggingface.co/z-lab/gpt-oss-20b-DFlash
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
