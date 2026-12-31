# JARC97-CL/JARC-2

## Resumen

JARC-2 (denominado "JARC D" en su model card) es un modelo de lenguaje causal denso de 98.064.704 parámetros (aproximadamente 98 millones) entrenado desde cero por el usuario JARC97-CL sobre el dataset que el autor llama "Minigolfo". El checkpoint final, ck_100, alcanza un BPB ponderado de 1,142050 en el examen BPB v1.2 de "Parámetro Golfo", frente a 1,446014 en el corte inicial ck_010, lo que documenta una curva de entrenamiento completa en cinco hitos intermedios.

Se trata de un experimento de escala reducida con ventana de contexto de solo 1.000 tokens y una semilla fija (101), por lo que su interés para desarrolladores e investigadores no es la competición con modelos de producción, sino la reproducibilidad de un pipeline completo: entrenamiento, conversión a safetensors, tokenizador oficial y código de inferencia propio empaquetados en el mismo repositorio de 2,0 GB. Es relevante ahora como ejemplo de artefacto pequeño, auditable y autocontenido para estudiar dinámicas de escalado a escala de laboratorio.

La documentación pública es mínima: no declara licencia, idiomas, arquitectura concreta más allá de "causal denso", ni resultados de benchmarks estándar. Quien lo evalúe debe asumir el coste de revisar el código personalizado antes de habilitar `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (no MoE; detalles de capas y atencion no disponibles) |
| Parametros totales | 98.064.704 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (convertido desde los checkpoints originales) |

## Arquitectura y entrenamiento

La model card describe JARC-2 como un modelo causal denso entrenado desde cero, con 98.064.704 parámetros, semilla 101 y una ventana de 1.000 tokens. No se especifican el número de capas, la dimensión del modelo, el tipo de normalización, la familia de activación ni si usa atención pura o alguna variante lineal. El código de inferencia incluido implementa inferencia causal sin caché KV, lo que implica recomputar el prefijo en cada paso y tiene consecuencias directas sobre la latencia en generación autoregresiva.

El entrenamiento se documenta mediante cinco cortes con su pérdida en bits por byte (BPB ponderado) sobre el "examen BPB v1.2 de Parámetro Golfo": ck_010 (1,446014), ck_025 (1,286734), ck_050 (1,209066), ck_075 (1,166238) y ck_100 (1,142050). La reducción total es de aproximadamente 0,304 puntos de BPB entre el 10 % y el 100 % del recorrido, con las mayores ganancias concentradas en el primer tramo. No se indica el número de tokens de entrenamiento, la composición de "Minigolfo", ni si hubo fases de ajuste fino con RLHF, DPO o instrucciones. Tampoco se documenta decodificación especulativa ni innovaciones de atención.

## Capacidades

- Generación de texto autoregresiva con ventana de 1.000 tokens: suficiente para completar frases, párrafos cortos y titulares, no para documentos largos.
- Modelado de lenguaje y estimación de probabilidad (perplejidad/BPB) sobre el corpus de evaluación de Parámetro Golfo.
- Continuación de secuencias estilo GPT, sin plantilla de chat documentada.
- Tokenizador oficial incluido en el repositorio, utilizable directamente con `AutoTokenizer`.
- Inferencia causal implementada en código propio, sin caché KV.
- Soporte de tool calling: no disponible.
- Soporte de agentes, razonamiento multi-paso o modo "thinking": no disponible; la model card no menciona etiquetas think ni formatos de razonamiento.
- Capacidades multilingües: no acreditadas; no se declara ningún idioma.
- Capacidades de visión, audio, matemáticas avanzadas o generación de código: no disponibles.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento a pequeña escala: los cinco checkpoints con su BPB permiten trazar curvas de aprendizaje y comparar recetas propias contra una línea base reproducible con semilla declarada.
- Docencia universitaria de transformers: el repositorio reúne configuración, tokenizador y código de inferencia en una única descarga (2,0 GB), lo que simplifica montar prácticas de tokenización, decodificación y cálculo de perplejidad.
- Evaluación de herramientas de conversión a safetensors: sirve como caso de prueba para validar pipelines de conversión y verificadores de `trust_remote_code` antes de aplicarlos a repositorios mayores.
- Medición de perplejidad sobre corpus propios: con 98 millones de parámetros y ventana de 1.000 tokens puede ejecutarse en CPU para calcular BPB en muestras de texto y detectar anomalías de tokenización.
- Pruebas de integración de WebDataset/Minigolfo: el corte ck_010 permite verificar que un pipeline de entrenamiento propio converge de forma comparable antes de escalar a tamaños mayores.
- Benchmarking de latencia sin caché KV: útil para cuantificar el coste de recomputar el prefijo en generación autoregresiva y justificar la implementación de una caché en el código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, HellaSwag) en la información disponible. El único dato de rendimiento documentado es la evolución del BPB ponderado en el examen v1.2 de Parámetro Golfo:

| Checkpoint | BPB ponderado |
|---|---:|
| ck_010 | 1,446014 |
| ck_025 | 1,286734 |
| ck_050 | 1,209066 |
| ck_075 | 1,166238 |
| ck_100 | 1,142050 |

No se ha publicado una comparativa con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32: unos 0,39 GB solo de pesos (98 M × 4 bytes), más activaciones y estado de tokens; en BF16/FP16 aproximadamente 0,20 GB de pesos.
- En CPU: viable para inferencia puntual y cálculo de BPB, dado el reducido número de parámetros, aunque penalizado por la ausencia de caché KV.
- GPU consumer: cabe con holgura en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En RTX 4090 el límite será el cuello de botella de Python y de la atención, no el tamaño del modelo.
- GPU de centro de datos: A100, H100 y L40S son innecesarias para el tamaño del modelo; solo tendrían sentido para ejecutar muchos procesos en paralelo.
- Opciones de despliegue: `transformers` con el tokenizador y el código propios (`trust_remote_code=True`, previa revisión). No se han publicado conversiones a GGUF, ni integración en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la inferencia sin caché KV implica recomputar el contexto en cada token generado, con coste creciente de forma cuadrática respecto al prefijo.

## Comparativa con modelos similares

No se ha publicado información sobre modelos comparables en la documentación disponible. Como referencia de categoría por tamaño, los modelos causales de ~100 M de parámetros (por ejemplo GPT-2 de 124 M) usan convenciones de contexto y licencia ampliamente documentadas, mientras que JARC-2 no declara ni licencia ni idiomas. No hay datos de rendimiento comunes que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ventana de contexto de solo 1.000 tokens: impide tareas que requieran documentos extensos, conversaciones largas o razonamiento de múltiples pasos.
- Inferencia sin caché KV: la generación autoregresiva recomputa el prefijo en cada paso, lo que reduce el throughput de forma notable a medida que crece la salida.
- Riesgo de alucinación: no disponible como dato medido, pero sin ajuste con datos de instrucciones ni documentación de idiomas, la fluidez y la coherencia factual no están garantizadas en ningún dominio.
- Idiomas y sesgos: no declarados; se desconoce si el modelo es monolingüe, qué idioma domina el corpus "Minigolfo" y qué sesgos puede reproducir.
- Licencia: no disponible; la ausencia de términos publicados impide asumir uso comercial y conviene tratar el modelo como uso estrictamente experimental.
- `trust_remote_code=True`: el código de inferencia es personalizado y la propia model card advierte de que requiere revisión antes de habilitar la ejecución remota.
- Pipeline declarado: no disponible; no hay integración documentada con librerías estándar de servido.
- Contexto de evaluación: el BPB corresponde al examen BPB v1.2 de Parámetro Golfo; no equivale a capacidades comparables con benchmarks de instrucción y no debe extrapolarse a tareas de usuario final.
- Sin resultados en MMLU, HumanEval, GSM8K ni HellaSwag: cualquier afirmación sobre el rendimiento en código, matemáticas o seguimiento de instrucciones carece de respaldo.

## Enlaces

- https://huggingface.co/JARC97-CL/JARC-2
