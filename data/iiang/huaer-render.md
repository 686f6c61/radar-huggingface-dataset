# iiang/huaer-render

## Resumen

Huaer-render es un modelo de conversión de voz (voice conversion) basado en RVC v2, desarrollado por el usuario `iiang` y publicado en Hugging Face bajo licencia MIT. Su propósito es transformar cualquier grabación de voz cantada en un timbre que imita el estilo del *hua'er*, una forma de canción folclórica tradicional del noroeste de China (Gansu, Qinghai, Ningxia) caracterizada por un registro agudo, potente y de gran amplitud vocal (C3–E5, más de dos octavas).

El modelo no es un modelo de lenguaje: es un generador acústico de audio-a-audio construido sobre la arquitectura RVC (Retrieval-based Voice Conversion), que combina extracción de características con HuBERT, estimación de tono con RMVPE y un generador basado en HiFi-GAN con indexación FAISS para la recuperación de características. El artefacto publicado es un archivo PyTorch (`.pth`) de 55 MB, entrenado a 40 kHz sobre 414 canciones de hua'er del noroeste de China durante 20 épocas.

Es relevante ahora como ejemplo de adaptación de un pipeline RVC de código abierto a un dominio cultural específico y de nicho, con documentación reproducible (scripts de instalación, WebUI Gradio, inferencia por CLI). No obstante, el propio autor reconoce que el modelo está en estado beta y no ha convergido: el rendimiento en el registro agudo es deficiente y el timbre en el registro medio es mediocre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (HuBERT + RMVPE + generador HiFi-GAN + FAISS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth` de 55 MB) |
| Idiomas soportados | chino (zh); la model card declara tambien en en metadatos, pero el entrenamiento es sobre canto en chino |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); requiere el ecosistema RVC (assets/weights) |
| Frecuencia de muestreo | 40 kHz |
| Version de arquitectura | RVC v2 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el pipeline estándar de RVC v2: extracción de características latentes con HuBERT, estimación de frecuencia fundamental (F0) con RMVPE, y un generador acústico basado en HiFi-GAN que sintetiza la forma de onda a 40 kHz. La conversión se refuerza con un índice FAISS que permite la recuperación de características (retrieval) para mejorar la fidelidad del timbre. El framework de entrenamiento es PyTorch y la inferencia puede ejecutarse en tiempo real según el autor.

El entrenamiento se realizó sobre 414 canciones de hua'er del noroeste de China, preprocesadas con denoising, separación vocal, troceado y normalización, con un batch size de 4 y solo 20 épocas. El propio autor señala que 20 épocas son insuficientes para la convergencia y recomienda entre 100 y 200 épocas en futuros entrenamientos. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de conversión de voz. La innovación principal es la adaptación de un pipeline RVC genérico a un estilo vocal folclórico concreto, incluyendo recomendaciones de parámetros (pitch shift de ±12 semitonos, ratio de retrieval de 0,75, envelope de 0,3–0,5) orientadas a preservar los agudos característicos del hua'er.

## Capacidades

- Conversión de voz cantada (audio-a-audio): transforma una grabación vocal en el timbre del estilo hua'er.
- Clonación de voz y conversión de timbre sobre la base del modelo preentrenado `lj1995/VoiceConversionWebUI`.
- Soporte de inferencia en tiempo real según la model card.
- Control de tono mediante pitch shift (recomendado +12 semitonos de hombre a mujer, −12 de mujer a hombre, con ajuste fino de ±1–2 semitonos para compensar agudos).
- Extracción de tono configurable con RMVPE o Crepe.
- Interfaz WebUI (Gradio) e inferencia por línea de comandos (`infer/cli.py`).
- Reproducibilidad: scripts de instalación (`install_rvc.bat`), arranque (`start_rvc.bat`) y dependencias documentadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto; no es un modelo multimodal en el sentido de visión o lenguaje.

## Casos de uso

- Producción musical de fusión folclórica: convertir voces de cantantes colaboradores al timbre hua'er para maquetas o demos, ajustando el pitch shift y el ratio de retrieval para preservar la expresividad.
- Documentación y preservación cultural: generar versiones sintéticas de canciones hua'er a partir de grabaciones de campo, con fines de archivo y divulgación, siempre que se respeten los derechos de las grabaciones originales.
- Educación musical: crear ejemplos de referencia del estilo hua'er (rango C3–E5, registro agudo) para estudiantes que aprenden esta forma folclórica, usando la WebUI para experimentar con parámetros.
- Investigación en conversión de voz: servir como caso de estudio de adaptación de RVC a un dominio de nicho con pocos datos (414 canciones, 20 épocas), útil para comparar estrategias de entrenamiento y retrieval.
- Prototipado rápido de contenido audiovisual: generar pistas vocales de estilo hua'er para vídeos, podcasts o piezas cortas, con la ventaja de que el modelo es ligero (55 MB) y la inferencia cabe en una GPU de 6 GB.
- Experimentación con estilos regionales: el pipeline permite entrenar variantes (Hezhou, Taomin, Ningxia) reutilizando la misma base RVC y el mismo flujo de preprocesado documentado.
- Integración en herramientas de edición de audio: la inferencia por CLI permite automatizar conversiones por lotes en pipelines de postproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card incluye únicamente una evaluación cualitativa del autor:

| Registro vocal | Valoracion | Descripcion |
|---|---|---|
| Registro agudo | Deficiente | Distorsion notable e inestabilidad de tono en notas altas |
| Registro medio | Media | Rendimiento mediocre; reproduccion de timbre insuficiente |

Problemas conocidos declarados por el autor: inestabilidad de tono en el registro agudo con tendencia a desafinar, y convergencia incompleta por entrenamiento insuficiente (20 épocas frente a las 100–200 recomendadas).

## Requisitos de hardware

- VRAM estimada para inferencia: 6 GB o más, según la recomendación explícita de la model card (GPU NVIDIA).
- GPU recomendadas: cualquier NVIDIA con 6 GB+ de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con 6 GB+ de VRAM (por ejemplo, gama RTX xx60 en adelante), aunque no se detallan modelos exactos.
- Opciones de despliegue: WebUI Gradio incluida en RVC (`webui.py`, puerto 7865), scripts `.bat` de instalación y arranque, e inferencia por CLI (`infer/cli.py`). Dependencias clave: PyTorch con CUDA 11.8, fairseq, faiss-cpu, onnxruntime-gpu, librosa 0.9.2, praat-parselmouth, entre otras.
- Latencia y throughput: no disponibles; el autor afirma soporte de inferencia en tiempo real sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Frecuencia | Licencia | Estado |
|---|---|---|---|---|---|
| huaer-render (este) | RVC v2 (HuBERT + RMVPE + HiFi-GAN) | 55 MB (`.pth`) | 40 kHz | MIT | Beta, no convergido |
| lj1995/VoiceConversionWebUI (base) | RVC | no disponible | no disponible | no disponible | Modelo base de referencia |
| RVC-Project/Retrieval-based-Voice-Conversion-WebUI | RVC (framework) | no disponible | configurable | MIT (repositorio) | Framework de código abierto |
| Modelos de conversión de voz comerciales (p. ej. servicios de clonación) | propietaria | no disponible | variable | propietaria | Comercial |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única referencia directa es el modelo base `lj1995/VoiceConversionWebUI` del que deriva.

## Limitaciones y advertencias

- Estado beta y convergencia incompleta: solo 20 épocas de entrenamiento; el autor recomienda 100–200 para mejorar el rendimiento.
- Calidad deficiente en el registro agudo: distorsión e inestabilidad de tono, justo en la zona donde el hua'er es más característico (hasta E5).
- Timbre insuficiente en el registro medio: la reproducción del timbre no alcanza el nivel esperado.
- Sesgos de datos: entrenado con 414 canciones de hua'er del noroeste de China; puede no generalizar a otras variantes regionales, estilos vocales o idiomas.
- Riesgo de alucinación sonora: al ser un modelo generativo de audio, puede producir artefactos, notas espurias o desafinaciones no presentes en la entrada.
- Restricciones de licencia: MIT permite uso comercial, pero las grabaciones de entrenamiento y las voces clonadas pueden estar sujetas a derechos de autor y derechos de imagen; el usuario debe verificar la procedencia de los datos.
- Requisitos de entorno: depende de un stack RVC con versiones concretas (librosa 0.9.2, CUDA 11.8, fairseq); la instalación puede ser frágil fuera de Windows (los scripts son `.bat`).
- Sin soporte de texto ni de tareas de lenguaje: no debe evaluarse como un LLM ni usarse para generación de texto, código o razonamiento.
- Documentación incompleta: no hay pipeline_tag asignado, ni parámetros totales, ni benchmarks cuantitativos; la validación es únicamente cualitativa y del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iiang/huaer-render
- Modelo base (RVC): https://huggingface.co/lj1995/VoiceConversionWebUI
- Generador preentrenado `f0G40k.pth`: https://huggingface.co/lj1995/VoiceConversionWebUI/blob/main/f0G40k.pth
- Discriminador preentrenado `f0D40k.pth`: https://huggingface.co/lj1995/VoiceConversionWebUI/blob/main/f0D40k.pth
- Repositorio RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- WebUI local (tras arranque): http://localhost:7865
