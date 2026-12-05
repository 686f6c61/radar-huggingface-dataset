# blueprint-ai-hq-main/glassnet-d256-2m-24pct

## Resumen

GlassNet es un modelo de lenguaje experimental desarrollado por Blueprint AI HQ que se distingue por no emplear ningun framework de aprendizaje automatico convencional: toda la arquitectura, el pase hacia atras, el optimizador y la cache KV estan escritos desde cero en NumPy puro, sin PyTorch, sin transformers y sin autograd. El checkpoint aqui descrito, `glassnet-d256-2m-24pct`, es la variante pequena de la familia, con 5.908.686 parametros y una ventana de contexto de tan solo 32 tokens.

El objetivo del proyecto no es competir en calidad de generacion, sino ofrecer un modelo totalmente inspeccionable: incorpora 256 neuronas de concepto con nombre ("is_a_question", "mentions_self", etc.) auditables contra definiciones medibles, una funcion `explain()` que reporta que conceptos se activaron y cuanto empujaron la salida, y un inspector en vivo que sirve pesos reales y activaciones en el navegador. La card declara explicitamente que el modelo "no es bueno todavia" y publica sus porcentajes reales, incluidos los malos.

Es relevante ahora como pieza de investigacion en interpretabilidad y transparencia de recetas de entrenamiento: todos los registros de ejecucion se publican, incluidas las variantes que fallaron (un bloque de atencion que perdio 5.41 puntos, una arquitectura propia que perdio frente a la forma simple por un residual sin normalizar). No esta pensado para produccion ni para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente propia con nucleo de estado (sin atencion) + capa de 256 neuronas de concepto + readout atado al embedding |
| Parametros totales | 5.908.686 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Blueprint AI License 1.0 (no aprobada por OSI) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro etapas declaradas en la card: embedding (0,0053 ms/token), nucleo de computo recurrente que arrastra un vector de estado a traves de las 32 posiciones en lugar de usar atencion (0,0027 ms/token), capa de conceptos con 256 neuronas con nombre (0,0008 ms/token) y readout final atado a la matriz de embedding sobre un vocabulario de 12.002 tokens (0,0273 ms/token). El codigo completo ocupa unas 7.000 lineas de NumPy legible y no existe implementacion en `transformers`, por lo que no puede cargarse con `AutoModel.from_pretrained`.

El entrenamiento es from-scratch, sin pesos preentrenados. La card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si documenta los resultados de ablaciones: un bloque de atencion de una sola cabeza sin posiciones, residual ni normalizacion perdio 5,41 puntos (18,69% frente a 24,10%), y la arquitectura propia del proyecto perdio frente a la forma simple en ambas semillas (3,87/4,07 frente a 5,53/5,87) por un residual sin normalizar que saturaba el estado. Las derivadas estan verificadas a mano con un gradient check por operacion que reporta 9/9 PASS y un error absoluto maximo de 7,5e-10. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto a nivel de frase corta: la gramatica es real, el contenido es debil segun la propia card.
- Razonamiento aritmetico: no funciona sobre operandos no vistos (0,0% exacto en tres implementaciones); una sonda por digito muestra una regla parcial en formacion (el digito 0 alcanza 100% en operandos no vistos).
- Interpretabilidad nativa: `explain()` imprime que conceptos con nombre se activaron y cuanto contribuyo cada uno a la salida.
- Inspeccion en vivo: `lens/liveview.py` sirve pesos y activaciones reales en el navegador en el puerto 8770.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: neuronas de concepto auditables, trazabilidad completa de la receta de entrenamiento, verificacion de gradientes documentada.

## Casos de uso

