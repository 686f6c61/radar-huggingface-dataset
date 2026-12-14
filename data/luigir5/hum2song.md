# luigir5/hum2song

## Resumen

hum2song es un codificador de contornos melódicos disenado para la tarea de query-by-melody (busqueda musical por melodia tarareada, silbada o cantada). Lo desarrolla Luigi Rivolta y se publica bajo licencia CC BY 4.0. El modelo resuelve un problema concreto: dada una consulta de audio donde el usuario tararea o silba una melodia, obtener una representacion vectorial que permita recuperar la cancion original por similitud de coseno, ignorando por completo la letra y el timbre.

La arquitectura es una red neuronal convolucional seguida de un transformer pre-norm de 6 capas (d=256, 4 cabezas) con pooling de atencion enmascarado, que produce un unico vector L2-normalizado de 256 dimensiones. El modelo es muy ligero, con aproximadamente 5,2 millones de parametros, y comparte una sola torre tanto para consultas como para canciones. La entrada es un contorno de pitch (F0) normalizado por tonalidad con indicador de sonoridad a tramas de 20 ms.

Es relevante porque aborda una limitacion documentada en la literatura: los datos sinteticos de silbidos y canto con letra incorrecta no transfieren bien a consultas reales. El paper asociado (arXiv:2610.25371) demuestra que el modelo entrenado con datos reales supera a generaciones de datos sinteticos, y publica resultados sobre el benchmark MLEnd de silbidos reales. El repositorio incluye dos variantes: E2b (modelo principal para recuperacion abierta) y un fine-tune cerrado sobre 8 canciones concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN front-end + transformer pre-norm de 6 capas (d=256, 4 cabezas) con masked attention pool |
| Parametros totales | ~5,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada variable por tramas de 20 ms; sin limite fijo documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa texto ni letra; opera sobre pitch) |
| Licencia | CC BY 4.0 (pesos); codigo segun repositorio GitHub |
| Formato de pesos | safetensors y .pt (PyTorch) |

## Arquitectura y entrenamiento

La entrada es un contorno de pitch normalizado por tonalidad mas una bandera de sonoridad, muestreado a tramas de 20 ms. Un front-end convolucional reduce a la mitad la tasa de tramas; a continuacion, un transformer pre-norm de 6 capas (dimension 256, 4 cabezas de atencion) y un pooling de atencion enmascarado producen un unico vector L2-normalizado de 256 dimensiones. El modelo emplea una sola torre compartida entre consultas y canciones, lo que permite comparar ambas mediante similitud de coseno.

El entrenamiento de E2b se realiza en dos fases: primero con InfoNCE simetrico sobre pares hum-to-MIDI de HumTrans, y despues con la perdida CLEWS (Serra et al.) sobre ventanas cover-to-original de CHAD. El F0 de las consultas se extrae con RMVPE; para silbidos se usa un rastreador de picos espectrales. El fine-tune cerrado parte de E2b y aplica InfoNCE con enmascaramiento de misma cancion sobre pares whistle-to-hum y hum-to-hum de MLEnd Hums and Whistles (solo los 136 interpretes de entrenamiento), durante 300 pasos con LR 3e-5. Los interpretes de train, validacion y test son disjuntos, pero las tres particiones usan las mismas 8 canciones. No se distribuye audio ni datasets con el modelo.

## Capacidades

- Extraccion de embeddings de contorno melodico: convierte un contorno de pitch (F0) en un vector de 256 dimensiones L2-normalizado.
- Recuperacion por melodia (query-by-humming, query-by-whistling, query-by-singing): comparacion por similitud de coseno entre consulta y melodia vocal de canciones.
- Invariancia a letra y timbre: el modelo no recibe texto ni caracteristicas timbricas, solo pitch y sonoridad.
- Normalizacion por tonalidad: la representacion es invariante a la tonalidad de la consulta.
- Soporte de consultas con letra incorrecta o sin sentido (el paper lo evalua explicitamente).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica (no procesa lenguaje natural).

## Casos de uso

