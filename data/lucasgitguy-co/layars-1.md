# Lucasgitguy-co/Layars-1

## Resumen

Layars-1 es un ajuste fino del decodificador RGBA del modelo Ming-Image-0.2-Design-Layer, desarrollado por inclusionAI. El autor, Lucasgitguy-co, ha entrenado únicamente la convolución final del decodificador VAE preentrenado para mejorar la representación de transparencias en letras con antialiasing, trazos y formas translúcidas. El modelo no genera imágenes por sí mismo: Ming predice las capas y el decodificador ajustado las renderiza como PNG RGBA.

El objetivo es corregir artefactos de transparencia en la descomposición de imágenes en capas, un problema típico en flujos de diseño gráfico donde los bordes suaves y las formas semitransparentes generan halos o mezclas incorrectas de color. El ajuste se limita a los pesos de la última convolución del decodificador, lo que mantiene el coste de entrenamiento bajo (una GPU L4 con un timeout de 60 minutos por función en Modal).

La relevancia del modelo es acotada: se trata de un experimento piloto con 13 descargas y sin likes, entrenado sobre 240 capas sintéticas de 256 × 256 píxeles. La mejora reportada es medible pero limitada al ámbito de reconstrucción del decodificador sobre gráficos sintéticos, no a la descomposición semántica completa de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador VAE (convolución final ajustada) sobre Ming-Image-0.2-Design-Layer |
| Parametros totales | no disponible (solo se ajusta la convolución final del decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; existe variante GGUF y MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (principal), GGUF, MLX |

## Arquitectura y entrenamiento

Layars-1 no es un transformer de lenguaje ni un modelo generativo completo, sino un ajuste del decodificador RGBA del VAE de Ming-Image-0.2-Design-Layer. El pipeline completo de Ming predice las capas de una imagen y el decodificador las convierte en PNG RGBA. Los únicos pesos entrenables son los de la convolución final del decodificador preentrenado; el resto de la arquitectura permanece congelada.

El entrenamiento se realizó en Modal con una GPU L4 y un timeout de 60 minutos por función. El conjunto de entrenamiento consta de 240 capas sintéticas de 256 × 256 píxeles, con 16 capas de validación separadas para selección de checkpoint y 32 capas de test independientes. El job descarga el VAE base en un volumen de Modal, renderiza los datos bajo demanda y registra las revisiones del modelo base y del código upstream. El mismo run ID permite reanudar desde el checkpoint más reciente de 40 pasos. La evaluación compara el decodificador original y el ajustado usando las mismas imágenes y modos posteriores deterministas.

## Capacidades

- Renderizado de capas RGBA con transparencia mejorada en bordes antialiased, trazos y formas translúcidas.
- Decodificación de capas generadas por Ming-Image-0.2-Design-Layer a PNG RGBA.
- Descomposición de una imagen en un número configurable de capas (`--num-layers`) o según un plan de capas explícito (`--prompt plan.txt`).
- Integración con el pipeline de inferencia de Ming-Image mediante `decompose.py`.
- No soporta generación de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un componente de decodificación visual.
- No dispone de capacidades multilingües ni de modo thinking.

## Casos de uso

- Descomposición de carteles y material gráfico en capas editables: el modelo recibe una imagen de entrada y genera un PNG RGBA por capa, lo que permite al diseñador editar cada elemento por separado en herramientas como Photoshop o GIMP.
- Preparación de assets para animación: las capas RGBA con transparencia limpia en bordes permiten rigging y animación de personajes o elementos gráficos sin halos en los contornos.
- Extracción de logotipos y tipografía: el ajuste del decodificador mejora específicamente las letras con antialiasing, lo que resulta útil para aislar texto de fondos complejos conservando bordes suaves.
- Generación de sprites y elementos de interfaz: la salida RGBA por capas facilita la creación de recursos para interfaces con transparencias controladas.
- Integración en pipelines de diseño automatizado: mediante `decompose.py` y las revisiones registradas en `run.json`, se puede encadenar la descomposición dentro de un flujo reproducible en un entorno CUDA.
- Evaluación y fine-tuning de decodificadores VAE: el repositorio incluye scripts de entrenamiento y calibración (`lvw-calibrate`) que sirven como base para experimentos similares sobre otros decodificadores.
- Prototipado en hardware modesto: las variantes GGUF y MLX permiten probar el decodificador en entornos con menor VRAM que los 80 GiB que requiere el pipeline completo de Ming.

## Benchmarks y rendimiento

Resultados del autor sobre 32 capas RGBA sintéticas de 256 × 256 píxeles, con las mismas imágenes y modos posteriores deterministas para ambos decodificadores. Error absoluto medio; menor es mejor.

| Decodificador | Alpha | Alpha ponderado por borde | RGB compuesto |
|---|---:|---:|---:|
| Ming-Image-0.2-Design-Layer | 0.00420 | 0.0302 | 0.00399 |
| Layars-1 | 0.00231 | 0.0262 | 0.00261 |

Los tres errores disminuyeron (alpha un 45 %), por lo que el run se considera mejorado según la regla del propio autor (que exige que bajen las tres medias en held-out). Estas métricas cubren únicamente la reconstrucción del decodificador sobre gráficos sintéticos, no la descomposición completa de capas.

## Requisitos de hardware

- VRAM para el pipeline completo de Ming: 80 GiB según la model card del modelo base (GPU de clase A100/H100 de 80 GB).
- El ajuste en sí (convolución final del decodificador) es ligero; el coste dominante es el resto del pipeline de Ming.
- Entrenamiento: una GPU L4 con timeout de 60 minutos por función en Modal.
- GPU consumer: no disponible de forma confirmada para el pipeline completo; las variantes GGUF y MLX podrían permitir ejecuciones parciales en hardware más modesto, pero no se especifican requisitos.
- Despliegue: inferencia mediante `decompose.py` del repositorio Ming-Image con dependencias CUDA; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este componente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros ajustados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Layars-1 | Decodificador VAE ajustado | Convolución final del decodificador | no aplica | MIT | Hugging Face (original, GGUF, MLX) |
| Ming-Image-0.2-Design-Layer | Modelo base de descomposición en capas | no disponible | no aplica | no disponible en la información | Hugging Face (inclusionAI) |
| Decodificadores VAE genéricos (p. ej. SD VAE) | Decodificador de imagen | no disponible | no aplica | varía | Amplia |

La comparación directa con alternativas es limitada: no se dispone de datos de otros decodificadores RGBA especializados en transparencia de capas. El único punto de referencia cuantitativo es el decodificador original de Ming, frente al que Layars-1 mejora en las tres métricas reportadas.

## Limitaciones y advertencias

- Las métricas se obtuvieron sobre gráficos sintéticos de 256 × 256 píxeles; no hay evidencia de generalización a imágenes reales o resoluciones mayores.
- La evaluación cubre solo la reconstrucción del decodificador; la selección semántica de capas y el rigging de personajes requieren una evaluación end-to-end separada que no se ha realizado.
- El pipeline completo requiere 80 GiB de VRAM, lo que excluye su uso en GPU consumer sin adaptaciones.
- Modelo experimental con 13 descargas y 0 likes; no hay validación independiente de los resultados.
- Riesgo de artefactos en transparencias fuera de la distribución de entrenamiento (formas no sintéticas, degradados complejos, texto con kerning inusual).
- Licencia MIT, que permite uso comercial, pero el modelo base Ming-Image-0.2-Design-Layer tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- El repositorio tiene un tamaño de 0.0 GB según Hugging Face, lo que sugiere que los pesos pueden no estar completamente subidos o que el tamaño reportado no refleja el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Layars-1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/layars-1
- Repositorio de Ming-Image: https://github.com/inclusionAI/Ming-Image
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
