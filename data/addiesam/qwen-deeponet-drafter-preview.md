# addiesam/Qwen-DeepONet-Drafter-preview

## Resumen

Qwen-DeepONet-Drafter-preview es un borrador (drafter) para decodificación especulativa entrenado con una arquitectura DeepONet, publicado por el investigador independiente addiesam (Dr. Addie Sam). No es un modelo de lenguaje generativo autónomo, sino un componente de aceleración de inferencia que lee los estados ocultos ya calculados por un modelo objetivo y propone los siguientes 7 tokens en un solo paso. Su función es reducir la latencia de decodificación de tres modelos Qwen concretos sin alterar la salida final, ya que el modelo objetivo verifica cada token propuesto.

El modelo destaca por dos propiedades poco habituales en el ecosistema de drafters: es genérico para tres tamaños distintos (Qwen3.8-27B, Qwen3.5-9B y Qwen3.5-0.8B) mediante un núcleo compartido y adaptadores finos, y su coste de borrado es O(1) respecto a la longitud de contexto, porque no mantiene caché KV ni atención sobre el contexto completo. Con 70,5 millones de parámetros y 141 MB en disco para los tres adaptadores, se posiciona como una pieza ligera de infraestructura.

Es relevante ahora porque la decodificación especulativa se ha consolidado como técnica estándar para abaratar inferencia, y este trabajo explora una vía distinta a los drafters convencionales (modelos pequeños o copias parciales del modelo grande). Se trata, sin embargo, de una versión preview con entrenamiento no finalizado y dependiente de un motor de inferencia propio (QVB8 v1.5.0 o superior), lo que limita su uso fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepONet (núcleo compartido + adaptadores por modelo objetivo) para decodificación especulativa |
| Parametros totales | 70.542.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el drafter es O(1) en longitud de contexto; solo mira las últimas posiciones de los estados ocultos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el motor QVB8 usa packs fp16 para los modelos objetivo) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en inglés/código, con algo de cantonés y mandarín) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin pickle; cuatro archivos: config.json, model.safetensors, vocab.safetensors, README.md) |

## Arquitectura y entrenamiento

El drafter es una red compacta de tipo DeepONet con dos componentes: un núcleo compartido y un adaptador fino específico para cada modelo objetivo. En lugar de ser un modelo de lenguaje pequeño que predice tokens desde cero, consume los estados ocultos que el modelo grande ya ha computado y emite 7 tokens candidatos por paso. Al no aplicar atención sobre el contexto completo ni mantener caché KV, el coste de borrado es constante independientemente de la longitud del prompt. El motor selecciona automáticamente el adaptador correspondiente al modelo servido; un modelo fuera de la lista de soportados se rechaza al arrancar con un mensaje explícito.

El entrenamiento se realizó sobre datos fuera de muestra generados por el propio motor QVB8 a partir de las salidas de los modelos objetivo, con predominio de conversaciones de agente de código estilo Cline y algo de cantonés y mandarín. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO, algo esperable en un drafter (que se entrena por destilación de las distribuciones del modelo objetivo, no por alineamiento). La model card indica que el entrenamiento no está finalizado y que versiones posteriores cambiarán los resultados.

## Capacidades

- Borrado especulativo de 7 tokens por paso para tres modelos objetivo: Qwen3.8-27B, Qwen3.5-9B y Qwen3.5-0.8B con un único directorio de pesos.
- Aceleración de decodificación sin pérdida: el modelo objetivo verifica cada token, por lo que la salida es idéntica a la decodificación normal.
- Coste de borrado O(1) en longitud de contexto: un prompt de 50.000 tokens cuesta lo mismo de borrar que uno corto.
- Compatibilidad con borrado n-gram, combinable mediante el modo `n-gram_with_deeponet`.
- Orientación a agentes de código: los datos de entrenamiento son mayoritariamente salidas de Cline, por lo que el borrado rinde mejor en código y llamadas a herramientas.
- No es un modelo generativo autónomo: no responde prompts por sí mismo ni soporta tool calling ni razonamiento multi-step de forma independiente.
- No soporta visión, audio ni modo thinking propio.
- No carga en `transformers` ni en otros motores: requiere el motor QVB8 v1.5.0 o superior.

## Casos de uso

- Aceleración de servidores de código en producción: desplegar Qwen3.8-27B con este drafter en el motor QVB8 para reducir la latencia de generación en asistentes de código, donde el borrado acierta más por la predictibilidad del siguiente token (1,33x en las pruebas del autor).
- Agentes de codificación multi-turno: integrar el drafter en pipelines de agentes estilo Cline para acelerar la generación de parches, llamadas a herramientas y edición de archivos, el escenario para el que fue entrenado.
- Despliegue de modelos pequeños en hardware limitado: usar Qwen3.5-0.8B con el drafter para obtener 1,15x de aceleración con un coste de memoria despreciable (141 MB), útil en entornos con presupuesto de VRAM ajustado.
- Servicio combinado n-gram + DeepONet: activar `--drafter n-gram_with_deeponet` para maximizar el throughput en los tres tamaños, con ganancias de 1,34x a 1,75x según el modelo.
- Evaluación de técnicas de decodificación especulativa: investigar el enfoque DeepONet frente a drafters convencionales, ya que el autor lo presenta como el primer drafter público entrenado con esta arquitectura.
- Aceleración de contextos largos: aprovechar la propiedad O(1) para servir prompts de decenas de miles de tokens (por ejemplo, análisis de repositorios completos) sin que el coste de borrado crezca con el contexto.
- Prototipado en una DGX Spark: reproducir los números del autor en un equipo compacto antes de escalar a otras GPU.

