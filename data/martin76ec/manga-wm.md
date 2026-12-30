# martin76ec/manga-wm

## Resumen

`manga-wm` es un experimento de generacion de manga que combina un modelo de mundo JEPA con un renderizador de difusion. Lo desarrolla el usuario de Hugging Face martin76ec y se publica como un primer prototipo funcional, no como un generador de manga listo para uso real. La idea central es que un predictor JEPA (33,7 millones de parametros) prediga en espacio latente como es el siguiente panel a partir de los cuatro paneles anteriores, su disposicion espacial, un embedding opcional de dialogo y una accion latente discreta; despues, un LoRA de rango 64 sobre el MMDiT de Stable Diffusion 3.5 Medium (58,8 millones de parametros entrenables) dibuja ese panel condicionado por los tokens latentes predichos, sin usar prompt de texto.

El modelo se entrena con Manga109-s (87 libros, 81.943 paneles, 74.585 transiciones) y se evalua sobre 8 libros reservados. Los resultados son modestos: la recuperacion del siguiente panel real alcanza un rango mediano de 4 solo cuando se aporta la accion latente inferida del panel verdadero (una cota superior), y las muestras generadas producen paneles de estilo y encuadre plausibles pero no el contenido concreto del siguiente panel real. Es relevante como prueba de concepto de world models en dominios visuales estructurados y como ejemplo de acoplamiento entre un predictor latente y un difusor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor JEPA (transformer de 8 capas) + LoRA sobre MMDiT de SD 3.5 Medium + encoder congelado DINOv2-L |
| Parametros totales | 33,7 M (predictor JEPA) + 58,8 M entrenables (renderer LoRA y proyector); total combinado no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4 paneles previos, codificados como 4 x 64 tokens latentes de 1024 dimensiones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Stability AI Community License + terminos de Manga109-s (`stabilityai-community-and-manga109s-terms`) |
| Formato de pesos | Checkpoints PyTorch pickles (`jepa.pt`, `renderer.pt`) |

## Arquitectura y entrenamiento

El pipeline tiene cuatro componentes. Un encoder de paneles congelado, `facebook/dinov2-large`, recibe cada panel con letterbox sobre fondo blanco a 224 px y agrupa la rejilla de patches en 8x8 tokens de 1024 dimensiones (64 tokens por panel). Un predictor JEPA de 8 capas y 33,7 millones de parametros toma los 64 tokens de los cuatro paneles previos, la disposicion del siguiente panel (posicion y forma), un embedding opcional de dialogo y una accion latente discreta opcional, y devuelve 64 tokens predichos. La accion latente se obtiene con un modelo de dinamica inversa que infiere un codigo de 125 posibles (cuantizacion escalar finita 5x5x5) a partir de cada par de paneles consecutivos. El renderer es un LoRA de rango 64 sobre el MMDiT de SD 3.5 Medium mas un proyector que mapea los 64 tokens JEPA al espacio de tokens de texto del MMDiT; esos tokens se anaden a un prompt vacio y se atienden mediante la atencion conjunta estandar, con classifier-free guidance que contrasta con y sin tokens JEPA.

El entrenamiento se hizo en una sola H200 y consta de cuatro etapas: codificacion de 81.943 paneles con DINOv2-L (64 s), codificacion con el VAE de SD 3.5 a 512 px (10 min), predictor JEPA durante 15 epocas con batch 256 sobre 74.585 transiciones (8 min) y renderer durante 20.000 pasos con batch 16 sobre 74.664 paneles (145 min). Los datos son Manga109-s, con los paneles ordenados mediante una heuristica recursiva de corte de derecha a izquierda y particion por libro (79 de entrenamiento, 8 de validacion). El predictor se entrena solo con perdida de regresion latente, sin termino de pixel, y el renderer mezcla latentes de paneles reales con latentes predichos por el JEPA.

## Capacidades

- Prediccion de transiciones entre paneles de manga en espacio latente, sin prompt de texto.
- Generacion de imagenes con pipeline image-to-image: renderizado de un siguiente panel condicionado por los cuatro anteriores, su disposicion y el dialogo opcional.
- Codificacion de paneles en tokens latentes de 64 posiciones mediante DINOv2-L congelado.
- Inferencia de acciones latentes discretas (125 codigos) para clasificar el tipo de transicion entre paneles.
- Condicionamiento por disposicion del panel (posicion y forma) y por embedding de dialogo opcional.
- Clasificacion y recuperacion del siguiente panel real frente a un conjunto de candidatos del mismo libro.
- No dispone de modelado de texto ni de identidad de personajes; no soporta tool calling ni flujos de agentes.

## Casos de uso

