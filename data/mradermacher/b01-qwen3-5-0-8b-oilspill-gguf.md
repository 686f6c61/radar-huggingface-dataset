# mradermacher/B01-Qwen3.5-0.8B-OilSpill-GGUF

## Resumen

B01-Qwen3.5-0.8B-OilSpill-GGUF es la publicacion de cuantizaciones estaticas en formato GGUF del modelo B01-Qwen3.5-0.8B-OilSpill, un modelo de 0,8 mil millones de parametros derivado de la familia Qwen3.5. La cuantizacion la realiza el usuario mradermacher mediante su flujo automatizado de conversion a GGUF, a partir de los pesos originales publicados en Hugging Face por hardyihan.

El interes de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3.5 en hardware modesto, incluidos portatiles y equipos sin GPU dedicada, gracias a los distintos niveles de cuantizacion disponibles desde Q2_K hasta Q8_0 y x-f16. Al tratarse de una cuantizacion de terceros, no hay informacion publicada sobre el proceso de entrenamiento del modelo base, sus datos de entrenamiento ni sus resultados de evaluacion.

La informacion disponible en la model card es minima: unicamente una lista de los tipos de cuantizacion generados y la referencia al repositorio original. Cualquier dato no presente en esa metadata se indica como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5 (transformer, detalles no disponibles) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que se trata de cuantizaciones estaticas con version de cuantizacion 2 y tensores cuantizados en salida, realizadas mediante una conversion de tipo HF (Hugging Face) a GGUF. El modelo base pertenece a la familia Qwen3.5, segun el identificador B01-Qwen3.5-0.8B-OilSpill, con aproximadamente 0,8 mil millones de parametros.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos, si hubo tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. El sufijo OilSpill sugiere que el modelo original ha sido especializado o ajustado en un dominio concreto relacionado con vertidos de petroleo, pero no hay documentacion publicada que lo confirme ni que describa el corpus utilizado para ese ajuste.

## Capacidades

- Generacion de texto en espanol e ingles: no confirmado en la informacion disponible; depende de las capacidades del modelo base Qwen3.5.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo y tool calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponible.
- Ejecucion en hardware de consumo gracias a la gama de cuantizaciones GGUF disponibles.

La unica capacidad confirmada por la metadata es la de ejecucion en formato GGUF con cuantizaciones de distintos niveles de precision, desde Q2_K hasta Q8_0 y x-f16.

## Casos de uso

- Inferencia local en portatil sin GPU: las cuantizaciones Q4_K_S y Q4_K_M permiten ejecutar un modelo de 0,8 mil millones de parametros en CPU o en GPU integrada con pocos gigabytes de RAM, usando llama.cpp o Ollama.
- Prototipado rapido de pipelines de generacion de texto: al cargar en minutos gracias al tamano reducido, sirve para validar integraciones antes de escalar a modelos mayores.
- Aplicaciones de bajo consumo en entornos con memoria restringida: la variante Q2_K reduce el peso del modelo al minimo, adecuada para dispositivos embebidos o contenedores con limites estrictos de RAM.
- Evaluacion de la familia Qwen3.5 sin acceso a infraestructura: permite a desarrolladores e investigadores probar el comportamiento de la familia en su propio hardware antes de delegar en versiones mayores.
- Clasificacion y extraccion de entidades en textos cortos: modelos del rango de 0,8 mil millones suelen usarse para tareas de etiquetado y extraccion con latencia baja; el dominio OilSpill podria orientarlo a documentos tecnicos de petroleo, aunque no hay evidencia publicada de su rendimiento.
- Base para ajuste fino posterior: los pesos GGUF son utiles para inferencia, pero para reentrenamiento se partiria del modelo original de hardyihan; no obstante, las cuantizaciones permiten comparar calidad entre niveles de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia (0,8 mil millones de parametros):
  - Q2_K: aproximadamente 0,4-0,6 GB de pesos, mas overhead de contexto y runtime (estimacion orientativa, no publicada).
  - Q4_K_M: aproximadamente 0,6-0,8 GB de pesos (estimacion orientativa).
  - Q8_0: aproximadamente 0,9-1,1 GB de pesos (estimacion orientativa).
  - x-f16: aproximadamente 1,6 GB de pesos (estimacion orientativa).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. Para maximizar throughput, GPUs de consumo como RTX 3060 o superiores son suficientes.
- Caben en practicamente cualquier GPU de consumo actual y en muchos equipos solo con CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y servidores compatibles con GGUF; vLLM y TGI no utilizan GGUF como formato nativo, por lo que habria que partir del modelo original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones GGUF | Licencia | Observaciones |
|---|---|---|---|---|---|
| B01-Qwen3.5-0.8B-OilSpill-GGUF | 0,8B (segun nombre) | no disponible | x-f16, Q2_K a Q8_0, IQ4_XS | no disponible | Cuantizacion de terceros; metadata minima |
| B01-Qwen3.5-0.8B-OilSpill (original) | 0,8B (segun nombre) | no disponible | no aplica | no disponible | Pesos originales en HF |
| Otros modelos Qwen3.5 de 0,8B | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No hay datos de rendimiento comparativo ni informacion publicada sobre modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta licencia; antes de usar el modelo en produccion es imprescindible consultar la licencia del modelo original en https://huggingface.co/hardyihan/B01-Qwen3.5-0.8B-OilSpill.
- Se recomienda verificar la calidad de la cuantizacion en funcion del nivel elegido: las cuantizaciones por debajo de Q4 suelen introducir perdida de calidad apreciable en modelos de este tamano.
- No hay informacion sobre sesgos, idiomas soportados ni tendencia a la alucinacion; el modelo hereda los de la familia Qwen3.5.
- El sufijo OilSpill sugiere especializacion en un dominio, pero no hay documentacion que describa el corpus ni sus posibles sesgos.
- Al tratarse de una cuantizacion de terceros, no existe garantia de soporte ni de actualizaciones por parte del autor original.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin verificarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/B01-Qwen3.5-0.8B-OilSpill-GGUF
- Modelo original: https://huggingface.co/hardyihan/B01-Qwen3.5-0.8B-OilSpill
