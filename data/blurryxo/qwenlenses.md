# Blurryxo/QwenLenses

## Resumen

QwenLenses es un conjunto de herramientas de interpretabilidad mecanicista publicadas por el desarrollador independiente Blurryxo. No es un modelo de lenguaje generativo, sino un paquete de mapas de lectura (readout maps) externos que se acoplan a Qwen2.5-7B-Instruct congelado para traducir activaciones residuales intermedias en distribuciones sobre el vocabulario. El objetivo es diagnosticar qué información representa el modelo durante la respuesta a hechos factuales, sin modificar sus pesos.

El paquete incluye tres lentes ajustadas (J++, R-lens y J-lens convencional) más una línea base logit-lens sin parámetros. Se construye sobre el trabajo J++ Lens de Ayonrinde y Lindsey y sobre el trabajo de J-lens de Anthropic, fijado a un commit concreto. El modelo base subyacente es un transformer denso de 7 mil millones de parámetros con ventana de contexto de 32 768 tokens (heredada de Qwen2.5-7B-Instruct).

Su relevancia es acotada pero específica: la release evaluada del 14 de noviembre de 2026 publica una comparación sobre 390 prompts retenidos en la que J++ supera a J-lens y a logit-lens, aunque su ventaja sobre R-lens queda calificada como no concluyente. El estudio causal asociado no validó un circuito de conocimiento selectivo, y el propio autor lo declara. Es material experimental de investigación, no una herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con mapas de lectura externos ajustados |
| Parametros totales | 7B en el modelo base; los mapas de lentes son adicionales y de tamano no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; los mapas se guardan en float32 y el modelo base se usa en BF16 |
| Idiomas soportados | no disponible (los items de evaluacion incluyen multilingue, pero no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) para las lentes; el modelo base se obtiene por separado en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer denso con 7B parámetros, ancho residual de 3584 y 28 bloques (capas 0 a 27). QwenLenses no entrena ni ajusta esos pesos: el modelo permanece congelado y lo que se ajusta son mapas de transporte externos. Las capas de origen son las salidas de los bloques 4, 8, 12, 16, 20, 24 y 26, y el destino es la salida del bloque 27 antes de la normalización final. Los mapas están ligados a la revisión exacta `a09a35458c702b33eeacc393d103063234e8bc28` y a esa convención de capas; no se ha establecido compatibilidad con otros checkpoints, fine-tunes ni versiones cuantizadas.

El ajuste usa un router con 256 párrafos genéricos de WikiText-103, normalización de activaciones, PCA a 64 dimensiones y ocho clústeres por capa de origen. Los estimadores J y LRP se ajustan con los primeros 64 párrafos truncados a 128 tokens, excluyendo las posiciones 0 a 15, y calculando cuatro filas del jacobiano por pasada hacia atrás. Los pesos de J++ son mezclas firmadas de expertos ajustadas sobre un 20% con semilla de items de lectura genéricos, multihop, multilingües, con erratas, de asociación y de poesía; la evaluación usa el 80% restante con idéntico filtrado de tokens. La semilla es 331112 y los expertos con menos de 50 posiciones caen al mapa agrupado. J-lens usa derivadas ordinarias, mientras que R-lens y J++ usan coeficientes hacia atrás modificados por LRP; el autor advierte explícitamente que no deben interpretarse como jacobianos ordinarios. Hay dos adaptaciones numéricas documentadas: SiLU exacto en forward con derivada LRP de sigmoide separada, y eigendescomposición de la covarianza en float64 para evitar un fallo reproducido del solver en float32 a anchura 3584. Antes del ajuste pasaron 51 tests y se replicaron 31 generaciones factuales nativas y 31 lesionadas.

## Capacidades

- Lectura diagnóstica de activaciones residuales intermedias de Qwen2.5-7B-Instruct y traducción a distribuciones sobre el vocabulario.
- Tres estimadores comparables (J++, R-lens, J-lens) más línea base logit-lens sin parámetros.
- Router con pesos de mezcla firmados por capa y por tipo de item de lectura.
- Evaluación publicada sobre 390 prompts retenidos con rankings por capa y puntuaciones agregadas.
- Diagnósticos de corrección de un solo token del modelo.
- Artefactos de procedencia: checksums SHA256, revisión exacta del modelo y registros de exportación verificada en CPU.
- No incluye generación de texto propia, tool calling, agentes, visión ni audio: esas capacidades pertenecen al modelo base, no a las lentes.

## Casos de uso

