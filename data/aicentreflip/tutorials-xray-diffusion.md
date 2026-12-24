# aicentreflip/tutorials-xray-diffusion

## Resumen

`tutorials-xray-diffusion` es un modelo de difusion DDPM bidimensional, incondicional, que genera radiografias de torax sinteticas de 128x128 pixeles. Lo publica la organizacion `aicentreflip` como modelo de tutorial de FLIP (Federated Learning Interoperability Platform), la plataforma de aprendizaje federado del London AI Centre para el ambito sanitario. Su proposito es demostrar un flujo completo de entrenamiento federado con NVIDIA FLARE sobre imagenes medicas sinteticas.

El modelo se implementa con MONAI `DiffusionModelUNet`, tiene 22,1 millones de parametros, y se entreno desde cero sobre dos sitios simulados en una unica GPU (NVIDIA GeForce RTX 5090), con aproximadamente 1.900 imagenes por sitio procedentes de los splits de tutorial Ark+ (DeCaf `balanced_synthetic_split`). No maneja contexto textual ni acepta condicionamiento externo: la unica entrada, ademas de la imagen, es el paso de ruido.

Su relevancia es metodologica y educativa, no clinica. Sirve como referencia reproducible para construir canalizaciones de generacion de imagenes medicas con aprendizaje federado, sin datos de pacientes reales y con una licencia permisiva (Apache-2.0). El propio autor advierte explicitamente de que es un modelo de tutorial y no esta destinado a uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffusionModelUNet 2D (MONAI), difusion DDPM incondicional |
| Parametros totales | 22,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`diffusion_model.safetensors`) |
| Resolucion de salida | 128x128, escala de grises |
| Pasos de difusion | 1000 (planificacion DDPM) |

## Arquitectura y entrenamiento

La red es una `DiffusionModelUNet` 2D incondicional de MONAI, con cuatro niveles de 64, 128, 192 y 256 canales y autoatencion en los dos niveles mas gruesos. Predice el ruido anadido en un paso aleatorio de un calendario DDPM de 1000 pasos, con perdida MSE. No hay acondicionamiento por texto, etiqueta ni clase: el unico condicionamiento es el indice del paso de ruido.

El entrenamiento se realizo de forma federada con NVIDIA FLARE, simulando dos sitios en una misma GPU. Cada sitio uso aproximadamente 1.900 imagenes de radiografia de torax completamente sinteticas (splits de tutorial Ark+, DeCaf `balanced_synthetic_split`), preprocesadas a escala de grises, redimensionadas a 128x128 y normalizadas a [0, 1], con transformaciones afines aleatorias ligeras durante el entrenamiento. Se ejecutaron 2 rondas de 300 epocas con tamano de lote 6 y una tasa de aprendizaje de 1e-3 que decae a 5e-5 en las primeras 200 epocas. Las perdidas de validacion finales fueron 0,0039 en el sitio 1 y 0,0036 en el sitio 2, evaluadas sobre el 20 % reservado de cada sitio. El tiempo total de ejecucion fue de 5 horas y 5 minutos en una RTX 5090, con PyTorch 2.13.0, MONAI 1.6.0 y NVIDIA FLARE 2.9.0.

## Capacidades

- Generacion incondicional de imagenes de radiografia de torax sinteticas de 128x128 en escala de grises.
- Muestreo con `DDPMScheduler` y `DiffusionInferer` de MONAI siguiendo el calendario DDPM de 1000 pasos.
- Entrenamiento federado reproducible mediante el flujo de tutorial de FLIP y NVIDIA FLARE.
- Carga directa de pesos en formato safetensors en float32.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido ("thinking mode").
- No acepta prompts, etiquetas ni condiciones externas: no hay generacion guiada por texto ni por patologia.

## Casos de uso

