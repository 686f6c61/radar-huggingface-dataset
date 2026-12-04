# dduyueyang/Krea-2-Kaedehara-Kazuha-LoRA

## Resumen

Krea 2 - Kaedehara Kazuha LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes a partir de texto, diseñado para reproducir el personaje Kaedehara Kazuha del videojuego Genshin Impact sobre el modelo base Krea 2 Raw. Lo publica el usuario dduyueyang dentro de una colección de LoRAs de personajes, y está pensado para su uso en ComfyUI y en flujos de trabajo de difusión texto-a-imagen. El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors con rango 16 y alpha 16.

Se trata de un adaptador de nicho, no de un modelo fundacional: su función es inyectar el conocimiento visual de un personaje concreto (apariencia, vestuario, rasgos faciales) en el modelo base Krea 2 Raw o en fine-tunes derivados de este, como la variante anime probada por el autor. No aporta capacidades nuevas de razonamiento ni de lenguaje; su relevancia es práctica para artistas y creadores que necesiten consistencia de personaje en ilustraciones generadas.

El modelo no declara idiomas soportados y no cuenta con descargas ni valoraciones en el momento de la consulta. La licencia es la Krea 2 Community License, lo que condiciona su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 Raw |
| Parametros totales | no disponible (adaptador r16/a16; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en bf16 segun la model card |
| Idiomas soportados | no disponibles |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 16 y alpha 16 (r16/a16), inyectada sobre las capas del modelo base Krea 2 Raw. El entrenamiento se realizo con la herramienta ai-toolkit, segun indica el autor en la model card. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales ni si hubo tecnicas de regularizacion o captions detallados mas alla del trigger.

El repositorio incluye dos checkpoints: el recomendado en el paso 1000 (`krea2_kaedehara_kazuha.safetensors`) y una alternativa en el paso 800 (`krea2_kaedehara_kazuha_000000800.safetensors`). El autor probo el adaptador tanto sobre Krea 2 Raw como sobre el fine-tune anime `krea2_anime_uwu_v2`, lo que sugiere que el LoRA conserva cierta compatibilidad con derivados del modelo base. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de imagenes de Kaedehara Kazuha a partir de texto, con control de vestuario, pose, expresion e iluminacion mediante prompt.
- Consistencia de personaje: el trigger `Kaedehara Kazuha from Genshin Impact` activa el conocimiento visual aprendido.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes anime derivados (probado en `krea2_anime_uwu_v2`).
- Integracion en ComfyUI y en pipelines de difusion texto-a-imagen que acepten adaptadores LoRA.
- Ajuste de intensidad del efecto mediante peso del adaptador, recomendado entre 0,8 y 1,0.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan art: generar escenas de Kaedehara Kazuha con prompts descriptivos, colocando el trigger al inicio y detallando vestuario y pose; el LoRA garantiza rasgos reconocibles del personaje.
- Creacion de fondos de pantalla y material para comunidades de Genshin Impact: permite producir variaciones de estilo (nocturno, otoñal, accion) manteniendo la identidad del personaje.
- Prototipado de personajes para proyectos de animacion o comic: el checkpoint del paso 800 ofrece una alternativa con menor sobreajuste para explorar expresiones.
- Integracion en ComfyUI para flujos de trabajo con otros LoRAs de estilo: el autor recomienda mantener los LoRAs de estilo fuertes en un peso menor o igual a 0,2 para evitar deriva facial.
- Generacion de material promocional para eventos o cosplay: combinado con el modelo base o con fine-tunes anime, permite obtener imagenes coherentes con la estetica del personaje.
- Experimentacion en investigacion sobre personalizacion de modelos de difusion: sirve como ejemplo de adaptador de personaje con r16/a16 entrenado con ai-toolkit y evaluable frente a otros LoRAs de la misma coleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende enteramente del modelo base Krea 2 Raw; el adaptador anade una sobrecarga minima (0,2 GB en disco). No se dispone de cifras oficiales de VRAM para el modelo base en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base; el adaptador puede cargarse en cualquier GPU que soporte el modelo base con suficiente VRAM.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Krea 2 Raw.
- Opciones de despliegue: ComfyUI (mencionado por el autor), ademas de cualquier entorno que cargue LoRAs safetensors sobre el modelo base (por ejemplo, diffusers). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Kaedehara Kazuha LoRA | LoRA de personaje sobre Krea 2 Raw | r16/a16, repo 0,2 GB | no aplica | Krea 2 Community License | Hugging Face |
| Krea 2 Character LoRAs (coleccion dduyueyang) | Coleccion de LoRAs de personaje | variable por adaptador | no aplica | Krea 2 Community License | Hugging Face |
| Krea 2 Raw | Modelo base de difusion texto-a-imagen | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| krea2_anime_uwu_v2 | Fine-tune anime de Krea 2 | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al ser un LoRA de personaje, puede reproducir sesgos estilisticos del dataset de entrenamiento y del modelo base.
- Alucinacion visual: posible deriva facial o de vestuario si se combina con LoRAs de estilo con peso alto; el autor recomienda mantenerlos en un peso menor o igual a 0,2.
- Idioma: no se declaran idiomas soportados; los prompts deben redactarse en el idioma que acepte el modelo base (no confirmado).
- Contexto: no aplica, pero la calidad depende de la ventana de prompt del modelo base y de la longitud del texto descriptivo.
- Licencia: la Krea 2 Community License Agreement impone restricciones que deben revisarse antes de cualquier uso comercial; el adaptador es un derivado comunitario no afiliado ni respaldado por Krea.
- Produccion: el repositorio tiene 0 descargas y 0 valoraciones, sin validacion externa; el checkpoint recomendado es el del paso 1000, pero no hay garantias de estabilidad mas alla de las pruebas del autor.
- El adaptador no aporta capacidades de lenguaje, razonamiento ni agentes; su uso esta limitado a generacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Kaedehara-Kazuha-LoRA
- Coleccion de LoRAs de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