- Investigacion en interpretabilidad: analizar que neuronas de concepto se activan para una entrada dada y contrastarlo con la explicacion generada por `explain()`, usando el modelo como banco de pruebas de mecanismos transparentes.
- Docencia de aprendizaje automatico: el codigo en NumPy puro permite recorrer el pase hacia atras y el optimizador linea a linea en un curso, sin la opacidad de un framework.
- Reproduccion de experimentos: los registros de ejecucion publicados, incluidas las ablaciones fallidas, sirven para replicar y contrastar los resultados reportados.
- Desarrollo de herramientas de auditoria: el inspector en vivo puede adaptarse para construir interfaces de visualizacion de activaciones sobre checkpoints propios.
- Verificacion de gradientes como referencia: el gradient check por operacion (9/9 PASS, error 7,5e-10) es un ejemplo reutilizable para validar implementaciones manuales.
- Pruebas de infraestructura de serving minimalista: con 5,9M de parametros y pesos en safetensors cargables con NumPy, sirve para validar pipelines de inferencia sin dependencias de framework.

## Benchmarks y rendimiento

| Checkpoint | Precision held-out por posicion | Parametros |
|---|---:|---:|
| `glassnet-d512-ext6-37pct` | 37,37% (28,57% con la metrica heredada by-id) | 15.567.566 |
| `glassnet-d256-2m-24pct` | 24,20% | 5.908.686 |

| Prueba de ablacion | Resultado |
|---|---|
| Bloque de atencion de una cabeza sin posiciones/residual/normalizacion | 18,69% frente a 24,10% (perdida de 5,41 puntos) |
| Arquitectura propia frente a forma simple (semillas) | 3,87/4,07 frente a 5,53/5,87 |
| Aritmetica exacta en operandos no vistos | 0,0% en tres implementaciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan aproximadamente 24 MB en safetensors (5,9M parametros en precision estandar).
- GPU recomendadas: no requiere GPU; la inferencia es viable en CPU dado el tamano y las latencias declaradas (suma de etapas en torno a 0,036 ms/token).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con NumPy y safetensors (`examples/load_weights.py`), servidor de inspeccion `lens/liveview.py` en el puerto 8770. No hay soporte para vLLM, llama.cpp, Ollama ni TGI al no existir implementacion en transformers.
- Latencia y throughput estimados: 0,0053 ms/token en embedding, 0,0027 ms/token en el nucleo de computo, 0,0008 ms/token en conceptos y 0,0273 ms/token en el readout.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GlassNet d256 (este) | 5,9M | 32 tokens | 24,20% held-out | Blueprint AI 1.0 (no OSI) | Hugging Face, safetensors |
| GlassNet d512-ext6 | 15,6M | 32 tokens | 37,37% held-out | Blueprint AI 1.0 (no OSI) | Hugging Face |
| Modelos de juguete tipo GPT-2 small | 124M | 1.024 tokens | no disponible | MIT | Hugging Face, transformers |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a los dos checkpoints de la propia familia y a una referencia generica de tamano.

## Limitaciones y advertencias

- Estado experimental y "not-for-production": la propia card indica que el checkpoint se publica para inspeccion y reproduccion, no para uso.
- Contexto de 32 tokens: no admite conversaciones multi-turno ni parrafos; no es un parametro ampliable.
- Precision de siguiente token del 24,20%: el contenido generado es debil aunque la gramatica sea correcta.
- Aritmetica nula sobre operandos no vistos (0,0% exacto).
- Solo ingles.
- Licencia no aprobada por OSI: gratuita para individuos, estudiantes, educadores, investigadores y uso no comercial, y para organizaciones con ingresos anuales inferiores a 1.000.000 USD; por encima se exige licencia comercial con 1% de participacion en ingresos. El uso danino no esta licenciado.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero la baja precision y la ausencia de contenido fiable lo hacen esperable en cualquier uso generativo.
- Sin soporte en transformers, vLLM, llama.cpp, Ollama ni TGI; la integracion requiere el codigo propio del proyecto.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/blueprint-ai-hq-main/glassnet-d256-2m-24pct
- Organizacion en Hugging Face: https://huggingface.co/blueprint-ai-hq-main
- Repositorio de codigo, tests y resultados: https://github.com/blueprint-ai-hq-git/glassnet
- Licencia: https://github.com/blueprint-ai-hq-git/glassnet/blob/main/LICENSE
- Estado y porcentajes: `STATUS.md` en el repositorio
- Guia de pruebas: `docs/TESTING.md` en el repositorio
- Documentacion de arquitectura: `docs/ARCHITECTURE.md` en el repositorio
- Contacto: blueprintai.help1@gmail.com
