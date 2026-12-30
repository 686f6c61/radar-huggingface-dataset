# mattt/stem-fission-v1-small-coreai

## Resumen

Stem Fission v1-Small para Core AI es una conversión del modelo v1-Small de Stem Fission de Meta (repositorio original en `facebook/stem-fission`) al formato Core AI de Apple, realizada por el usuario mattt. Su función es la separación de fuentes musicales: recibe una canción estéreo y devuelve máscaras espectrales para aislar cuatro pistas (batería, bajo, otros instrumentos y voz). El paquete incluye únicamente la red neuronal en pesos de 16 bits, con un tamaño de aproximadamente 888 MB.

La conversión está pensada para ejecutarse en macOS 27 sobre Apple silicon, preferentemente en la GPU (también funciona en el Neural Engine, aunque con mucha más lentitud, y en CPU puede devolver valores incorrectos o fallar). El modelo no incluye el preprocesamiento ni el postprocesamiento: la aplicación debe calcular los espectrogramas, aplicar las máscaras y concatenar los fragmentos siguiendo la implementación de referencia de Meta. Es relevante porque permite ejecutar inferencia local de separación de fuentes en equipos Mac sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de separación de fuentes con encoder de posición rotativa y mapeo de 200 pasos a 800 frames de espectrograma; detalles completos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 8 segundos de audio estéreo a 44,1 kHz |
| Tipos de cuantizacion | pesos en float de 16 bits (16-bit floats); no se indican otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT (con componente adicional derivado de PupuM2D, también MIT) |
| Formato de pesos | Core AI (`StemFission-v1-Small.aimodel`), aproximadamente 888 MB; el repositorio ocupa 0,9 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una red neuronal de separación de fuentes que opera sobre espectrogramas. La entrada consta de un espectrograma estéreo (`spectrum`, forma 1 × 4 × 801 × 1025, con ventana de 2048 muestras y salto de 441), un log-mel normalizado de 24 kHz (`mel`, 1 × 800 × 128), cosenos y senos del embedding de posición rotativa del encoder (`rotary`, 2 × 1600 × 32), una máscara de tokens (`token_mask`, 1600), una matriz de interpolación de 200 pasos del encoder a 800 frames (`interpolation`, 800 × 200) y una máscara de frames (`frame_mask`, 800). La salida son máscaras complejas para 16 combinaciones de pista y canal (`masks`, 1 × 16 × 801 × 1025), con las partes reales primero y las imaginarias después; el orden de pistas es batería, bajo, otros y voz, cada una con canal izquierdo y derecho.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni si se empleó RLHF o DPO. El encoder de audio deriva de PupuM2D, según indica la propia model card. Todas las formas son fijas y los valores son float de 16 bits salvo `token_mask`, que es booleano. Para fragmentos de menos de 8 segundos se mantienen las formas, se rellena `mel` con ceros y se usan las cuatro últimas entradas para marcar dónde termina el audio.

## Capacidades

- Separación de audio en cuatro pistas: batería, bajo, otros instrumentos y voz.
- Procesamiento de audio estéreo a 44,1 kHz en fragmentos de 8 segundos.
- Generación de máscaras espectrales complejas por pista y canal, aplicables multiplicativamente sobre el espectrograma.
- Ejecución local en Apple silicon mediante Core AI, con selección de unidad de cómputo (GPU, Neural Engine o CPU).
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente de audio a audio.
- No se documentan capacidades multilingües ni funciones de agente.

## Casos de uso

- Edición musical en aplicaciones de escritorio para Mac: separar una mezcla en batería, bajo, otros y voz para permitir al usuario silenciar o ajustar cada pista sin salir del equipo.
- Creación de pistas de karaoke o versiones instrumentales: extraer la pista de voz y reconstruir la mezcla sin ella aplicando las máscaras espectrales correspondientes.
- Herramientas de práctica para músicos: aislar el bajo o la batería de una grabación para estudiar partes concretas con reproducción local.
- Muestreo y remezcla: obtener stems individuales de temas propios o con licencia para reutilizarlos en nuevas producciones.
- Investigación en procesamiento de audio: usar el modelo como referencia local en experimentos de separación de fuentes sobre Apple silicon, comparando resultados con la implementación de Meta.
- Aplicaciones de accesibilidad o análisis musical: generar pistas separadas para transcripción, detección de tempo o análisis de armonía en pipelines de audio.
- Procesamiento por lotes en Mac: integrar el modelo en un flujo que divida canciones en fragmentos de 8 segundos, aplique el modelo en GPU y recomponga la señal, aprovechando la inferencia local sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Sistema operativo: macOS 27 en un Mac con Apple silicon.
- Unidad de cómputo recomendada: GPU; el Neural Engine funciona pero es mucho más lento; en CPU, con macOS 27.0.1, devuelve valores incorrectos o se bloquea.
- Memoria: los pesos ocupan aproximadamente 888 MB en float de 16 bits; no se indica VRAM o memoria unificada mínima concreta.
- Primera carga: Core AI prepara el modelo para el Mac la primera vez, lo que puede tardar un minuto; las cargas posteriores usan la copia preparada.
- Despliegue: a través del framework Core AI en Swift (`AIModel`, `SpecializationOptions(preferredComputeUnitKind: .gpu)` y `loadFunction(named: "main")`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stem Fission v1-Small para Core AI (este repositorio) | Conversión Core AI de separación de fuentes en 4 pistas | 8 s estéreo a 44,1 kHz | MIT | Hugging Face, formato `.aimodel` para macOS 27 en Apple silicon |
| Stem Fission v1-Small original (`facebook/stem-fission`) | Modelo original de Meta | No disponible en la información proporcionada | MIT | Hugging Face y repositorio de código de Meta |
| PupuM2D | Encoder de audio del que deriva el encoder de Stem Fission | No disponible | MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El paquete contiene solo la red neuronal: sin el cálculo de espectrogramas, la aplicación de máscaras y la concatenación de fragmentos, el modelo no produce audio utilizable. Hay que portar esos pasos desde el código de referencia de Meta.
- Todas las formas de entrada y salida son fijas; el audio debe trocearse en ventanas de 8 segundos y gestionarse el relleno en fragmentos más cortos.
- En CPU con macOS 27.0.1 el modelo devuelve valores incorrectos o se bloquea; en el Neural Engine es considerablemente más lento que en GPU.
- Requiere macOS 27 y Apple silicon, por lo que no es portable a otros sistemas ni a GPUs de otros fabricantes.
- La primera carga implica una preparación que puede tardar alrededor de un minuto.
- Al distribuir el modelo con una aplicación hay que incluir las dos licencias MIT: la de Stem Fission (Meta Platforms, Inc. y afiliados) y la de PupuM2D.
- No se documentan sesgos, tasas de alucinación ni calidad subjetiva de la separación en la información disponible.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mattt/stem-fission-v1-small-coreai
- Modelo base: https://huggingface.co/facebook/stem-fission
- Código de referencia de Meta: https://github.com/facebookresearch/stem-fission
- PupuM2D: https://github.com/sizigi/PupuM2D
