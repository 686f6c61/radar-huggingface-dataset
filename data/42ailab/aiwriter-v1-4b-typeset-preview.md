# 42ailab/AIWriter-V1-4B-Typeset-Preview

## Resumen

AIWriter-V1-4B-Typeset-Preview es un modelo de lenguaje especializado en convertir intenciones de maquetación en código Typst compilable, desarrollado por 42ailab. Se trata de un fine-tuning del modelo base Qwen3-4B (Apache-2.0) orientado específicamente a la composición tipográfica de libros y artículos académicos en chino, cubriendo elementos como sangría de primera línea, marcas de título, puntos de énfasis, mezcla CJK/latino, ecuaciones numeradas, booktabs, referencias a figuras y bibliografías.

La propuesta diferencial del modelo es que optimiza la tasa de renderizado (si el código Typst generado compila correctamente) como métrica principal, en lugar de limitarse a la puntuación de maquetación. Según la model card, el modelo base sin entrenar compila un 0% de sus salidas, mientras que este fine-tuning alcanza un 94% de render rate. Con 4.022 millones de parámetros y una ventana de contexto de 16.384 tokens, está diseñado para ejecutarse localmente en un portátil convencional, sin conexión y sin enviar el manuscrito a servidores externos.

Es relevante ahora porque los modelos generalistas han visto poco TeX en su entrenamiento y aún menos Typst, un lenguaje de maquetación más reciente, y los modelos públicos especializados en maquetación compleja siguen siendo escasos. Esta es una versión preview: la versión estable se publicará en `42ailab/AIWriter-V1-4B-Typeset` tras el evento de lanzamiento de AIWriter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | GGUF Q8_0 (4,28 GB) |
| Idiomas soportados | chino (zh) |
| Licencia | AIWriter Model License 1.0 (gratuita para uso académico y personal; uso comercial requiere licencia) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer Qwen3-4B de Qwen Team (licencia Apache-2.0). No se dispone de detalles sobre la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO. La model card indica que el entrenamiento combina el éxito de compilación como señal de entrenamiento junto con aprendizaje por refuerzo (reinforcement learning), y que el informe técnico completo, la receta de entrenamiento y las ablaciones se publicarán en un futuro technical report.

La innovación técnica destacable es el enfoque en la tasa de renderizado como métrica primaria: el modelo se optimiza para producir código Typst que compile, no solo que sea estructuralmente elegante. La model card señala explícitamente que "la salida de maquetación que no compila no vale nada, por elegante que sea su estructura". La salida recomendada es de 900 tokens en formato Typst source.

## Capacidades

- Generación de código Typst compilable para maquetación de libros y artículos académicos.
- Maquetación de libros en chino: sangría de primera línea, marcas de título, puntos de énfasis y mezcla de caracteres CJK y latinos.
- Maquetación académica: ecuaciones numeradas, tablas booktabs, referencias a figuras y bibliografías.
- Generación de código (tag `code-generation` en el repositorio).
- Escritura y generación de texto (tags `writing` y `text-generation`).
- Ejecución completamente local y offline: el manuscrito no sale de la máquina del usuario.
- Integración con el motor de inferencia 42model y la aplicación de escritorio AIWriter, que compila el resultado antes de mostrarlo al usuario.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio.

## Casos de uso

- Maquetación de libros en chino: el modelo genera código Typst con sangría de primera línea, marcas de título y puntos de énfasis, adecuado para editoriales y autores que necesitan producir libros con convenciones tipográficas chinas sin dominar Typst.
- Composición de artículos académicos: genera ecuaciones numeradas, tablas booktabs, referencias a figuras y bibliografías en Typst, lo que permite a investigadores producir documentos académicos listos para compilar desde una descripción de intención.
- Edición local de manuscritos confidenciales: al ejecutarse completamente offline en un portátil, el modelo es adecuado para manuscritos que no pueden enviarse a servicios en la nube por motivos de confidencialidad o propiedad intelectual.
- Automatización de pipelines editoriales: la salida en Typst compilable (94% de render rate) permite integrar el modelo en flujos de producción donde el código generado debe compilar sin intervención manual, reduciendo el trabajo de corrección posterior.
- Asistencia a autores que migran de LaTeX a Typst: el modelo traduce intenciones de maquetación a Typst, un lenguaje más reciente con menos ejemplos públicos disponibles, facilitando la transición a autores familiarizados con flujos LaTeX.
- Prototipado rápido de plantillas de maquetación: con una ventana de contexto de 16.384 tokens y salidas recomendadas de 900 tokens, el modelo permite iterar rápidamente sobre fragmentos de maquetación (capítulos, secciones, tablas) antes de ensamblar el documento completo.
- Generación de código Typst en entornos de escritorio: integrado en la aplicación AIWriter, que descubre automáticamente el motor local y compila el resultado antes de mostrarlo, adecuado para usuarios no técnicos que necesitan maquetar documentos sin configurar endpoints ni claves de API.

## Benchmarks y rendimiento