## Benchmarks y rendimiento

Resultados de tokens por segundo sobre 30 peticiones de agente de código (Cline) grabadas, decodificación greedy, una ejecución por petición, medidos en una DGX Spark con el motor QVB8:

| Modelo objetivo | Plano | n-gram | DeepONet | n-gram + DeepONet |
|---|---|---|---|---|
| Qwen3.8-27B | 5,2 | 6,0 (1,15x) | 6,9 (1,33x) | 7,2 (1,38x) |
| Qwen3.5-9B | 13,1 | 17,4 (1,33x) | 21,2 (1,62x) | 22,9 (1,75x) |
| Qwen3.5-0.8B | 50,8 | 57,0 (1,12x) | 58,3 (1,15x) | 68,2 (1,34x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, algo coherente con la naturaleza del modelo: no es un modelo evaluable por calidad de respuesta, sino un acelerador que no altera la salida del modelo objetivo. El autor indica que un drafter DFlash dedicado es más rápido que este en el 27B, mientras que en el 9B este drafter fue superior en su prueba.

## Requisitos de hardware

- VRAM estimada para el drafter: muy baja; 141 MB en disco para los tres adaptadores, más el espacio de los estados ocultos que consume.
- El modelo objetivo domina el consumo: el pack Qwen3.8-27B en fp16 ocupa 22,2 GB y el Qwen3.5-9B, 7,6 GB.
- GPU recomendadas: el autor midió en una DGX Spark; no se especifican otras GPU soportadas. El 27B en fp16 requiere previsiblemente GPUs de 24 GB o más (A100, H100, RTX 4090) y el 9B cabe en consumer GPU de gama alta.
- Cabe en consumer GPU: sí, siempre que el modelo objetivo quepa; el drafter en sí es marginal.
- Opciones de despliegue: exclusivamente el motor QVB8 v1.5.0 o superior (`scripts/servers/llm_server.sh`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 3 ms por paso de borrado; throughput medido de 6,9 a 58,3 tokens/s según el modelo objetivo (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-DeepONet-Drafter-preview | Drafter DeepONet genérico | 70,5 M | O(1) en contexto | Apache-2.0 | Hugging Face, solo motor QVB8 |
| Drafter DFlash (mencionado por el autor) | Drafter dedicado | no disponible | no disponible | no disponible | no disponible |
| Drafters convencionales (modelo pequeño o copia parcial) | Drafter específico por objetivo | variable | depende del drafter | variable | ecosistema transformers/vLLM |
| Borrado n-gram | Método sin modelo | 0 | O(1) | según implementación | integrado en motores como QVB8 |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada; el autor solo aporta la comparación cualitativa con DFlash (más rápido en el 27B, más lento en el 9B según su prueba) y con el borrado n-gram (medido en la tabla de rendimiento).

## Limitaciones y advertencias

- Es una versión preview: el entrenamiento no está finalizado y los resultados cambiarán en versiones posteriores.
- Solo acelera la decodificación; no mejora la calidad ni cambia las respuestas del modelo objetivo.
- La ganancia depende del contenido: es mayor en código y llamadas a herramientas y menor en texto libre en cantonés y mandarín.
- No es el drafter más rápido: un DFlash dedicado supera a este en el 27B.
- Dependencia total del motor QVB8 v1.5.0 o superior; no carga en `transformers` ni en otros motores, lo que limita su portabilidad.
- Solo admite tres modelos objetivo concretos; cualquier otro se rechaza al arrancar.
- Los números de velocidad provienen de una única máquina (DGX Spark) y un único conjunto de 30 peticiones; no son extrapolables sin validación propia.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre salidas de Cline, el borrado puede estar sesgado hacia patrones de código y agentes.
- Riesgo de alucinación: no aplica al drafter en sí, ya que el modelo objetivo verifica cada token; el riesgo reside en el modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantía alguna (ver el disclaimer del README del motor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addiesam/Qwen-DeepONet-Drafter-preview
- Motor QVB8: https://github.com/addiesam/qvb8
- Pack Qwen3.8-27B: https://huggingface.co/addiesam/Qwen3.8-27B_qvb8_1e-3_fp16
- Pack Qwen3.5-9B: https://huggingface.co/addiesam/Qwen3.5-9B_qvb8_1e-3_fp16
- Modelo objetivo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo objetivo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo objetivo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Patrocinio del autor: https://github.com/sponsors/addiesam
- Paper citado (título truncado en la model card): Sam, Chi Ngai, "A DeepONet Drafter for Speculative Decoding: Block-Parallel Drafting from the Target..." (enlace no disponible)
