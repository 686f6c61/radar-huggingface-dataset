# AfterlightHDHR/maigen

## Resumen

maigen es un generador automatico de chartas para el juego de ritmo maimai, desarrollado por AfterlightHDHR. Se trata de un fine-tune del modelo Mapperatorinator v32-mini, un transformer encoder-decoder de 55,8 millones de parametros originalmente disenado para generar beatmaps de osu!, adaptado aqui para producir archivos `maidata.txt` en formato simai reproducibles en simuladores como MajdataPlay y AstroDX.

El modelo recibe como entrada audio (log-mel a 16 kHz) junto con el nivel y la dificultad deseados, y opcionalmente un mapa de osu! de la misma cancion para aprovechar su rejilla de timing. La salida es una charta jugable con notas, botones, zonas tactiles, formas de slide, duraciones y esperas, etiquetada automaticamente como generada por IA.

Es relevante como ejemplo de adaptacion de un modelo de generacion musical estructurada a un dominio muy especifico mediante vocabulario extendido y fine-tuning por capas, aunque su calidad es deliberadamente limitada (entrenado en una unica GPU RTX 3050 de portatil) y su licencia restringe la redistribucion de las chartas generadas. No esta afiliado a SEGA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (osuT5 de Mapperatorinator v32-mini) |
| Parametros totales | 55,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo audio-a-secuencia, no linguistico) |
| Licencia | maigen-openrail-m (licencia personalizada, ver LICENSE) |
| Formato de pesos | `model.pt` (PyTorch) y `new.json` |
| Entrada de audio | log-mel a 16 kHz |
| Modelo base | OliBomby/Mapperatorinator-v32-mini |
| Tamano del repo | 0,2 GB |
| Libreria | pytorch |

## Arquitectura y entrenamiento

maigen reutiliza la arquitectura osuT5 del proyecto Mapperatorinator: un transformer encoder-decoder que procesa audio como espectrograma log-mel a 16 kHz en el encoder y genera secuencias de tokens en el decoder. El vocabulario preentrenado se conserva integro y se le anaden tokens especificos de maimai (tipos de nota, botones, zonas tactiles, formas de slide, duraciones, esperas y condiciones de nivel, dificultad y modo DX/STD) tanto en el embedding del decoder como en la cabeza de salida.

El entrenamiento se realizo en dos fases: primero una sonda lineal (linear probe) y despues un fine-tuning progresivo en el que el encoder permanece congelado, los tokens nuevos aprenden primero y finalmente se descongela el decoder, con `torch.compile` aplicado al decoder. Todo el entrenamiento se llevo a cabo en una unica GPU RTX 3050 de portatil, lo que explica las limitaciones de calidad declaradas por el autor. La generacion emplea un muestreo en dos pasadas: cadenas de borrador que planifican la densidad por ventana y una pasada final que sigue ese plan, complementado con filtros de jugabilidad (evitar momentos de tres o mas manos y notas sobre la liberacion de un hold).

## Capacidades

- Generacion de chartas de maimai completas en formato `maidata.txt` (simai) a partir de audio.
- Control de nivel (por ejemplo 13, 14.7 para 14+) y de dificultad segun el slot simai (2 Basic a 6 Re:Master).
- Condicionamiento por modo DX o STD.
- Uso opcional de un mapa de osu! de la misma cancion para mejorar la rejilla de timing; sin el, el modelo estima el BPM por si mismo.
- Planificacion de densidad mediante muestreo en dos pasadas con cadenas de borrador.
- Filtros de jugabilidad integrados para evitar patrones injugables.
- Etiquetado automatico de cada charta con `&des=maigen (AI generated, not for public upload)`.
- No soporta tool calling, agentes, vision ni audio de entrada distinto al condicionamiento musical.

## Casos de uso

- Generacion de chartas de practica para simuladores: un jugador puede producir una charta jugable de una cancion propia para MajdataPlay o AstroDX indicando nivel y dificultad, sin necesidad de chartista.
- Prototipado rapido de niveles: un disenador puede obtener un borrador de charta y refinarlo manualmente, usando la salida como punto de partida estructural.
- Investigacion en generacion musical estructurada: sirve como caso de estudio de adaptacion de un modelo osu! a otro dominio mediante extension de vocabulario y fine-tuning por capas.
- Docencia y proyectos de curso: el propio autor lo desarrollo como proyecto academico, y su pipeline de entrenamiento reproducible en una GPU de consumo lo hace util para ensenar fine-tuning de transformers audio-a-secuencia.
- Analisis de timing y rejilla: con un mapa de osu! de la misma cancion, el modelo alinea la rejilla y produce chartas con mejor sincronia, util para estudiar alineacion audio-estructura.
- Generacion de variantes por dificultad: a partir de un mismo audio se pueden producir versiones Basic, Master o Re:Master cambiando el slot, lo que permite comparar densidades y patrones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una herramienta `tools/score.py` para evaluar contra Masters reales en conjuntos de validacion, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 55,8 millones de parametros el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se especifica una cifra exacta.
- GPU de entrenamiento documentada: una unica RTX 3050 de portatil.
- GPU recomendadas para inferencia: cualquier GPU consumer moderna (RTX 3050 o superior) deberia ser suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, segun el propio autor entreno en una RTX 3050.
- Opciones de despliegue: scripts propios `mai.py` sobre PyTorch, requiriendo el codigo de Mapperatorinator (`osuT5`) clonado aparte. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maigen | 55,8 M | maimai (simai) | no disponible | maigen-openrail-m | Hugging Face |
| Mapperatorinator v32-mini | 55,8 M | osu! beatmaps | no disponible | no disponible | GitHub / Hugging Face |
| Otros generadores de chartas de ritmo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad declarada por el autor: "jugable, suena a chartista novato"; no supera ese nivel.
- Entrenado en una unica RTX 3050 de portatil, con datos limitados: no genera slides lentos, pocos giros, los buildups son mediocres y los niveles quedan aproximadamente 0,5 por debajo de lo indicado.
- Sin un mapa de osu! de la misma cancion, el timing empeora porque el modelo debe adivinar la rejilla de BPM.
- Las chartas generadas no se pueden subir a Majdata, packs de chartas ni presentar como hechas a mano; la licencia de pesos lo prohibe.
- La etiqueta `&des=maigen (AI generated, not for public upload)` no debe eliminarse.
- No es posible jugar las chartas en la recreativa real; solo en simuladores.
- El modelo se distribuye "tal cual", sin garantia, con clausula de indemnizacion (seccion 13 de la licencia).
- No afiliado ni respaldado por SEGA; maimai y sus chartas oficiales pertenecen a SEGA.
- Los datos de entrenamiento no se incluyen en el repositorio.
- No se documentan sesgos linguisticos ni de otro tipo, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfterlightHDHR/maigen
- Repositorio de codigo maigen: https://github.com/Afterlight0338/maigen
- Licencia del modelo: LICENSE (en el repositorio de Hugging Face)
- Licencia del codigo: https://github.com/Afterlight0338/maigen/blob/main/LICENSE
- Mapperatorinator (modelo base y codigo osuT5): https://github.com/OliBomby/Mapperatorinator
- Modelo base en Hugging Face: OliBomby/Mapperatorinator-v32-mini
