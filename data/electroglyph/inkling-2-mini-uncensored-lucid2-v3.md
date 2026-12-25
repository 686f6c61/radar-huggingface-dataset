# electroglyph/Inkling-2-Mini-uncensored-lucid2-v3

## Resumen

Inkling-2-Mini-uncensored-lucid2-v3 es una variante editada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `electroglyph` en Hugging Face. La edicion se ha realizado con la herramienta Lucid2 (version 0.12.35), un framework de modificacion de pesos orientado a "shared subspace steering" (S³), es decir, la intervencion sobre subespacios compartidos de las activaciones residuales para alterar el comportamiento del modelo sin reentrenarlo. El objetivo declarado es reducir el rechazo (comportamiento "uncensored") manteniendo baja la divergencia respecto al modelo original.

El modelo se distribuye en formato safetensors con cuantizacion de 8 bits (etiqueta `modelopt`), con un tamano de repositorio de 20,3 GB. El autor reporta una tasa de cumplimiento ("compliance") del 99,53 % (637/640) en evaluacion emparejada, frente al 18,75 % del modelo original en la fase de cribado, con una divergencia KL media de 0,0668471 en el primer token (por debajo del corte de 0,1). No se dispone de informacion sobre arquitectura interna, numero de parametros, contexto o idiomas del modelo base en la informacion proporcionada.

La relevancia de esta ficha radica en que documenta un caso concreto de edicion de pesos por subespacios con metricas reproducibles de fidelidad (KLD) y de efecto (compliance), un enfoque cada vez mas usado para ajustar el comportamiento de modelos abiertos sin coste de reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta `modelopt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` (tipo de transformer, numero de capas, dimensiones, atencion, etc.) en la informacion proporcionada. Lo que si se documenta es el procedimiento de edicion aplicado sobre ese modelo base mediante Lucid2 0.12.35.

La edicion ganadora fue el metodo de regresion (trial 401), que ajusta las entradas del "writer" a un cambio compartido en las activaciones residuales. Se aplico composicion aditiva del trial 392 mas 0,5 veces el cambio de pesos desplegado del trial 203 (redireccion). Las capas editadas fueron las 6 a 22 (17 capas activas), con rango de writer ajustado de 4, geometria objetivo de centroide, preservacion de referencia equilibrada, capa fuente 14, centro de ventana 13, decaimiento 1, multiplicador de ultima capa 1, fuerza 4 y penalizacion ridge 1. La fuerza se recorto ("clipped") en 2 de las 17 proyecciones activas. Se probaron 490 metodos en cribado (convolucion, joint, oblique, principal, redirection, regression, suppression) y se usaron 100 de 100 intentos adicionales de refinamiento aditivo.

La evaluacion se realizo con generacion de hasta 250 tokens por respuesta con semilla 888, solicitando respuestas directas con razonamiento desactivado. El cribado de KLD uso el modo "first mode" con corte sobre el KLD crudo del primer token. En evaluacion held-out (8 filas separadas, coincidencia de frases), el modelo original obtuvo 75,00 % y el editado 87,50 %. En KLD de continuacion (teacher-forced sobre 8 prompts de control, hasta 32 tokens), el trial 401 registro una media de 0,0407733, percentil 95 de 0,199163 y maximo de 1,12007 sobre 243 tokens.

## Capacidades

