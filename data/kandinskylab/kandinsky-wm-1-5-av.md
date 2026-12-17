# kandinskylab/Kandinsky-WM-1.5-AV

## Resumen

Kandinsky WM 1.5 AV es un modelo de mundo (world model) generativo de vídeo especializado en conducción autónoma, desarrollado por KandinskyLab. Adapta el backbone de vídeo preentrenado de Kandinsky 6.0 Video Lite a escenas de carretera, empleando un transformer de difusión latente para vídeo, el VAE de HunyuanVideo y codificadores de texto Qwen y CLIP. Su propósito es generar metraje sintético de conducción para investigación en Physical AI, con énfasis en movimiento plausible de vehículos, geometría de la vía e interacciones tanto rutinarias como poco frecuentes.

El modelo se entrenó con flow matching sobre clips de cinco segundos de tráfico, maniobras y colisiones en distintas carreteras, condiciones meteorológicas e iluminación, seguido de ajuste fino con corrección parcial de la dirección de denoising predicha y fusión de modelos especializados. El repositorio agrupa cuatro checkpoints (Base AV, UCPE, AR y Multireference) que cubren image-to-video, continuación de vídeo, control explícito de cámara, continuación autorregresiva y generación entre dos fotogramas de referencia.

La relevancia actual radica en la escasez de datos reales etiquetados para conducción autónoma, especialmente en escenarios raros o peligrosos (colisiones, maniobras evasivas). Un world model capaz de generar vídeo condicionado por trayectorias de cámara calibradas permite aumentar datasets de entrenamiento y validar percepciones en simulación con control geométrico preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión latente para vídeo (latent video diffusion transformer) con VAE de HunyuanVideo y codificadores de texto Qwen y CLIP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de generación de aproximadamente 5 segundos a 24 fps; AR opera en ventanas de 16 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de difusión latente para vídeo que reutiliza el backbone de Kandinsky 6.0 Video Lite, combinado con el VAE de HunyuanVideo para codificar y decodificar vídeo en el espacio latente y con codificadores de texto Qwen y CLIP para el condicionamiento textual. El entrenamiento emplea flow matching sobre clips de cinco segundos que cubren tráfico, maniobras y colisiones en diversas carreteras, condiciones meteorológicas e iluminación. Posteriormente se aplica un ajuste fino con corrección parcial de la dirección de denoising predicha y una fusión de modelos especializados.

La familia incluye cuatro checkpoints con modos de generación diferenciados: Base AV (image-to-video y continuación de vídeo con prompts textuales o temporizados), UCPE (condicionamiento por texto, imagen o vídeo con trayectoria de cámara calibrada), AR (continuación autorregresiva con trayectoria calibrada o conducción en vivo mediante teclado) y Multireference (generación del primer al último fotograma a lo largo de una trayectoria de cámara calibrada). La resolución objetivo es 768×512 a 24 fps para clips cortos, y el modo AR extiende la escena en ventanas sucesivas de 16 fotogramas aceptando poses de cámara desde un fichero de trayectoria o desde la demo de teclado.

## Capacidades

- Generación de vídeo image-to-video y continuación de vídeo a partir de un prefijo de imagen o vídeo.
- Prompts textuales con asignación de distintos prompts a distintas ventanas temporales.
- Control explícito de cámara mediante trayectorias calibradas (UCPE, AR y Multireference).
- Continuación autorregresiva de escenas en ventanas sucesivas de 16 fotogramas.
- Conducción interactiva en vivo mediante la demo de teclado en el modo AR.
- Generación entre dos fotogramas de referencia (first-to-last-frame) siguiendo una trayectoria de cámara calibrada.
- Generación de escenas de conducción rutinarias y poco frecuentes: intersecciones con colisión, conducción nocturna bajo lluvia, adelantamientos de motocicletas, apertura de puertas de vehículos.
- Condicionamiento multimodal: texto, imagen o vídeo según el checkpoint.

## Casos de uso

- Aumento de datos para percepción en conducción autónoma: generar clips sintéticos de escenarios raros (colisiones en intersecciones, adelantamientos peligrosos, apertura de puertas) para entrenar detectores y modelos de predicción de trayectorias donde los datos reales son escasos.
- Simulación con control geométrico de cámara: usar UCPE o AR con trayectorias calibradas para producir vídeo coherente con una trayectoria de ego-vehículo concreta, útil para validar algoritmos de planificación en bucle cerrado.
- Evaluación de sistemas de percepción en condiciones adversas: generar secuencias nocturnas con lluvia o distintas iluminaciones para medir la robustez de modelos de detección y segmentación.
- Generación de vídeo entre dos fotogramas de referencia: con Multireference, interpolar una maniobra completa entre un estado inicial y uno final conocidos, útil para reconstruir secuencias de entrenamiento a partir de fotogramas clave.
- Investigación en Physical AI y world models: servir como banco de pruebas para estudiar la plausibilidad física de movimientos de vehículos y la consistencia temporal de interacciones en escenas de tráfico.
- Prototipado interactivo de escenarios: la demo de teclado del modo AR permite a investigadores explorar escenarios de conducción en tiempo real para diseñar casos de prueba antes de llevarlos a simulación formal.
- Generación de material para formación y comunicación técnica: crear clips ilustrativos de maniobras y situaciones de riesgo para documentación de sistemas ADAS o formación de evaluadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 77,6 GB e incluye cuatro checkpoints; el espacio en disco necesario para descargar la familia completa es de al menos 78 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño del repositorio y el uso de un transformer de difusión latente con VAE de HunyuanVideo, se espera que la inferencia requiera GPU de gama alta, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que los checkpoints se ejecutan con sus pipelines nativos de diffusers mediante los quickstarts del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card cita Kandinsky 6.0 Video Lite como backbone preentrenado del que deriva este modelo, pero no ofrece comparativas cuantitativas con otras familias de world models para conducción autónoma.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, por lo que el uso comercial queda sin garantía hasta que el autor la publique.
- Idiomas soportados no disponibles: no se detalla el soporte multilingüe de los prompts, aunque los codificadores de texto son Qwen y CLIP.
- Los clips cortos están orientados a aproximadamente cinco segundos a 768×512 y 24 fps; escenas más largas requieren el modo autorregresivo AR en ventanas de 16 fotogramas, con el posible riesgo de deriva acumulada entre ventanas.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir geometría de vía o movimientos de vehículos físicamente implausibles; la model card enfatiza la plausibilidad, pero no cuantifica tasas de fallo.
- Orientado específicamente a escenas de conducción: no está pensado para otros dominios de vídeo.
- El control de cámara requiere trayectorias calibradas; trayectorias mal calibradas degradarán la coherencia geométrica de la generación.
- Repositorio de 77,6 GB con cuatro checkpoints: el coste de almacenamiento y descarga es elevado para entornos con recursos limitados.
- Descargas registradas: 0 en el momento de la consulta, lo que indica un modelo recién publicado y con poca validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-WM-1.5-AV
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-wm-1.5
- Quickstart Base AV: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/base_av/README.md
- Quickstart UCPE: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/ucpe/README.md
- Quickstart AR y demo de teclado: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/ar/README.md
- Quickstart Multireference: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/multireference/README.md
- Ejemplos y convenciones de coordenadas: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/examples/README.md
- Informe técnico de Kandinsky 6.0 Video (arXiv): https://arxiv.org/abs/2610.05608
- Sitio web de KandinskyLab: https://kandinskylab.ai/
- Artículo en Habr: https://habr.com/ru/companies/sberbank/articles/1110862
