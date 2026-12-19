# AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6

## Resumen

Qwen4-35B-A3B-Minecraft-Clean6 es un adaptador LoRA (PEFT) entrenado por AfkaraLP sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos. El adaptador especializa al modelo en el uso de herramientas JavaScript para operar en un entorno de Minecraft Java Edition: minar, construir, navegar y gestionar inventario. Se trata, por tanto, de un modelo orientado a agentes, no de un modelo de proposito general.

El entrenamiento se realizo con refuerzo (SkyRL DPPO) sobre un conjunto de tareas de Minecraft, con 191 episodios puntuados de 192 intentos y 23 actualizaciones del optimizador. El resultado publicado por el autor es modesto: mejoras de 2 intentos sobre 32 en la suite independiente y un empeoramiento de 1 intento sobre 40 en el reteste, sin ventaja general establecida frente al modelo base. Es relevante como ejemplo de flujo completo de RL para agentes sobre un MoE grande, y como caso practico de LoRA de rango 16 servido con SGLang.

El repositorio es de 0,0 GB porque contiene unicamente el adaptador (adapter_config.json y adapter_model.safetensors), no los pesos base. La licencia no esta declarada y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA rango 16, alpha 32, dropout 0 |
| Parametros totales | 35.000 millones en el modelo base (adaptador LoRA de rango 16 sobre atencion q, k, v, o y linear attention out_proj) |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento con conversion FP8 local; servicio con Spark NVFP4 (piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark) y SGLang parcheado. Otras cuantizaciones no verificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35B totales y 3B activos. El LoRA tiene rango 16, alpha 32 y dropout cero, con objetivos en las proyecciones q, k, v, o y en la salida de atencion lineal (linear attention out_proj), lo que indica que el modelo base incorpora atencion lineal en alguna capa o bloque. El adaptador se sirve con SGLang habilitando LoRA con `--max-lora-rank 16`.

El entrenamiento uso SkyRL DPPO con variacion total binaria, delta 0,2, tasa de aprendizaje 2e-5 y ponderacion igualada de episodios. Se recolectaron seis pasos de coleccion, cuatro tareas por paso y ocho intentos por tarea, produciendo 191 episodios puntuados de 192 intentos (un intento de cosecha de trigo fallo en el paso 2). Se realizaron 23 actualizaciones del optimizador; el grupo de mineria sin variacion de ventaja no genero actualizacion. La funcion de recompensa combino progreso de tarea ajustado por salud, eficiencia relativa de tokens, descuento de presupuesto tardio y penalizacion por repeticion, con ventajas centradas dentro de cada grupo de tarea.

El autor documento tambien una comparativa de velocidad de borrador (draft speed) con 24 generaciones muestreadas de 512 tokens por candidato en una DGX Spark; DFlash2 en version estandar obtuvo el mayor throughput agregado, aunque esa metrica es independiente del exito en tareas.

## Capacidades

- Generacion de texto y razonamiento dentro de un bucle de agente sobre Minecraft Java Edition.
- Uso de herramientas (tool calling) en JavaScript para minar, construir, navegar y gestionar inventario.
- Razonamiento multi-paso y ejecucion de secuencias de acciones en un entorno con estado.
- Capacidad multilingue limitada al ingles.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para agentes: el adaptador sirve como referencia reproducible de un pipeline SkyRL DPPO con LoRA sobre un MoE de 35B, con metricas de pasos, tareas y episodios publicadas en CSV.
- Evaluacion de tecnicas de eficiencia de tokens: el autor reporta reducciones de tokens generados (de 16.884 a 12.170 en desarrollo y de 10.844 a 9.513 en la suite independiente), util para estudiar penalizaciones de eficiencia en RL.
- Servicio multi-adaptador con SGLang: al ser un LoRA de rango 16, puede cargarse junto al modelo base en un servidor SGLang con `--enable-lora`, permitiendo alternar entre politicas (Clean 6, Hard 6) sin duplicar pesos.
- Benchmark de agentes en entornos de juego: util como linea base para comparar politicas de mineria, construccion y navegacion bajo un umbral de recompensa de 0,8.
- Estudio de seleccion de checkpoint: el autor selecciono el checkpoint con resultados de desarrollo, lo que lo convierte en un caso de analisis de sobreajuste a la suite de desarrollo y de umbrales preseleccionados.
- Pruebas de cuantizacion NVFP4 en DGX Spark: el flujo de servicio documentado (Qwen4 en NVFP4 con SGLang parcheado) sirve como receta de despliegue en hardware de borde con memoria limitada.