- Reproduccion de tutoriales de aprendizaje federado: el modelo permite recorrer de extremo a extremo una ejecucion federada con NVIDIA FLARE simulando dos sitios, sirviendo como base verificable para experimentos docentes y de investigacion metodologica.
- Generacion de datos sinteticos para analisis tecnico de datos: util para analizar la distribucion de intensidades, ruido y estructura anatomica de imagenes radiologicas sinteticas en tareas de investigacion no clinica.
- Pruebas de canalizacion de preprocesado e inferencia con MONAI: el modelo y su script `evaluation/sample_xray.py` permiten validar tuberias de carga de pesos safetensors, configuracion de `DiffusionModelUNet` y muestreo con `DiffusionInferer` antes de escalar a modelos mayores.
- Comparacion de estrategias de agregacion federada: al entrenarse con dos rondas y dos sitios, ofrece una referencia base para evaluar variantes de agregacion (FedAvg, ponderacion por sitio, etc.) en modelos de difusion pequenos.
- Experimentos de privacidad y no uso de datos reales: el flujo completo opera sobre datos sinteticos sin pacientes, lo que lo hace adecuado para estudios de cumplimiento y documentacion de procedencia (incluye `provenance.json` con commit, comandos, versiones y hardware).
- Prototipado de incrementos de resolucion o condicionamiento: al ser un modelo pequeno (22,1 M de parametros) y con licencia Apache-2.0, es una base manejable para pruebas academicas de mezcla condicional, aumento de resolucion o ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion MSE final: 0,0039 (sitio 1) y 0,0036 (sitio 2) sobre el 20 % reservado de cada sitio. No se proporcionan FID, IS ni metricas de calidad de imagen.

## Requisitos de hardware

- Inferencia: 22,1 M de parametros en float32 suponen unos 88 MB de pesos; el pico de memoria en muestreo DDPM de 1000 pasos con 128x128 es reducido y cabe en cualquier GPU de consumo actual.
- Entrenamiento: la ejecucion de referencia uso una unica NVIDIA GeForce RTX 5090 durante 5 h 05 min para dos rondas x 300 epocas con dos sitios simulados.
- Compatibilidad con GPU de consumo: si, cabe con holgura en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090; no se requieren H100 ni A100.
- Despliegue: carga mediante `monai` (`DiffusionModelUNet`, `DDPMScheduler`, `DiffusionInferer`) y `safetensors`; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia requiere 1000 pasos DDPM, lo que marca el coste dominante.
- Almacenamiento: repositorio de aproximadamente 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Condicionamiento | Licencia | Contexto de publicacion |
|---|---|---|---|---|---|
| aicentreflip/tutorials-xray-diffusion | 22,1 M | 128x128 | no (incondicional) | Apache-2.0 | Tutorial federado FLIP/NVFLARE |
| Otros modelos de difusion para radiografia de torax | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada; se recomienda consultar el catalogo de MONAI y de FLIP para identificar alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de tutorial: el autor indica explicitamente que no es para uso clinico; sus salidas no deben interpretarse como imagenes diagnosticables.
- Datos completamente sinteticos: entrenado sobre DeCaf `balanced_synthetic_split`, sin pacientes reales; las muestras heredan las sesgas y simplificaciones de ese generador sintetico.
- Baja resolucion: 128x128 en escala de grises, insuficiente para tareas que requieran detalle anatomico fino.
- Generacion incondicional: no se puede dirigir la salida hacia una patologia, una proyeccion concreta o un estilo; la unica entrada es el paso de ruido.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir estructuras anatomicas plausibles pero incorrectas o artefactos; no hay garantia de coherencia anatomica.
- Reproducibilidad: el entrenamiento en GPU no es repetible bit a bit; se esperan muestras de calidad similar, no las mismas muestras.
- Sin datos de benchmarks: no hay FID, IS ni evaluaciones comparativas publicadas que permitan cuantificar la calidad frente a alternativas.
- Sin soporte de idioma ni texto: no es aplicable a tareas de PLN, dialogo o generacion de codigo.
- Licencia Apache-2.0: permisiva para uso comercial, pero las restricciones eticas y regulatorias sobre dispositivos medicos siguen aplicando si se pretendiera un uso clinico, que el autor descarta.

## Enlaces

- Hugging Face: https://huggingface.co/aicentreflip/tutorials-xray-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/londonaicentre/tutorials-arkplus-cxr-classification
- Repositorio FLIP: https://github.com/londonaicentre/FLIP
- Ruta del tutorial en FLIP: `fl-tutorials/nvflare/image_generation/xray_diffusion/` (el autor indica que la ejecucion precede al movimiento de la carpeta a `image_generation/`)
