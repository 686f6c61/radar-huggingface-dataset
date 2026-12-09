# CladeTeam/CENO-80M-A30M-1m

## Resumen

CENO-80M-A30M-1m es el checkpoint de contexto largo (hasta 1.048.576 tokens de entrenamiento) del modelo fundacional de ADN CENO, desarrollado por CladeTeam. Se trata de un modelo de lenguaje causal sobre secuencia genomica construido sobre una columna vertebral hibrida Mamba / Attention / Mixture-of-Experts inspirada en la arquitectura Nemotron-H de NVIDIA, sin necesidad de alineamientos multiples de secuencia (MSA) como entrada. Con 79,3 millones de parametros totales y 29,0 millones activos por token (8 expertos, top-2), esta pensado como modelo base para generacion de secuencias genomicas y extraccion de embeddings, no como asistente conversacional.

El modelo forma parte de la familia CENO de modelos fundacionales de ADN. Este checkpoint corresponde a la etapa 4 de entrenamiento (extension de contexto largo), y acumula 500.000 millones de tokens a lo largo de las cuatro etapas, de los cuales 100.000 millones corresponden solo a esta etapa final con contexto de 1.048.576 tokens. La tokenizacion es a nivel de caracter (mapeo de bases de ADN a sus codigos ASCII), con un vocabulario de 512 entradas.

