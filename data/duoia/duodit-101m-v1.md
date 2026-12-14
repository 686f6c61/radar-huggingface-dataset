# Duoia/duodit-101m-v1

## Resumen

DuoDiT-101M es un modelo de difusion texto-a-imagen (text-to-image) de 101 millones de parametros, desarrollado por Duoia. Se trata de un Diffusion Transformer (DiT) entrenado desde cero que genera imagenes RGB de 256x256 a partir de prompts en ingles, empleando flow matching como objetivo de entrenamiento. El modelo se distribuye bajo licencia Apache 2.0 y su checkpoint principal pesa aproximadamente 0,2 GB en formato safetensors (BF16).

El modelo destaca por su enfoque de componentes congelados: el backbone DiT se entrena integramente desde cero, pero la codificacion de imagen y el condicionamiento de texto dependen de modelos upstream congelados (el VAE de Z-Image-Turbo y el text tower CLIP de sd-turbo), cuyos pesos no se redistribuyen en el repositorio. El entrenamiento se realizo en un acelerador MetaX C550 con una cuota de computo del 25 % y 16 GB de VRAM.

Esta version corresponde al checkpoint entregado de la run-v4, epoca 8. Respecto a la fase 1, reduce la region gris inferior de las imagenes manteniendo el detalle del sujeto, aunque con mayor variabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), 12 capas, ancho 640, 10 cabezas, patch 2 |
| Parametros totales | 100.978.624 (170 tensores, BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto de 77 tokens x 1024) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16) |
| Idiomas soportados | ingles (prompts); no se especifican otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El backbone es un Diffusion Transformer de 12 capas, anchura 640, 10 cabezas de atencion y patch de tamano 2. La secuencia latente es de 16x32x32, que se reduce a 16x16 = 256 tokens con posiciones absolutas aprendidas. El condicionamiento de texto se realiza mediante cross-attention en las capas impares, usando el text tower CLIP de sd-turbo (77 tokens x 1024, congelado). La codificacion de imagen emplea el VAE de Z-Image-Turbo (latente de 16 canales, 32x32 = 256 px, congelado). El objetivo de entrenamiento es flow matching con prediccion de velocidad (v-prediction): se define x_t = (1-t)·ε + t·x y se regresa x-ε. El muestreo usa Euler con 30 pasos y cfg 3.0 (dos forwards por paso).

Los datos de entrenamiento proceden de 6 shards de 512 px de ModelScope `AI-ModelScope/text-to-image-2M`, con 299.604 pares imagen-texto; los 3 shards antiguos (149.760) y los 3 nuevos (149.844) se mezclaron 1:1. La limpieza consistio unicamente en deduplicacion exacta (SHA256 de la imagen en escala de grises 256x256, dentro y entre shards), sin duplicados encontrados; no se manejan casi-duplicados. El entrenamiento parte de un warm start desde la epoca 32 de la fase 1, con 8 epocas y 4.656 pasos por epoca (batch global 64, sin acumulacion de gradientes; 297.984 muestras por epoca). Se uso learning rate de 1e-4 con decaimiento coseno (esquema 0.05+0.95·cos, valor final 5e-6), warmup de 500 pasos, EMA con decaimiento 0.99995 (los pesos EMA son los exportados, en BF16), y sampler-chunk 16 (cada batch mezcla 4 segmentos de origen distintos). El entrenamiento se ejecuto en un MetaX C550 con cuota de computo del 25 % y 16 GB de VRAM, con un rendimiento medido de aproximadamente 580 img/s.

## Capacidades

- Generacion de texto a imagen en resolucion 256x256 a partir de prompts en ingles.
- Generacion de escenas, objetos y espacios interiores/arquitectura (el conjunto de evaluacion cubre 10 escenas, 8 objetos y 6 lugares).
- Control de la generacion mediante semilla y parametros de muestreo (pasos, cfg).
- Condicionamiento de texto mediante CLIP (sd-turbo) con cross-attention en capas impares.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision, audio ni etiquetas think.

## Casos de uso

