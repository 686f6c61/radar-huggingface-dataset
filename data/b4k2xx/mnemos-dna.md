# B4K2xx/Mnemos-DNA

## Resumen

Mnemos-DNA es una familia de modelos de lenguaje genómico a nivel de carácter desarrollada por Akshat Balyan (publicada bajo el identificador B4K2xx en Hugging Face) que aborda el modelado de secuencias de ADN mediante una arquitectura de atención lineal con regla delta (KDA, gated delta-rule linear attention) combinada con una memoria de pesos rápidos basada en k-mers. Con aproximadamente 2,3 millones de parámetros, el modelo se sitúa en la escala de borde (edge-scale) y fue preentrenado sobre el genoma de referencia humano GRCh38/hg38 durante 4,5 mil millones de tokens con un contexto causal de 131.072 pares de bases, todo ello en una única GPU de consumo de 8 GB.

El problema que resuelve es concreto: la atención lineal pura de regla delta, a este tamaño de estado recurrente, no logra recuperar información exacta a ninguna distancia sobre el ruido de fondo genómico. La memoria de pesos rápidos por k-mers restaura entre 0,53 y 0,87 nats de ventaja en la copia de repeticiones hasta 64 kbp, y es robusta frente a sustituciones puntuales (SNP). La inferencia troceada exacta permite alcanzar 1 Mbp de contexto en 5,6 GB de VRAM.

El modelo es relevante ahora porque demuestra que es posible entrenar modelos de contexto ultralargo sobre genoma humano con recursos de consumo, y porque documenta un hallazgo contraintuitivo y reproducido: el preentrenamiento con contexto ultralargo fijo daña la gramática sub-kilobase (la inicialización aleatoria supera a estos checkpoints en ajuste fino de sitios de splicing), un resultado que también se reprodujo sobre HyenaDNA-1M. Los checkpoints son de investigación y no son compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated delta-rule linear attention (KDA) con memoria de pesos rápidos por k-mer; variante D07 añade bloque de atención local (w=256) |
| Parametros totales | 2,32 M (D06, modelo principal); 2,29 M (D07); 2,25 M (D01); 2,23 M (D02) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 bp en entrenamiento; inferencia troceada exacta hasta 1 Mbp |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de ADN; vocabulario A/C/G/T/N + tokens especiales) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, diccionario con `model_state_dict`, `config` y `step`); no compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura se basa en atención lineal con regla delta con compuertas (KDA), un mecanismo recurrente de estado fijo al que se le añade una memoria de pesos rápidos direccionable por k-mers: cada evento de 8-mer escribe en una matriz de pesos rápidos de 16x16, lo que proporciona direccionamiento por contenido que la atención lineal pura no ofrece. La variante D07 incorpora además un bloque de atención local con ventana de 256 y un currículo de longitud. Existen controles de ablación que aíslan cada componente: memoria con k=4, k=6 y k=7, hash posicional sin contenido, matriz compartida sin direccionamiento, y estados recurrentes de 4x y 16x para controlar el efecto del tamaño de memoria (este último con 8,96 M de parámetros).

El preentrenamiento se realizó sobre el genoma de referencia humano GRCh38/hg38 usando la partición de cromosomas retenidos de HyenaDNA, durante 4,5 mil millones de tokens con contexto causal de 131.072 bp. El checkpoint D02 se entrenó con 5,0 mil millones de tokens, contexto de 262K y NTK-RoPE bajo un protocolo previo a la congelación. El entrenamiento completo cupo en una GPU de consumo de 8 GB. No se especifica en la información disponible si hubo RLHF, DPO ni datos adicionales fuera del genoma de referencia.

## Capacidades

- Modelado de lenguaje de ADN a nivel de carácter sobre el vocabulario A/C/G/T/N más tokens especiales.
- Recuperación exacta de repeticiones (repeat-copy) hasta 64 kbp gracias a la memoria de pesos rápidos por k-mers, robusta a sustituciones SNP.
- Inferencia troceada exacta con contexto de hasta 1 Mbp en 5,6 GB de VRAM.
- Evaluación de entropía cruzada sobre cromosomas retenidos de hg38 (aproximadamente 1,07 nats/base, plana de 8 K a 1 M bp).
- Ajuste fino para tareas genómicas descendentes como predicción de sitios de splicing (con la advertencia de rendimiento descrita más abajo).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento; no es un modelo de instrucciones.
- Capacidades multilingües: no aplica.

## Casos de uso

