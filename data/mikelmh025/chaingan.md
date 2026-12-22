# mikelmh025/ChainGAN

## Resumen

ChainGAN es una reconstruccion compacta en PyTorch del modelo propuesto en el articulo "Low-light Image Enhancement Using Chain-consistent Adversarial Networks" (ICPR 2022) de Liu, Luo, Zhang, Liu y Davis. La publica el usuario mikelmh025 en Hugging Face como un paquete de inferencia con cuatro checkpoints entrenados para la tarea de mejora de imagenes en condiciones de baja luminosidad (image-to-image). No es un modelo de lenguaje: es una red generativa adversaria de muy pequeno tamano (302.470 parametros en la configuracion de dos etapas) orientada a la restauracion fotografica.

El modelo aplica una cadena de dos etapas de exposicion: primero estima una exposicion intermedia y despues una mas brillante, con una segunda etapa opcional de fine-tuning que penaliza desviaciones respecto al modelo base sobre imagenes oscuras reales. Su relevancia actual es limitada pero practica: ofrece una implementacion ligera, con pesos en safetensors sin necesidad de pickle, ejecutable en CPU, MPS o CUDA, y con scripts de inferencia y evaluacion reproducibles. Los pesos originales de 2022 no estan disponibles; estos checkpoints son una reconstruccion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con generador en cadena de dos etapas (Chain-consistent Adversarial Network), reconstruccion en PyTorch |
| Parametros totales | 302.470 (modelo de dos etapas); 151.235 (modelo de una etapa) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de texto) |
| Licencia | MIT (codigo y checkpoints reconstruidos; el manuscrito del autor queda excluido) |
| Formato de pesos | safetensors (sin loader de pickle) |

## Arquitectura y entrenamiento

La arquitectura es una GAN de reconstruccion de imagen con un generador en cadena de dos etapas que estima secuencialmente una exposicion intermedia y una mas brillante. El modelo de una etapa usa la mitad de parametros (151.235) y sirve como control de arquitectura no emparejada. Los ficheros safetensors incluyen en sus metadatos el numero de etapas y la configuracion de skip connections.

El preentrenamiento utiliza imagenes muestreadas de forma independiente de los dos dominios de LOL-v1 our485 (pares oscuro/claro no emparejados). El fine-tuning anade degradaciones sinteticas de exposicion y ruido a recortes brillantes y penaliza las desviaciones respecto al modelo base sobre imagenes oscuras reales, manteniendo fija la arquitectura. Para la seleccion de checkpoints se uso LOL-v1 eval15 y un subconjunto separado de LOL-v2 con 32 pares reales y 32 sinteticos; el conjunto de comparacion de etapas usa 26 pares por fuente. Estas particiones son pequenas, filtradas por similitud alta entre imagenes y no coinciden con los splits oficiales de test. Los experimentos emplean ajustes de una configuracion archivada de abril de 2020 y supuestos documentados en el repositorio de investigacion.

## Capacidades

- Mejora de imagenes con baja luminosidad mediante mapeo image-to-image a resolucion nativa.
- Cadena de dos etapas de exposicion (intermedia y brillante) en el checkpoint por defecto.
- Modo de reduccion de ruido opcional (`--denoise`) basado en estadisticas locales de luma y croma con los mismos pesos.
- Procesamiento por lotes de directorios de fotografias.
- Seleccion automatica de dispositivo (CUDA, Apple MPS o CPU).
- Redimensionado opcional a 512 x 512 con `--size 512`.
- Salida en PNG RGB de 8 bits.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Restauracion de fotografias nocturnas o con poca luz en flujos de edicion: el modelo acepta una imagen RGB, la mapea a [-1, 1] y devuelve una version mejorada a resolucion nativa, adecuada para preprocesar lotes antes de una revision manual.
- Preprocesado para pipelines de vision por computador: mejorar la exposicion de imagenes oscuras antes de alimentar un detector o clasificador puede aumentar la senal visual, aunque el autor advierte que la fidelidad puede cambiar.
- Prototipado academico de metodos GAN de bajo coste: con 302.470 parametros y latencias de decenas de milisegundos en una RTX 6000 Ada, sirve como linea base reproducible en investigacion sobre mejora de baja luz.
- Evaluacion comparativa de arquitecturas de una y dos etapas: los cuatro checkpoints (dos etapas y una etapa, base y refinado) permiten ablaciones controladas con el mismo codigo.
- Procesamiento por lotes en equipos sin GPU: al seleccionar CPU o MPS automaticamente, puede ejecutarse en portatiles para conjuntos pequenos de fotografias.
- Reduccion de ruido en imagenes oscuras reales: el modo `--denoise` mejoro SSIM de 0,3963 a 0,5539 y redujo LPIPS de 0,6841 a 0,5037 en 26 pares reales de holdout, a costa de suavizar textura.
- Demostraciones interactivas o web: su tamano minimo y la ausencia de dependencias de pickle facilitan integrarlo en demos ligeras.