Resultados en el benchmark público StructEval-Typst, ordenados por puntuación global. La model card advierte que esta lista recoge los modelos que ejecutaron, no un leaderboard completo, y que los modelos externos no se llamaron todos bajo un mismo protocolo.

| Modelo | Tamaño | Overall | render (tasa de compilación) |
|---|---:|---:|---:|
| Kimi-k2.7-code | 1T | 78,99 | 92% |
| **Este modelo** | **4B** | **76,12** | **94%** |
| DeepSeek-V4.1-Flash | 552B | 75,57 | 84% |
| GLM-5.2 | ~753B | 64,55 | 72% |
| qwen3.8-flash | 125B | 60,88 | 68% |
| Qwen3.5-397B | 397B | 57,37 | 62% |
| Modelo base (sin entrenar) | 4B | 9,94 | 0% |

Nota de alcance de la model card: la puntuación de maquetación utiliza un modelo multimodal abierto como aproximación (el protocolo oficial emplea jueces de clase GPT-4o); las puntuaciones de render y keywords siguen exactamente la lógica oficial. Kimi-k2.7-code, GLM-5.2, Qwen3.5-397B y el modelo base sin entrenar provienen de una ejecución de 2026-07 bajo el mismo juez; DeepSeek-V4.1-Flash y qwen3.8-flash se midieron en 2026-09, por lo que los dos lotes de modelos externos no se llamaron bajo protocolos idénticos. Se reserva un conjunto de test held-out para la evaluación cerrada de la versión estable.

## Requisitos de hardware

- VRAM estimada para inferencia: el único archivo publicado es GGUF Q8_0 de 4,28 GB, por lo que se necesita aproximadamente esa cantidad de memoria más el overhead del runtime; no se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: la model card indica que el modelo de 4B parámetros "se ejecuta en un portátil convencional" y funciona offline; no se especifican modelos concretos de GPU.
- Opciones de despliegue: el modelo está empaquetado para 42model, el motor de inferencia local de 42ailab, que es la vía recomendada. La aplicación de escritorio AIWriter descubre automáticamente el motor local sin configurar endpoints ni claves. Al ser un GGUF, es compatible con runtimes de inferencia GGUF en general, aunque la model card no detalla otras opciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (StructEval-Typst) | render | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| **AIWriter-V1-4B-Typeset-Preview** | 4B | 16.384 | 76,12 | 94% | AIWriter Model License 1.0 (comercial requiere licencia) | Hugging Face, ModelScope, 42model |
| Kimi-k2.7-code | 1T | no disponible | 78,99 | 92% | no disponible | no disponible |
| DeepSeek-V4.1-Flash | 552B | no disponible | 75,57 | 84% | no disponible | no disponible |
| Qwen3.5-397B | 397B | no disponible | 57,37 | 62% | no disponible | no disponible |

El modelo se posiciona 2,87 puntos por debajo de Kimi-k2.7-code (1T) y supera a DeepSeek-V4.1-Flash (552B) y GLM-5.2 (~753B), con 18,75 puntos de ventaja sobre Qwen3.5-397B, con solo 4B de parámetros. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto de 16.384 tokens con salida recomendada de 900 tokens: un libro completo debe segmentarse desde la aplicación.
- Compilar no es lo mismo que ser fiel: el código Typst que compila puede haber eliminado o alterado texto, por lo que la aplicación debe verificar la fidelidad del contenido.
- La model card está marcada como preview release: V1 no está finalizada y la versión estable se publicará tras el evento de lanzamiento de AIWriter. El repositorio se conservará, no se eliminará, y se marcará como superado.
- El modelo solo soporta chino (zh) según los metadatos del repositorio, lo que limita su uso en otros idiomas.
- La licencia AIWriter Model License 1.0 es gratuita para uso académico y personal, pero el uso comercial requiere una licencia específica.
- Los resultados de benchmarks tienen limitaciones de alcance: la puntuación de maquetación usa un modelo multimodal abierto como aproximación en lugar de jueces de clase GPT-4o, y los dos lotes de modelos externos no se llamaron bajo protocolos idénticos.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni otras limitaciones de producción más allá de las indicadas.
- El modelo está empaquetado principalmente para el motor 42model y la aplicación AIWriter; el despliegue en otros runtimes no está documentado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/42ailab/AIWriter-V1-4B-Typeset-Preview
- Modelo en ModelScope: https://modelscope.cn/models/42ailab/AIWriter-V1-4B-Typeset-Preview
- Sitio web de 42ailab: https://42ailab.com
- Plataforma 42model: https://42model.com
- Aplicación AIWriter: https://aiwriter.cn
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Typst: https://typst.app
- Licencia (AIWriter Model License 1.0): https://huggingface.co/42ailab/AIWriter-V1-4B-Typeset-Preview/blob/main/LICENSE
- README en chino: https://huggingface.co/42ailab/AIWriter-V1-4B-Typeset-Preview/blob/main/README_zh.md