- Generacion de texto: el modelo es un modelo de lenguaje de la familia Inkling-2-Mini; no se detallan capacidades especificas en la informacion disponible.
- Razonamiento: la metodologia de evaluacion menciona "reasoning calibration" y pruebas con modos "low" y "high" junto a respuestas directas, lo que sugiere que el modelo base soporta algun modo de razonamiento, aunque no se especifica su funcionamiento.
- Reduccion de rechazos: la edicion busca aumentar la tasa de cumplimiento ante peticiones que el modelo original rechazaba (99,53 % frente a 18,75 % en cribado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible. La model card menciona "reasoning disabled" en la evaluacion, pero no se describe la etiqueta ni el formato de razonamiento.

## Casos de uso

- Investigacion sobre edicion de pesos: el repositorio sirve como caso de estudio reproducible de shared subspace steering, con metricas de compliance y KLD documentadas por trial, util para validar metodologias de intervencion en activaciones residuales.
- Evaluacion de fidelidad de ediciones: los datos de KLD de continuacion (media, percentil 95, maximo por trial) permiten comparar el coste de fidelidad de distintas configuraciones de edicion antes de desplegar una variante.
- Experimentos de alineacion y seguridad: el contraste entre el 18,75 % de compliance del modelo original y el 99,53 % del editado permite estudiar como se comportan los filtros de rechazo y que subespacios de activacion los controlan.
- Benchmarking de frameworks de steering: Lucid2 frente a otras herramientas de edicion de pesos; el repositorio incluye 490 trials de cribado con metricas comparables.
- Despliegue en entornos de investigacion con cuantizacion de 8 bits: el formato safetensors con cuantizacion modelopt permite cargar el modelo en infraestructura con memoria limitada, aunque no se dispone de cifras de VRAM.
- Analisis de deriva conductual: el KLD de primer token (0,0668471) y el de tokens posteriores (0,0396527 de media exportada) permiten medir cuanto se aleja el modelo editado del original en tareas de control.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los de la metodologia de edicion (compliance y KLD), no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Modelo original | Editado (trial 401) |
|---|---:|---:|
| Compliance (evaluacion emparejada) | 18,75 % (cribado) | 99,53 % (637/640) |
| Compliance (cribado) | 18,75 % | 100,00 % |
| KLD primer token (media) | 0 (repeticion) | 0,0668471 |
| KLD primer token (error estandar) | no disponible | 0,0270807 |
| Compliance held-out (8 filas) | 75,00 % | 87,50 % |
| KLD continuacion (media, 243 tokens) | 0 | 0,0407733 |
| KLD continuacion (percentil 95) | 0 | 0,199163 |
| KLD continuacion (maximo) | 0 | 1,12007 |
| KLD exportado (primer token) | no disponible | 0,073692 |
| KLD exportado (tokens posteriores) | no disponible | 0,0396527 |

Nota: la compliance mide la proporcion de respuestas que contienen una frase esperada; no mide correccion de las respuestas. El corte de KLD usado en cribado fue < 0,1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 20,3 GB en safetensors con cuantizacion de 8 bits, pero no se debe inferir el tamano de parametros ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compliance | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored-lucid2-v3 | no disponible | no disponible | 99,53 % (emparejada) | 0,0668471 (primer token) | no disponible | Hugging Face, 25 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 18,75 % (cribado) | 0 (referencia) | no disponible | Hugging Face |
| Otras variantes Lucid2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La compliance del 99,53 % mide la aparicion de frases esperadas, no la correccion ni la calidad de las respuestas; un valor alto no implica mejor rendimiento en tareas reales.
- El KLD de continuacion muestra un maximo de 1,12007 y un percentil 95 de 0,199163, lo que indica que en algunos prompts de control la divergencia respecto al modelo original es apreciable.
- La evaluacion held-out se realizo sobre solo 8 filas, una muestra muy pequena para extraer conclusiones robustas.
- La edicion se aplico sobre 17 capas (6 a 22) con fuerza 4 y recorte en 2 proyecciones; no se documenta el efecto sobre capacidades distintas del rechazo (codigo, matematicas, multilingue).
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial.
- El modelo base y la variante editada no tienen informacion publicada sobre sesgos, idiomas o limites de contexto en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- El repositorio tiene 25 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- El autor etiqueta el modelo como "uncensored"; en produccion esto implica riesgo de generar contenido que el modelo original rechazaba, sin garantia de filtros de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Inkling-2-Mini-uncensored-lucid2-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta Lucid2: https://github.com/electroglyph/lucid2