- Investigación en interpretabilidad mecanicista: comparar qué capas codifican información factual y cómo varía la legibilidad del residual según el estimador, usando los rankings por capa de `evaluations/v35/`.
- Auditoría de representaciones internas: aplicar el router y los mapas J++ sobre activaciones capturadas para identificar en qué punto del forward aparece una entidad o atributo concreto.
- Reproducción de experimentos: reejecutar la comparación de 390 prompts retenidos con la semilla 331112 y el split documentado en `readout_split.json` para verificar los resultados publicados.
- Validación de metodología de lentes: contrastar J-lens (derivadas ordinarias) frente a R-lens y J++ (coeficientes LRP) sobre el mismo conjunto de items y aislar el efecto del estimador.
- Docencia y formación: ilustrar el funcionamiento de un logit-lens y de sus variantes con jacobianos sobre un modelo abierto de 7B, con artefactos listos para cargar mediante `load_example.py`.
- Estudio de fallos factuales: usar los diagnósticos de corrección de un solo token y el panel factual de control de `evaluations/v36/` para analizar discrepancias entre lo que el modelo representa y lo que finalmente emite.
- Integración en pipelines de análisis offline: cargar los mapas en float32 en CPU o GPU y procesar lotes de activaciones previamente extraídas, dado que la exportación verificada es solo en CPU.

## Benchmarks y rendimiento

La información disponible no incluye cifras numéricas de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor publica una comparación cualitativa sobre 390 prompts retenidos:

| Comparación | Resultado declarado |
|---|---|
| J++ frente a J-lens | J++ mejora la lectura |
| J++ frente a logit-lens | J++ mejora la lectura |
| J++ frente a R-lens | Ventaja no concluyente |
| Estudio causal de circuito de conocimiento | No validado (hallazgo negativo en `evaluations/v34/`) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base: aproximadamente 14-16 GB en BF16 para los 7B parámetros, más overhead de activaciones; los mapas de lentes añaden una cantidad no especificada (repo de 1,1 GB).
- GPU recomendadas: A100 40/80 GB o H100 para experimentación cómoda con lotes grandes; RTX 4090 (24 GB) suficiente para el modelo base en BF16 y para extracción de activaciones por capas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización del modelo base, en tarjetas de 16 GB; la cuantización del modelo base no está validada por el autor para estas lentes.
- Opciones de despliegue: el paquete es PyTorch puro con `requirements.txt` fijado; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, y la exportación verificada es solo en CPU. La inferencia del modelo base puede hacerse con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Modelo base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| QwenLenses (este) | Qwen2.5-7B-Instruct fijado a revisión | J++, R-lens, J-lens y logit-lens; 390 prompts retenidos | MIT | Hugging Face, experimental |
| J++ Lens (Ayonrinde y Lindsey) | Variable | J++ Lens de referencia, commit fijado | no disponible | GitHub |
| J-lens (Anthropic) | Variable | J-lens sobre trabajo de Transformer Circuits | no disponible | Publicación web |
| Logit-lens clásico | Cualquier transformer | Proyección directa del residual al vocabulario, sin ajuste | no aplicable | Implementaciones múltiples |

La comparación con modelos generativos de 7B no aplica: QwenLenses no compite como modelo de lenguaje, sino como capa de diagnóstico sobre uno concreto.

## Limitaciones y advertencias

- Los mapas están ligados a la revisión exacta `a09a35458c702b33eeacc393d103063234e8bc28` y a la convención de capas 4-8-12-16-20-24-26 con destino en la capa 27; no se ha establecido compatibilidad con otros checkpoints, fine-tunes ni modelos cuantizados.
- El estudio causal asociado no validó un circuito de conocimiento selectivo; no debe interpretarse ninguna lectura como evidencia de un mecanismo causal identificado.
- La ventaja de J++ sobre R-lens es no concluyente según el propio autor.
- El ajuste usa solo 64 párrafos de calibración, lo que el autor califica de inicial y no de reproducción a escala completa.
- Los coeficientes LRP de R-lens y J++ no son jacobianos ordinarios y no deben compararse directamente con J-lens sin tenerlo en cuenta.
- El modelo base puede alucinar y arrastrar sesgos propios de Qwen2.5-7B-Instruct; las lentes diagnostican representaciones, no corrigen esos comportamientos.
- La licencia MIT cubre los artefactos publicados, pero el uso del modelo base queda sujeto a la licencia de Qwen2.5-7B-Instruct.
- No se declara lista de idiomas soportados ni se han publicado benchmarks estándar; el paquete es experimental y sin descargas ni likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Blurryxo/QwenLenses
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- J++ Lens (repositorio, commit `d7efc0de372e20589e899188c0cfe8434acc63ec`): https://github.com/safety-research/jpp_lens
- Trabajo de J-lens de Anthropic: https://transformer-circuits.pub/2026/workspace/index.html
- Dataset de calibración: https://huggingface.co/datasets/Salesforce/wikitext
