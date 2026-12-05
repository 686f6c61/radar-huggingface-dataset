# masahiroid/chronos-bolt-small-coreml

## Resumen

Chronos-bolt-small-coreml es una conversión a formato Core ML del modelo de predicción de series temporales amazon/chronos-bolt-small, publicada por el usuario masahiroid. No se trata de un modelo de lenguaje ni de un modelo reentrenado: es un checkpoint convertido (revisión `772f3d25d38aec6d914c8949dab4462e2d46f5d8`) con pesos y cómputo en F32, empaquetado como ML Program para su ejecución nativa en el ecosistema Apple (macOS 14+ e iOS 17+).

El modelo resuelve un problema acotado y bien definido: el pronóstico probabilístico de series temporales. Genera 9 cuantiles (de 0,1 a 0,9) sobre un horizonte de 64 pasos futuros, partiendo de un contexto de hasta 2048 observaciones. No dispone de tokenizador de texto ni de capacidades conversacionales, por lo que su ámbito es exclusivamente numérico y de forecasting.

Su relevancia es práctica: permite desplegar un modelo de forecasting dentro de aplicaciones Apple sin depender de un runtime de PyTorch, manteniendo una paridad numérica verificada con la implementación original (diferencia absoluta máxima de 3,8146973e-06 y similitud coseno mínima de 1 en tres casos deterministas). Conviene subrayar que la validación publicada es de paridad de conversión, no de calidad de tarea ni de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (base de Chronos-Bolt), exportada como Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 observaciones (forma de entrada fija `[1, 2048]`, batch 1) |
| Tipos de cuantizacion | F32 (pesos y computo); el autor indica explicitamente que no es una cuantizacion de 4 bits |
| Idiomas soportados | no aplica (modelo numerico de series temporales, sin tokenizador de texto) |
| Licencia | apache-2.0 (pesos); las anadiduras del conversor y runtime son MIT (`CODE_LICENSE`) |
| Formato de pesos | Core ML `.mlpackage` (ML Program); tamano del repo 0,2 GB |
| Horizonte de prediccion | 64 pasos futuros |
| Cuantiles de salida | 9 (0,1 a 0,9) |
| Plataformas objetivo | macOS 14+ / iOS 17+ |
| Revision del modelo base | `772f3d25d38aec6d914c8949dab4462e2d46f5d8` |

## Arquitectura y entrenamiento

El modelo subyacente, Chronos-Bolt, se construye sobre una arquitectura de tipo T5 adaptada al pronóstico de series temporales: las observaciones numéricas se tratan como una secuencia de entrada y el modelo produce directamente la distribución predictiva cuantílica. La conversión aquí publicada no altera el entrenamiento original; es un checkpoint convertido sin fine-tuning ni reemplazo de pesos, según declara el autor.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, algo por otra parte poco habitual en modelos de forecasting. La innovación destacable de esta publicación no está en el modelo sino en el pipeline de conversión: exportación a Core ML ML Program en F32 con scripts reproducibles incluidos, y validación numérica frente a la implementación en PyTorch. El autor documenta el entorno exacto de reproducción (PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4, NumPy 1.26.4, coremltools 9.0, chronos-forecasting 2.3.2, GGUF 0.19.0), y advierte que la compatibilidad fuera de ese entorno no está garantizada. Las entradas cortas pueden rellenarse por la izquierda con NaN para ajustarse a la forma fija de 2048.

## Capacidades

- Pronóstico probabilístico de series temporales: 9 cuantiles (0,1 a 0,9) sobre 64 pasos futuros.
- Manejo de contexto largo de hasta 2048 observaciones.
- Tolerancia a observaciones faltantes (uno de los casos de validación incluye una serie con valores ausentes).
- Modelado de tendencia y estacionalidad (caso de validación con tendencia más sinusoide).
- Ejecución nativa en Apple Silicon mediante Core ML, sin runtime de PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: carece de tokenizador.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Pronóstico de demanda en aplicaciones iOS: integrado en una app nativa, el modelo puede generar previsiones cuantílicas de ventas o pedidos a 64 pasos con intervalos de incertidumbre, aprovechando la ejecución on-device de Core ML.
- Planificación de inventario en macOS: un proceso de escritorio puede pronosticar series de stock con 2048 observaciones de histórico y usar los cuantiles 0,1 y 0,9 para dimensionar márgenes de seguridad.
- Predicción de métricas de infraestructura: series de latencia, CPU o tráfico con hasta 2048 puntos pueden proyectarse 64 pasos para alertas tempranas, ejecutando el modelo localmente sin enviar datos a la nube.
- Previsión financiera de series univariantes: modelado de curvas de precios o tipos con bandas cuantílicas, adecuado por su tratamiento probabilístico y su tolerancia a huecos en los datos.
- Sensórica industrial o domótica en dispositivos Apple: pronóstico de lecturas de sensores con valores ausentes, aprovechando el relleno con NaN para entradas incompletas.
- Análisis de series energéticas: previsión de consumo o generación a 64 pasos con cuantiles para gestión de picos, ejecutada en un Mac sin dependencias de servidor.
- Prototipado e investigación reproducible: los scripts de conversión y los ficheros `validation.json` y `provenance.json` permiten auditar la paridad numérica y replicar el pipeline en otros formatos (MLX, GGUF, Core AI).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de tarea ni de latencia en la información disponible. La única validación documentada es de paridad de conversión frente a PyTorch:

