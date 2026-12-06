# masterofaudio2077/sana-manga-coloring

## Resumen

Sana manga coloring es un modelo de difusion condicional para colorear paginas de manga en blanco y negro. Lo publica el usuario masterofaudio2077 en Hugging Face y es un fine-tuning del modelo base Efficient-Large-Model/Sana_600M_1024px_diffusers, un transformer de difusion de aproximadamente 593 millones de parametros. El modelo resuelve un problema concreto: automatizar la colorizacion de line art y paginas entintadas manteniendo coherencia cromatica dentro de la escena, algo que los modelos genericos de image-to-image no garantizan.

Su rasgo diferencial es el control semantico: ademas de la imagen de entrada, acepta cinco etiquetas opcionales (mood, time_of_day, lighting, saturation y palette) que permiten dirigir el resultado como lo haria un colorista. Cualquiera de ellas puede dejarse vacia, en cuyo caso el modelo elige por si mismo. Esta pensado para flujos de trabajo de ilustracion, comics y previsualizacion de color, no para generacion de texto ni tareas multimodales generales.

El checkpoint publicado corresponde a los pesos EMA de la fase de profesor en el paso 30000, entrenado a 512 px sobre unos 60 GB de paginas de manga de diversos generos. La licencia Apache 2.0 y el reducido tamano del modelo lo hacen accesible para prototipado e integracion en herramientas de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Sana, fine-tuning condicional image-to-image) |
| Parametros totales | 593.525.749 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, ejecucion en bfloat16 segun el ejemplo del autor) |
| Idiomas soportados | no disponible (sin componente textual; las etiquetas de control estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 2,4 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Sana del checkpoint base Sana_600M_1024px_diffusers, un transformer de difusion con atencion lineal y compresion de tokens en el autoencoder, disenado para generar imagenes de alta resolucion con un coste computacional contenido. Sobre esa base se anade una cabeza de condicionamiento que proyecta las cinco etiquetas discretas (mood, time_of_day, lighting, saturation, palette) en embeddings que se inyectan en el proceso de difusion junto con la imagen en blanco y negro. El codigo de inferencia (data.py, model.py) y el diccionario de etiquetas (meta.json) acompanan a los pesos en el repositorio.

El entrenamiento se realizo a 512 px sobre aproximadamente 60 GB de paginas de manga de multiples generos, segun la model card. El checkpoint publicado son los pesos EMA de la fase de profesor en el paso 30000; el autor remite a params.json para la lista completa de hiperparametros. No se documenta en la informacion disponible el numero de tokens de imagen, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo poco habitual en modelos de difusion.

## Capacidades

- Colorizacion de paginas de manga en blanco y negro a partir de una imagen de entrada (pipeline image-to-image).
- Control semantico mediante cinco etiquetas opcionales: mood (12 valores), time_of_day (5 valores), lighting (11 valores), saturation (3 valores) y palette (17 combinaciones cromaticas).
- Modo "modelo elige": si todas las etiquetas se dejan vacias, el modelo decide la paleta y la iluminacion de forma autonoma.
- Generacion de variantes controladas de una misma pagina cambiando solo las etiquetas, util para explorar direcciones de color.
- Trabajo a resoluciones variables en multiplos de 32, con escalado interno a partir de 512 px en el lado menor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.
- Capacidades multilingues: no aplica; las etiquetas de control estan definidas en ingles.

## Casos de uso

- Previsualizacion de color en produccion de comics: el colorista introduce la pagina entintada y prueba combinaciones de palette y lighting para decidir la direccion cromatica antes de pintar a mano.
- Coloreado asistido de webtoons y mangas indie: con saturation y palette fijas se obtiene una primera pasada coherente que despues se retoca, reduciendo el tiempo por pagina.
- Herramientas de escritorio para dibujantes: al ser un modelo de 593 M de parametros y licencia Apache 2.0, puede integrarse en plugins de Krita, Photoshop o Clip Studio mediante un backend local en PyTorch.
- Generacion de storyboards y bocetos de presentacion: a partir de line art rapido se obtienen imagenes con mood y time_of_day concretos para pitching a editoriales.
- Ajuste de atmosfera en secuencias narrativas: aplicar mood "horror" o "romantic" a una misma pagina para comparar como cambia la lectura emocional de la escena.
- Restauracion cromatica de escaneos: normalizar paginas antiguas en blanco y negro con palettes sepia o cream para ediciones recopilatorias.
- Docencia y experimentacion: por su tamano y su API de etiquetas, sirve como banco de pruebas para estudiar control semantico en modelos de difusion condicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una rejilla cualitativa de resultados (results/grid.webp) sin metricas numericas como FID, LPIPS ni comparaciones cuantitativas con otros colorizadores.

## Requisitos de hardware

- VRAM estimada: con 593 M de parametros en bfloat16, los pesos ocupan aproximadamente 1,2 GB; sumando el VAE y las activaciones de difusion, se estima un consumo de 4-8 GB de VRAM para inferencia a 512 px. No es un dato confirmado por el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes. En A100 o H100 el modelo queda sobredimensionado para el hardware.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas.
- Opciones de despliegue: el autor proporciona un script en PyTorch puro con safetensors y torchvision; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen). La integracion con diffusers no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles; el ejemplo del autor usa 20 pasos de muestreo, lo que sugiere una inferencia de segundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Control por etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sana manga coloring | 593 M | Difusion image-to-image | Si (5 campos) | Apache 2.0 | Hugging Face |
| Sana_600M_1024px_diffusers (base) | ~600 M | Difusion texto-a-imagen | No | Apache 2.0 | Hugging Face |
| Modelos genericos de colorizacion (p. ej. variantes de Stable Diffusion img2img) | 1-2 B tipicamente | Difusion image-to-image | No nativo | Segun variante | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada; la comparativa se limita a parametros, tipo de tarea y licencia.

## Limitaciones y advertencias

- El tramado denso y los screentones pueden convertirse en manchas irregulares.
- El modelo confunde ocasionalmente colores de ropa y de piel.
- La paleta resultante sigue la distribucion del dataset de entrenamiento y tiende a tonos suaves salvo que se seleccionen etiquetas vivid.
- Entrenado a 512 px: las paginas de mayor resolucion se reescalan, lo que puede perder detalle en tramados finos.
- Las etiquetas de control estan en ingles y limitadas a los valores listados; no admite descripciones libres.
- No se documentan sesgos demograficos ni de representacion en el dataset de 60 GB.
- Riesgo de alucinacion visual: puede inventar detalles cromaticos donde el line art es ambiguo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con muy pocas descargas (74) y un solo like en el momento de la consulta: no ha pasado por una validacion amplia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/sana-manga-coloring
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_600M_1024px_diffusers
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (Slide Members sobre OneNote) no guardan relacion.
