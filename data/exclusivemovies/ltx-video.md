# ExclusiveMovies/LTX-Video

## Resumen

LTX-Video es un modelo de generación de vídeo basado en Diffusion Transformer (DiT) desarrollado por Lightricks, redistribuido en este repositorio bajo el identificador `ExclusiveMovies/LTX-Video`. Es el primer modelo DiT de generación de vídeo diseñado para producir clips en tiempo real: genera vídeo a 30 FPS y 1216×704 píxeles a una velocidad superior a la de reproducción, lo que permite iterar sobre resultados sin esperas prolongadas. El pipeline principal es image-to-video, es decir, anima una imagen fija de partida.

El modelo se distribuye en varias variantes con distintos equilibrios de calidad y consumo de recursos: la familia 13b (en versiones dev, distilled, mix y fp8) y la familia 2b. Entrenado sobre un conjunto de datos a gran escala de vídeos diversos, está pensado para generar contenido de alta resolución y variedad realista, y se integra con el ecosistema `diffusers` (clase `LTXPipeline`) y con ComfyUI mediante el repositorio `ComfyUI-LTXVideo`.

Su relevancia actual radica en la combinación de velocidad de inferencia (factor clave para flujos de trabajo de creación de vídeo) y disponibilidad de pesos abiertos. La licencia es un punto crítico: las versiones 0.9.6 y posteriores se rigen por la LTXV Open Weights License 0.X, mientras que las versiones v0.9, v0.9.1 y v0.9.5 incluidas en el mismo repositorio conservan la licencia RAIL-M, por lo que cada variante tiene términos distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de vídeo |
| Parametros totales | No confirmado en la información disponible; las variantes se denominan 13b y 2b según nombre de modelo, sin recuento verificado ni tamaño de pesos desglosado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Variante fp8 publicada (`ltxv-13b-0.9.8-fp8`); otras cuantizaciones no documentadas en la model card |
| Idiomas soportados | Inglés (`en`) para el texto de prompts |
| Licencia | LTXV Open Weights License 0.X (Lightricks) en pesos 0.9.6+; RAIL-M en v0.9, v0.9.1 y v0.9.5 |
| Formato de pesos | safetensors (repo con formato `diffusers`) |

## Arquitectura y entrenamiento

LTX-Video emplea una arquitectura de tipo Diffusion Transformer (DiT) aplicada a la generación de vídeo. El modelo genera clips a 30 FPS con resolución 1216×704 a una velocidad superior a la de visualización, lo que constituye su principal innovación técnica: demostrar que un DiT de vídeo puede operar en tiempo real. Está entrenado sobre un dataset a gran escala de vídeos diversos y produce contenido de alta resolución.

El repositorio incluye varias variantes y flujos de trabajo documentados: `ltxv-13b-0.9.8-dev` (máxima calidad, mayor VRAM), `ltxv-13b-0.9.8-mix` (combinación de variantes dev y distilled en un flujo de renderizado multiescala para equilibrio velocidad-calidad), `ltxv-13b-0.9.8-distilled` (más rápida y con menos VRAM, ligera pérdida de calidad), `ltxv-2b-0.9.8-distilled` (modelo pequeño para VRAM reducida) y `ltxv-13b-0.9.8-fp8` (versión cuantizada en fp8). No se han detallado en la información disponible el número exacto de tokens o frames de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video), el pipeline principal del modelo.
- Generación de vídeo a 30 FPS y 1216×704 píxeles en tiempo real (más rápido que la reproducción).
- Producción de contenido de alta resolución y temática variada gracias al entrenamiento sobre vídeos diversos.
- Flujo de trabajo multiescala mediante la variante mix (dev + distilled) para combinar velocidad y calidad.
- Variantes destiladas para iteración rápida y menor consumo de memoria.
- Integración nativa con `diffusers` (`LTXPipeline`) y con ComfyUI (`ComfyUI-LTXVideo`).
- Soporte de cuantización fp8 para despliegue con menor huella de memoria.
- Idiomas soportados: inglés para los prompts.
- No se documentan en la información disponible capacidades de tool calling, agentes o razonamiento multi-paso, dado que es un modelo generativo de vídeo.

## Casos de uso

