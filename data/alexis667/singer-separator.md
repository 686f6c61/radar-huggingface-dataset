# alexis667/singer-separator

## Resumen

Singer Separator es un proyecto de separacion de fuentes de audio orientado a **una voz cantante concreta**: permite entrenar un separador personalizado a partir de grabaciones en _solo_ de un interprete, sin necesidad de disponer de duetos reales. Lo publica el usuario alexis667 (repositorio asociado en GitHub: alexnik667/singer-separator) como una receta de entrenamiento y no como un paquete de pesos preentrenados.

El modelo se basa en una arquitectura **Mel-Band RoFormer** (arXiv:2310.01809) que se afina sobre mezclas sinteticas generadas al vuelo: cada fuente recibe una degradacion aleatoria (filtro paso bajo entre 3 y 16 kHz, reverberacion, ecualizacion), de modo que el separador aprende a identificar el timbre de la voz y no las condiciones de la grabacion. El autor describe dos modos de operacion, **duet mode** y **crowd mode**, con un numero creciente de voces durante el entrenamiento.

La relevancia actual es practica: la separacion de voz cantada en produccion musical, karaoke, remezclas o limpieza de grabaciones de directo suele fallar con separadores genericos cuando el objetivo es un interprete especifico, y este proyecto propone entrenar uno propio en una tarde con una GPU NVIDIA. La ficha se publica sin pesos en la pagina de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con banda mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana de procesado no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma; el proyecto menciona voz cantada y habla) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card (no se publican pesos; se generan tras el entrenamiento del usuario) |

## Arquitectura y entrenamiento

El modelo es un **Mel-Band RoFormer**, una variante de RoFormer que descompone la senal en bandas mel y aplica atencion rotatoria por banda, orientada a separacion musical. El proyecto parte de la implementacion de ZFTurbo / Music-Source-Separation-Training (MIT), basada a su vez en lucidrains / BS-RoFormer, y afina el modelo base KimberleyJSN / melbandroformer (MIT).

El entrenamiento no utiliza duetos reales: se construyen mezclas sinteticas a partir de grabaciones en solo del cantante objetivo. En **duet mode**, la voz objetivo se mezcla contra uno o pocos companeros; en **crowd mode**, contra 1 a N voces distintas (otras voces cantadas o habla) con posible ruido de sala o de publico, y el numero de voces se incrementa progresivamente durante el entrenamiento. Ademas, cada fuente sufre una degradacion aleatoria independiente: filtro paso bajo entre 3 kHz y 16 kHz, reverberacion y ecualizacion. No se mencionan datos sobre numero de tokens, horas de audio, uso de RLHF o DPO, ni innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.).

El proyecto se instala desde Pinokio (boton "Download from URL" con el repositorio de GitHub) y requiere una GPU NVIDIA. La pagina de Hugging Face no contiene pesos.

## Capacidades

- Separacion de voz cantada dirigida a un interprete concreto tras entrenamiento.
- Modo dueto: aisla al cantante objetivo frente a uno o varios companeros.
- Modo multitud: aisla al cantante objetivo frente a 1 a N voces simultaneas (cantadas o habla) con ruido opcional de sala o publico.
- Robustez frente a variaciones de calidad de grabacion (filtro paso bajo, reverberacion, ecualizacion) gracias al protocolo de degradacion sintetica.
- Flujo de audio-a-audio (pipeline `audio-to-audio`).
- Instalador automatizado mediante Pinokio.
- Aislamiento de la voz de un cantante en mezclas densas.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes: es un modelo exclusivamente de audio.

## Casos de uso

- **Karaoke personalizado**: entrenar el separador con la voz en solo del cantante que interese y aplicarlo a sus grabaciones con acompanamiento para aislar la voz y generar una pista instrumental.
- **Extraccion de voz en duetos**: con el modo dueto, separar la voz de un interprete concreto en grabaciones donde canta junto a uno o varios companeros, util para remezclas o archivo.
- **Limpieza de directos y grabaciones de publico**: con el modo multitud y ruido de sala o publico, aislar la voz del cantante objetivo en conciertos o grabaciones en directo con interferencia ambiental.
- **Rescate de archivos en baja calidad**: el entrenamiento con paso bajo entre 3 y 16 kHz y reverberacion aleatoria ayuda a separar voces en cintas, grabaciones de baja calidad o material antiguo.
- **Preproduccion y doblaje musical**: aislar la voz de un interprete para reutilizarla en una mezcla nueva o para estudio de interpretacion, sin depender de las partes multipista originales.
- **Investigacion en separacion de fuentes**: usar el pipeline como banco de pruebas para evaluar Mel-Band RoFormer en tareas de separacion dirigida a un hablante o cantante.
- **Integracion en flujos de produccion**: con un modelo entrenado y una GPU NVIDIA, procesar lotes de canciones en un pipeline automatizado de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA requerida segun la model card.
- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamano del modelo).
- GPU recomendadas: no disponible; el proyecto no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible (depende de la configuracion y del modelo Mel-Band RoFormer afinado).
- Opciones de despliegue: instalador de Pinokio con el repositorio de GitHub; pipeline `audio-to-audio` de Hugging Face una vez entrenado el modelo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| alexis667/singer-separator | Separador dirigido (Mel-Band RoFormer afinado) | no disponible | no disponible | MIT | No (se entrenan) |
| KimberleyJSN/melbandroformer | Separador generico (Mel-Band RoFormer) | no disponible | no disponible | MIT | Si (modelo base) |
| ZFTurbo / Music-Source-Separation-Training | Framework de entrenamiento y modelos | no disponible | no disponible | MIT | Si (codigo y modelos) |
| lucidrains / BS-RoFormer | Implementacion de referencia | no disponible | no disponible | MIT | Si (codigo) |

La diferencia principal frente al modelo base es el enfoque en una voz concreta mediante entrenamiento sintetico, frente a la separacion generica de pistas musicales; el precio es que no hay pesos preentrenados y el usuario debe entrenar su propio modelo.

## Limitaciones y advertencias

- La pagina de Hugging Face no contiene pesos: el proyecto es una receta de entrenamiento; no es directamente ejecutable sin entrenar.
- No se documentan resultados de benchmarks; no hay evidencia publicada de calidad objetiva.
- Requiere GPU NVIDIA para el entrenamiento y para la inferencia.
- La calidad del separador depende de la calidad y cantidad de grabaciones en _solo_ del cantante objetivo.
- Solo se debe entrenar con grabaciones cuyos derechos de uso se tengan; la model card lo advierte explicitamente.
- No se especifican sesgos conocidos ni comportamiento del modelo con otros idiomas o estilos de voz distintos del entrenado.
- Riesgo de alucinacion sonora (artefactos o fuga de la voz objetivo) no evaluado en la informacion disponible.
- Licencia MIT, por lo que no hay restricciones adicionales conocidas de uso comercial derivadas de la licencia del propio proyecto; las dependencias (Mel-Band RoFormer, BS-RoFormer) tambien son MIT.

## Enlaces

- Hugging Face: https://huggingface.co/alexis667/singer-separator
- GitHub del proyecto: https://github.com/alexnik667/singer-separator
- Pinokio: https://pinokio.co
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Framework de entrenamiento: https://github.com/ZFTurbo/Music-Source-Separation-Training
- Implementacion de referencia: https://github.com/lucidrains/BS-RoFormer
- Paper Mel-Band RoFormer: https://arxiv.org/abs/2310.01809
