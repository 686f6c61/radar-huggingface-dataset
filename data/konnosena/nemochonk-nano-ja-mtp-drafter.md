# konnosena/nemochonk-nano-ja-mtp-drafter

## Resumen

NemoChonk-Nano Japanese MTP Drafter es un modelo borrador (*drafter*) de pesos abiertos para decodificación especulativa, publicado por el usuario konnosena en Hugging Face. No es un modelo autónomo: contiene únicamente los tensores de una capa MTP (*multi-token prediction*) más una proyección que alimenta la fase de borrador con los estados ocultos de dos bloques del modelo objetivo, NemoChonk-Nano-95B-A7B-Preview. Su función es acelerar la inferencia del modelo grande proponiendo tokens candidatos que el modelo objetivo valida en una sola pasada.

El artefacto pesa 220 MB (26 tensores en BF16, con escalas de cuantización en FP32) frente a los 95.000 millones de parámetros totales del modelo objetivo, del que solo se activan 7.000 millones por token. La especialización en japonés es su rasgo diferencial: fue destilado sobre unos 7,2 millones de tokens generados por el propio modelo objetivo, mayoritariamente en japonés, con algo de inglés, código y conversaciones de uso de herramientas, durante 380 pasos de optimizador.

Su relevancia práctica es acotada pero concreta: en un único NVIDIA GB10, con el motor modificado del autor y el fichero opcional de estadísticas de la cabeza de salida, la decodificación para un solo usuario alcanza unos 91 tokens por segundo. La longitud de aceptación media medida (E[L]@K2) es de 1,852 tokens por pasada del modelo objetivo sobre siete conjuntos de validación, con el mejor resultado en japonés (1,953).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP (multi-token prediction) de un transformer MoE, mas proyeccion `mtp_fc_3tap` que toma estados ocultos de dos bloques del modelo objetivo |
| Parametros totales | 220 MB en 26 tensores BF16 (parametros exactos no disponibles); el modelo objetivo NemoChonk-Nano-95B-A7B-Preview tiene 95.000 millones |
| Parametros activos | 7.000 millones en el modelo objetivo (A7B); no aplica al drafter, que no es MoE por si mismo |
| Longitud de contexto | No disponible para el drafter; hereda la del modelo objetivo (no disponible) |
| Tipos de cuantizacion | Pesos en BF16 con escalas de cuantizacion en FP32; no se ofrecen variantes GGUF, INT8 ni INT4 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (derivada de NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors: `nemochonk-nano-ja-mtp-drafter.safetensors` (26 tensores, 220 MB) y, opcional, `head_moment.safetensors` (3 tensores, 9,5 MB); ademas `draft_vocab_32k.json` con 32.768 ids de tokenizer |

## Arquitectura y entrenamiento

El drafter replica la capa MTP del modelo objetivo y anade una proyeccion de tres tomas (`mtp_fc_3tap`) que inyecta en el paso de borrador los estados ocultos procedentes de dos bloques de NemoChonk-Nano-95B-A7B-Preview. En tiempo de carga, los tensores sustituyen a los tensores MTP del checkpoint con el mismo nombre dentro del motor, de modo que los pesos completos del modelo objetivo siguen siendo imprescindibles. La cabeza de borrador emplea un vocabulario reducido de 32.768 tokens, listado en `draft_vocab_32k.json`.

Los pesos derivan de la capa MTP del modelo objetivo a traves de etapas previas de ajuste fino que incorporaron dicha proyeccion. Para esta version se destilaron adicionalmente sobre texto autogenerado por NemoChonk-Nano-95B-A7B-Preview: principalmente japones, con algo de ingles, codigo y dialogos de uso de herramientas, en total unos 7,2 millones de tokens y 380 pasos de optimizador. No se menciona el uso de RLHF ni DPO en esta etapa. El fichero opcional `head_moment.safetensors` almacena la media, la escala y la correlacion de los estados ocultos finales del modelo objetivo, medidos sobre textos del repositorio del motor y las respuestas del modelo a esos textos; no contiene texto ni pesos y permite al motor calcular logits completos solo para los tokens que el muestreo aun puede escoger.

## Capacidades

- Propuesta de tokens para decodificacion especulativa: genera borradores de 2 tokens por paso cuando hay una peticion en curso y de 1 token cuando hay entre 2 y 12 peticiones simultaneas.
- Especializacion por idioma: el tuneado se concentra en japones, con soporte secundario de ingles, codigo y conversaciones de tool use.
- Integracion con la cabeza de salida del modelo objetivo mediante el fichero opcional de estadisticas, que reduce el coste de calcular logits.
- No es un modelo generativo autonomo: no responde peticiones por si mismo y necesita siempre el modelo objetivo y el motor especifico.
- No soporta vision, audio ni ninguna modalidad distinta de texto.

## Casos de uso

- Servicio de chat en japones de baja latencia: cargando el drafter junto a NemoChonk-Nano-95B-A7B-Preview en el motor `nemochonk-gb10-engine`, la generacion para un usuario alcanza unos 91 tokens por segundo en un GB10, lo que hace viable un asistente conversacional en japones sobre hardware de gama de escritorio profesional.
- Generacion de codigo asistida en IDE: el drafter mantiene E[L]@K2 de 1,859 en el conjunto de codigo, por lo que la autocompletacion de fragmentos en japonés e ingles se beneficia de la validacion en bloque, reduciendo el numero de pasadas del modelo de 95.000 millones.
- Agentes con llamadas a herramientas: con E[L]@K2 de 1,860 en el conjunto de tool use, los bucles de razonamiento multi-paso con function calling se aceleran sin cambiar la distribucion de salida del modelo objetivo, que sigue siendo el responsable de la validacion.
- Analisis de documentos largos en japones: el drafter incluye un conjunto de validacion de prompts largos con E[L]@K2 de 1,730, adecuado para resumenes y extraccion sobre textos extensos en los que la latencia sostenida es critica.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: los siete conjuntos de validacion con valores E[L]@K2 publicados sirven como referencia reproducible para medir el impacto de un drafter MTP frente a otros esquemas de speculative decoding en modelos MoE grandes.
- Despliegue en un unico nodo GB10 para equipos pequenos: el motor incluido en el repositorio del autor esta adaptado a una sola GPU NVIDIA GB10, lo que permite servir localmente un modelo de 95.000 millones con aceleracion sin infraestructura de cluster.
- Investigacion en destilacion de capas MTP: el historial de entrenamiento (7,2 millones de tokens autogenerados, 380 pasos, proyeccion de tres tomas) documenta un metodo replicable para adaptar borradores MTP a un idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica la longitud esperada de aceptacion con dos tokens de borrador (E[L]@K2) medida fuera de linea a temperatura 1 sobre conjuntos de validacion de texto generado por el modelo:

| Conjunto de validacion | E[L]@K2 |
|---|---|
| Japones | 1,953 |
| Ingles | 1,918 |
| Japones, conjunto 2 | 1,908 |
| Tool use | 1,860 |
| Codigo | 1,859 |
| Ingles, conjunto 2 | 1,737 |
| Prompts largos | 1,730 |
| **Media de los 7 conjuntos** | **1,852** |

## Requisitos de hardware

- VRAM del drafter: 220 MB en BF16 (mas 9,5 MB si se usa `head_moment.safetensors`); el grueso de los requisitos proviene del modelo objetivo NemoChonk-Nano-95B-A7B-Preview.
- GPU de referencia del autor: un NVIDIA GB10, con el motor basado en vLLM modificado `nemochonk-gb10-engine`.
- GPU recomendadas: GB10 como plataforma validada; no hay datos publicados para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no se ha confirmado en ninguna; el limite practico depende de los 95.000 millones de parametros del modelo objetivo, no del drafter.
- Opciones de despliegue: solo `nemochonk-gb10-engine` (vLLM modificado). vLLM estandar y Transformers no cargan este fichero. Instalacion mediante `scripts/install_gb10.sh` y arranque con `scripts/serve_gb10.sh` pasando `MODEL_DIR` y `DRAFTER_DIR`.
- Rendimiento: unos 91 tokens por segundo en decodificacion de usuario unico en un GB10 con el drafter y `head_moment.safetensors`; sin ese fichero el motor funciona igual pero algo mas lento. No hay datos de throughput agregado ni de latencia p99.

## Comparativa con modelos similares

No se conocen drofters MTP publicos directamente comparables a este en japonés, ninguno con modelos comparables en la informacion disponible. A modo de referencia de la categoria, la tabla contrasta el modelo objetivo y su drafter frente a otros modelos MoE grandes de pesos abiertos:

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview + este drafter | 95.000 M / 7.000 M | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (repositorio del autor) y GitHub del motor |
| Drafter MTP generico para modelos MoE | no disponible | no disponible | no disponible | no disponible |
| Alternativas de speculative decoding (EAGLE, Medusa, n-gram) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere NemoChonk-Nano-95B-A7B-Preview cargado y el motor especifico del autor; los tensores solo sustituyen a los MTP del checkpoint al cargar.
- Dependencia de un motor no estandar: vLLM estandar, Transformers y otros servidores no cargan este fichero, lo que ata el despliegue al repositorio `nemochonk-gb10-engine`.
- Cobertura linguistica limitada a japones e ingles; el comportamiento fuera de estos idiomas no esta validado.
- La ganancia en prompts largos es menor (E[L]@K2 de 1,730 frente a 1,953 en japones estandar), por lo que la aceleracion se reduce en ese escenario.
- Solo se publican metricas de aceptacion, no benchmarks de calidad: el drafter no altera la calidad del modelo objetivo siempre que el mecanismo de verificacion este correcto, pero no hay evaluaciones independientes.
- Licencia: permitida la copia, modificacion y redistribucion comercial .
- Restricciones adicionales de la licencia: si el usuario o sus afiliados operan un negocio de Model-as-a-Service (con control significativo sobre entradas, parametros o datos de entrenamiento) o su facturacion agregada supera los 1.000 millones de dolares en 12 meses consecutivos, es necesario obtener una licencia comercial separada de Mistral AI. Las pruebas internas temporales y las evaluaciones que no exponen el modelo a terceros estan exentas.
- Obligacion de incluir aviso de copyright, `LICENSE` y `NOTICE` en toda redistribucion de los pesos o derivados.
- Es un trabajo comunitario no oficial, no afiliado ni respaldado por Mistral AI.
- Sin garantias: los pesos y sus salidas se distribuyen "as is".
- El drafter contiene tensores derivados del modelo objetivo, por lo que hereda sus sesgos y sus riesgos de alucinacion de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/konnosena/nemochonk-nano-ja-mtp-drafter
- Motor de despliegue: https://github.com/konnosena/nemochonk-gb10-engine
- Fichero de licencia: https://huggingface.co/konnosena/nemochonk-nano-ja-mtp-drafter/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/konnosena/nemochonk-nano-ja-mtp-drafter/blob/main/NOTICE
- Descarga del drafter: `hf download konnosena/nemochonk-nano-ja-mtp-drafter --local-dir ~/models/nemochonk-nano-ja-mtp-drafter`
- Paper del modelo: no disponible
- Blog o demo: no disponible
