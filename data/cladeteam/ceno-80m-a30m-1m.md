# CladeTeam/CENO-80M-A30M-1m

## Resumen

CENO-80M-A30M-1m es el checkpoint de contexto largo (1M) de CENO, un modelo fundacional de ADN de 80M de parametros desarrollado por CladeTeam. Se trata de un modelo de lenguaje causal sobre secuencia genomica construido sobre una columna vertebral hibrida Mamba / Attention / Mixture-of-Experts inspirada en Nemotron-H, sin necesidad de alineamientos multiples de secuencia (MSA) como entrada. El modelo opera a nivel de caracter (bases de ADN mapeadas a sus codigos ASCII), con un vocabulario de solo 512 tokens.

Este checkpoint corresponde a la etapa 4 del entrenamiento (extension de contexto largo), completada en la iteracion final 11.920, con un contexto de entrenamiento de 1.048.576 tokens. Acumula 500.000 millones de tokens en las cuatro etapas y 79,3M de parametros totales con 29,0M activos gracias al enrutamiento top-2 sobre 8 expertos. Es relevante porque demuestra que un modelo de apenas 80M de parametros puede alcanzar ventanas de contexto de un millon de tokens sobre secuencias genomicas, un regimen donde los transformers densos resultan prohibitivos en coste.

La familia CENO se orienta a generacion de secuencia genomica, extraccion de embeddings y adaptacion posterior (fine-tuning, probing) para tareas de genomica. La licencia Apache-2.0 y el codigo empaquetado en el repositorio facilitan su uso en investigacion y en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / Attention / Mixture-of-Experts (Nemotron-H) |
| Parametros totales | 79.290.560 (79,3M) |
| Parametros activos | 28.958.912 (29,0M) |
| Longitud de contexto | 1.048.576 tokens de entrenamiento; sin ventana fija (Mamba) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no aplica; secuencia genomica (ADN) a nivel de caracter |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Capas ocultas | 9 |
| Tamano oculto | 512 |
| Cabezas de atencion | 8 |
| Tamano intermedio | 2048 |
| Expertos (MoE) | 8, top-2 por token |
| Vocabulario | 512 (byte / caracter) |
| Precision | bfloat16 |
| `model_type` | `ceno` |
| Clase de arquitectura | `CENOForCausalLM` |

## Arquitectura y entrenamiento

El modelo combina capas Mamba (modelo de espacio de estados), capas de atencion y capas de mezcla de expertos en una columna vertebral de 9 capas ocultas y 512 dimensiones, con 8 expertos y enrutamiento top-2 por token. Esta hibridacion reduce el coste computacional frente a un transformer denso equivalente y, gracias a Mamba, no impone una ventana de contexto fija: la longitud de 1.048.576 tokens es la secuencia de entrenamiento, no un limite duro. El tokenizador es de nivel de caracter, derivado del `CharLevelTokenizer` de Evo2 (Arc Institute), que mapea cada base de ADN a su codigo ASCII.

El entrenamiento se estructuro en cuatro etapas. Las etapas 1 y 2 usaron contexto de 8.192 y batch global de 1.024 durante 23.841 y 11.920 iteraciones (200.000M + 100.000M tokens). La etapa 3 empleo contexto de 131.072 y batch global de 16 durante 47.683 iteraciones (100.000M tokens). La etapa 4, la de este checkpoint, uso contexto de 1.048.576, batch global de 8 y 11.920 iteraciones (100.000M tokens), hasta completar 95.360 de las 95.367 muestras planificadas. El total acumulado asciende a 500.000M de tokens. El coste 6ND reportado es de 8,69e+19 FLOPs acumulados y 1,74e+19 FLOPs en la etapa 4, calculado sobre los 29,0M de parametros activos (convencion, no medicion real). No se documenta RLHF ni DPO en la informacion disponible. El repositorio actualiza los pesos desde la iteracion 9.500 a la 11.920; los pesos antiguos siguen accesibles en la revision `i9500`.

## Capacidades

- Generacion de secuencia genomica autoregresiva a nivel de base (ADN).
- Extraccion de embeddings para tareas posteriores de genomica (probing, clasificacion).
- Modelado de dependencias de muy largo alcance gracias a la ventana de 1M tokens y a las capas Mamba.
- Adaptacion mediante fine-tuning para tareas especificas de genomica.
- La variante MSA de la familia (`CENO-P-*`) habilita prediccion de efecto de variante (VEP) mediante delta de log-verosimilitud entre secuencia silvestre y variante.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo thinking segun la informacion disponible.
- El soporte multilingue no aplica: la entrada es secuencia de ADN, no lenguaje natural.

## Casos de uso

