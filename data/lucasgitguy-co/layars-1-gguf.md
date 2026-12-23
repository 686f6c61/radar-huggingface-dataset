# Lucasgitguy-co/Layars-1-GGUF

## Resumen

Layars-1-GGUF es la conversión a formato GGUF del adaptador Layars-1, un pequeño adaptador entrenado que se inyecta en el decodificador de imagen (VAE) del modelo Ming-Image-0.2-Design-Layer para realizar descomposición de imágenes en capas RGBA. Lo publica el usuario Lucasgitguy-co y se distribuye bajo licencia MIT, con el pipeline declarado como image-to-image.

No se trata de un modelo de lenguaje ni de un modelo de difusión completo: es un adaptador de dos tensores que debe cargarse mediante el script `adapter_runtime.py` junto al modelo base fijado en `adapter.json`. La model card advierte explícitamente de que llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente, por lo que el formato GGUF aquí actúa como contenedor de pesos y no como formato de inferencia estándar.

Su relevancia es limitada pero específica: permite reproducir la funcionalidad de Layars-1 en entornos que consuman GGUF, siempre que se disponga del pipeline completo de Ming-Image-0.2-Design-Layer, cuyo modelo base requiere, según su propia model card, una GPU de 80 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador para el decodificador VAE de Ming-Image-0.2-Design-Layer (no es un transformer de lenguaje) |
| Parámetros totales | No disponible (la model card indica 2 tensores en 1 archivo; el recuento de parámetros no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | GGUF (contenedor de adaptador); no se detallan niveles de cuantización |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador); el modelo original está en Layars-1 y existe versión MLX en Layars-1-MLX |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador de dos tensores que se instala sobre el VAE de Ming-Image-0.2-Design-Layer en la revisión fijada en `adapter.json`. La carga se realiza con la función `install_ming_decoder(vae, "adapter.gguf")` del módulo `adapter_runtime.py`. La model card aclara que la prueba se realizó sobre una convolución de la misma forma, no en el pipeline completo.

No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un adaptador de imagen, esos conceptos no aplican de forma directa. La model card remite a `training/` del repositorio de código para la explicación del entrenamiento y el fine-tuning, y a `calibration/README.md` para la calibración aplicable. La verificación publicada el 2026-12-08 confirma que los 2 tensores del archivo GGUF son idénticos valor a valor al checkpoint original de Layars-1 en el commit `fafaeb8`, con un tensor almacenado en orden de ejes GGUF pero con los mismos valores.

## Capacidades

- Descomposición de una imagen en capas RGBA mediante el adaptador instalado en el VAE de Ming-Image-0.2-Design-Layer.
- Integración como adaptador ligero sobre un modelo base fijado por revisión (`adapter.json`).
- Distribución en GGUF (este repositorio) y en MLX (repositorio Layars-1-MLX).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documenta soporte de visión más allá de la propia tarea image-to-image del pipeline base.

## Casos de uso

- Separación de capas en flujos de diseño gráfico: el adaptador permite obtener capas RGBA a partir de una imagen plana, lo que facilita la edición posterior en herramientas de diseño.
- Preparación de activos para animación o composición: al disponer de capas independientes, se pueden animar o recolocar elementos sin regenerar la imagen completa.
- Prototipado de pipelines de edición por capas: investigadores pueden evaluar el adaptador sobre el VAE de Ming-Image-0.2-Design-Layer antes de integrarlo en un flujo de producción.
- Reproducibilidad de resultados: al estar los pesos verificados como idénticos al checkpoint original, sirve para reproducir las evaluaciones publicadas en la model card de Layars-1 en entornos que consuman GGUF.
- Investigación sobre adaptadores de VAE: el repositorio incluye scripts de calibración y entrenamiento (`lvw-calibrate`, `training/`) que permiten estudiar cómo se comporta un adaptador de dos tensores sobre un decodificador de imagen.
- Despliegue en entornos MLX: la variante Layars-1-MLX cubre el caso de ejecución en hardware Apple Silicon, complementaria a esta versión GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, al ser los pesos idénticos al checkpoint original, los resultados de la model card de Layars-1 aplican sin cambios a esta copia GGUF, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador es de dos tensores, pero requiere el pipeline completo de Ming-Image-0.2-Design-Layer, cuya model card indica que necesita una GPU de 80 GiB.
- GPU recomendadas: no disponible; el modelo base apunta a GPUs de 80 GiB (por ejemplo, A100 80 GB o H100).
- Cabe en GPU de consumo: no disponible; el requisito del pipeline base (80 GiB) lo descarta en GPUs de consumo convencionales.
- Opciones de despliegue: `adapter_runtime.py` con `install_ming_decoder`; llama.cpp y mlx-lm no pueden ejecutar esta arquitectura directamente según la model card. Existe variante MLX para hardware Apple.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Layars-1-GGUF | Adaptador VAE en GGUF | 2 tensores (recuento no verificado) | No aplica | MIT | Hugging Face |
| Layars-1 | Adaptador VAE original | No disponible | No aplica | MIT | Hugging Face |
| Layars-1-MLX | Adaptador VAE en MLX | No disponible | No aplica | MIT | Hugging Face |
| Ming-Image-0.2-Design-Layer | Pipeline base de imagen | No disponible | No aplica | No disponible | Hugging Face |

No se han identificado en la información disponible otros adaptadores comparables de descomposición en capas RGBA sobre VAE.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el pipeline Ming-Image-0.2-Design-Layer y el script `adapter_runtime.py`; no funciona en llama.cpp ni en mlx-lm.
- El pipeline base necesita una GPU de 80 GiB según su model card, lo que restringe su uso a entornos de investigación con hardware de gama alta.
- La prueba del adaptador se realizó sobre una convolución de la misma forma, no en el pipeline completo, por lo que el comportamiento extremo a extremo no está verificado en esta ficha.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al ser un modelo de imagen, estos conceptos no aplican directamente.
- La licencia MIT permite uso comercial, pero el modelo base tiene su propia licencia no especificada en la información disponible.
- El repositorio tiene 93 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Layars-1-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Layars-1
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Layars-1-MLX
- Modelo base del pipeline: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Código y scripts de entrenamiento: https://github.com/Gitguy268/layars-1
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