- Anotación de elementos reguladores a larga distancia: el modelo puede puntuar la probabilidad de secuencias de hasta 1 Mbp, lo que permite evaluar cómo varía la entropía cruzada alrededor de enhancers y promotores situados a decenas o cientos de kilobases del gen afectado.
- Detección de repeticiones y elementos móviles: la memoria por k-mers permite comparar copias de repeticiones separadas hasta 64 kbp y detectar divergencias por SNP, útil en el cribado de duplicaciones segmentarias y familias de transposones.
- Puntuación de variantes en regiones no codificantes: calculando el delta de log-verosimilitud entre la secuencia de referencia y la variante, el modelo sirve como prior en estudios de asociación para variantes fuera de exones.
- Filtrado y control de calidad de ensamblados: la entropía cruzada plana entre 8 K y 1 M bp permite usar el modelo como detector de regiones mal ensambladas o quiméricas en genomas nuevos.
- Investigación en arquitecturas de contexto largo: los checkpoints de ablación (k=4/6/7, hash posicional, matriz compartida, estado 4x/16x) están pensados para reproducir experimentos de atribución de la memoria y comparar mecanismos de atención lineal en dominios biológicos.
- Prototipado en hardware de consumo: al entrenar e inferir en una GPU de 8 GB, es adecuado para laboratorios sin clúster que quieran experimentar con modelos de ADN de contexto largo antes de escalar.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Entropía cruzada en hg38 retenido | ≈1,07 nats/base, plana de 8 K a 1 M bp de contexto de evaluación |
| Ventaja en repeat-copy (memoria k-mer vs. KDA pura) | 0,53–0,87 nats hasta 64 kbp |
| Recall exacto de KDA pura a este tamaño de estado | 0 en cualquier distancia sobre fondo genómico |
| Ajuste fino de sitios de splicing | La inicialización aleatoria supera a los checkpoints preentrenados con contexto ultralargo fijo; reproducido en HyenaDNA-1M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo genómico de carácter.

## Requisitos de hardware

- VRAM para inferencia: el modelo principal (2,32 M parámetros) ocupa unos pocos MB en fp32; el requisito dominante es el estado de contexto, no los pesos.
- Inferencia a 1 Mbp: 5,6 GB de VRAM con la inferencia troceada exacta de la memoria de pesos rápidos.
- Entrenamiento: una única GPU de consumo de 8 GB fue suficiente para el preentrenamiento completo.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti); para contextos de 1 Mbp conviene 8 GB o más. No se dispone de datos de rendimiento en A100/H100.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere clonar el repositorio de GitHub, cargar `model.pt` con `torch.load` y construir el modelo con `build_model(ck["config"])`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Mnemos-DNA (D06) | 2,32 M | 131 K bp (1 Mbp en inferencia) | KDA + memoria k-mer | no disponible | Repo propio, no `transformers` |
| HyenaDNA-1M | no disponible en la informacion | 1 M bp | Convoluciones implícitas de largo alcance | no disponible | Repo propio |
| KDA pura (D01, control interno) | 2,25 M | 131 K bp | Atención lineal delta sin memoria | no disponible | Repo propio |

La comparación con HyenaDNA se limita a que el split de cromosomas retenidos y el hallazgo sobre el daño a la gramática sub-kilobase se reprodujeron sobre HyenaDNA-1M; no se dispone de sus parámetros ni de su licencia en la información proporcionada. No se conocen otros modelos comparables de esta escala con memoria direccionable por k-mers.

## Limitaciones y advertencias

- El preentrenamiento con contexto ultralargo fijo daña la gramática sub-kilobase: en el ajuste fino de sitios de splicing, la inicialización aleatoria supera a estos checkpoints. No deben usarse directamente para tareas de resolución fina sin un ajuste cuidadoso.
- La atención lineal pura sin memoria k-mer tiene recall exacto nulo sobre fondo genómico; la recuperación depende críticamente del componente de memoria.
- Modelo de investigación a nivel de carácter, sin instrucciones, sin alineación y sin soporte de `transformers`; requiere el código del repositorio.
- Vocabulario limitado a A/C/G/T/N; no cubre bases ambiguas adicionales ni modificaciones epigenéticas.
- Licencia no especificada: no se puede confirmar el uso comercial. Verificar antes de cualquier despliegue en producción.
- Riesgo de sesgo: entrenado únicamente sobre el genoma de referencia humano, por lo que su comportamiento en otras especies o en regiones altamente divergentes no está caracterizado.
- Riesgo de alucinación en sentido genómico: las puntuaciones de probabilidad no equivalen a evidencia funcional; no deben interpretarse como anotación validada.
- El contexto de entrenamiento es de 131.072 bp; la extensión a 1 Mbp se logra por inferencia troceada exacta, no por entrenamiento a esa longitud.
- Sin datos publicados de cuantización, latencia ni throughput, lo que dificulta planificar despliegues de producción.

## Enlaces

- Hugging Face: https://huggingface.co/B4K2xx/Mnemos-DNA
- Repositorio de código, harness de evaluación y paper: https://github.com/B4K2/Mnemos-DNA
