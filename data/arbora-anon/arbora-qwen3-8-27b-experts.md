# arbora-anon/arbora-qwen3.8-27b-experts

## Resumen

Arbora Qwen3.8-27B Experts es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por el usuario anonimo arbora-anon como parte del codigo asociado al paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima. No es un modelo generativo autonomo, sino un componente auxiliar que acelera la inferencia de un modelo objetivo mayor, en este caso z-lab/Qwen3.8-27B-DFlash2, del que hereda la arquitectura congelada como base.

El modelo parte del drafter congelado de Qwen3.8-27B y anade ocho expertos Arbora por capa, implementados como MLP de un octavo de anchura, entrenados mediante entropia cruzada hasta el paso 1.000. La innovacion principal es el uso de un "path scorer" en lugar de un "path selector" dentro del layout de SGLang, lo que permite puntuar candidatos de forma consciente al contexto durante el borrador de bloques de difusion.

Con 3.261.543.720 parametros reales en safetensors y un repositorio de 6,5 GB, el modelo esta pensado para integrarse en pipelines de serving especulativo junto al modelo objetivo de 27B. Su relevancia actual radica en que la decodificacion especulativa con multiples especuladores es una de las lineas mas activas para reducir la latencia de modelos grandes sin degradar la calidad de salida, y este release publica los pesos concretos que carga la fila Arbora del codigo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con drafter congelado Qwen3.8-27B mas ocho expertos Arbora (MLP de un octavo de anchura) por capa, layout SGLang |
| Parametros totales | 3.261.543.720 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) mas config.json |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa construido sobre el modelo base z-lab/Qwen3.8-27B-DFlash2, que se mantiene congelado. Sobre esa base se anaden ocho expertos Arbora por capa, cada uno implementado como un MLP de un octavo de anchura respecto al MLP original, siguiendo el layout de SGLang. La variante publicada sustituye el path selector por un path scorer, que es la configuracion que carga la fila Arbora en el codigo de serving. El resultado es un modelo de 3.260 millones de parametros que propone bloques de tokens candidatos para que el modelo objetivo los verifique.

El entrenamiento se realizo con perdida de entropia cruzada hasta el paso 1.000. Los datos de entrenamiento provienen de las propias respuestas del modelo objetivo, es decir, se genera un dataset a partir de un fichero de prompts y de las salidas de Qwen3.8-27B-DFlash2; el release de codigo incluye los scripts que construyen ese dataset. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO, algo esperable en un drafter entrenado solo con entropia cruzada.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa por bloques de difusion, no generacion de texto final.
- Puntuacion de caminos candidatos mediante path scorer, en lugar de seleccion discreta, para mejorar la aceptacion por parte del modelo objetivo.
- Integracion con el stack de serving SGLang a traves del layout de configuracion publicado.
- Mezcla de especuladores (ocho expertos por capa) que permite adaptar el borrador a distintos modos del modelo objetivo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto a Qwen3.8-27B-DFlash2 en SGLang para reducir la latencia por token generado, aprovechando que el modelo propone bloques que el objetivo verifica en paralelo.
- Serving de alto throughput: al aumentar la tasa de aceptacion del borrador, se reduce el numero de pasos del modelo grande, lo que se traduce en mas peticiones por segundo en un mismo pool de GPU.
- Investigacion en decodificacion especulativa: el release incluye pesos y scripts para reproducir el entrenamiento del drafter a partir de un fichero de prompts, util para comparar variantes de path scorer frente a path selector.
- Experimentacion con mezcla de especuladores: los ocho expertos por capa permiten estudiar como se reparte la carga de borrado entre subredes y medir el impacto en la tasa de aceptacion.
- Evaluacion de pipelines de difusion por bloques: sirve como banco de pruebas para medir latencia y calidad en esquemas de block diffusion drafting frente a drafters autoregresivos clasicos.
- Integracion en entornos de desarrollo con SGLang: el comando `DRAFT=<directorio> arbora/serving/serve.sh qwen3.8-27b arbora` permite levantar el par drafter-objetivo de forma local para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,5 GB en safetensors (fp16/bf16), por lo que el drafter necesita del orden de 6-7 GB de VRAM adicionales al modelo objetivo de 27B.
- El modelo objetivo Qwen3.8-27B-DFlash2 requiere por si mismo del orden de 54 GB en bf16, o aproximadamente 14-16 GB en cuantizacion de 4 bits, a lo que hay que sumar el drafter.
- GPU recomendadas: A100 80 GB o H100 para servir el par completo en bf16; en consumer, una RTX 4090 (24 GB) solo es viable si el objetivo se cuantiza agresivamente y el drafter se mantiene en bf16.
- Cabe en consumer GPU solo el drafter por separado; el par completo no cabe en una unica GPU de 24 GB en bf16.
- Opciones de despliegue: SGLang con el layout publicado y el script `arbora/serving/serve.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbora Qwen3.8-27B Experts | 3.261 M | no disponible | Drafter especulativo para Qwen3.8-27B-DFlash2 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-DFlash2 (modelo base) | no disponible | no disponible | Modelo objetivo de 27B | no disponible | Hugging Face (z-lab) |
| Drafters especulativos genericos (EAGLE, Medusa) | variable, tipicamente 0,1-1 B | heredado del objetivo | Borrador de tokens | variable | Multiples repositorios |

La comparacion directa con otros drafters no es posible con los datos disponibles, ya que no se publican metricas de tasa de aceptacion ni de speedup frente a alternativas como EAGLE o Medusa.

## Limitaciones y advertencias

- El modelo no es autonomo: solo tiene sentido junto a z-lab/Qwen3.8-27B-DFlash2 y el stack de serving Arbora/SGLang; no funciona como modelo de chat o generacion por si solo.
- Sesgos conocidos: no disponible; al entrenarse sobre respuestas del modelo objetivo, hereda los sesgos de este.
- Riesgo de alucinacion: el drafter no genera contenido final, por lo que el riesgo se traslada al modelo objetivo; una mala aceptacion de candidatos puede degradar la calidad si el verificador no es estricto.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los avisos de terceros en NOTICE deben respetarse; conviene revisar la licencia del modelo objetivo.
- El paper asociado esta en revision anonima, por lo que los resultados pueden cambiar y la documentacion es limitada.
- Solo 97 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- Paso de entrenamiento bajo (1.000 pasos) y sin datos publicados de convergencia; la calidad del drafter no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3.8-27b-experts
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Codigo e instrucciones del paper: https://anonymous.4open.science/r/arbora-7ABE