- Animación de fotografías y stills: el pipeline image-to-video permite tomar una imagen fija y generar un clip animado a 30 FPS y 1216×704, útil para previsualizaciones rápidas y prototipos de contenido audiovisual.
- Iteración rápida en preproducción audiovisual: gracias a que la generación es más rápida que la reproducción, el equipo creativo puede probar múltiples variantes de una escena y descartar opciones en minutos.
- Generación de contenido para redes sociales: la variante distilled reduce el tiempo de generación y el consumo de VRAM, permitiendo producir clips de formato corto en hardware más modesto.
- Flujos de trabajo en ComfyUI: los workflows `ltxv-13b-i2v-base.json` y `13b-distilled/ltxv-13b-dist-i2v-base.json` permiten integrar el modelo en pipelines visuales para artistas y estudios que ya trabajan con nodos.
- Renderizado multiescala de equilibrio calidad-velocidad: la variante mix combina dev y distilled para obtener una calidad cercana a la máxima (dev) con la velocidad de la destilada, adecuada para producción con presupuesto de tiempo ajustado.
- Despliegue con memoria limitada: la variante `ltxv-2b-0.9.8-distilled` y la versión fp8 permiten ejecutar el modelo en entornos con VRAM reducida, como servidores de gama media o configuraciones de consumo.
- Investigación en modelos DiT de vídeo: el código y los configs (YAML) publicados permiten reproducir y extendir el entrenamiento o la inferencia para investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La información proporcionada menciona el rendimiento en términos de velocidad de generación (30 FPS a 1216×704, más rápido que la reproducción en tiempo real), pero no incluye métricas cuantitativas como FVD, MMLU, HumanEval ni comparaciones numéricas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Las variantes 13b requieren más VRAM, especialmente `ltxv-13b-0.9.8-dev`; la versión `ltxv-13b-0.9.8-fp8` está cuantizada en fp8 para reducir la huella de memoria; `ltxv-2b-0.9.8-distilled` está indicada para uso ligero de VRAM. No se ofrecen cifras exactas de VRAM en la documentación disponible.
- GPU recomendadas: no disponible explícitamente en la información proporcionada; por la naturaleza de los modelos DiT de vídeo, se espera que las variantes 13b requieran GPU de gama alta o数据中心 y las 2b puedan operar en GPU de consumo, pero este dato no está confirmado en la model card.
- Cabe en GPU de consumo: la variante `ltxv-2b-0.9.8-distilled` está orientada a "light VRAM usage", pero sin confirmación explícita de modelos de GPU concretos.
- Opciones de despliegue: `diffusers` (clase `LTXPipeline`), ComfyUI (repositorio `ComfyUI-LTXVideo` con workflows publicados), y el repositorio oficial de código `Lightricks/LTX-Video` (con `inference.py` y configs YAML). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo genera 30 FPS a 1216×704 más rápido que en tiempo real en las condiciones de ejecución del autor; no se especifican números de latencia o throughput por GPU.

## Comparativa con modelos similares

No se proporcionan datos comparativos suficientes en la información disponible para elaborar una tabla rigurosa frente a otros modelos de generación de vídeo. La model card no incluye tablas de comparación con alternativas (por ejemplo, otros DiT de vídeo o modelos image-to-video). Por tanto, la comparativa se indica como no disponible, a excepción de la comparativa interna entre las propias variantes del modelo.

| Variante | Calidad | Velocidad | VRAM | Uso recomendado |
|---|---|---|---|---|
| ltxv-13b-0.9.8-dev | Máxima | Menor | Alta | Resultados finales de alta calidad |
| ltxv-13b-0.9.8-mix | Balanceada (dev+distilled) | Media | Alta | Producción con equilibrio velocidad-calidad |
| ltxv-13b-0.9.8-distilled | Ligeramente inferior a 13b | Mayor | Media | Iteraciones rápidas |
| ltxv-2b-0.9.8-distilled | Ligeramente inferior a 13b distilled | Mayor | Baja | Uso ligero de VRAM |
| ltxv-13b-0.9.8-fp8 | Cercana a 13b (cuantizada) | Similar | Reducida (fp8) | Despliegue con memoria limitada |

## Limitaciones y advertencias

- Licencia fragmentada: las versiones 0.9.6+ se rigen por la LTXV Open Weights License 0.X, pero v0.9, v0.9.1 y v0.9.5 incluidas en el mismo repositorio conservan la licencia RAIL-M. Es obligatorio revisar qué versión se descarga y su licencia correspondiente antes de usar comercialmente.
- Licencia "other": no es una licencia open source estándar; las condiciones concretas de uso comercial, redistribución y atribución deben verificarse en el fichero `LTX-Video-Open-Weights-License-0.X.txt`.
- Idiomas: el modelo solo está etiquetado para inglés (`en`); el rendimiento con prompts en castellano no está garantizado.
- Alucinación y calidad: al ser un modelo generativo de vídeo, puede producir artefactos, incoherencias temporales y contenido no fiel a la imagen de entrada; no se han publicado métricas objetivas de fidelidad en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; en modelos de vídeo entrenados con datos masivos suelen existir sesgos de representación, pero no hay evidencia específica en la información proporcionada.
- Repositorio espejo: el autor del repositorio es `ExclusiveMovies`, no Lightricks; consultar `MIRROR-NOTICE.md` para términos y revisión de origen antes de confiar en los pesos.
- Alcance de parámetros: el recuento de parámetros sin verificar no debe usarse para inferir tamaño de pesos ni VRAM; el tamaño del repo (208.8 GB) incluye múltiples variantes y formatos, no un único checkpoint.
- Licencia propia del redistribuidor: la model card indica que la licencia de `ExclusiveMovies` no aplica a estos pesos; la responsabilidad de cumplir la licencia original es del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/LTX-Video
- Licencia LTXV Open Weights License 0.X: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/LTX-Video-Open-Weights-License-0.X.txt
- Aviso de espejo (MIRROR-NOTICE.md): https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/MIRROR-NOTICE.md
- Código oficial Lightricks/LTX-Video: https://github.com/Lightricks/LTX-Video
- Repositorio ComfyUI-LTXVideo: https://github.com/Lightricks/ComfyUI-LTXVideo
- Config `ltxv-13b-0.9.8-dev.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Config `ltxv-13b-0.9.8-dev-fp8.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev-fp8.yaml
- Workflow ComfyUI base 13b: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Workflow ComfyUI mix multiescala: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Workflow ComfyUI distilled 13b: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Workflow ComfyUI fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base-fp8.json
- Demo / workspace LTX Studio: https://app.ltx.studio/motion-workspace?videoModel=ltxv-13b
