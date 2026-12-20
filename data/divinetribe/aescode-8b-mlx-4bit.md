# divinetribe/AesCode-8B-MLX-4bit

## Resumen

AesCode-8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal AesCode-8B de Microsoft, orientado a la generacion de artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. El modelo parte de Qwen3-VL-8B-Instruct y ha sido entrenado con SFT de arranque en frio seguido de GDPO sobre siete canales de recompensa, separando requisitos semanticos de senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas.

Esta variante concreta, publicada por el usuario divinetribe, mantiene intacta la torre de vision para que el modelo pueda leer un diseno o una captura de pantalla y devolver el HTML/CSS correspondiente en Apple Silicon. Usa cuantizacion mixta de 5.256 bits por peso de media (capas sensibles a mayor precision), grupo de tamano 64, dos shards y un total de 5.8 GB en el repositorio. La arquitectura es Qwen3VLForConditionalGeneration, con torre de vision qwen3_vl alimentando un decodificador qwen3_vl_text, y 8.8B parametros en el checkpoint original.

Su relevancia actual radica en que ofrece una via de ejecucion local en equipos Apple con 8 GB de memoria unificada para una tarea especializada (generacion de codigo visual a partir de imagenes) que normalmente requiere modelos mucho mayores o servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision qwen3_vl + decodificador qwen3_vl_text) |
| Parametros totales | 8.8B (checkpoint original); recuento de parametros del repo MLX sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX con precision mixta (5.256 bits por peso de media, group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 5.8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: una torre de vision qwen3_vl que procesa imagenes y las proyecta al decodificador de texto qwen3_vl_text. El checkpoint fuente microsoft/AesCode-8B se entreno a partir de Qwen3-VL-8B-Instruct mediante SFT de arranque en frio seguido de GDPO (una variante de optimizacion por preferencias) sobre siete canales de recompensa. La innovacion clave del entrenamiento es la separacion entre requisitos semanticos y senales visuales mediante supervision estructurada en grafo y recompensas cross-modales desacopladas, lo que permite optimizar simultaneamente la correccion del contenido (texto, limites, graficos) y la calidad visual (contenido, layout, estilo) de los artefactos generados.

La cuantizacion 4-bit de este repositorio emplea precision mixta con group size 64, manteniendo las capas sensibles a mayor precision y conservando la torre de vision sin cuantizar en exceso. Segun la model card, el build 4-bit fue sometido a la misma prueba de lectura de pose que las versiones bf16 y 8-bit, y supero la comprobacion, lo que sugiere que la reduccion de precision no degrada gravemente la percepcion visual.

## Capacidades

- Generacion de codigo HTML/CSS a partir de imagenes: lee disenos, capturas de pantalla o mockups y produce artefactos visuales estructurados y editables.
- Generacion de artefactos visuales ricos en informacion: slides, posters, dashboards, informes y graficos.
- Vision multimodal: comprension de imagenes, descripcion de contenido visual y generacion de alt-text.
- Generacion de texto en modo solo texto (con `num_images=0` y sin argumento `image`).
- Razonamiento multi-paso sobre contenido visual (la model card muestra un ejemplo de control de calidad de pose con respuesta detallada).
- Capacidades conversacionales segun los tags del repositorio.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: un desarrollador frontend sube una captura de una UI existente y el modelo devuelve un unico archivo HTML con el marcado y los estilos equivalentes, acelerando el prototipado o la migracion de disenos.
- Generacion de dashboards y paneles de datos: a partir de una imagen de referencia o de una descripcion visual, el modelo produce el HTML/CSS del panel, util para equipos de business intelligence que necesitan maquetas rapidas y verificables.
- Creacion de posters y material grafico editable: el modelo convierte una referencia visual en HTML/CSS que puede editarse en un editor de codigo, lo que facilita iterar sobre tipografia, colores y layout sin depender de herramientas de diseno propietarias.
- Generacion de slides e informes estructurados: el modelo puede producir presentaciones o informes en HTML a partir de una imagen de esquema o de un boceto, con contenido semantico verificable (el entrenamiento con recompensas separadas favorece la correccion del contenido).
- Alt-text y accesibilidad automatica: dado un diseno o una imagen, el modelo genera descripciones textuales y marcado accesible, util en pipelines de publicacion web que requieren atributos alt y estructura semantica.
- Control de calidad visual en juegos o aplicaciones de movimiento: la model card documenta un caso real de verificacion de pose sobre un frame de un juego de movimiento, donde el modelo evalua si la figura dibujada es una pose humana correcta, sin extremidades extra ni articulaciones invertidas.
- Ejecucion local en Apple Silicon: al estar en formato MLX 4-bit con 5.8 GB, puede integrarse en flujos de trabajo locales en Mac con 8 GB de memoria unificada, sin enviar imagenes a servicios externos, lo que resulta adecuado para datos sensibles o entornos sin conectividad.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del paper de AesCode (arXiv:2610.18860), no de esta cuantizacion concreta. La evaluacion usa 300 prompts de infografias puntuados en una pista programatica `Rule` (Text, Bound, Chart) y una lista de comprobacion `Visual` (Content, Layout, Style), con `Overall` como media de ambas, promediado sobre tres generaciones sin seleccion.

| Metrica | AesCode-8B (paper) | Referencia |
|---|---|---|
| Overall | 82.94 | GPT-5.5 reference-conditioned: 81.28; Claude Opus 4.8: 80.39 |
| Rule | 90.07 | No disponible |
| Visual | Mejora de +31.1 puntos sobre Qwen3-VL-8B backbone | No disponible |

La model card advierte que la cuantizacion 4-bit intercambia precision por tamano, por lo que los valores exactos de esta variante pueden diferir de los del checkpoint original. No se han publicado resultados de benchmarks especificos para esta cuantizacion 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5.8 GB de pesos en 4-bit, mas overhead de contexto y activaciones; la model card indica que esta pensado para equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada; el formato MLX esta disenado para el framework MLX de Apple.
- Cabe en GPU consumer: si, en Mac con 8 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA en este formato; para esas plataformas habria que usar el checkpoint original en otro formato.
- Opciones de despliegue: mlx-vlm (libreria principal), con soporte de inferencia local en macOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-4bit (este) | 8.8B (4-bit, 5.8 GB) | No disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, MLX |
| AesCode-8B-MLX-8bit | 8.8B (8-bit) | No disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, MLX |
| AesCode-8B-MLX-bf16 | 8.8B (bf16) | No disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-8B | 8.8B | No disponible | Vision + generacion de HTML/CSS | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | No disponible | Vision-lenguaje general | No disponible en la informacion | Hugging Face |

Las tres variantes MLX de divinetribe comparten arquitectura y difieren solo en precision y tamano: la 4-bit es la mas pequena (5.8 GB, para 8 GB de memoria), la 8-bit es intermedia y la bf16 es la de maxima calidad. Frente a Qwen3-VL-8B-Instruct, AesCode-8B esta especializado en generacion de codigo visual y mejora el rendimiento Visual en 31.1 puntos segun el paper.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-VL-8B-Instruct, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: como todo modelo generativo, puede producir HTML/CSS que no corresponda fielmente a la imagen de entrada; la evaluacion del paper mide esta fidelidad, pero no la elimina.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas soportados no estan documentados. La model card no especifica cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las licencias de los modelos base (Qwen3-VL-8B-Instruct) antes de desplegar en produccion.
- Caveat de cuantizacion: la version 4-bit intercambia precision por tamano; los benchmarks del paper corresponden al checkpoint original, no a esta cuantizacion. La model card indica que las puntuaciones exactas pueden variar.
- Caveat de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a GPUs NVIDIA ni a entornos Linux con CUDA sin reconversion.
- Caveat de vision: la model card senala que el modelo coloco los brazos en posicion baja en lugar de alta en la prueba de pose, un rasgo del modelo y no de la cuantizacion; es un ejemplo de que la percepcion visual puede tener errores sistematicos.
- Recuento de parametros del repo sin verificar: el tamano de pesos y la VRAM no deben inferirse del recuento de parametros del repositorio MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/microsoft/AesCode-8B
- Variante bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Modelo Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Pagina del proyecto: https://microsoft.github.io/AesCode/
- Codigo de Microsoft: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