- Modelado de genomas completos: procesar regiones de hasta un millon de bases en una sola pasada para capturar interacciones regulatorias de largo alcance, aprovechando que Mamba no impone ventana fija.
- Extraccion de embeddings genomicos: generar representaciones de secuencia para alimentar clasificadores o modelos de regresion en tareas como prediccion de elementos regulatorios.
- Fine-tuning para tareas de genomica supervisadas: adaptar el checkpoint base a tareas concretas (por ejemplo, prediccion de senales de splicing) con conjuntos etiquetados.
- Prediccion de efecto de variante (via la variante MSA de la familia): puntuar secuencias silvestres frente a variantes con delta de log-verosimilitud para priorizar variantes candidatas.
- Generacion de secuencias sinteticas de ADN: muestrear secuencias plausibles bajo el modelo para experimentos de diseno o aumento de datos.
- Investigacion sobre arquitecturas hibridas eficientes: servir como banco de pruebas de bajo coste (80M de parametros) para estudiar el comportamiento Mamba/MoE en contexto de un millon de tokens.
- Preentrenamiento base para modelos genomicos mayores: usar los pesos como inicializacion en pipelines de escalado dentro de la familia CENO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras publicadas para CENO-80M antes de la revision se midieron sobre la iteracion 9.500 y siguen siendo reproducibles cargando la revision `i9500`.

## Requisitos de hardware

- Inferencia en GPU obligatoria: las capas Mamba requieren kernels CUDA, por lo que las pasadas forward y la generacion necesitan GPU. La carga de configuracion, tokenizador y pesos es segura en CPU.
- VRAM estimada: con 79,3M de parametros en bfloat16, los pesos ocupan aproximadamente 0,16 GB; el consumo real dependera de la longitud de secuencia y de las activaciones, especialmente en prefills largos.
- GPU recomendadas: cualquier GPU CUDA moderna; una RTX 4090 o superior es adecuada. Para prefills de mas de 131.072 tokens se recomienda la entrada vLLM del repositorio, ya que la ruta HF esta limitada a 131.072 tokens por prefill en una sola GPU.
- Cabe holgadamente en GPU de consumo (por ejemplo, RTX 3060 en adelante) para secuencias moderadas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (pila probada: PyTorch 2.7.0a0, Transformers 4.48.3, mamba-ssm 2.2.4, causal-conv1d 1.2.2.post1, FlashAttention 2.7.3); vLLM mediante la entrada del repositorio de codigo para prefills grandes. HF y vLLM usan entornos separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia |
|---|---|---|---|---|
| CENO-80M-A30M-1m | 79,3M totales / 29,0M activos | 1.048.576 (entrenamiento) | Mamba/Attention/MoE hibrida | Apache-2.0 |
| Evo2 (Arc Institute) | no disponible en la informacion | no disponible | transformer genomico | no disponible en la informacion |
| Nemotron-H (NVIDIA) | familia de mayor tamano | variable | Mamba/Attention/MoE | Apache-2.0 (base del codigo) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparacion con Evo2 se limita a la reutilizacion de su tokenizador de nivel de caracter; no se aportan cifras de parametros ni contexto para ese modelo.

## Limitaciones y advertencias

- El modelo es un checkpoint base: no esta afinado para instrucciones ni para tareas concretas; requiere adaptacion para uso productivo.
- La correccion numerica no garantiza generacion libre de repeticiones ni biologicamente funcional; las secuencias generadas deben validarse experimentalmente.
- Requiere GPU con kernels CUDA para inferencia; no funciona en CPU para forward ni generacion.
- La ruta HF de precision esta limitada a 131.072 tokens por prefill en una sola GPU; para contextos mayores hay que usar vLLM.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre secuencias genomicas, puede reflejar los sesgos de composicion de los genomas presentes en el corpus.
- Riesgo de alucinacion: aplicable en el sentido de generar secuencias plausibles pero no funcionales; no hay metricas de calibracion publicadas.
- Limitaciones de idioma: no aplica lenguaje natural; el modelo no procesa texto convencional.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el codigo empaquetado deriva de Nemotron-H (NVIDIA) y el tokenizador de Evo2 (Arc Institute), ambos Apache-2.0; deben conservarse los avisos de atribucion en `LICENSE` y `NOTICE`.
- Las cifras de benchmarks previas a la revision corresponden a la iteracion 9.500; para reproducirlas hay que cargar la revision `i9500`.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/CENO-80M-A30M-1m
- Repositorio de codigo CENO: https://github.com/CladeTeam/CENO
- Revision de pesos i9.500: https://huggingface.co/CladeTeam/CENO-80M-A30M-1m/tree/i9500
