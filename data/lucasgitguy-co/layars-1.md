# Lucasgitguy-co/Layars-1

## Resumen

Layars-1 es un ajuste fino (fine-tune) del decodificador RGBA del modelo Ming-Image-0.2-Design-Layer, desarrollado por inclusionAI. El autor, Lucasgitguy-co, ha entrenado únicamente los pesos de la convolución final del decodificador VAE preentrenado, con el objetivo de mejorar la calidad de la transparencia en la generación de capas de imagen. El experimento se centra específicamente en los bordes de letras con antialiasing, trazos y formas translúcidas, donde la reconstrucción alfa suele presentar artefactos.

El modelo no es un generador de imágenes autónomo: Ming-Image predice las capas y Layars-1 se encarga de renderizarlas con mayor fidelidad en el canal alfa. Se distribuye con licencia MIT y el repositorio incluye los scripts de entrenamiento (ejecutables en Modal), evaluación y descomposición de imágenes en capas RGBA.

Por su naturaleza de ajuste puntual sobre un componente del pipeline, su relevancia es acotada: resulta útil para flujos de trabajo de diseño gráfico que requieran separación de capas con transparencia limpia, pero no sustituye al modelo base ni aporta capacidades nuevas de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador VAE convolucional (fine-tune de la convolución final del decodificador RGBA de Ming-Image-0.2-Design-Layer) |
| Parametros totales | no disponible (solo se entrena la convolución final del decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos originales, GGUF y MLX) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (decoder.safetensors), GGUF, MLX |

## Arquitectura y entrenamiento

Layars-1 no es un transformer ni un modelo de lenguaje: es un ajuste del decodificador VAE del pipeline Ming-Image-0.2-Design-Layer. El único componente entrenable es la convolución final del decodificador preentrenado; el resto de pesos permanece congelado. En inferencia, Ming predice las capas y el decodificador ajustado las renderiza como PNG RGBA.

El entrenamiento se ejecutó en Modal con una única GPU L4 y un tiempo máximo de función de 60 minutos. El conjunto de datos consiste en 240 capas sintéticas de entrenamiento, 16 capas de validación para selección de checkpoint y 32 capas de test, todas de 256x256 píxeles. La evaluación compara referencia y candidato sobre las mismas imágenes de test con modos posteriores deterministas, midiendo error absoluto medio en alfa, alfa ponderado por bordes y RGB visible compuesto sobre fondo negro y blanco. El candidato se marca como mejorado solo si las tres medias de held-out disminuyen. Los datos de entrenamiento se renderizan bajo demanda y no requieren imágenes de entrada del usuario.

## Capacidades

- Renderizado de capas RGBA con transparencia mejorada en bordes antialiased de tipografía y trazos.
- Reconstrucción de formas translúcidas con menor error en el canal alfa.
- Integración en el pipeline de descomposición de imágenes de Ming-Image para producir un PNG RGBA por capa.
- Soporte de planes de capas explícitos o cajas delimitadoras mediante especificación de capas de Ming (`--prompt plan.txt`).
- No incluye generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.
- No dispone de modo thinking, audio ni capacidades multilingües.

## Casos de uso

- Preparación de assets para diseño gráfico: descomponer un póster o cartel en capas RGBA separadas con transparencia limpia en los textos, útil para editores que necesitan recolocar tipografía sin halos.
- Producción de material para animación por capas: generar capas independientes de personajes y elementos gráficos que luego se animan en herramientas como After Effects o Blender.
- Separación de logotipos y marcas: extraer el logotipo con canal alfa preciso sobre fondos complejos para reutilizarlo en distintas composiciones.
- Flujos de trabajo de impresión y preimpresión: obtener capas con bordes limpios para su uso en artes finales donde el antialiasing defectuoso genera rebordes visibles.
- Generación de sprites para videojuegos: producir capas RGBA de elementos 2D con transparencia correcta para motores que componen sobre múltiples fondos.
- Investigación en decodificadores VAE: servir como punto de partida reproducible (scripts en Modal, métricas de evaluación) para experimentar con la reconstrucción alfa en modelos de capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe una metodología de evaluación (240 capas de entrenamiento, 16 de validación, 32 de test, 256x256, métricas MAE en alfa, alfa ponderado por bordes y RGB compuesto sobre negro y blanco) y la salida `metrics.json`, pero no se incluyen cifras numéricas de los resultados.

## Requisitos de hardware

- El pipeline completo de Ming-Image requiere una GPU de 80 GiB según la model card del modelo base.
- El entrenamiento del ajuste se ejecutó en una GPU L4 (24 GB) con un timeout de 60 minutos por función en Modal.
- No se dispone de estimación de VRAM para inferencia aislada del decodificador.
- Opciones de despliegue: el flujo documentado usa el repositorio Ming-Image con dependencias CUDA y el script `decompose.py`; se distribuyen variantes GGUF y MLX, aunque no se detallan los runners compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Layars-1 | Decodificador VAE RGBA ajustado | no disponible (solo convolución final) | no aplica | MIT | Hugging Face (original, GGUF, MLX) |
| Ming-Image-0.2-Design-Layer | Modelo base de capas de diseño | no disponible | no aplica | no disponible en la información | Hugging Face (inclusionAI) |
| Alternativas de descomposición en capas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El ajuste solo modifica la convolución final del decodificador; no mejora la selección semántica de capas ni el rigging de personajes, que requieren evaluación end-to-end separada.
- Las métricas se obtuvieron sobre gráficos sintéticos de 256x256; el comportamiento en imágenes reales de mayor resolución no está validado.
- Riesgo de artefactos en transparencias fuera del dominio de entrenamiento (tipografía antialiased, trazos y formas translúcidas).
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; conviene verificar la integridad y disponibilidad real de los pesos antes de usarlo en producción.
- Requiere el pipeline completo de Ming-Image (GPU de 80 GiB) para la descomposición, lo que limita su uso a infraestructura con recursos elevados.
- Licencia MIT permite uso comercial, pero el modelo base Ming-Image puede tener condiciones adicionales no detalladas en la información disponible.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de razonamiento o generación textual.

## Enlaces

- Hugging Face (original): https://huggingface.co/Lucasgitguy-co/Layars-1
- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/layars-1
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Repositorio Ming-Image: https://github.com/inclusionAI/Ming-Image
