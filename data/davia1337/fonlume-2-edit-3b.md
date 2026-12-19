# davia1337/Fonlume-2-Edit-3B

## Resumen

Fonlume 2 Edit 3B es un adaptador LoRA en formato MLX desarrollado por davia1337 sobre el modelo base Nanbeige/Nanbeige4.3-3B, entrenado para editar dictado corto en portugues, ingles y mezcla de ambos idiomas. Su funcion concreta es limpiar transcripciones de voz: elimina arranques falsos, resuelve correcciones habladas del tipo "14h15, quiero decir, 15h15" y produce una version revisada del texto, siempre conservando el original para que el usuario valide el cambio. No es un modelo generalista, sino una herramienta especializada de post-procesado de dictado.

El adaptador se entreno con 999 pares de ejemplo (753 sinteticos y 246 de tres fuentes externas), con solo 425.984 parametros entrenables en FP32, rango 8 y alpha 16. El modelo base tiene 4.170 millones de parametros almacenados, incluyendo tablas de embedding y salida, aunque se comercializa con la etiqueta "3B". La relevancia actual reside en su enfoque de bajo coste computacional para una tarea acotada: corre en Apple Silicon con un pico de asignacion MLX de 2,88 GB y latencias medianas de 262 ms en un M4 Pro.

El proyecto es experimental, con descargas nulas y un solo "like" en Hugging Face en el momento de la consulta. La licencia Apache 2.0 permite uso comercial, pero el autor advierte explicitamente que el borrador generado nunca debe usarse como instruccion ni como reemplazo automatico sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rango 8, alpha 16) sobre Nanbeige4.3-3B; bloques 18-21 comparten matrices LoRA de query y value entre dos pasadas |
| Parametros totales | 4,17 mil millones en el modelo base (incluye embedding y output); 425.984 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas usan un limite de salida de 96 tokens; el contexto de entrada del base no se detalla) |
| Tipos de cuantizacion | Pesos MLX mixtos 4/6/8 bits (2,49 GB); existe una variante de 2,23 GB que no supero el limite de error de desarrollo |
| Idiomas soportados | Portugues (brasileno), ingles y mezcla PT/EN |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); modelo base en BF16 en Hugging Face |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Nanbeige4.3-3B con el modelo base congelado en BF16. Los bloques 18 a 21 comparten las matrices LoRA de query y value entre dos pasadas, una innovacion de eficiencia parametral que reduce el numero de parametros entrenables a 425.984. El entrenamiento se realizo en una A100 de Vast.ai con AdamW, learning rate 0,0002, batch 8, semilla 214, tres pasadas y 375 actualizaciones. El paso 321 presento la perdida de validacion minima sobre 24 comprobaciones.

El corpus de entrenamiento consta de 999 pares: 753 ejemplos sinteticos originales y 246 procedentes de tres fuentes externas. Solo el subconjunto sintetico esta publicado en NexoCorpus v3. El entrenador registra el prompt exacto y requiere modo no-thinking y el wrapper de tokenizer del proyecto. La inferencia se midio con pesos MLX mixtos 4/6/8 bits de 2,49 GB; una variante mas pequena de 2,23 GB no alcanzo el limite de error de desarrollo. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Edicion de dictado corto: elimina arranques falsos, hesitaciones y resuelve correcciones habladas ("14h15, quiero decir, 15h15" pasa a "15h15").
- Soporte multilingue limitado a portugues brasileno, ingles y mezcla de ambos.
- Decodificador de copia verificada: reproduce 108 de 108 salidas en serie, con tiempos medianos de 262 ms y p95 de 340 ms en un Apple M4 Pro.
- Modo no-thinking obligatorio para el funcionamiento previsto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Limpieza de dictado por voz en aplicaciones de notas: el adaptador recibe la transcripcion bruta y devuelve una version con arranques falsos eliminados y correcciones resueltas, manteniendo el original para revision del usuario.
- Post-procesado de mensajes cortos en portugues brasileno: en las pruebas, el modelo conservo 18 de 20 mensajes limpios sin cambios en modo raw y 20 de 20 con las reglas de revision de la CLI.
- Edicion de dictado en ingles: fue el idioma con mas ediciones exactas en la muestra pequena (15 de 16 en modo raw), adecuado para entornos donde el dictado en ingles es frecuente.
- Dictado mixto portugues-ingles: el modelo maneja mensajes que alternan ambos idiomas, con 19 de 20 mensajes limpios conservados en modo raw.
- Integracion en pipelines locales de Apple Silicon: con 2,88 GB de asignacion pico MLX y latencias sub-400 ms, es viable en portatiles con chip M4 Pro para edicion en tiempo real.
- Revision con salvaguardas de CLI: el flujo "Checked" aplica reglas de revision que protegen mensajes ambiguos y rechazan ediciones numericas no soportadas, util para entornos donde la precision factual es critica.
- Prototipado de asistentes de escritura por voz: el adaptador sirve como componente de investigacion para experimentar con edicion de dictado antes de integrarlo en productos mayores.

## Benchmarks y rendimiento

Resultados de la evaluacion sobre 108 mensajes sinteticos cortos (13 de diciembre de 2026), con techo de salida de 96 tokens:

