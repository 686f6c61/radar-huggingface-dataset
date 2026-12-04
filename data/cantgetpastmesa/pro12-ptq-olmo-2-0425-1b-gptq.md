# cantgetpastmesa/pro12-ptq-OLMo-2-0425-1B-gptq

## Resumen

`pro12-ptq-OLMo-2-0425-1B-gptq` es una coleccion de checkpoints cuantizados con GPTQ de solo pesos (W*b*A16) sobre el modelo base `allenai/OLMo-2-0425-1B`, publicado por el usuario `cantgetpastmesa` en el marco del proyecto academico "Cuantizacion post-entrenamiento en LLMs densos y Mixture-of-Experts: evaluacion comparativa" del curso de Procesamiento de Lenguaje Natural de la Universidad de los Andes (2026). No es un modelo nuevo ni un fine-tuning: es un artefacto de investigacion que empaqueta los pesos del OLMo-2 de 1B parametros en seis configuraciones de cuantizacion distintas (de 2 a 8 bits) para comparar su comportamiento frente a la cuantizacion RTN.

El interes practico esta en que permite reproducir y auditar un estudio comparativo de GPTQ frente a RTN bajo condiciones controladas (misma semilla, mismo conjunto de calibracion, misma granularidad de grupo), algo poco habitual en publicaciones de cuantizacion. El modelo base OLMo-2-0425-1B es un transformer denso de ~1.000 millones de parametros desarrollado por el Allen Institute for AI (Ai2), con licencia Apache 2.0 y entrenamiento completamente abierto.

La relevancia es doble: por un lado, ofrece pesos de 2, 3, 4 y 8 bits listos para evaluar el trade-off entre tamano y calidad en un modelo denso pequeno; por otro, el formato es personalizado, no compatible con el cargador GPTQ estandar de `transformers`, lo que lo hace adecuado para investigacion pero no para despliegue directo en produccion sin el codigo del repositorio asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base OLMo-2-0425-1B) |
| Parametros totales | ~1.000 millones (modelo base, no disponible el dato exacto en la informacion) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ de solo pesos, asimetrico min-max por grupos, sin act-order; configuraciones de 2, 3, 4 y 8 bits |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors personalizado (`quant.safetensors` con enteros empaquetados, escalas fp16 y zero-points uint8 por grupo, mas `meta.json`) |

Configuraciones incluidas en el repositorio:

| Carpeta | Bits | Grupo | Semilla | Calibracion | Tamano (GB) |
|---|---|---|---|---|---|
| `gptq_w2g32_s0` | 2 | 32 | 0 | The Pile (validacion) | 0.37 |
| `gptq_w3g64_s0` | 3 | 64 | 0 | The Pile (validacion) | 0.45 |
| `gptq_w4g64_s0` | 4 | 64 | 0 | The Pile (validacion) | 0.59 |
| `gptq_w4g64_s1` | 4 | 64 | 1 | The Pile (validacion) | 0.59 |
| `gptq_w4g64_s2` | 4 | 64 | 2 | The Pile (validacion) | 0.59 |
| `gptq_w8g128_s0` | 8 | 128 | 0 | The Pile (validacion) | 1.10 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `allenai/OLMo-2-0425-1B`, un transformer denso de aproximadamente 1.000 millones de parametros entrenado por Ai2 con su pipeline abierto (datos, codigo y checkpoints publicos). La informacion disponible no detalla la configuracion interna del transformer (numero de capas, dimension oculta, cabezas de atencion) ni el volumen de tokens de preentrenamiento del modelo base; esos datos deben consultarse en la model card oficial de `allenai/OLMo-2-0425-1B`.

El proceso de cuantizacion aplicado es GPTQ de solo pesos con cuantizador asimetrico min-max por grupos, sin act-order y con un unico bloque por capa. Esta decision de diseno hace que la rejilla de escalas y zero-points sea identica a la que produciria RTN con los mismos bits y grupo, lo que permite una comparacion limpia entre ambos metodos en el estudio. La calibracion usa 128 secuencias de 2.048 tokens extraidas de la validacion de The Pile (`mit-han-lab/pile-val-backup`), con la semilla controlando que secuencias se seleccionan. El enrutador de los MoE (aplicable al componente MoE del estudio, no a este modelo denso), el `lm_head` y los embeddings permanecen en bf16.

El formato es personalizado: `quant.safetensors` almacena por capa lineal cuantizada los enteros empaquetados, las escalas en fp16 y los zero-points en uint8 por grupo, mientras que `meta.json` registra el modelo base, su commit (`a1847dff35000b4271fa70afc5db10fd29fedbdf`), la configuracion y la lista de capas. Las capas no cuantizadas se cargan del modelo base en ese mismo commit, por lo que la carga descarga tambien los pesos originales.

