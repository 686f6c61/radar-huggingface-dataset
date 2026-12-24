# kandinskylab/Kandinsky-WM-1.5-AV

## Resumen

Kandinsky WM 1.5 AV es un modelo de generacion de video orientado a conduccion autonoma, publicado por KandinskyLab (vinculado a Sberbank). Se trata de un world model que adapta el backbone de video preentrenado de Kandinsky 6.0 Video Lite a escenas de carretera, generando video sintetico de conduccion para investigacion en Physical AI. El enfasis esta en la plausibilidad del movimiento de vehiculos, la geometria de la via y las interacciones en escenarios tanto rutinarios como raros.

Arquitectonicamente es un diffusion transformer de video en espacio latente, que combina un VAE de HunyuanVideo con codificadores de texto Qwen y CLIP. El repositorio agrupa cuatro checkpoints: Base AV (image-to-video y continuacion con prompts temporizados), UCPE (condicionamiento por texto, imagen o video con trayectoria de camara calibrada), AR (continuacion autorregresiva con trayectoria calibrada o control en vivo) y Multireference (generacion entre primer y ultimo fotograma).

Los modelos de clip corto apuntan a unos cinco segundos a 768x512 y 24 fps. El checkpoint AR extiende la escena en ventanas sucesivas de 16 fotogramas y acepta poses de camara desde archivo de trayectoria o desde una demo de teclado. El tamano del repositorio es de 77,6 GB y el modelo se distribuye bajo la libreria `kandinsky-wm` con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de video en espacio latente (flow matching); VAE de HunyuanVideo; codificadores de texto Qwen y CLIP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por ventanas de 16 fotogramas en modo AR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kandinsky WM 1.5 AV parte del backbone de video de Kandinsky 6.0 Video Lite y lo adapta a escenas viales. El modelo es un diffusion transformer sobre representaciones latentes de video, con VAE de HunyuanVideo para la compresion temporal y espacial y con codificadores Qwen y CLIP para el condicionamiento textual. El entrenamiento emplea flow matching, seguido de un ajuste fino con correccion parcial de la direccion de denoising predicha y fusion de modelos especializados.

El checkpoint Base AV se adapto sobre clips de cinco segundos con trafico, maniobras y colisiones en distintos tipos de carretera, condiciones meteorologicas e iluminacion. Acepta un prefijo de imagen o video y permite asignar prompts distintos a ventanas temporales diferentes. La familia incorpora ademas control explicito de camara, continuacion autorregresiva en ventanas de 16 fotogramas y generacion entre dos fotogramas de referencia. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video de conduccion a partir de una imagen (image-to-video) o de un prefijo de video.
- Continuacion de video con prompts temporizados, es decir, instrucciones distintas por ventana de tiempo.
- Control explicito de camara mediante trayectorias calibradas.
- Generacion autorregresiva de clips de 16 fotogramas, con extension progresiva de la escena.
- Control en tiempo real de la trayectoria mediante demo de teclado.
- Generacion entre primer y ultimo fotograma (interpolacion condicionada por camino de camara calibrado).
- Sintesis de maniobras, colisiones y escenarios raros de trafico en condiciones variadas de clima e iluminacion.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, vision general fuera del dominio vial ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de datos sinteticos para entrenamiento de percepcion y planificacion en conduccion autonoma: el checkpoint Base AV produce clips de cinco segundos a 768x512 y 24 fps con maniobras y colisiones etiquetables, utiles para aumentar datasets reales en escenarios raros.
- Simulacion de escenarios de riesgo: la generacion entre primer y ultimo fotograma del checkpoint Multireference permite construir trayectorias controladas hacia una situacion de colision o de maniobra evasiva, con la trayectoria de camara fijada por el usuario.
- Evaluacion de sistemas de conduccion en condiciones meteorologicas adversas: el modelo se entreno con clips en lluvia, noche y distintas iluminaciones, por lo que sirve para probar robustez de un stack ante entradas sinteticas de esas condiciones.
- Continuacion de video largo para pruebas de navegacion: el checkpoint AR, con ventanas de 16 fotogramas y trayectoria de camara calibrada, permite extender un recorrido de forma autorregresiva sin recomputar el clip completo.
- Prototipado interactivo de politicas de conduccion: la demo de teclado del checkpoint AR permite a investigadores recorrer una escena generada en vivo y observar la respuesta del world model ante cambios de trayectoria.
- Benchmarking de modelos de video en dominio vial: al estar disponibles los cuatro checkpoints en un mismo repositorio y con configuraciones de inferencia nativas, sirve como referencia reproducible para comparar metodos de condicionamiento por camara o por prompts temporizados.
- Aumento de datos para deteccion de peatones, motocicletas y maniobras de apertura de puertas: la model card muestra ejemplos de adelantamiento de motocicleta y apertura de puerta de coche, escenarios dificiles de capturar en volumen en datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 77,6 GB, lo que sugiere un modelo pesado para inferencia en local; no hay datos oficiales de parametros totales ni de VRAM requerida.
- No se especifican GPU recomendadas ni minimos en la model card.
- No hay informacion sobre si cabe en GPUs de consumo; dado el tamano del repositorio, es improbable que quepa en tarjetas con menos de 24 GB en precision nativa sin cuantizacion.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el modelo usa la libreria propietaria `kandinsky-wm` y se integra con diffusers segun las etiquetas.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky WM 1.5 AV | Diffusion transformer de video en latente | no disponible | clips de ~5 s, ventanas AR de 16 fotogramas | no disponible | Hugging Face (kandinskylab) |
| Kandinsky 6.0 Video Lite | Backbone de video base | no disponible | no disponible | no disponible | no disponible |
| Alternativas genericas de video (p. ej. Wan, CogVideoX) | Diffusion transformer de video | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos similares concretos.

## Limitaciones y advertencias

- La licencia no esta especificada en el repositorio, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar con el autor antes de integrarlo en produccion.
- No hay informacion sobre sesgos del dataset de entrenamiento, composicion geografica ni idiomas; el dominio parece limitado a escenas viales rusas o europeas, sin confirmacion.
- Riesgo de alucinacion: como modelo generativo de video, puede producir geometrias viales y movimientos fisicamente plausibles pero incorrectos; no debe usarse como simulador fisico de alta fidelidad sin validacion.
- El horizonte temporal es corto: los clips base son de unos cinco segundos y la extension autorregresiva se hace en ventanas de 16 fotogramas, lo que puede acumular deriva en escenas largas.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware limitado no esta soportado directamente.
- El numero de descargas es muy bajo (1) y la fecha de creacion reciente (2026-11-26), por lo que se trata de un lanzamiento inicial con poca validacion externa.
- No hay benchmarks publicados que permitan verificar el rendimiento frente a alternativas.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-WM-1.5-AV
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-wm-1.5
- Articulo en Habr (Sberbank): https://habr.com/ru/companies/sberbank/articles/1110862
- Informe tecnico de Kandinsky 6.0 Video: https://arxiv.org/abs/2610.05608
- Quickstart Base AV: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/base_av/README.md
- Quickstart UCPE: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/ucpe/README.md
- Quickstart AR: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/ar/README.md
- Quickstart Multireference: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/src/multireference/README.md
- Ejemplos y convenciones de coordenadas: https://github.com/kandinskylab/kandinsky-wm-1.5/blob/main/examples/README.md