| Idioma | Raw clean kept | Raw exact edits | Checked clean kept | Checked exact edits |
|---|---:|---:|---:|---:|
| Portugues brasileno | 18/20 | 12/16 | 20/20 | 10/16 |
| Ingles | 19/20 | 15/16 | 20/20 | 10/16 |
| Mixto PT/EN | 19/20 | 12/16 | 20/20 | 8/16 |
| Total | 56/60 | 39/48 | 60/60 | 28/48 |

Comparativa de metodos sobre los mismos 108 casos:

| Metodo | Clean preservado / 60 | Ediciones acertadas / 48 | Exacto / 108 |
|---|---:|---:|---:|
| Copy all | 60 | 0 | 60 |
| Nanbeige sin modificar | 35 | 2 | 37 |
| Primera pasada N1 | 48 | 7 | 55 |
| Adaptador Qwen3-1.7B G1 | 50 | 38 | 88 |
| N2 raw | 56 | 39 | 95 |
| N2 con salvaguarda CLI | 60 | 28 | 88 |

En el test de estres publico UtterMark, el modelo sin salvaguardas de CLI acerto 57 de 102 propuestas y genero 24 alarmas; en el suplemento aleman separado acerto 30 de 34. La ventaja sobre G1 fue de siete aciertos con un intervalo de remuestreo por familias emparejadas de -2 a +17. El base alcanzo el techo de tokens 39 veces; N2 nunca lo alcanzo en test. No hay revision humana independiente ni posicion oficial en leaderboard.

## Requisitos de hardware

- VRAM estimada: 2,49 GB con pesos MLX mixtos 4/6/8 bits; pico de asignacion MLX de 2,88 GB en inferencia.
- GPU recomendadas: Apple Silicon (M4 Pro medido); el entrenamiento se realizo en A100 de Vast.ai.
- Cabe en GPU de consumo: si, en chips Apple Silicon con al menos 4 GB de memoria unificada disponible; no se documentan pruebas en RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: MLX (libreria nativa del adaptador); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 262 ms y p95 de 340 ms en M4 Pro con decodificador de copia verificada; la carga y verificacion del modelo tarda 1,67 s tras los imports. En la evaluacion anterior, la mediana bajo de 533 a 291 ms y el p95 de 736 a 387 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 2 Edit 3B (N2) | 4,17B base + 425.984 adaptador | No disponible | 95/108 exacto (raw), 88/108 con CLI | Apache 2.0 | Hugging Face, experimental |
| Nanbeige4.3-3B sin modificar | 4,17B | No disponible | 37/108 exacto | No disponible en la informacion | Hugging Face |
| Adaptador Qwen3-1.7B G1 | 1,7B base + adaptador | No disponible | 88/108 exacto | No disponible en la informacion | No disponible |
| Copy all (linea base) | No aplica | No aplica | 60/108 exacto | No aplica | No aplica |

No se dispone de comparativas con otros modelos de edicion de dictado fuera del conjunto de pruebas del autor.

## Limitaciones y advertencias

- Debil en ambiguedad y numeros: el modo raw cambio los tres mensajes ambiguos de la prueba y solo acerto una de tres ediciones numericas; las salvaguardas de CLI protegieron los tres ambiguos pero sacrificaron 11 correcciones exactas.
- Riesgo de alucinacion numerica: en una prueba, el modelo convirtio "dezoito por cento" en "10%"; la CLI rechaza ese numero no soportado, pero el borrador generado nunca debe usarse como instruccion ni como reemplazo automatico.
- Las salvaguardas de CLI pueden rechazar cambios validos y no garantizan que un hecho siga perteneciendo a la persona correcta.
- Las pruebas se limitan a mensajes sinteticos cortos con techo de 96 tokens; no hay evidencia sobre reescrituras largas ni aceptacion humana.
- No hay revision humana independiente, posicion en leaderboard ni evidencia de insercion automatica segura.
- El modelo requiere modo no-thinking y el wrapper de tokenizer del proyecto; el uso fuera de ese flujo no esta validado.
- Cobertura linguistica limitada a portugues brasileno, ingles y mezcla; el suplemento aleman solo se probo como diagnostico.
- Proyecto experimental con cero descargas y un solo "like" en Hugging Face; el tamano del repo es de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o son minimos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-2-Edit-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Pesos MLX 4 bits del base: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit/tree/ba34e6093c3b7342174bc1d9d10bb2f40cfec095
- Dataset NexoCorpus v3: https://huggingface.co/datasets/davia1337/NexoCorpus
- Reproduccion de la comparativa (editbench): https://github.com/davi-1337/nexo-model/tree/352359fdbc89a1cd6dc089ec27a3b92e42b0a56a/lab/editbench
- Conteos agregados: https://github.com/davi-1337/nexo-model/blob/352359fdbc89a1cd6dc089ec27a3b92e42b0a56a/lab/editbench/results/e5.json
- Corpus card: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/corpus-card.md
- Entrenador: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/lab/linux/nanbeige
- Protocolo de evaluacion: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/evaluation-protocol.md
- UtterMark: https://github.com/davi-1337/uttermark