Su relevancia actual radica en que ofrece contexto genomico extremadamente largo en un modelo muy compacto (0,3 GB de repositorio), lo que permite modelar regiones regulatorias distantes y variantes estructurales que los modelos de contexto corto no capturan. Requiere GPU con nucleos CUDA para las capas Mamba, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / Attention / Mixture-of-Experts (Nemotron-H) |
| Parametros totales | 79.290.560 (79,3M) |
| Parametros activos | 28.958.912 (29,0M), MoE con 8 expertos y top-2 por token |
| Longitud de contexto | 1.048.576 tokens de entrenamiento (sin ventana fija por la arquitectura Mamba) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | no disponible (modelo de secuencia genomica, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral hibrida que combina capas Mamba (modelo de espacio de estados), atencion y mezcla de expertos, siguiendo el diseno Nemotron-H. Cuenta con 9 capas ocultas, tamano oculto de 512, 8 cabezas de atencion, tamano intermedio de 2048 y 8 expertos con enrutamiento top-2. La tokenizacion es a nivel de caracter, mapeando cada base de ADN a su codigo de byte ASCII, con un vocabulario de 512 entradas. El modelo no requiere MSA como entrada.

El entrenamiento se organizo en cuatro etapas: las etapas 1 y 2 con contexto de 8192 y lote global de 1024 (23.841 y 11.920 iteraciones, 200.000 y 100.000 millones de tokens respectivamente); la etapa 3 con contexto de 131.072 y lote global de 16 (47.683 iteraciones, 100.000 millones de tokens); y la etapa 4, este checkpoint, con contexto de 1.048.576 y lote global de 8 (11.920 iteraciones, 100.000 millones de tokens). El computo acumulado segun la convencion 6ND es de 8,69e+19 FLOPs (evaluado sobre parametros activos), y de 1,74e+19 FLOPs para la etapa 4. El checkpoint corresponde a la iteracion final 11.920, que completa 95.360 de las 95.367 muestras planificadas; los pesos anteriores de la iteracion 9.500 siguen disponibles en la revision `i9500`.

## Capacidades

- Generacion de secuencias genomicas de ADN a nivel de caracter.
- Extraccion de embeddings de secuencias de ADN para tareas posteriores (probing, clasificacion).
- Modelado de dependencias de muy largo alcance gracias al contexto de 1.048.576 tokens y a la ausencia de ventana fija en la arquitectura Mamba.
- Adaptacion posterior mediante fine-tuning para tareas genomicas especificas.
- Puntuacion de secuencias mediante log-verosimilitud (base para evaluacion de efecto de variantes en los checkpoints MSA de la familia).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM de proposito general.
- No dispone de capacidades multilingues de lenguaje natural ni de vision o audio.

## Casos de uso

- Modelado de regiones regulatorias distantes: el contexto de 1.048.576 tokens permite capturar interacciones entre elementos reguladores separados por cientos de kilobases, algo inviable con modelos de contexto corto.
- Extraccion de embeddings para clasificacion genomica: se usan las representaciones internas del modelo como caracteristicas para tareas downstream como prediccion de elementos funcionales.
- Fine-tuning para tareas especificas de genomica: partiendo del checkpoint base, se adapta a tareas como prediccion de senales de splicing o regiones de union de proteinas.
- Puntuacion de secuencias de referencia frente a variantes: aunque la evaluacion de efecto de variantes (VEP) se asocia a los checkpoints MSA (CENO-P-*), el modelo base permite calcular diferencias de log-verosimilitud entre secuencias.
- Investigacion en modelos de lenguaje de ADN: su tamano compacto (0,3 GB) y licencia Apache-2.0 lo hacen adecuado para experimentacion academica y reproduccion de resultados.
- Analisis de variantes estructurales de gran escala: la ventana efectiva larga permite procesar reordenamientos que abarcan multiples genes en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras publicadas para CENO-80M antes de la revision se midieron sobre la iteracion 9.500 y que el informe tecnico se esta actualizando a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 79,3M parametros en bfloat16 el peso ronda los 0,16 GB, aunque el contexto de 1.048.576 tokens domina el consumo de memoria.
- GPU recomendadas: se requiere GPU con soporte de nucleos CUDA para las capas Mamba; el stack probado es PyTorch 2.7.0a0 (NVIDIA 25.03), Transformers 4.48.3, mamba-ssm 2.2.4, causal-conv1d 1.2.2.post1 y FlashAttention 2.7.3.
- Cabe en GPU de consumo (por ejemplo, RTX 4090) para contextos moderados, aunque el prefill de contexto completo exige mas memoria.
- La ruta de precision de Hugging Face es de una sola GPU, sin padding, y admite como maximo 131.072 tokens por prefill; para prefills mayores debe usarse la entrada vLLM del repositorio.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y vLLM (entornos separados). La carga de configuracion, tokenizer y pesos es segura en CPU, pero el forward y la generacion requieren GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| CENO-80M-A30M-1m | 79,3M totales / 29,0M activos | 1.048.576 tokens de entrenamiento | Mamba/Attention/MoE | Apache-2.0 | Modelo de ADN, sin MSA, requiere GPU |
| CENO-P-* (familia CENO) | no disponible | no disponible | no disponible | Apache-2.0 | Checkpoints MSA orientados a VEP |
| Evo2 (Arc Institute) | no disponible | no disponible | no disponible | Apache-2.0 (tokenizer derivado) | Referencia de tokenizer de nivel de caracter |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de ADN, no un asistente de lenguaje natural; no debe esperarse conversacion ni capacidades de razonamiento general.
- La correccion numerica no garantiza generaciones libres de repeticiones ni biologicamente funcionales, segun advierte la model card.
- Requiere GPU con nucleos CUDA para forward y generacion; no es desplegable en CPU para inferencia.
- La ruta de precision de Hugging Face limita el prefill a 131.072 tokens; contextos mayores exigen vLLM.
- No se han facilitado datos sobre sesgos, tasas de alucinacion ni cobertura de idiomas.
- Las cifras de benchmarks previas corresponden a la iteracion 9.500, no a este checkpoint final.
- Licencia Apache-2.0 permite uso comercial, pero el codigo del modelo deriva de la implementacion Nemotron-H de NVIDIA y el tokenizer del `CharLevelTokenizer` de Evo2, ambos Apache-2.0; deben respetarse los archivos LICENSE y NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/CENO-80M-A30M-1m
- Repositorio de codigo CENO: https://github.com/CladeTeam/CENO
- Revision de pesos i9.500: https://huggingface.co/CladeTeam/CENO-80M-A30M-1m/tree/i9500
