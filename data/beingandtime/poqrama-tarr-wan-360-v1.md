# beingandtime/PoQrama.Tarr.WAN.360.v1

## Resumen

PoQrama.Tarr.WAN.360.v1 es un par de adaptadores LoRA desarrollados por Being & Time, LLC sobre el modelo base Wan-AI/Wan2.2-I2V-A14B, un modelo de generacion de video a partir de imagen (image-to-video). El adaptador anade movimiento a panoramas equirectangulares (ERP) completos de 2:1 con punto de vista estacionario, es decir, convierte una imagen 360 estatica en un video ERP breve con movimiento de escena pero sin desplazamiento de camara.

El modelo se enmarca en la linea de investigacion PoQrama, orientada a reconstruir entornos a partir de medios personales para su relectura como memoria episodica; el adaptador complementario PoQrama.Tarr.FLUX.360.v1 completa panoramas parciales en imagen fija y este WAN anade dinamica. La relevancia actual reside en que el soporte de video 360 generativo sigue siendo escaso y este adaptador ofrece una via de integracion sobre un modelo abierto con licencia Apache 2.0.

El repo de adaptadores ocupa 0,6 GB en total (dos ficheros de 306.801.576 bytes cada uno, uno para el experto de alto ruido y otro para el de bajo ruido). El modelo fue entrenado sobre 131 clips ERP de 960 x 480, 49 fotogramas a 16 FPS, con un rango de LoRA de 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-I2V-A14B (dos expertos de denoising, alto y bajo ruido) |
| Parametros totales | No disponible para los adaptadores; el modelo base es Wan2.2-I2V-A14B (14B) |
| Parametros activos | No aplica (no es MoE; el base usa dos expertos separados de ruido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de inferencia usa BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (adaptadores e inference.py); Wan2.2-I2V-A14B bajo su licencia upstream |
| Formato de pesos | safetensors (high_noise_lora.safetensors, low_noise_lora.safetensors) |
| Tamano del repo | 0,6 GB |
| Resolucion de entrenamiento | 960 x 480, 49 fotogramas, 16 FPS |
| Resolucion de salida | 960 x 480 por defecto; 2048 x 1024 con --width 2048 |

## Arquitectura y entrenamiento

El modelo consiste en dos adaptadores LoRA de rango 32 sobre Wan-AI/Wan2.2-I2V-A14B, que utiliza dos expertos de denoising separados (alto ruido y bajo ruido). Cada fichero LoRA se carga en su experto correspondiente; el script de inferencia carga ambos a alpha 1. Los modulos objetivo del LoRA son `q`, `k`, `v`, `o`, `ffn.0` y `ffn.2`. La tasa de aprendizaje empleada fue 1e-4.

El entrenamiento se realizo en DiffSynth-Studio (version 2.2.4 en el entorno de validacion) sobre 131 clips ERP de punto de vista estacionario a 960 x 480, con 49 fotogramas a 16 FPS, subtitulados automaticamente con Qwen3-VL-8B. La procedencia del material es publica: NASA, Wikimedia Commons y Pexels, con buena parte de los clips provenientes de 360 Content Exchange en Pexels. Se entrenaron una epoca por experto con repeticion del dataset 8 veces y 1.048 iteraciones por experto. Las fracciones de indice del scheduler fueron 0–0.358 para el experto de alto ruido y 0.358–1.0 para el de bajo ruido. Se uso dtype BF16 con gradient checkpointing offload activado. El entrenamiento es de adaptacion (adapter) sobre el modelo base, sin datos publicados sobre RLHF o DPO.

## Capacidades

- Generacion de video a partir de una imagen panoramica ERP completa (2:1) con movimiento de escena y punto de vista fijo.
- Control mediante prompt de movimiento en texto (en ingles); orientado a instrucciones de accion y ambiente.
- Compatibilidad con extension de prompt de Wan2.2 mediante un modelo vision-lenguaje (referencia con Qwen2.5-VL-7B adaptado a ERPs bidimensionales).
- Inferencia a 960 x 480 y a 2048 x 1024 con VAE por tiles.
- Generacion de 49 fotogramas a 16 FPS.
- Sin soporte de tool calling ni de agentes (no es una capacidad relevante en este pipeline de generacion de video).
- Multilingüismo: solo ingles en los prompts.
- Capacidades especiales: adaptador especifico para continuidad de costura esferica y consistencia polar (no evaluadas de forma exhaustiva segun el autor).

## Casos de uso

- Reconstruccion de memoria episodica: a partir de un panorama personal existente (por ejemplo, una habitacion o un paisaje) el adaptador anade movimiento creible (viento, gestos, gente cruzando) para revisitar la escena con dinamica.
- Generacion de video 360 para turismo o inmobiliaria: convertir capturas ESP de puntos de interes en clips breves con movimiento de personas y vegetacion.
- Simulacion de entornos para previsualizacion en Cine VR: empezar con un panorama completado por PoQrama.Tarr.FLUX.360.v1 y anadir movimiento con este adaptador.
- Prototipado de escenarios para videojuegos o experiencias esfericas: generar fondos animados de 360 grados como referencia conceptual.
- Creacion de contenido para plataformas 360 en redes sociales o web: clips de 2 a 3 segundos (49 fotogramas a 16 FPS) en bucle a 960 x 480 o 2048 x 1024.
- Investigacion sobre continuidad esferica y consistencia de costura: banco de pruebas para medir distorsion polar y drift en modelos de video sobre ERPs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado es el tiempo de denoising en una RTX PRO 6000 Blackwell (96 GB): alrededor de 5 minutos y 44 segundos para 960 x 480 y 60 minutos para 2048 x 1024.

## Requisitos de hardware

- El ejemplo de inferencia requiere un entorno CUDA con soporte BF16 y memoria suficiente para ambos expertos de Wan mas el codificador de texto y el VAE.
- No se especifica VRAM minima; los adaptadores en si ocupan unos 613 MB (2 x 306.801.576 bytes) mas el modelo base de 14B que se descarga aparte.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) fue el entorno de validacion del autor. No hay datos de consumo en A100, H100, RTX 4090 ni otras consumer.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: DiffSynth-Studio (diffsynth==2.2.4, Python 2.11.0 / CUDA 12.8 en la validacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: denoising de ~5m44s a 960 x 480 y ~60 min a 2048 x 1024 en RTX PRO 6000 Blackwell. No se reportan medidas de codificador de texto, VAE ni extremo a extremo.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables (adaptadores LoRA de video 360 sobre modelos base abiertos). El unico referente cercano es PoQrama.Tarr.FLUX.360.v1, que es complementario y no comparable (completa imagen fija, no genera video).

## Limitaciones y advertencias

- No se ha evaluado de forma exhaustiva la continuidad de la costura esferica, la consistencia polar ni la generalizacion a escenas nuevas.
- El autor advierte de que la apariencia y el movimiento pueden divergir de la fuente; los detalles generados deben interpretarse como reconstruccion plausible.
- La demostracion en bucle puede cortar visiblemente al volver al primer fotograma.
- Entrenado con solo 131 clips y en un unico idioma de prompt (ingles); la calidad en prompts en otros idiomas no esta respaldada.
- Dependencia de un prior de direccion visual (Qwen2.5-VL-7B en la referencia) no incluido en los pesos LoRA; sin el, la calidad del movimiento puede ser menor.
- La licencia Apache 2.0 cubre los adaptadores y el script de inferencia; el modelo base Wan2.2-I2V-A14B se distribuye bajo su licencia upstream, cuyos terminos deben revisarse para uso comercial.
- El material de entrenamiento proviene de fuentes publicas (NASA, Wikimedia Commons, Pexels) cuyo tratamiento de derechos debe ser revisado segun el uso previsto.

## Enlaces

- Repositorio del modelo: https://huggingface.co/beingandtime/PoQrama.Tarr.WAN.360.v1
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Adaptador complementario de imagen fija: https://huggingface.co/beingandtime/PoQrama.Tarr.FLUX.360.v1
- Investigacion PoQrama: https://poqrr.com/research/poqrama
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Dataset fuente de clips 360 (Pexels): https://www.pexels.com/@360-content-exchange-911305817/
- Demostracion 2048 x 1024 en MP4: https://storage.poqrr.com/assets/research/ugc-flux-directed-2048.mp4
