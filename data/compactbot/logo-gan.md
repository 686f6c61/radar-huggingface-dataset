# Compactbot/logo-gan

## Resumen

logo-gan es una DCGAN entrenada desde cero por Compactbot para generar imagenes de estilo logotipo corporativo de 64×64 píxeles. El modelo nace como respuesta a una peticion de la comunidad ("un GAN que aprenda a hacer logos") y se distribuye como checkpoint de PyTorch con pesos en formato `.pt`, no como un modelo de lenguaje. La arquitectura sigue el esquema clasico de DCGAN: un generador que proyecta un vector latente de 128 dimensiones a 256×8×8 y lo amplia con tres capas ConvTranspose2d, y un discriminador con tres Conv2d, AdaptiveAvgPool y una capa lineal final.

El modelo es deliberadamente pequeno: 3.464.708 parametros entrenables (2.805.123 en el generador y 659.585 en el discriminador), entrenado durante 8.000 pasos con batch 16 sobre 1.500 logos de 64×64. Su relevancia es mas didactica y experimental que productiva: sirve como referencia reproducible de entrenamiento GAN desde cero, con script de entrenamiento incluido y metricas de calidad publicadas (diversidad, coherencia espacial). No es un modelo de lenguaje ni tiene capacidades de texto, razonamiento o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCGAN (generador ConvTranspose2d + discriminador Conv2d) |
| Parametros totales | 3.464.708 entrenables (2.805.123 generador + 659.585 discriminador); ~3.498.756 contando buffers de BatchNorm |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (state dicts `g` y `d`); el repo incluye `final.pt` y `grid_final.png` |
| Dimension latente | 128 |
| Resolucion de salida | 64×64×3, rango [-1, 1] |
| Tamano del repo | 0,0 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

El generador es una DCGAN estandar: una capa lineal proyecta el vector latente de 128 dimensiones a un tensor de 256×8×8, seguido de tres capas ConvTranspose2d que reducen canales (256→128→64→3) y aumentan la resolucion hasta 64×64, con activacion Tanh en la salida. El discriminador aplica tres Conv2d (3→64→128→256), un AdaptiveAvgPool y una capa lineal que produce un unico logit. El entrenamiento usa el objetivo GAN no saturante, optimizador Adam con lr 2e-4 y β=(0.5, 0.999), batch de 16 y 8.000 pasos, con semilla 0 para reproducibilidad. Se completo en aproximadamente 64 segundos sobre una RTX 5090.

Los datos de entrenamiento son 1.500 logos de 64×64×3 en flotante 0–1, ensamblados a partir de datasets publicos de logos del Hub y cacheados en `logos_big.npy`. No se reporta uso de RLHF, DPO ni tecnicas de refinamiento posteriores; el pipeline es exclusivamente adversarial.

## Capacidades

- Generacion de imagenes sinteticas de 64×64×3 con apariencia de logotipo abstracto (campos de color y formas tipo logo).
- Muestreo desde un vector latente de 128 dimensiones con diversidad medida (sin colapso de modo).
- Reproducibilidad completa: se incluye el script de entrenamiento `train_logo_gan_v2.py` con semilla fija.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision por entrada ni tool calling.
- No tiene soporte de agentes, multi-step reasoning ni capacidades multilingues.
- No dispone de modo thinking ni de entrada multimodal.

## Casos de uso

- Prototipado rapido de ideas visuales: generar 64 muestras en una rejilla 8×8 para explorar paletas y formas abstractas antes de encargar un diseno real; es adecuado porque el muestreo es instantaneo y no requiere GPU dedicada.
- Docencia y formacion en GANs: usar el script de entrenamiento reproducible (semilla 0, 8.000 pasos, ~64 s en RTX 5090) para explicar el ciclo generador-discriminador con un caso real y medible.
- Investigacion de metricas de calidad GAN: el modelo publica metricas de diversidad (L2 minimo entre pares 51,7; L2 medio 103,9) y coherencia espacial (diferencia media entre pixeles adyacentes 0,109), utiles como linea base para comparar tecnicas de estabilizacion.
- Generacion de fondos o texturas abstractas para mockups: los campos de color espacialmente coherentes sirven como relleno decorativo en maquetas de baja fidelidad, no como marcas registrables.
- Pruebas de pipelines de inferencia PyTorch: el checkpoint con state dicts `g` y `d` permite validar carga de pesos, modo eval y generacion determinista en entornos CI sin dependencias pesadas.
- Benchmark de hardware de bajo coste: al ser un modelo de 3,5 M de parametros, sirve para medir latencia y throughput de PyTorch en GPUs consumer o CPU antes de escalar a modelos mayores.
- Educacion sobre limitaciones de escala: el propio autor documenta que con 1.500 imagenes y 3,5 M de parametros el techo son "blobs con forma de logo", lo que lo convierte en un caso practico para ensenar cuando un GAN pequeno no es suficiente y hace falta difusion con mas datos.

## Benchmarks y rendimiento

El autor publica metricas internas de calidad sobre 64 muestras generadas con semilla 42 desde `final.pt`:

| Metrica | Valor | Interpretacion |
|---|---|---|
| L2 minimo entre pares (64 muestras) | 51,7 | Sin colapso de modo (0,0 % de pares < 0,01) |
| L2 medio entre pares | 103,9 | Muestras diversas |
| Diferencia media absoluta entre pixeles adyacentes | 0,109 | Estructura espacial (datos reales 0,057; ruido puro ~0,4–0,6) |
| Desviacion estandar por canal | 0,85 | Rango dinamico completo utilizado |

No se han publicado resultados de benchmarks estandar (FID, IS, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para el generador en FP32 (2,8 M de parametros); el checkpoint completo con discriminador ocupa unos pocos MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el entrenamiento se realizo en una RTX 5090 en ~64 s, pero la inferencia funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa del state dict), exportacion a TorchScript u ONNX; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano del modelo, la generacion de 64 imagenes en GPU es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| logo-gan (Compactbot) | 3,46 M entrenables | 64×64 | 1.500 logos | Apache 2.0 | Hugging Face |
| DCGAN original (Radford et al.) | ~variado por configuracion | 64×64 | LSUN, ImageNet | Codigo abierto | Repositorios academicos |
| StyleGAN2 (NVIDIA) | decenas de millones | hasta 1024×1024 | datasets grandes | Licencia NVIDIA | GitHub oficial |
| Difusion para logos (p. ej. Stable Diffusion fine-tuned) | cientos de millones a miles de millones | 512×512+ | datasets masivos | variable | Hugging Face |

La comparativa se limita a modelos de la misma categoria (generacion de imagen con GAN o difusion); no hay modelos comparables de la misma tarea exacta (generacion de logos) con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo produce "blobs con forma de logo y campos de color", no logos nitidos, legibles ni fieles a marcas registradas. No es utilizable como marca comercial.
- La escala (3,5 M de parametros) y el presupuesto de datos (1.500 imagenes) imponen un techo de calidad bajo; un pipeline real de logos requiere un modelo de difusion con un dataset mucho mayor y mas limpio.
- Riesgo de sesgo hacia los logos presentes en los datasets publicos del Hub utilizados para construir `logos_big.npy`; no se documenta la composicion ni la diversidad de esos datos.
- La resolucion fija de 64×64 limita cualquier uso profesional de diseno grafico.
- No hay datos de idiomas, contexto ni cuantizacion porque el modelo no es de texto.
- La licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el autor desaconseja explicitamente su uso como generador de marcas reales.
- El repo aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Compactbot/logo-gan
- Discusion de la peticion original: https://huggingface.co/spaces/Compactbot/model-requests/discussions/1