| Metrica | Valor |
|---|---|
| Casos de validacion | 3 (tendencia + sinusoide, serie constante, serie con observaciones faltantes) |
| Diferencia absoluta maxima de salida | 3,8146973e-06 |
| Similitud coseno minima | 1 |
| Tipo de prueba | Paridad de conversion, no benchmark de calidad ni de latencia |

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo se ejecuta en el Neural Engine o la GPU integrada de Apple mediante Core ML. El repositorio ocupa 0,2 GB en F32.
- GPU recomendadas: no aplica; el destino es hardware Apple (Apple Silicon en macOS 14+ o dispositivos con iOS 17+).
- Compatibilidad con GPU de consumo: no está pensado para GPUs NVIDIA o AMD; requiere el runtime de Core ML.
- Despliegue: Core ML mediante `coremltools` (`ct.models.MLModel`), cargando `model.mlpackage` desde el snapshot de Hugging Face. Existen variantes en MLX, GGUF y Core AI publicadas por el mismo autor para otros entornos.
- Latencia y throughput: no disponibles; el autor indica explícitamente que la validación no incluye benchmarks de latencia. La prueba se realizó en macOS, no en un iPhone.
- Memoria: no disponible; el contexto fijo de 2048 y el batch 1 limitan la huella, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia |
|---|---|---|---|---|---|
| chronos-bolt-small-coreml (esta ficha) | no disponible | 2048 | 64 pasos, 9 cuantiles | Core ML F32 | apache-2.0 |
| amazon/chronos-bolt-small (original) | no disponible | hasta 2048 | 64 pasos, 9 cuantiles | PyTorch/safetensors | apache-2.0 |
| masahiroid/chronos-bolt-small-mlx | no disponible | contexto original maximo | 64 pasos | MLX | apache-2.0 |
| masahiroid/chronos-bolt-small-gguf | no disponible | contexto original maximo | 64 pasos | GGUF | apache-2.0 |

La comparación relevante es entre formatos del mismo modelo base: Core ML fija batch 1 y contexto 2048, mientras que las variantes MLX y GGUF preservan el contexto máximo original. No se dispone de datos de benchmarks para comparar calidad entre ellas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de tokenizador y no procesa texto; cualquier uso conversacional es inviable.
- La forma de entrada está fijada en `[1, 2048]` con batch 1, lo que impide inferencia por lotes y obliga a rellenar entradas cortas (con NaN por la izquierda).
- El horizonte está limitado a 64 pasos; no se documenta extrapolación más allá.
- La validación numérica cubre solo tres casos deterministas; no certifica calidad de pronóstico en datos reales ni comportamiento en dominios no probados.
- No hay benchmarks de latencia ni pruebas en iPhone; solo se verificó en macOS.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de pronósticos poco fiables fuera de la distribución de entrenamiento, dato no documentado.
- Sesgos conocidos: no disponibles.
- La licencia apache-2.0 permite uso comercial de los pesos, pero el autor aclara que no se implica certificación de seguridad ni licencia comercial adicional; las anadiduras del conversor son MIT.
- La compatibilidad de versiones fuera del entorno probado no está garantizada.
- El modelo no ha recibido entrenamiento de tarea nuevo en esta conversión; es un checkpoint convertido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/chronos-bolt-small-coreml
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Revision base: https://huggingface.co/amazon/chronos-bolt-small/tree/772f3d25d38aec6d914c8949dab4462e2d46f5d8
- Variante MLX: https://huggingface.co/masahiroid/chronos-bolt-small-mlx
- Variante Core AI: https://huggingface.co/masahiroid/chronos-bolt-small-coreai
- Variante GGUF: https://huggingface.co/masahiroid/chronos-bolt-small-gguf
