# heyanzhuo/Legit-DiT

## Resumen

Legit-DiT es un modelo de difusion para generacion de imagenes publicado en Hugging Face por el usuario heyanzhuo bajo el identificador `heyanzhuo/Legit-DiT`, aunque la model card lo presenta internamente como "QwQ DiT High". El modelo genera imagenes de retrato de 192 × 288 pixeles a partir de atributos estructurados de prendas, lenceria, calzado y pose, con la posibilidad opcional de guiar la pose mediante una mascara de silueta en escala de grises.

Tecnicamente se distribuye como un conjunto de pesos en formato safetensors compatible con la libreria diffusers, con un repositorio de 1,2 GB. La model card describe tres variantes de pesos: un modelo "Teacher Base" con muestreo Heun a 24 pasos por defecto, y dos modelos "student" destilados que incorporan attribute CFG 3.0 y pose guidance 1.5 directamente en los pesos, permitiendo generar con 8 o 4 pasos respectivamente. El VAE incluido procede de FLUX.2 Klein 4B de Black Forest Labs.

El modelo esta claramente orientado a un dominio muy especifico (generacion de figuras vestidas con control fino de atributos y pose) y su relevancia practica es limitada fuera de ese nicho. No se han publicado especificaciones sobre numero de parametros, contexto, idiomas ni licencia del modelo principal, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), segun el nombre del repositorio y la model card; no se detalla la variante concreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors y la model card recomienda BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo principal; el VAE incluido es Apache 2.0 (FLUX.2 Klein 4B) |
| Formato de pesos | safetensors (teacher-base.safetensors, cfg8.safetensors, cfg4.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de difusion de tipo DiT (Diffusion Transformer) para generacion de imagenes condicionada por atributos. La model card describe tres checkpoints: un "Teacher Base" que se muestrea con Heun a 24 pasos por defecto, y dos estudiantes destilados (`cfg8` y `cfg4`) que tienen el attribute CFG (3.0) y el pose guidance (1.5) incorporados en los pesos, lo que permite reducir el numero de pasos de muestreo a 8 o 4. Esto sugiere un proceso de destilacion por destilacion de pasos (step distillation) y de guidance, aunque los detalles del entrenamiento no se documentan.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO (no aplicables en un modelo de difusion). La guia por pose se implementa mediante una mascara de silueta en escala de grises con proporcion 2:3, y existe soporte de image-to-image mediante `--init-image` y `--strength`. El VAE procede de FLUX.2 Klein 4B (Apache 2.0). No se documentan innovaciones adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de imagenes de retrato de 192 × 288 pixeles a partir de atributos estructurados (prendas, lenceria, calzado, pose) definidos en un fichero JSON con campos `global` y `local`.
- Control de pose mediante mascara de silueta en escala de grises (blanco = silueta, negro = fondo) con proporcion 2:3.
- Generacion image-to-image usando una imagen de referencia y un parametro de fuerza (`--strength`, por ejemplo 0.75).
- Muestreo acelerado con modelos destilados: 4 u 8 pasos frente a los 24 del teacher.
- Reproducibilidad mediante seed fija (el ejemplo de la model card usa seed 42).
- No se documentan capacidades de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de variaciones de vestuario en diseno de moda: dado un conjunto de atributos de prendas y calzado, el modelo produce retratos coherentes de 192 × 288 que sirven como bocetos rapidos para explorar combinaciones antes de pasar a un modelo de mayor resolucion.
- Previsualizacion de poses para fotografia o ilustracion: usando una mascara de silueta 2:3, el modelo genera una figura que respeta la pose indicada, util para planificar encuadres o storyboards.
- Prototipado de catalogos de producto en e-commerce: con atributos estructurados se pueden generar imagenes de referencia de conjuntos (prenda + lenceria + calzado) de forma reproducible mediante seed, lo que facilita comparar variantes.
- Iteracion image-to-image sobre referencias existentes: partiendo de una imagen 2:3 y un `--strength` de 0.75, el modelo permite refinar o variar un diseno manteniendo la composicion general.
- Pruebas de concepto en investigacion de difusion condicionada por atributos: el par teacher/students destilados permite estudiar el efecto de la destilacion de pasos y de guidance sobre la fidelidad a los atributos.
- Generacion de assets de baja resolucion para pipelines de superresolucion: las salidas de 192 × 288 pueden actuar como etapa inicial en un pipeline que luego aplique un modelo de upscaling.
- Reproduccion de experimentos: al fijar seed y atributos, el modelo es adecuado para generar conjuntos de imagenes comparables en estudios de evaluacion de modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,2 GB en safetensors y la model card recomienda BF16, por lo que se requiere una GPU con soporte BF16.
- GPU recomendadas: la model card solo exige una GPU CUDA con soporte BF16 y PyTorch con CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del repositorio (1,2 GB) es plausible que quepa en GPUs de consumo modernas con BF16, pero no se documenta.
- Opciones de despliegue: el repositorio se ejecuta mediante `python -m qwq_high.sample` con los scripts incluidos y `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; la model card indica 24 pasos (Heun) para el teacher y 4 u 8 pasos para los estudiantes, pero no aporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legit-DiT (QwQ DiT High) | no disponible | 192 × 288 px | sin benchmarks publicados | no disponible (VAE Apache 2.0) | Hugging Face, 0 descargas |
| FLUX.2 Klein 4B (Black Forest Labs) | 4B (segun nombre) | no disponible | no disponible | Apache 2.0 (segun la model card) | Hugging Face |
| Otros DiT de generacion de imagenes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es limitada porque no hay datos publicados de rendimiento ni de parametros del modelo principal. El unico punto de referencia claro es FLUX.2 Klein 4B, del que Legit-DiT reutiliza el VAE, pero no se dispone de informacion suficiente para comparar capacidades de generacion.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera retratos de 192 × 288 con atributos de vestuario, lenceria, calzado y pose; no es un modelo de generacion general.
- Resolucion de salida baja (192 × 288), insuficiente para muchos usos de produccion sin un paso posterior de upscaling.
- No se especifica la licencia del modelo principal, lo que impide confirmar si el uso comercial esta permitido; solo el VAE tiene licencia Apache 2.0 documentada.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre riesgos de alucinacion visual (artefactos, atributos ignorados); no se puede evaluar su fiabilidad en produccion.
- El repositorio no registra descargas ni likes, y la model card referencia una ruta de descarga distinta (`heyanzhuo/qwq-dit-high`) del identificador del repositorio (`heyanzhuo/Legit-DiT`), lo que puede causar confusion al integrarlo.
- La fecha de creacion indicada (2026-12-04) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes o un error en el registro.
- No hay soporte documentado de texto, agentes, tool calling ni capacidades multilingues.
- Requiere GPU CUDA con BF16; no se documenta funcionamiento en CPU ni en GPUs sin soporte BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/heyanzhuo/Legit-DiT
- Ruta de descarga citada en la model card: `heyanzhuo/qwq-dit-high`
- VAE de referencia (FLUX.2 Klein 4B): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Fichero de ejemplo de atributos: `condition.example.json` (dentro del repositorio)
- Vocabulario de atributos: `cache/attributes.json` (dentro del repositorio)
- Mascara de pose de ejemplo: `examples/pose-mask.png` (dentro del repositorio)
- Licencia del VAE: `vae/LICENSE` (dentro del repositorio)