- Busqueda musical por tarareo en aplicaciones de consumo: el usuario tararea un fragmento y el sistema recupera la cancion original comparando el embedding de la consulta con los embeddings precalculados de las melodias vocales del catalogo.
- Identificacion de canciones en bibliotecas personales: indexar las melodias vocales de la coleccion del usuario y permitir busquedas por silbido o canto sin necesidad de metadatos ni letras.
- Sistemas de recomendacion basados en melodia: usar el vector de 256 dimensiones como caracteristica para calcular similitud melodica entre canciones y generar recomendaciones.
- Investigacion en music information retrieval (MIR): servir como baseline reproducible para experimentos de query-by-melody, con pesos publicados y benchmark sobre MLEnd.
- Herramientas de anotacion musical: alinear consultas tarareadas con grabaciones de referencia para asistir en tareas de etiquetado de melodia.
- Deteccion de versiones y covers: comparar la melodia vocal de una grabacion con la de una version cover para identificar correspondencias, aprovechando el entrenamiento con pares cover-to-original de CHAD.
- Prototipos de karaoke o afinacion: extraer el contorno melodico de una interpretacion y compararlo con la melodia de referencia para evaluar la fidelidad del tarareo.

## Benchmarks y rendimiento

Resultados del paper sobre el benchmark MLEnd (interpretes de test, 339 silbidos reales de 26 interpretes, recuperacion whistle-to-hums sobre 8 canciones; azar top-1 = 0,125). Intervalos de confianza al 95 % por bootstrap sobre clips.

| Modelo | Top-1 | Top-3 |
|---|---|---|
| E2b (zero-shot) | 0,631 [0,581; 0,681] (214/339) | 0,770 |
| Whistle closed-set fine-tune | 0,673 [0,622; 0,723] (228/339) | 0,820 |

Resultados de E2b sobre tarareos:

| Benchmark | Top-1 | Top-10 |
|---|---|---|
| HumTrans test | 0,996 | 1,000 |
| MIR-QBSH (4.431 consultas, 48 canciones MIDI) | 0,949 | 0,990 |

Los intervalos por bootstrap sobre interpretes son amplios (E2b [0,500; 0,753]; fine-tune [0,536; 0,801]). El fine-tune es de conjunto cerrado sobre canciones conocidas y no constituye una afirmacion sobre canciones nuevas. La mejor ejecucion con datos sinteticos de codigo abierto alcanzo 0,619 (diferencia pareada -0,012, IC 95 % [-0,038; +0,015]).

## Requisitos de hardware

- VRAM estimada: minima, dado que el modelo tiene ~5,2 M de parametros (del orden de decenas de MB en precision completa); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; tambien funciona en CPU, como muestra el ejemplo de uso de la model card.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: el modelo se carga mediante el paquete `training/` del repositorio GitHub (`load_checkpoint`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros codificadores de contorno melodico en la informacion disponible. El paper compara el modelo con generaciones de datos sinteticos (silbidos fisicos, modelo musical neuronal comercial y canto neuronal de codigo abierto con DDSP), pero no con modelos alternativos de recuperacion por melodia. Datos comparativos: no disponible.

## Limitaciones y advertencias

- Los datos sinteticos no transfirieron: tres generaciones de silbidos sinteticos y canto con letra incorrecta mejoraron la recuperacion sobre consultas sinteticas pero nunca superaron a E2b sobre silbidos reales. Las consultas reales son el paso que falta.
- El benchmark de silbidos reales solo tiene 8 canciones e interpretes aficionados, con una sola semilla por ejecucion; los intervalos por bootstrap sobre interpretes son amplios.
- El fine-tune de silbidos esta ajustado a las 8 canciones de MLEnd; para recuperacion abierta debe usarse E2b.
- El modelo es solo de melodia: no puede usar letra, y las canciones sin melodia vocal clara son dificiles.
- Riesgo de sesgo: el benchmark se limita a interpretes aficionados y a un conjunto reducido de canciones, por lo que el rendimiento en catalogos amplios y profesionales no esta caracterizado.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribucion; el codigo se rige por los terminos del repositorio GitHub.
- No se distribuye audio ni datasets con el modelo; deben verificarse los terminos de HumTrans, CHAD y MLEnd antes de su reutilizacion.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luigir5/hum2song
- Paper (arXiv:2610.25371): https://arxiv.org/abs/2610.25371
- Codigo en GitHub: https://github.com/luiginotmario/hum2song