## Benchmarks y rendimiento

Resultados de la comparacion de etapas (PSNR en dB y SSIM, RGB8 a resolucion nativa, promedio por imagen):

| Modelo fine-tuned | PSNR real | SSIM real | PSNR sintetico | SSIM sintetico | Latencia 720p |
|---|---:|---:|---:|---:|---:|
| Una etapa | 16,55 | 0,3879 | 15,87 | 0,7135 | 19,69 ms |
| Dos etapas | 16,30 | 0,3963 | 16,02 | 0,7038 | 39,49 ms |

Las latencias son medianas de 50 forwards sincronizados con batch uno tras 10 calentamientos en una RTX 6000 Ada. El modelo de dos etapas no mejoro de forma consistente la calidad frente al de una etapa en estos conjuntos pequenos; el de una etapa usa la mitad de parametros y fue mas rapido. El fine-tuning mejoro las puntuaciones emparejadas medias del modelo de dos etapas, pero empeoro la media de BRISQUE en cinco colecciones no emparejadas. En un espejo real de LOL-v2, 91 de 100 pares de test tienen al menos una coincidencia exacta con los datos de entrenamiento de LOL-v1, por lo que ese split no es adecuado para estimar generalizacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima; con 302.470 parametros el modelo cabe holgadamente en cualquier GPU consumer, en MPS o en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 4090, A100, H100 o cualquier GPU con CUDA, y tambien en Apple MPS y CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con soporte PyTorch.
- Opciones de despliegue: script `inference.py` incluido con PyTorch (Python 3.10+); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: 19,69 ms (una etapa) y 39,49 ms (dos etapas) por imagen a 720p en RTX 6000 Ada, solo llamadas al modelo; los tiempos con transferencias y conversion RGB estan en `results/latency.csv` para adaptador 600 x 400.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El autor menciona que metodos externos aparecen solo en las puntuaciones y que sus pesos quedan excluidos, pero no se detallan nombres ni cifras en la model card.

## Limitaciones y advertencias

- Disenado para investigacion y mejora fotografica; la exposicion, la textura y el color pueden cambiar respecto a la entrada.
- Riesgo de artefactos y de perdida de fidelidad: conviene comparar la salida con la entrada cuando la fidelidad importa.
- El runner espera fotos RGB renderizadas y no preserva valores RAW del sensor, EXIF ni transparencia.
- Las particiones de evaluacion son pequenas (26 pares por fuente), filtradas por similitud y distintas de los splits oficiales, por lo que las cifras no deben interpretarse como generalizacion robusta.
- El espejo real de LOL-v2 presenta solapamiento con los datos de entrenamiento (91 de 100 pares con coincidencia exacta), lo que invalida esa evaluacion para medir generalizacion.
- El fine-tuning empeoro BRISQUE medio en cinco colecciones no emparejadas.
- El modo `--denoise` puede suavizar textura; en pares sinteticos LPIPS subio ligeramente de 0,3587 a 0,3590.
- La licencia MIT cubre el codigo y los cuatro checkpoints reconstruidos, pero excluye el manuscrito del autor y sus figuras; los datasets y modelos de terceros mantienen sus propios terminos.
- Los pesos y el script de entrenamiento originales de 2022 no estan disponibles; estos checkpoints son una reconstruccion independiente.
- Uso comercial: permitido por la licencia MIT, con las salvedades anteriores sobre fidelidad y evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikelmh025/ChainGAN
- Repositorio de investigacion y entrenamiento: https://github.com/mikelmh025/ICPR22_ChianGAN
- Articulo (DOI): https://doi.org/10.1109/ICPR56361.2022.9956704
- Manuscrito del autor (PDF): ChainGAN-ICPR2022.pdf (en el repositorio del modelo)
- Figura 2 interactiva: https://mikelmh025.github.io/Minghao-web-page/labs/chaingan/
- Checkpoints: model.safetensors, unpaired.safetensors, single-base.safetensors, single-refined.safetensors (en el repositorio del modelo)
- Resultados de evaluacion: results/holdout/scores.csv, results/paired/scores.csv, results/paired/strata.csv, results/unpaired/scores.csv, results/ablation/holdout.csv, results/ablation/speed.csv, results/latency.csv, results/denoise/selection.csv (en el repositorio del modelo)
