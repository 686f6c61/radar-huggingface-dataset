# CladeTeam/CENO-80M-1m

## Resumen

CENO-80M-A30M-1m es el checkpoint de contexto largo (hasta 1.048.576 tokens de entrenamiento) del modelo fundacional de ADN CENO, desarrollado por CladeTeam. Se trata de un modelo de lenguaje causal sobre secuencia genomica construido sobre una columna vertebral hibrida Nemotron-H que combina capas Mamba, atencion y mezcla de expertos (MoE), sin necesidad de alineamientos multiples de secuencia (MSA) como entrada.

Con 79,3 millones de parametros totales y 29,0 millones activos por token (8 expertos, top-2), el modelo esta disenado para generacion de secuencias genomicas y extraccion de embeddings, asi como para adaptacion posterior (fine-tuning, probing) en tareas de genomica. Su tokenizador es a nivel de caracter, mapeando cada base de ADN a su codigo de byte ASCII, con un vocabulario de solo 512 entradas.

Este checkpoint corresponde a la etapa 4 (extension de contexto largo) del entrenamiento, con 100.000 millones de tokens en esta fase y 500.000 millones acumulados en las cuatro etapas. Es relevante porque ofrece una ventana de contexto genomico muy amplia (mas de un millon de tokens) en un modelo compacto y con licencia Apache-2.0, lo que facilita su uso en investigacion genomica sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / Attention / Mixture-of-Experts (Nemotron-H) |
| Parametros totales | 79.290.560 (79,3 M) |
| Parametros activos | 28.958.912 (29,0 M) |
| Longitud de contexto | 1.048.576 tokens de entrenamiento (sin ventana fija por arquitectura) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (modelo de secuencia genomica, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Capas ocultas | 9 |
| Tamano oculto | 512 |
| Cabezas de atencion | 8 |
| Tamano intermedio | 2048 |
| Expertos (MoE) | 8 (top-2 por token) |
| Vocabulario | 512 (byte / caracter) |
| Precision | bfloat16 |
| `model_type` | `ceno` |
| Clase de arquitectura | `CENOForCausalLM` |

## Arquitectura y entrenamiento

La columna vertebral es una arquitectura hibrida Nemotron-H que intercala capas Mamba, atencion y mezcla de expertos. El modelo tiene 9 capas ocultas con tamano oculto de 512 y tamano intermedio de 2048, 8 cabezas de atencion y 8 expertos con enrutamiento top-2 por token. El tokenizador es a nivel de caracter (derivado del `CharLevelTokenizer` de Evo2 del Arc Institute), mapeando las bases de ADN a sus codigos ASCII, con un vocabulario de 512 entradas. La ausencia de una ventana de contexto fija en la arquitectura Mamba implica que `max_position_embeddings` en `config.json` es nominal y no restrictivo.

El entrenamiento se estructuro en cuatro etapas. Las etapas 1 y 2 se realizaron con contexto de 8.192 y lote global de 1.024 durante 23.841 y 11.920 iteraciones respectivamente (200.000 millones + 100.000 millones de tokens). La etapa 3 uso contexto de 131.072 y lote global de 16 durante 47.683 iteraciones (100.000 millones de tokens). La etapa 4, correspondiente a este checkpoint, se ejecuto con contexto de 1.048.576 y lote global de 8 durante 11.920 iteraciones, completando 100.000 millones de tokens. El total acumulado asciende a 499.975.716.864 tokens (500.000 millones). El computo convencional 6ND acumulado es de 8,69e+19 FLOPs (con N = 28.958.912 parametros activos y D = 500.000 millones de tokens). No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de secuencias genomicas de ADN a nivel de caracter.
- Extraccion de embeddings de secuencia genomica para tareas posteriores (probing, clasificacion).
- Modelado de contexto largo: entrenado con secuencias de hasta 1.048.576 tokens, sin ventana fija por la arquitectura Mamba.
- Capacidad de adaptacion posterior mediante fine-tuning para tareas de genomica.
- Prediccion de efectos de variantes (VEP) mediante comparacion de log-verosimilitud entre secuencia wild-type y variante (funcionalidad documentada en la familia, con checkpoints especificos `CENO-P-*`; este checkpoint base es el punto de partida).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje natural: es un modelo de secuencia genomica.
- Capacidades multilingues: no aplicable (no procesa lenguaje natural).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en genomica comparativa: el modelo puede procesar regiones genomicas de mas de un millon de pares de bases en una sola pasada gracias a su contexto de entrenamiento de 1.048.576 tokens, lo que permite modelar dependencias de largo alcance entre elementos regulatorios distantes.
- Extraccion de embeddings para clasificacion de elementos funcionales: se pueden obtener representaciones de secuencias genomicas y usarlas como entrada a clasificadores ligeros para identificar promotores, enhancers u otras regiones regulatorias.
- Punto de partida para fine-tuning en tareas especificas: al ser un checkpoint base de 80 M de parametros con licencia Apache-2.0, es adecuado para adaptacion supervisada en tareas como prediccion de estructura secundaria de ARN o anotacion de variantes.
- Prediccion de efectos de variantes (VEP): puntuando la diferencia de log-verosimilitud entre secuencia de referencia y variante, se puede priorizar variantes candidatas en estudios de asociacion genomica (la familia incluye checkpoints `CENO-P-*` especializados en esta tarea).
- Generacion de secuencias sinteticas de ADN: el modelo puede generar secuencias genomicas plausibles para aumento de datos o diseno de experimentos, siempre con validacion biologica posterior.
- Analisis de variacion estructural: la ventana de contexto larga permite modelar haplotipos completos o regiones con reorganizaciones complejas sin truncar la secuencia.
- Docencia y prototipado en bioinformatica: su tamano compacto (29 M de parametros activos) y su licencia permisiva lo hacen accesible para entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que los numeros de benchmarks publicados para CENO-80M antes de la revision de pesos se midieron sobre la iteracion 9.500, y que el informe tecnico se esta actualizando a este checkpoint. Los pesos de la iteracion 9.500 siguen disponibles en la etiqueta de revision `i9500`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 79,3 M de parametros en bfloat16, los pesos ocupan aproximadamente 0,16 GB; con overhead de activaciones y kernels Mamba, el consumo practico es de pocos GB, aunque no se especifica una cifra exacta en la informacion disponible.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; no se requiere una GPU de datacenter. Una RTX 4090 o incluso GPUs consumer de gama media son adecuadas.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Requisito critico: las capas Mamba requieren kernels CUDA, por lo que las pasadas forward y la generacion necesitan GPU. La carga de configuracion, tokenizador y pesos es segura en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM (entrada especifica en el repositorio de codigo para prefills mayores). La ruta de precision de HF es de una sola GPU, sin padding y permite como maximo 131.072 tokens por prefill; para prefills mayores se debe usar la entrada vLLM del repositorio.
- Stack probado: PyTorch 2.7.0a0 (NVIDIA 25.03), Transformers 4.48.3, mamba-ssm 2.2.4, causal-conv1d 1.2.2.post1 y FlashAttention 2.7.3. HF y vLLM usan entornos separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CENO-80M-A30M-1m | 79,3 M totales / 29,0 M activos | 1.048.576 tokens de entrenamiento | Mamba / Attention / MoE hibrida | Apache-2.0 | Hugging Face |
| Evo2 (Arc Institute) | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |
| Otros modelos genomicos de la familia CENO (`CENO-P-*`) | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Es un modelo de secuencia genomica, no un modelo de lenguaje natural: no debe esperarse que genere texto en castellano ni que responda a instrucciones conversacionales.
- La correccion numerica del modelo no garantiza generacion libre de repeticiones ni biologicamente funcional; las secuencias generadas requieren validacion biologica.
- Requiere GPU para inferencia (kernels Mamba en CUDA); no puede ejecutarse en CPU para forward o generacion.
- La ruta de precision de HF limita los prefills a 131.072 tokens; para contextos mayores es necesario usar la implementacion vLLM del repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre secuencias genomicas, puede reflejar sesgos de composicion del dataset de entrenamiento (no detallado).
- Riesgo de alucinacion: no aplicable en el sentido convencional, pero el modelo puede generar secuencias genomicas plausibles que no correspondan a secuencias reales.
- Limitaciones de idioma: no aplicable; el vocabulario es de caracteres de ADN (512 entradas).
- Restricciones de licencia: Apache-2.0 permite uso comercial; el codigo del modelo deriva de la implementacion Nemotron-H de NVIDIA (Apache-2.0) y el tokenizador del `CharLevelTokenizer` de Evo2 (Apache-2.0); consultar los archivos `LICENSE` y `NOTICE` del repositorio para la atribucion completa.
- Los numeros de benchmarks publicados antes de la revision corresponden a la iteracion 9.500, no al checkpoint final 11.920; para reproducibilidad usar `revision="i9500"`.
- El checkpoint es la iteracion final de la etapa 4 (11.920 de 95.367 muestras planificadas; el resto es menos de un lote global).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/CENO-80M-1m
- Repositorio de codigo CENO: https://github.com/CladeTeam/CENO
- Revision de pesos i9500: https://huggingface.co/CladeTeam/CENO-80M-1m/tree/i9500
- Implementacion Nemotron-H de NVIDIA (referencia de codigo): no disponible en la informacion proporcionada
- Tokenizador CharLevelTokenizer de Evo2 (Arc Institute): no disponible en la informacion proporcionada
