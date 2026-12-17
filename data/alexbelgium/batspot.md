# alexbelgium/BatSpot

## Resumen

BatSpot es un conjunto de modelos de clasificacion de audio bioacustico desarrollado por el grupo de investigacion de Smeele et al. (2026) y convertido a ONNX por alexbelgium. Se compone de dos redes neuronales convolucionales ResNet18 entrenadas sobre espectrogramas de ultrasonidos reales: un clasificador de llamadas de murcielago (`batspot_m09.onnx`) que identifica la especie a partir de senales de ecolocalizacion a 250 kHz, y un detector de llamadas (`batspot_m03.onnx`) que determina si una ventana de 20 ms contiene una llamada o solo ruido a 192 kHz.

El modelo resuelve el problema del monitoreo acustico pasivo de murcielagos en campo, donde la identificacion manual de especies a partir de grabaciones de ultrasonidos es costosa y requiere expertos. La relevancia actual radica en su integracion en BirdNET-Go, una aplicacion de monitoreo acustico en tiempo real, y en su diseno retrenable con pequenas cantidades de datos locales. El repo ocupa 0,1 GB y se distribuye en formato ONNX para su uso con ONNX Runtime en Python, Go, C++ y otros lenguajes sin dependencia de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN) sobre espectrogramas lineales de 20 ms |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, ventana de 20 ms) |
| Tipos de cuantizacion | no disponible (solo ONNX float32) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

Ambos modelos son ResNet18 con un stem de convolucion 7x7 sin max-pooling, global average pooling y una capa lineal final (512 a 15 clases para m09; 512 a 2 clases para m03). La entrada es un espectrograma `[batch, 1, frames, 256]` en float32, donde `frames` es 38 para m09 y 29 para m03. El frontend de procesamiento incluye remuestreo a 250 kHz (m09) o 192 kHz (m03), ventana deslizante de 20 ms con hop de 5 ms (m09) o 10 ms (m03), pre-enfasis, STFT con n_fft 256 y hop 128, recorte de frecuencias y normalizacion min-max por ventana.

Los modelos fueron entrenados por Smeele et al. (2026) sobre datos de ultrasonidos reales y publicados en *Biological Conservation*. La conversion a ONNX es numericamente verificada respecto a los checkpoints originales de PyTorch, sin reentrenamiento ni modificacion. El pipeline original esta disenado para ser retrenable con pequenas cantidades de datos locales. La arquitectura se basa en ANIMAL-SPOT (Bergler et al.), un framework de deteccion de sonidos animales.

## Capacidades

- Clasificacion de llamadas de ecolocalizacion de murcielagos en 15 clases: 11 especies o complejos de especies, ruido, buzz de alimentacion (clase B) y llamada social (clase s).
- Deteccion binaria de presencia de llamada (m03: ruido vs. objetivo) en ventanas de 20 ms.
- Identificacion de especies que otros modelos no cubren: Myotis dasycneme, Myotis nattereri y el complejo Myotis brandtii/mystacinus.
- Reconocimiento de buzzes de alimentacion y llamadas sociales como clases propias.
- Procesamiento de audio ultrasonico a 250 kHz (m09) y 192 kHz (m03).
- Inferencia via ONNX Runtime en Python, Go, C++ y otros lenguajes.
- Integracion en pipelines de monitoreo acustico en tiempo real (BirdNET-Go).
- Capacidad de retrenamiento con datos locales (segun el articulo original).
- No soporta tool calling, agentes, vision, audio general ni generacion de texto.

## Casos de uso

- Monitoreo acustico pasivo de murcielagos en campo: el detector m03 filtra ventanas de 20 ms para identificar presencia de llamadas, y el clasificador m09 asigna especie, permitiendo censos automaticos en estudios de biodiversidad sin revision manual de horas de grabacion.
- Integracion en BirdNET-Go para vigilancia en tiempo real: los modelos ONNX se ejecutan junto a los modelos de aves y BSG-BAT, aportando una segunda opinion independiente sobre detecciones de murcielagos.
- Validacion cruzada de detecciones: al ser un modelo independiente de BSG-BAT (ResNet18 sobre espectrogramas lineales de 20 ms frente a CNN sobre mel de 1 s), el acuerdo entre ambos modelos sirve como evidencia de que una deteccion es real.
- Estudios de actividad de murcielagos en parques eolicos: el modelo permite cuantificar la actividad de especies concretas (por ejemplo, Nyctalus noctula o Pipistrellus spp.) cerca de aerogeneradores para evaluar impacto ambiental.
- Investigacion sobre comportamiento alimentario: la clase B (feeding buzz) permite detectar eventos de caza y cuantificar la actividad de alimentacion en grabaciones continuas.
- Analisis de llamadas sociales: la clase s permite separar llamadas sociales de ecolocalizacion, util en estudios de comunicacion y comportamiento social.
- Pipelines de investigacion en Python/Go sin PyTorch: el formato ONNX permite desplegar los modelos en entornos ligeros o embebidos donde no se quiere instalar el stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo ResNet18, repo de 0,1 GB); cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) acelera la inferencia pero no es necesaria.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, Go, C++, etc.); BirdNET-Go; cualquier pipeline que cargue ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/ventana | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BatSpot (m09 + m03) | ResNet18 sobre espectrograma lineal de 20 ms | 20 ms, 250/192 kHz | 15 (m09) / 2 (m03) | CC-BY-4.0 | ONNX en HF |
| BSG-BAT | CNN sobre mel spectrogram de 1 s | 1 s | no disponible | no disponible | HF (tphakala/BSG-BAT) |
| ANIMAL-SPOT | Framework base (ResNet18) | configurable | configurable | no disponible | GitHub |

## Limitaciones y advertencias

- El modelo solo clasifica las 11 especies/complejos incluidos; especies fuera de esa lista se asignaran a la clase mas cercana o a ruido.
- Las clases `noise`, `B` y `s` no son especies: las aplicaciones deben reportarlas por separado o descartarlas.
- Riesgo de alucinacion en clasificacion: ventanas con ruido o senales atipicas pueden producir falsos positivos con probabilidad >= 0,5.
- El umbral de 0,5 es el valor por defecto original; puede requerir ajuste segun el entorno acustico.
- Solo se han convertido el clasificador (m09) y el detector (m03); el detector de buzz y el de llamadas sociales del release original no estan incluidos.
- La licencia CC-BY-4.0 requiere atribucion; verificar condiciones para uso comercial.
- El modelo esta entrenado para audio ultrasonico de murcielagos; no es un modelo de audio general ni multilingue.
- La documentacion y etiquetas estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/alexbelgium/BatSpot
- Articulo: Smeele et al. (2026), *Biological Conservation*, 321, 111975
- ANIMAL-SPOT: https://github.com/ChristianBergler/ANIMAL-SPOT
- BirdNET-Go: https://github.com/tphakala/birdnet-go
- BSG-BAT: https://huggingface.co/tphakala/BSG-BAT
