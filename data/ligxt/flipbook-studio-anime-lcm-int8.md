# ligxt/flipbook-studio-anime-lcm-int8

## Resumen

Flipbook Studio Anime LCM INT8 es una version cuantizada a 8 bits y exportada a ONNX del modelo de difusion texto-a-imagen LCM Dreamshaper v7, pensada para ejecutarse integramente en telefonos Android dentro de la aplicacion Flipbook Studio, en su modo offline de "escenas de IA". El autor, ligxt, no entrena un modelo nuevo: parte de SimianLuo/LCM_Dreamshaper_v7, un Latent Consistency Model destilado de Dreamshaper v7 (que a su vez deriva de Stable Diffusion 1.5) y capaz de generar imagenes en tan solo 4 pasos de inferencia.

La contribucion tecnica es de empaquetado y optimizacion: el UNet y el codificador de texto se cuantizan dinamicamente a 8 bits con ONNX Runtime, reduciendo el peso total de unos 4 GB a aproximadamente 1,3 GB, mientras que el decodificador VAE se mantiene sin cambios. Se incluye un fichero SHA256SUMS con las sumas de verificacion que la app comprueba tras la descarga.

Es relevante porque demuestra el patron de despliegue de difusion en el borde (edge): destilacion por consistencia para reducir pasos, cuantizacion int8 para reducir memoria y ONNX Runtime para portabilidad entre dispositivos sin GPU dedicada. Su licencia MIT y su tamano contenido lo hacen facil de integrar, aunque su especializacion (anime, movil, 4 pasos) limita su uso fuera de ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (Stable Diffusion 1.5) destilado como Latent Consistency Model |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | int8 dinamica (UNet y text encoder) via ONNX Runtime; VAE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (unet.onnx, text_encoder.onnx, vae_decoder.onnx) mas vocab.json y merges.txt |
| Tamano del repositorio | 1,3 GB (frente a unos 4 GB del modelo sin cuantizar) |
| Pasos de inferencia | 4 pasos suficientes (destilacion LCM) |
| Modelo base | SimianLuo/LCM_Dreamshaper_v7 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de difusion latente de tipo UNet, heredado de Stable Diffusion 1.5 a traves de Dreamshaper v7 y posteriormente destilado mediante Latent Consistency Distillation para que genere muestras de calidad en muy pocos pasos (4 en lugar de los 20-50 habituales). Esta destilacion es la que hace viable la inferencia en movil, ya que reduce proporcionalmente el coste computacional por imagen.

Sobre esa base, el autor aplica cuantizacion dinamica a 8 bits con ONNX Runtime al UNet y al codificador de texto, exporta los tres componentes a ONNX y deja el VAE sin tocar. No se documentan en la informacion disponible datos sobre el dataset de entrenamiento, el numero de tokens, ni procesos de RLHF o DPO, ya que el autor no reentrena el modelo. La innovacion destacable es el propio pipeline de compresion y empaquetado para Android, no una arquitectura nueva.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime, en 4 pasos de inferencia.
- Ejecucion offline en dispositivos Android, sin necesidad de conexion ni de GPU de servidor.
- Inferencia con ONNX Runtime, lo que permite despliegue portable en CPU y aceleradores compatibles.
- Verificacion de integridad de los pesos mediante SHA256SUMS tras la descarga.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues: no documentadas (el prompt se procesa con el tokenizador CLIP original, en ingles de facto).
- No incluye modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones anime en apps moviles: el modelo cabe en 1,3 GB y requiere solo 4 pasos, por lo que puede generar escenas dentro de una app Android sin conexion, como hace Flipbook Studio.
- Prototipado rapido de assets para videojuegos indie: util para producir bocetos de personajes o fondos con estetica anime en un portatil modesto antes de encargar arte final.
- Herramientas creativas offline para entornos sin red: al ejecutarse en local, encaja en contextos con conectividad limitada o requisitos de privacidad, donde el prompt no sale del dispositivo.
- Generacion de contenido para redes sociales y storytelling: la velocidad de 4 pasos permite iterar variaciones rapidas de una misma escena hasta dar con la composicion deseada.
- Educacion y demos de difusion en el borde: sirve para mostrar en talleres como la cuantizacion int8 y la destilacion LCM permiten llevar difusion a hardware de consumo.
- Integracion en pipelines de automatizacion ligeros: mediante ONNX Runtime se puede invocar desde scripts Python o servicios embebidos para generar lotes pequenos de imagenes sin desplegar GPUs grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso de los pesos ronda 1,3 GB, por lo que la memoria necesaria en inferencia es del orden de pocos GB, aunque la cifra exacta no esta documentada.
- Orientado a CPU de telefonos Android con ONNX Runtime; tambien ejecutable en CPU de escritorio.
- GPU recomendadas: no aplica de forma especifica; puede acelerarse con proveedores ONNX (CUDA, DirectML, NNAPI) si el hardware los soporta.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) con holgura, aunque su destino principal es movil.
- Opciones de despliegue: ONNX Runtime (principal), y conversion adicional a otros runtimes si se desea; no se distribuye en formato GGUF ni para vLLM/TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la ventaja de los 4 pasos reduce el coste frente a modelos de 20-50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flipbook Studio Anime LCM INT8 | no disponible | no aplica | Difusion LCM int8 ONNX para movil | MIT | Hugging Face (repo de 1,3 GB) |
| SimianLuo/LCM_Dreamshaper_v7 | no disponible | no aplica | Difusion LCM original (4 pasos) | MIT | Hugging Face |
| Dreamshaper v7 | no disponible | no aplica | Difusion SD 1.5 afinada | CreativeML OpenRAIL-M (segun modelo original) | Hugging Face |
| Stable Diffusion 1.5 | no disponible | no aplica | Difusion latente base | CreativeML OpenRAIL-M | Hugging Face |

La comparativa se limita a la estirpe del modelo, ya que no se dispone de datos de rendimiento cuantitativos para contrastar con alternativas.

## Limitaciones y advertencias

- Modelo especializado en estetica anime; su rendimiento en fotorrealismo u otros estilos no esta documentado.
- Al derivar de Stable Diffusion 1.5, puede heredar sesgos de representacion del dataset original (genero, etnia, cultura) y no se han publicado evaluaciones al respecto.
- Riesgo de alucinacion visual: puede generar anatomia incorrecta, texto ilegible o detalles incoherentes, especialmente con prompts complejos.
- La cuantizacion int8 puede introducir una perdida de calidad frente al modelo original; no se documenta la magnitud de esa degradacion.
- El tokenizador CLIP original funciona mejor en ingles; el soporte de otros idiomas no esta garantizado.
- Aunque la licencia del repo es MIT, el modelo base y su ancestro SD 1.5 arrastran condiciones de las licencias originales; conviene revisar la cadena completa antes de un uso comercial.
- No es un modelo de lenguaje: no admite conversacion, tool calling ni tareas de razonamiento textual.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ligxt/flipbook-studio-anime-lcm-int8
- Modelo base: https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7