- Generacion rapida de bocetos e ideas visuales: el modelo produce imagenes de 256x256 en 30 pasos, adecuado para explorar conceptos visuales en fases tempranas de diseno con bajo coste computacional.
- Prototipado de escenas para videojuegos o storyboards: con prompts de escenas (valle, bosque, costa) se pueden generar variaciones rapidas que sirvan como referencia para artistas.
- Generacion de miniaturas o thumbnails: la resolucion de 256x256 y el bajo peso (0,2 GB) permiten integrarlo en pipelines ligeros de generacion de miniaturas para contenido web.
- Pruebas de investigacion sobre flow matching: el codigo de entrenamiento, muestreo y evaluacion incluido (10 scripts .py con 3 tests unitarios) permite reproducir y experimentar con el objetivo de flow matching en un DiT pequeno.
- Evaluacion comparativa de componentes congelados: al depender de VAE y CLIP congelados de modelos conocidos, sirve como banco de pruebas para estudiar el efecto de distintos componentes upstream en un backbone entrenado desde cero.
- Generacion de datos sinteticos para aumento de datasets: puede generar pares imagen-texto a 256x256 para tareas de clasificacion o retrieval en dominios controlados por prompt.
- Demostraciones educativas de difusion: su tamano reducido (101M) y la disponibilidad de scripts de inferencia en CPU (fp32, unos minutos por imagen) lo hacen util para ensenar el funcionamiento de un DiT con flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de generacion de imagen. La evaluacion proporcionada por el autor emplea una metrica propia, `bottom_ratio` (saturacion media de las filas inferiores dividida por la saturacion media de la banda central; mayor valor indica menos gris), sobre 24 prompts x 2 semillas (42/1234), 30 pasos y cfg 3.0:

| Pesos | escenas (10) | objetos (8) | lugares (6) | global |
|---|---|---|---|---|
| ep32 (fase 1) | 0.95 | 0.96 | 0.94 | 0.95 |
| ep48 (fase 1) | 0.78 | 0.90 | 0.89 | 0.85 |
| ep8 (este repo) | 0.91 | 1.03 | 1.08 | no disponible (valor global truncado en la informacion) |

La perdida de validacion de flow matching para este checkpoint es 0.4707 (20 micro-batches x 32 = 640 muestras fijas). El autor advierte que no es directamente comparable con la de la fase 1 (0.4483) porque las filas de validacion provienen del conjunto antiguo de 3000 muestras. Ademas, la dispersion entre semillas es mayor que la diferencia entre versiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 0,2 GB en BF16, por lo que la inferencia con los componentes congelados (VAE y CLIP) requiere bastante mas memoria que el backbone.
- GPU recomendadas: el entrenamiento se realizo en un MetaX C550 con 16 GB de VRAM y cuota del 25 %. Para inferencia se menciona `--device cuda` sin GPU concreta; no se especifican modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no se indica; el script admite `--device cpu` en fp32 (varios minutos por imagen).
- Opciones de despliegue: scripts propios de PyTorch (`code/sample.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se midio aproximadamente 580 img/s en MetaX C550 con cuota del 25 %; no se da latencia de inferencia por imagen en GPU.

## Comparativa con modelos similares

No se proporcionan comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo reutiliza componentes congelados de Z-Image-Turbo (VAE) y sd-turbo (text tower CLIP), pero no se ofrecen datos comparativos de rendimiento, parametros o contexto frente a esos u otros modelos de texto a imagen.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DuoDiT-101M | 100.978.624 | no disponible | Apache 2.0 | Hugging Face (Duoia/duodit-101m-v1) |
| Z-Image-Turbo (solo VAE usado) | no disponible | no disponible | no disponible | no disponible |
| sd-turbo (solo text tower usado) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el dataset de entrenamiento (ModelScope text-to-image-2M) puede introducir sesgos de dominio no analizados.
- Riesgo de alucinacion: propio de modelos generativos de imagen; no se cuantifica.
- Limitaciones de contexto o idioma: los prompts estan pensados en ingles; no se especifica soporte multilingue. La resolucion esta fija en 256x256.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero los componentes congelados (VAE de Z-Image-Turbo y text tower de sd-turbo) no se redistribuyen y deben obtenerse por separado, con sus propias licencias.
- Caveats para produccion: la limpieza de datos solo cubre duplicados exactos; no se manejan casi-duplicados (recompresion, recortes, reescalado, marcas de agua), lo que constituye una frontera conocida. La dispersion entre semillas es mayor que la diferencia entre versiones del modelo. Algunos prompts empeoran respecto a la fase 1 (valle brumoso, campos de trigo, sendero de pinos nevado). Los scripts `local_web.py` y `local_*.py` tienen rutas y dispositivo CUDA hardcodeados y fallan tal cual en otras maquinas. El script de muestreo exige que el directorio de salida no exista previamente.

## Enlaces

- Hugging Face: https://huggingface.co/Duoia/duodit-101m-v1
- README en chino: README.zh.md (referenciado en la model card, dentro del repositorio)
- VAE upstream (Z-Image-Turbo): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Text tower upstream (sd-turbo): https://huggingface.co/stabilityai/sd-turbo
- Dataset de entrenamiento: ModelScope `AI-ModelScope/text-to-image-2M` (no se proporciona URL directa)