## Capacidades

- Generacion de texto autoregresiva en ingles y espanol, heredada del modelo base OLMo-2.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo y matematicas simples, con calidad propia de un modelo de esta escala.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas a ingles y espanol segun los tags del repositorio.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en cuantizacion: reproducir el estudio comparativo GPTQ frente a RTN cargando cada carpeta de configuracion y ejecutando `src/evaluar.py` y `src/cola_eval.py` del repositorio, para medir la degradacion de perplejidad y tareas downstream a 2, 3, 4 y 8 bits.
- Evaluacion de robustez a baja precision: comparar las tres semillas de 4 bits (`s0`, `s1`, `s2`) para cuantificar la varianza introducida por el conjunto de calibracion en un mismo esquema de cuantizacion.
- Docencia y formacion: usar los checkpoints como material practico en cursos de PLN o sistemas para ilustrar el impacto de la granularidad de grupo (32, 64, 128) y del numero de bits en un modelo denso pequeno.
- Prototipado en entornos con recursos limitados: la configuracion de 2 bits (0,37 GB) permite experimentar con OLMo-2-1B en hardware muy modesto, aceptando la perdida de calidad asociada.
- Analisis de eficiencia memoria-calidad: medir el trade-off entre tamano en disco y rendimiento en tareas de generacion en ingles y espanol, con vistas a decidir que configuracion desplegar en un pipeline concreto.
- Reproducibilidad de resultados academicos: el repositorio fija el commit del modelo base y las semillas de calibracion, lo que permite replicar exactamente los numeros del articulo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (`https://github.com/cantgetpastmesa/pro12_ptq`) para consultar los resultados y el articulo, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la configuracion. La de 2 bits ocupa 0,37 GB en disco; la de 8 bits, 1,10 GB. A ello hay que sumar los pesos no cuantizados (embeddings, `lm_head`) en bf16 y el overhead de activaciones y KV cache, por lo que el consumo real en VRAM sera superior al tamano del checkpoint.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder alojar las configuraciones de 2 a 4 bits; para la de 8 bits se recomienda 8 GB o mas. GPU de datacenter (A100, H100) no son necesarias para un modelo de 1B.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y equivalentes, aunque no se proporcionan cifras medidas.
- Opciones de despliegue: el formato es personalizado, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion. La carga debe hacerse con la funcion `load_quantized` del repositorio `pro12_ptq`, que reconstruye un modelo en bf16 con los pesos cuantizados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| `pro12-ptq-OLMo-2-0425-1B-gptq` (este) | ~1B (denso) | no disponible | GPTQ 2/3/4/8 bits, formato propio | Apache 2.0 | safetensors personalizado |
| `allenai/OLMo-2-0425-1B` (base) | ~1B (denso) | no disponible | bf16 | Apache 2.0 | safetensors estandar |
| Otros GPTQ de OLMo-2-1B publicos | ~1B (denso) | no disponible | GPTQ estandar | Apache 2.0 | safetensors compatible con transformers |

La comparativa con alternativas de cuantizacion estandar no puede completarse con datos de rendimiento porque la informacion disponible no incluye benchmarks. La diferencia principal frente a un GPTQ convencional es el formato personalizado y la ausencia de act-order, disenada para igualar la rejilla de RTN y facilitar la comparacion experimental.

## Limitaciones y advertencias

- Formato no estandar: no se carga con `AutoModelForCausalLM` ni con el GPTQ integrado en `transformers`; requiere el codigo del repositorio `pro12_ptq` y descarga adicional del modelo base.
- No es un modelo listo para produccion: es un artefacto de investigacion academica, sin pipeline declarado, sin descargas ni validacion externa (0 descargas y 0 likes en el momento de la consulta).
- Calidad degradada a baja precision: las configuraciones de 2 y 3 bits probablemente sufren perdida notable de calidad, aunque no se aportan cifras.
- Riesgo de alucinacion: inherente al modelo base de 1B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Cobertura idiomatica limitada: solo ingles y espanol declarados; el rendimiento en espanol no esta cuantificado en la informacion disponible.
- Sesgos: no documentados en la model card; deben asumirse los del modelo base OLMo-2 y su corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar del modelo base conviene verificar los terminos de `allenai/OLMo-2-0425-1B` y de los datos de calibracion (The Pile tiene sus propias condiciones).
- Mantenimiento incierto: repositorio de un unico autor, creado y actualizado el mismo dia (2026-12-01), sin garantia de soporte futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cantgetpastmesa/pro12-ptq-OLMo-2-0425-1B-gptq
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Repositorio del proyecto (codigo, resultados y articulo): https://github.com/cantgetpastmesa/pro12_ptq
- Dataset de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