- Prueba de concepto de world models visuales: servir de base para investigar prediccion de transiciones en dominios estructurados como el manga, comparando el rango mediano de recuperacion (27 o 4 segun condicionamiento) frente a baselines como copiar el panel anterior (rango 343).
- Investigacion sobre condicionamiento latente en difusores: el proyector de tokens JEPA al espacio de texto del MMDiT permite estudiar como inyectar senales latentes en modelos de difusion sin prompts textuales.
- Experimentos de dinamica inversa: el codigo de 125 acciones latentes se puede reutilizar para analizar y etiquetar tipos de transicion entre paneles en corpus de manga.
- Generacion de paneles de estilo coherente para estudios academicos: el renderer reproduce forma, tipo de plano y estilo del manga entrenado cuando recibe latentes predichos, util para experimentos de coherencia estilistica.
- Evaluacion comparativa de predictores: la tarea de recuperacion del siguiente panel sobre unos 910 candidatos por libro es un banco de pruebas reutilizable para otros predictores latentes.
- Generacion de bocetos con control estructural: la reconstruccion desde los latentes reales de un panel produce una reconstruccion cercana del original, aprovechable como base para edicion o variacion guiada.

## Benchmarks y rendimiento

Recuperacion del siguiente panel real (rango mediano sobre unos 910 candidatos del mismo libro, 8 libros reservados):

| Consulta | Rango mediano del siguiente panel real | En top 5 |
|---|---|---|
| Copiar el panel anterior | 343 | 4,0 % |
| Prediccion a partir de disposicion | 38 | 13,9 % |
| Prediccion a partir de disposicion + dialogo | 27 | 19,9 % |
| Prediccion a partir de disposicion + dialogo + accion latente | 4 | 55,9 % |

La ultima fila es una cota superior: la accion latente se infiere del panel verdadero.

Perdida de denoising del renderer al final del entrenamiento:

| Condicionamiento | Perdida |
|---|---|
| Latentes del panel real | 0,1810 |
| Prediccion JEPA + accion latente | 0,1986 |
| Prediccion JEPA | 0,1994 |
| Sin condicionamiento | 0,2024 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; requiere cargar SD 3.5 Medium completo mas DINOv2-L, el checkpoint JEPA (33,7 M) y el renderer (58,8 M). El repo ocupa 0,4 GB.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una H200.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta la ejecucion mediante el codigo `src/manga_wm` con `uv run` y checkpoints PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; tiempos de entrenamiento registrados: 64 s de codificacion DINOv2, 10 min de codificacion VAE, 8 min de entrenamiento del JEPA y 145 min del renderer.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `martin76ec/manga-wm` | 33,7 M (JEPA) + 58,8 M entrenables (LoRA) | 4 paneles previos (4 x 64 tokens) | Rango mediano 4-38 segun condicionamiento; perdida 0,1986-0,1994 | Stability AI Community + Manga109-s | Hugging Face, 0 descargas, 0 likes |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El predictor se entrena por regresion, por lo que su salida es un promedio de los siguientes paneles plausibles; segun el autor es el principal cuello de botella y un head de muestreo seria el siguiente paso.
- Sobreajuste rapido del predictor con la cantidad de datos disponible: la validacion fue mejor en torno a la epoca 15 de 60.
- El texto rotulado en los paneles generados sale corrupto: ningun componente del pipeline modela texto.
- No existe condicionamiento por identidad de personaje.
- Evaluado con un punado de muestras y una sola semilla; el autor lo declara no apto para ningun uso en produccion.
- Los pesos combinan la licencia comunitaria de Stability AI (el renderer deriva de SD 3.5 Medium) y los terminos de Manga109-s, que condicionan el uso de los pesos; conviene revisar ambas antes de cualquier uso comercial o redistribucion.
- El repositorio no contiene imagenes de manga; se requiere acceso a `stabilityai/stable-diffusion-3.5-medium` y una copia propia de Manga109-s, ademas del indexado de paneles generado por mangamulti-modal-rag.
- Ambos checkpoints son pickles de PyTorch y deben cargarse solo de fuentes de confianza.
- Riesgo de alucinacion: las muestras generadas son paneles plausibles en forma, tipo de plano y estilo, pero no reproducen el contenido real del siguiente panel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martin76ec/manga-wm
- Modelo base SD 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia de Stability AI: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
- Modelo base DINOv2-L: https://huggingface.co/facebook/dinov2-large
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Repositorio auxiliar manga-multi-modal-rag: https://github.com/martin76ec/manga-multi-modal-rag
- Referencia bibliografica citada (Manga109-v2026): no disponible en la informacion proporcionada, salvo la entrada BibTeX de Baek et al. incluida en la model card.
