# Lucasgitguy-co/Layars-1

## Resumen

Layars-1 es un ajuste fino del decodificador RGBA del modelo Ming-Image-0.2-Design-Layer, desarrollado por Lucasgitguy-co. El proyecto no entrena un modelo generativo completo, sino que adapta únicamente los pesos de la convolución final del decodificador VAE preentrenado para mejorar la calidad de la transparencia en la generación de capas de imagen. El objetivo concreto es reducir artefactos en los bordes de letras con antialiasing, trazos y formas translúcidas, un problema habitual cuando se descomponen diseños gráficos en capas RGBA.

El modelo se distribuye como pesos de decodificador (no como pipeline completo) y se usa junto con el pipeline de inferencia de Ming-Image: Ming predice las capas y el decodificador ajustado las renderiza. La relevancia práctica es acotada pero clara: mejora métricas de reconstrucción del canal alfa y del RGB compuesto sobre gráficos sintéticos, con una reducción del error absoluto medio en alfa del 45 % respecto al decodificador base. El repositorio principal ocupa 0,0 GB y el modelo base es inclusionAI/Ming-Image-0.2-Design-Layer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador VAE (convolución final ajustada) sobre el pipeline Ming-Image-0.2-Design-Layer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (existen repos GGUF y MLX, sin detalle de niveles) |
| Idiomas soportados | no disponible (modelo de imagen; no se declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (decoder.safetensors); también GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

Layars-1 no es un transformer de lenguaje ni un modelo MoE: es un ajuste del decodificador RGBA de un VAE dentro del pipeline de Ming-Image-0.2-Design-Layer. Los únicos pesos entrenables son la convolución final del decodificador preentrenado; el resto del pipeline (predicción de capas de Ming) permanece congelado. En inferencia, Ming predice las capas y el decodificador ajustado se encarga de renderizarlas como imágenes RGBA.

El entrenamiento se ejecuta en Modal con una GPU L4 y un timeout de función de 60 minutos, usando 240 capas sintéticas de entrenamiento, 16 capas de validación para selección de checkpoint y 32 capas de test, todas de 256 × 256 píxeles. El job descarga el VAE base a un volumen de Modal, renderiza los datos de entrenamiento bajo demanda y registra las revisiones del modelo base y del código upstream. Los checkpoints se guardan cada 40 pasos y el mismo run ID permite reanudar o recuperar un resultado completado. La evaluación compara referencia y candidato con las mismas imágenes y modos posteriores deterministas, midiendo error absoluto medio en alfa, alfa ponderado por bordes y RGB visible compuesto sobre negro y blanco.

## Capacidades

- Renderizado de capas RGBA con transparencia mejorada en bordes antialiasados de tipografía, trazos y formas translúcidas.
- Descomposición de una imagen en capas RGBA mediante el pipeline Ming-Image (un PNG RGBA por capa).
- Soporte de plan de capas explícito o cajas delimitadoras mediante una especificación de capas de Ming pasada con `--prompt plan.txt`.
- Control del número de capas de salida mediante el parámetro `--num-layers`.
- Integración con el código de inferencia de Ming-Image fijando la revisión de código registrada por el entrenador.
- Formatos alternativos publicados: GGUF y MLX, además del safetensors original.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un componente de visión por imagen.

## Casos de uso

- Descomposición de carteles y diseños en capas editables: a partir de un PNG de póster, el pipeline genera un PNG RGBA por capa con transparencia más limpia en los bordes de texto, lo que facilita reutilizar tipografía y formas en un editor gráfico.
- Preparación de assets para animación o rigging de personajes: las capas RGBA separadas sirven como entrada para animar elementos individuales, aunque el autor advierte que el rigging de personajes requiere evaluación end-to-end aparte.
- Limpieza de bordes en logotipos y marcas: el ajuste del decodificador reduce el halo y los artefactos en contornos antialiasados, útil al componer logotipos sobre fondos de color variable.
- Generación de capas para interfaces y mockups: permite separar fondos, formas translúcidas y texto en capas independientes con canal alfa fiable para prototipado de UI.
- Evaluación comparativa de decodificadores VAE: el repositorio incluye métricas reproducibles (MAE de alfa, alfa ponderado por bordes y RGB compuesto) que sirven como referencia para experimentos de ajuste de decodificadores RGBA.
- Flujos de diseño asistido por IA con control de plan de capas: usando `--prompt plan.txt` se puede imponer una estructura de capas o cajas delimitadoras concreta, útil para pipelines que necesitan salidas deterministas por capa.
- Despliegue en entornos Apple Silicon o con cuantización: los repos GGUF y MLX permiten ejecutar el decodificador en hardware alternativo al entorno CUDA de referencia.

## Benchmarks y rendimiento

Resultados publicados en `runs/decoder-pilot-01/metrics.json` sobre 32 capas RGBA sintéticas de 256 × 256, con las mismas imágenes y modos posteriores deterministas para ambos decodificadores. Error absoluto medio, menor es mejor:

| Decoder | Alpha | Edge-weighted alpha | Composite RGB |
|---|---:|---:|---:|
| Ming-Image-0.2-Design-Layer | 0.00420 | 0.0302 | 0.00399 |
| Layars-1 | 0.00231 | 0.0262 | 0.00261 |

Las tres métricas disminuyen (alfa un 45 %), por lo que el run se considera mejorado según la regla del propio proyecto. El autor aclara que estas cifras cubren únicamente la reconstrucción del decodificador sobre gráficos sintéticos, no la descomposición completa en capas. Los datos se recopilaron en la model card el 2026-12-08 y no se han vuelto a ejecutar.

## Requisitos de hardware

- El pipeline completo de Ming-Image requiere una GPU de 80 GiB según la model card del modelo base; Layars-1 hereda ese requisito al ejecutarse dentro de ese pipeline.
- El entrenamiento del decodificador se ejecutó en Modal con una GPU L4 y un timeout de 60 minutos por función.
- No se especifica VRAM de inferencia aislada para el decodificador ni si cabe en GPU de consumo; no disponible.
- Opciones de despliegue: entorno CUDA con las dependencias de inferencia de Ming-Image (repositorio github.com/inclusionAI/Ming-Image), y variantes GGUF y MLX publicadas en repos separados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Layars-1 | Ajuste del decodificador RGBA de Ming-Image-0.2-Design-Layer | no disponible | no aplica | MAE alfa 0.00231; alfa borde 0.0262; RGB compuesto 0.00261 | MIT | Hugging Face (original, GGUF, MLX) |
| Ming-Image-0.2-Design-Layer | Modelo base de descomposición en capas | no disponible | no aplica | MAE alfa 0.00420; alfa borde 0.0302; RGB compuesto 0.00399 | no disponible | Hugging Face (inclusionAI) |
| Otros decodificadores VAE RGBA | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

La única comparación con datos disponibles es frente al propio modelo base, donde Layars-1 mejora las tres métricas de reconstrucción del decodificador. No se han identificado en la información proporcionada otros modelos comparables de ajuste de decodificadores RGBA.

## Limitaciones y advertencias

- Las métricas publicadas solo cubren reconstrucción del decodificador sobre gráficos sintéticos de 256 × 256; no evalúan la descomposición completa en capas ni la selección semántica de capas.
- El rigging de personajes y la selección semántica de capas requieren evaluación end-to-end separada, según el propio autor.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en imágenes reales fuera del conjunto sintético.
- El repositorio principal ocupa 0,0 GB y solo contiene los pesos del decodificador; no es un modelo autónomo y necesita el pipeline de Ming-Image para funcionar.
- La inferencia de referencia exige CUDA y una GPU de 80 GiB para el pipeline completo, lo que limita su uso en producción sin hardware de gama alta.
- No se declaran idiomas soportados ni cobertura multilingüe (es un modelo de imagen).
- La licencia MIT permite uso comercial, pero el modelo base tiene licencia no disponible en la información proporcionada, por lo que conviene verificar sus términos antes de desplegar.
- Los benchmarks se recopilaron el 2026-12-08 sin volver a ejecutarse; no hay verificación independiente.

## Enlaces

- Repositorio principal: https://huggingface.co/Lucasgitguy-co/Layars-1
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/layars-1
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Repositorio de inferencia Ming-Image: https://github.com/inclusionAI/Ming-Image
