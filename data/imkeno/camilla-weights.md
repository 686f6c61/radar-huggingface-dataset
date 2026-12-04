# ImKeno/camilla-weights

## Resumen

Camilla es una familia de tres modelos GPT de tipo transformer entrenados desde cero por el desarrollador independiente ImKeno con un objetivo fundamentalmente didactico: ilustrar como funcionan internamente los modelos de lenguaje. Los pesos se publican en este repositorio para alimentar la pagina "Camilla explorer", un Hugging Face Space que los descarga y los ejecuta directamente en el navegador del usuario.

La familia escala en tamano y complejidad: Camilla 1 (1,4 millones de parametros, 4 capas, 4 cabezas de atencion, contexto de 64 tokens) y Camilla 2 (10,4 millones de parametros, 8 capas, 8 cabezas, contexto de 256 tokens) se entrenaron sobre el dataset TinyStories, un corpus de relatos infantiles sinteticos disenado para estudiar el aprendizaje temprano del lenguaje. Camilla 3 (111 millones de parametros, 12 capas, 12 cabezas, contexto de 1.024 tokens) se entrena sobre FineWeb-Edu y SmolTalk e incorpora un modo conversacional que, segun la model card, esta todavia en entrenamiento.

El interes del proyecto es educativo y experimental, no de produccion: ofrece un caso de estudio abierto de entrenamiento from-scratch, con arquitecturas de complejidad creciente y pesos ejecutables en el navegador, lo que permite a estudiantes e investigadores inspeccionar el comportamiento de modelos de escala reducida sin infraestructura de GPU. El repositorio ocupa 1,9 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT con MLP ReLU (las tres variantes) |
| Parametros totales | Camilla 1: 1,4 M; Camilla 2: 10,4 M; Camilla 3: 111 M |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | Camilla 1: 64 tokens; Camilla 2: 256 tokens; Camilla 3: 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento con TinyStories y FineWeb-Edu es predominantemente en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la model card; el repo incluye ficheros `model.json` por carpeta y un script `deploy.py` |

## Arquitectura y entrenamiento

Las tres variantes siguen el esquema clasico de un transformer decoder-only con activacion ReLU en el bloque MLP, sin innovaciones arquitectonicas declaradas (no se mencionan atencion lineal, SSM ni mezcla de expertos). El escalado es progresivo en profundidad, anchura y ventana de contexto: de 4 a 12 capas y de 64 a 1.024 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron fases de RLHF o DPO.

Los datos de entrenamiento si estan identificados a nivel de dataset: TinyStories para Camilla 1 y Camilla 2, y FineWeb-Edu junto con SmolTalk para Camilla 3. La eleccion de TinyStories en las dos primeras variantes es coherente con el proposito didactico, ya que es un corpus sintetico de vocabulario controlado que permite observar la adquisicion de gramatica y coherencia narrativa en modelos muy pequenos. El modo chat de Camilla 3, apoyado en SmolTalk, figura como "en entrenamiento" en la model card, por lo que su calidad conversacional no debe darse por consolidada.

## Capacidades

- Generacion de texto autoregresiva en las tres variantes, con coherencia limitada al dominio de entrenamiento.
- Generacion de relatos cortos y narrativa simple en Camilla 1 y Camilla 2, gracias al corpus TinyStories.
- Modelado de lenguaje general y contenido educativo en Camilla 3, entrenado sobre FineWeb-Edu.
- Modo conversacional en Camilla 3 (chat), declarado como en entrenamiento y por tanto no validado.
- Ejecucion en el navegador mediante la pagina Camilla explorer, que descarga los pesos y los ejecuta en cliente.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento es en ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Docencia sobre fundamentos de transformers: los tres modelos permiten recorrer el efecto de escalar capas, cabezas y contexto sobre la calidad de la generacion, con pesos ligeros y ejecutables en el navegador.
- Demostraciones interactivas en el aula: la Camilla explorer carga los pesos en el cliente, de modo que un estudiante puede generar texto y ajustar parametros sin instalar CUDA ni disponer de GPU.
- Estudio de aprendizaje temprano del lenguaje: Camilla 1 y Camilla 2, entrenados con TinyStories, sirven para reproducir experimentos sobre adquisicion de gramatica y coherencia narrativa en regimen de datos sinteticos.
- Analisis comparativo de curvas de escalado: la progresion 1,4 M / 10,4 M / 111 M permite medir como cambia la perplejidad y la calidad de muestreo con el tamano y el contexto.
- Prototipado de interfaces de inferencia en navegador: el par `model.json` + `deploy.py` documenta un patron para publicar pesos y construir un catalogo de modelos en un Space.
- Base para experimentos de alineacion a pequena escala: Camilla 3, con su fase de chat sobre SmolTalk, puede emplearse como banco de pruebas de tecnicas de instruccion y dialogo con coste computacional minimo.
- Generacion de cuentos infantiles de prueba: Camilla 2 produce narrativa simple en ingles util para pruebas de pipelines de texto, sin pretension de calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para las tres variantes en precision completa (1,4 M, 10,4 M y 111 M de parametros); el repositorio completo ocupa 1,9 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es sobredimensionada; la inferencia es viable en CPU.
- Cabe en GPU consumer: si, con enorme margen, en cualquier GPU con al menos 2 GB de memoria.
- Despliegue: inferencia en navegador mediante la Camilla explorer; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no esta declarado.
- Latencia y throughput: no disponibles; por el tamano de los modelos, la generacion en CPU deberia ser interactiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Camilla 1 | 1,4 M | 64 | TinyStories | No disponible | Pesos en HF |
| Camilla 2 | 10,4 M | 256 | TinyStories | No disponible | Pesos en HF |
| Camilla 3 | 111 M | 1.024 | FineWeb-Edu, SmolTalk | No disponible | Pesos en HF |
| GPT-2 small (referencia) | 124 M | 1.024 | WebText | MIT | Pesos en HF |
| TinyStories-1M (referencia) | ~1 M | 512 | TinyStories | MIT | Pesos en HF |

La comparacion con GPT-2 small y con los modelos de referencia de TinyStories es la mas natural por escala y dominio, pero la model card no aporta metricas que permitan situar a Camilla frente a ellos; la licencia y el formato de pesos tampoco estan declarados, lo que limita la comparacion en esos ejes.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- Formato de pesos no documentado: la model card solo menciona `model.json` y `deploy.py`, sin especificar safetensors, GGUF ni otro contenedor.
- Ventanas de contexto muy cortas (64 y 256 tokens en Camilla 1 y 2), insuficientes para conversaciones o documentos reales.
- Entrenamiento predominantemente en ingles; el castellano no esta soportado de forma fiable.
- Riesgo elevado de alucinacion y de incoherencia fuera del dominio de TinyStories o FineWeb-Edu.
- El modo chat de Camilla 3 esta en entrenamiento: no debe evaluarse como asistente conversacional terminado.
- Sesgos no evaluados: no hay informacion sobre filtrado de datos ni sobre evaluaciones de sesgo.
- Sin descargas ni validacion comunitaria: no existen reportes independientes de calidad.
- No apto para produccion: el proposito declarado es educativo y de exploracion.

## Enlaces

- Repositorio de pesos: https://huggingface.co/ImKeno/camilla-weights
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-Edu: no disponible en la informacion proporcionada
- Dataset SmolTalk: no disponible en la informacion proporcionada
- Pagina Camilla explorer (Hugging Face Space): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
