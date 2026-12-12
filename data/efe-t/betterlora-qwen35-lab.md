# efe-T/betterlora-qwen35-lab

## Resumen

BetterLoRA | Qwen3.5 karar geometrisi es un archivo de experimento publicado por el usuario efe-T en Hugging Face, no un modelo entrenado listo para uso. El repositorio no contiene pesos, datos de texto ni credenciales de usuario: es un conjunto de artefactos de investigación (informe PDF, demostraciones teóricas, código ejecutable y resultados numéricos) sobre una técnica de adaptación de bajo rango llamada BetterLoRA aplicada a la ruta de texto de Qwen3.5-4B y Qwen3.5-9B. El trabajo se centra en la última capa MLP `down_proj` de esos modelos.

La contribución principal es un resultado teórico: para preservar todas las ordenaciones entre un número fijo K de etiquetas de un solo token, basta con un rango de como máximo K-1 en la actualización lineal previa a la última RMSNorm. Aplicando U(CD) en lugar de D sobre la matriz de salida centrada C, se consigue que CU sea la matriz identidad, lo que preserva las decisiones para toda entrada en aritmética exacta. El resultado depende de supuestos de capa, posición común y normalización común positiva.

El interés actual es metodológico: propone una receta de compresión de adaptadores LoRA (rank-8) que reduce el número de escalares registrados un 62,5 % en problemas de 4 clases y un 37,5 % en problemas de 6 clases, con cero cambios de decisión en 8.928 comparaciones FP32 repetidas sobre 744 entradas de test únicas. El autor advierte explícitamente de que no hay reivindicación de equivalencia ni de superioridad general en producción, y que los resultados no han pasado revisión por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA (rank-8) sobre la capa MLP `down_proj` de la ruta de texto de Qwen3.5-4B y Qwen3.5-9B |
| Parametros totales | No disponible (el repo no contiene pesos; tamano del repo 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el estudio menciona controles en BF16 y comparaciones en FP32) |
| Idiomas soportados | No disponible (la model card esta en turco; el estudio usa AG News y Emotion en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene PDF, Markdown, JSON y scripts Python; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El objeto de estudio no es un transformer completo, sino la geometría de una actualización LoRA de rango 8 sobre la proyección lineal `down_proj` del último bloque MLP de la ruta de texto de Qwen3.5-4B y Qwen3.5-9B. El resultado teórico principal establece que, bajo supuestos de capa, posición común y normalización común positiva, un rango de K-1 es suficiente para preservar todas las ordenaciones entre K etiquetas de un solo token. La construcción sustituye D por U(CD), de modo que CU es la matriz identidad y las decisiones se conservan en aritmética exacta.

El entrenamiento se evaluó en dos tareas de clasificación (AG News y Emotion) con dos presupuestos de datos y tres sorteos, lo que da 24 comparaciones emparejadas. El presupuesto principal es de 32 ejemplos de entrenamiento por clase con media de 3 sorteos. Se compararon la solución rank-8 estándar, LoRA+ y una variante de entrenamiento directo con multiplicador de salida fijo como traspuesta derecha. Los controles incluyen SVD y permutaciones, comparaciones numéricas FP32 con 8.928 repeticiones y un control más estrecho en BF16 con 1.488 comparaciones en el que aparecieron 7 diferencias. Las mediciones de divergencia se hicieron con KL sobre WikiText frente al modelo base.

## Capacidades

- El repositorio no publica un modelo con capacidades de generación; es un archivo de experimento.
- Aporta una construcción teórica para comprimir adaptadores LoRA preservando las decisiones de clasificación sobre etiquetas de un solo token.
- Incluye código ejecutable para geometría (`geometry.py`), extracción de características (`extract.py`), entrenamiento (`fit.py`), controles SVD y permutaciones (`controls.py`), seguimiento (`follow.py`), precisión BF16 (`precision.py`), verificación numérica independiente (`verify.py`) y auditoría de datos (`audit.py`).
- Incluye resultados numéricos estructurados en JSON: análisis principal, comparaciones secundarias, mediciones de recursos y pruebas algebraicas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se documentan capacidades multilingües del adaptador; las tareas evaluadas son de clasificación en inglés.

## Casos de uso

- Investigación sobre compresión de adaptadores LoRA: el material sirve para reproducir el resultado de que un rango K-1 preserva las ordenaciones entre K etiquetas, útil para quien diseñe adaptadores de bajo rango en clasificación.
- Auditoría de métodos PEFT: los scripts `verify.py` y `controls.py` permiten comprobar de forma independiente la equivalencia numérica de una compresión de adaptador antes de adoptarla en un pipeline propio.
- Diseño de clasificadores con etiquetas de un solo token: la construcción U(CD) se puede aplicar cuando el modelo base expone logits por token y se quiere reducir el número de escalares del adaptador sin alterar las decisiones en aritmética exacta.
- Estudio de olvido catastrófico: las métricas KL sobre WikiText frente al modelo base permiten medir cuánto se desvía la distribución del modelo adaptado y comparar variantes de compresión.
- Reproducción de experimentos en hardware modesto: los experimentos principales se ejecutaron en una NVIDIA L4 vía Google Colab CLI, lo que sirve de referencia para replicar el protocolo con recursos limitados.
- Formación y revisión metodológica: el repositorio incluye protocolo preregistrado, registro de cambios y documentos de literatura, útil como ejemplo de buenas prácticas de registro experimental en PEFT.

## Benchmarks y rendimiento

Resultados de precisión de test (porcentaje sobre etiquetas seleccionadas, media de 3 sorteos, 32 ejemplos de entrenamiento por clase):

| Modelo y tarea | r8 % | LoRA+ % | Directo % | KL Euclid | KL Fisher medio | KL Fisher condicional |
|---|---:|---:|---:|---:|---:|---:|
| 4B AG News | 81.42 | 80.56 | 81.25 | 1.274 | 0.346 | 0.343 |
| 4B Emotion | 45.00 | 47.69 | 49.17 | 0.112 | 0.0469 | 0.0485 |
| 9B AG News | 83.07 | 83.42 | 82.99 | 0.406 | 0.298 | 0.317 |
| 9B Emotion | 46.39 | 49.35 | 51.02 | 0.0127 | 0.0104 | 0.0103 |

Diferencia media entre Fisher condicional y Euclid: -0,2715 nat, intervalo emparejado del 95 % [-0,3380, -0,2095]. Diferencia entre condicional y Fisher medio: +0,0046 nat [-0,0080, +0,0161]. El autor señala que la diferencia principal la arrastra 4B AG News y que el KL no es una medida directa de olvido general ni de pérdida de información. No hay benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que el repositorio no contiene pesos desplegables.
- GPU empleadas en los experimentos: NVIDIA L4 (Google Colab CLI) para los experimentos principales de GPU; la sesión ya está cerrada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables al contenido actual del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efe-T/betterlora-qwen35-lab | Archivo de experimento PEFT sobre Qwen3.5-4B/9B | No disponible (sin pesos) | No disponible | No disponible | Hugging Face, repo de 0.0 GB |
| Adaptador LoRA rank-8 estándar | Adaptador PEFT | Depende del modelo base | Depende del modelo base | Depende del modelo base | Amplia |
| LoRA+ | Adaptador PEFT con tasas de aprendizaje diferenciadas | Depende del modelo base | Depende del modelo base | Depende del modelo base | Amplia |

La comparación relevante es metodológica (r8 frente a LoRA+ frente a entrenamiento directo), no frente a modelos completos. No se dispone de datos para comparar con otros adaptadores publicados en las mismas tareas y presupuestos.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos de texto ni credenciales: no es un modelo desplegable.
- Los resultados no han pasado revisión por pares, según indica el propio autor.
- La equivalencia de decisiones se demuestra en aritmética exacta y bajo supuestos de capa, posición común y normalización común positiva; el control en BF16 mostró 7 diferencias en 1.488 comparaciones.
- El autor declara explícitamente que no hay reivindicación de equivalencia ni de superioridad general en producción.
- El KL sobre WikiText no mide directamente olvido general ni pérdida de información.
- El alcance se limita a la última capa `down_proj` de la ruta de texto de Qwen3.5-4B y Qwen3.5-9B, y a clasificación con etiquetas de un solo token.
- No hay información sobre sesgos, riesgos de alucinación ni restricciones de licencia para uso comercial.
- La model card está redactada en turco, lo que puede dificultar la revisión a lectores no familiarizados con el idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/efe-T/betterlora-qwen35-lab
- Informe científico (PDF): https://huggingface.co/efe-T/betterlora-qwen35-lab/resolve/main/output/pdf/BetterLoRA.pdf
- Demostraciones teóricas (`theory.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/theory.md
- Revisión de literatura y código fuente (`literature.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/literature.md
- Reproducción (`reproduce.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/reproduce.md
- Registro diario (`log.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/log.md
- Protocolo principal (`protocol.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/protocol.md
- Documento P2 (`p2.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/p2.md
- Documento P3 (`p3.md`): https://huggingface.co/efe-T/betterlora-qwen35-lab/blob/main/p3.md
- Resultados (`results/`): https://huggingface.co/efe-T/betterlora-qwen35-lab/tree/main/results