## Benchmarks y rendimiento

| Suite | Aciertos base | Aciertos Clean 6 | Tokens generados medios base | Tokens generados medios Clean 6 |
|---|---:|---:|---:|---:|
| Desarrollo, 4 tareas | 11/16 | 11/16 | 16.884 | 12.170 |
| Independiente, 8 tareas | 14/32 | 16/32 | 10.844 | 9.513 |
| Reteste nuevo, 5 tareas | 23/40 | 22/40 | 10.897 | 11.320 |

Cada intento se considera aprobado con recompensa del evaluador mayor o igual que 0,8. El reteste reutiliza cinco tareas de la suite independiente y el autor advierte de no agrupar las suites. El checkpoint se selecciono con resultados de desarrollo y el resultado independiente no alcanzo el umbral preseleccionado de cuatro intentos de mejora. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 35B parametros totales y 3B activos, por lo que la memoria depende de la cuantizacion (FP8 o NVFP4 en el flujo documentado).
- GPU recomendadas: el autor documento servicio en DGX Spark con pesos NVFP4 y SGLang parcheado. No se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible; no se ha verificado.
- Opciones de despliegue: SGLang con soporte LoRA (`--enable-lora --max-lora-rank 16 --lora-paths clean6=...`), usando `LLM_MODEL=qwen4:clean6` en el runner Qwen-RSI. La carga generica con PEFT y otras cuantizaciones no estan verificadas.
- Latencia y throughput: no se reportan cifras de latencia; existe una comparativa de velocidad de borrador (draft speed) con 24 generaciones de 512 tokens por candidato en DGX Spark, donde DFlash2 estandar obtuvo el mayor throughput agregado. Los tokens generados medios por intento se detallan en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Minecraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Minecraft-Clean6 | 35B totales / 3B activos (LoRA rango 16) | no disponible | 16/32 en suite independiente; 22/40 en reteste | no disponible | Adaptador publico en Hugging Face; requiere pesos base |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 14/32 en suite independiente; 23/40 en reteste | no disponible | Publico en Hugging Face |
| Qwen4-35B-A3B-Minecraft-Hard6 | 35B totales / 3B activos (LoRA) | no disponible | no disponible | no disponible | Adaptador publico en Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de otros modelos de agentes para Minecraft en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no establece una ventaja general del adaptador sobre el modelo base: la mejora en la suite independiente (+2 intentos sobre 32) no alcanzo el umbral preseleccionado de cuatro intentos, y en el reteste el adaptador rindio peor (-1 intento sobre 40).
- El checkpoint se selecciono usando resultados de desarrollo, lo que introduce sesgo de seleccion; las suites no deben agruparse.
- No se probo una partida de supervivencia completa.
- La licencia no esta declarada, por lo que el uso comercial queda sin cobertura legal explicita.
- El modelo solo soporta ingles.
- La carga generica con PEFT y cuantizaciones distintas de FP8/NVFP4 no estan verificadas; el flujo de servicio documentado depende de un build parcheado de SGLang.
- El adaptador no incluye los pesos base; es necesario descargar Qwen/Qwen4-35B-A3B por separado.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hard 6: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6
- Dataset de entornos: https://huggingface.co/datasets/AfkaraLP/Qwen-RSI-Minecraft
- Repositorio del generador y runner: https://github.com/AfkaraLP/Qwen-RSI
- Pesos NVFP4 para DGX Spark: https://huggingface.co/piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Benchmark CSV: stats/benchmarks.csv (relativo al repositorio del modelo)
- Metricas de entrenamiento: stats/steps.csv, stats/tasks.csv, stats/training.csv, stats/evaluation.csv, stats/draft-speed.json (relativos al repositorio del modelo)
