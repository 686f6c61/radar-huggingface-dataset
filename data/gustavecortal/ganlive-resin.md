# gustavecortal/ganlive-resin

## Resumen
ganlive-resin es un generador de imagenes incondicional basado en una GAN de arquitectura R3GAN2, entrenado por el autor gustavecortal con 7.658 fotografias propias de lugares, objetos, texturas y personas. Genera imagenes de 768x512 pixeles (formato 3:2) a partir de un espacio latente de 64 dimensiones, y su salida se obtiene decodificando latentes del autoencoder de FLUX.2 mediante un decodificador pequeno entrenado para imitarlo.

Su relevancia radica en que combina generacion de imagenes en tiempo real (unos 130 fps en Edge y Firefox sobre una Intel Arc A770 de gama media) con ejecucion integramente en navegador mediante WebGPU, sin instalacion local. El modelo esta pensado para arte generativo y visuales en directo (VJ), con controles derivados automaticamente del espacio latente que pueden manipularse a mano, por MIDI o sincronizados con percusion.

Pertenece a la familia ganlive, junto a ganlive-amber (1536x1024) y ganlive-lichen (3072x2048), y se distribuye bajo licencia MIT con el formato de pesos propio del runtime `ganlive` (`engine/program.json` y `engine/weights8.bin`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | R3GAN2 (GAN) con latente de 64 dimensiones y decodificador pequeno que imita el autoencoder de FLUX.2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagenes incondicional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de imagen sin entrada textual) |
| Licencia | MIT |
| Formato de pesos | `engine/program.json` y `engine/weights8.bin` (runtime `ganlive`, pensado para WebGPU) |
| Resolucion de salida | 768x512 (3:2) |
| Libreria | ganlive |
| Pipeline | unconditional-image-generation |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura R3GAN2 descrita en el paper arXiv:2612.25388, con una representacion latente de 64 dimensiones. En lugar de decodificar directamente a pixeles, genera latentes del autoencoder de FLUX.2-klein-4B y los pasa por un decodificador pequeno entrenado para imitar el del autoencoder, lo que produce imagenes de 768x512 pixeles. La generacion es incondicional: no recibe prompt ni texto, solo el vector latente.

El entrenamiento se realizo sobre 7.658 fotografias propias del autor, que cubren lugares, objetos, texturas y personas. No se detalla en la informacion disponible el numero de pasos, el regimen de aumento de datos ni si se emplearon tecnicas de regularizacion o EMA adicionales. La metrica reportada por el autor es una distancia de Frechet sobre caracteristicas DINOv2 de 5.000 imagenes, calculada frente a las 5.469 fotografias que comparten ambos modelos de la familia: 862 para ganlive-resin frente a 1506 para ganlive-amber (menor es mejor).

## Capacidades
- Generacion de imagenes incondicionales a 768x512 pixeles a partir de vectores latentes de 64 dimensiones.
- Exploracion interactiva del espacio latente en tiempo real mediante diales derivados automaticamente.
- Control en directo por MIDI, por gesto manual o sincronizado con percusion (modo audio-reactivo).
- Ejecucion en el navegador con WebGPU, descargando el modelo una sola vez y ejecutandolo en la GPU del equipo.
- Rendimiento aproximado de 130 fps en Edge y Firefox sobre una Intel Arc A770.
- Uso como motor de visuales en directo (VJ) y arte generativo.
- No soporta texto, tool calling, agentes ni razonamiento multi-paso; no dispone de capacidades de vision ni de audio como entrada, solo de sincronizacion con senales de audio externas en la aplicacion.

## Casos de uso
- Visuales en directo para VJ: el modelo se ejecuta en el navegador y responde a MIDI o a la percusion de la sesion, de modo que los diales del espacio latente se mueven en tiempo real con el ritmo. Es adecuado porque la latencia es de milisegundos y no requiere instalacion en el equipo del artist'a.
- Instalaciones artisticas interactivas: una pantalla con WebGPU puede ejecutar el modelo y exponer los diales a traves de un controlador MIDI fisico o de un sensor, permitiendo al publico alterar la imagen de forma continua sin reiniciar el modelo.
- Generacion de fondos procedurales para escenas 3D: el flujo de imagenes a 130 fps permite usar el modelo como textura o fondo animado en un motor grafico, sincronizando la evolucion latente con la camara o la musica.
- Demos de arte generativo en web: al ejecutarse con WebGPU y descargarse una vez, encaja en paginas de portfolio o exposiciones online sin backend ni GPU en servidor.
- Exploracion del espacio latente en docencia e investigacion: la dimension latente pequena (64) y los diales automaticos permiten estudiar interpolaciones y trayectorias entre imagenes de forma reproducible a traves de `engine/program.json`.
- Prototipado de efectos de transicion en directo: la variacion continua del latente sirve para crear transiciones morfologicas entre dos imagenes generadas, utiles en sesiones audiovisuales o emisiones en vivo.
- Banco de pruebas de inferencia en navegador: sirve como referencia para medir el rendimiento de WebGPU en Intel Arc, AMD o NVIDIA con un modelo generativo real y un consumo de memoria bajo.

## Benchmarks y rendimiento

| Metrica | ganlive-resin | ganlive-amber |
|---|---|---|
| Distancia de Frechet DINOv2 (menor es mejor) | 862 | 1506 |
| Resolucion | 768x512 | 1536x1024 |
| Fps (Edge/Firefox, Intel Arc A770) | ~130 | no disponible |
| Imagenes evaluadas / referencia | 5.000 / 5.469 fotografias | 5.000 / 5.469 fotografias |

No se han publicado resultados de benchmarks estandar (FID clasico, IS, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica medida de calidad reportada es la distancia de Frechet sobre caracteristicas DINOv2 indicada arriba.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo se ejecuta en el navegador con WebGPU y el autor lo ha probado a unos 130 fps en una Intel Arc A770, por lo que el consumo debe ser reducido y compatible con GPU de gama media.
- GPU recomendadas: Intel Arc A770 (valorada por el autor en torno a 350 USD) es la referencia reportada; cualquier GPU con soporte WebGPU actual (NVIDIA, AMD, Intel) deberia poder ejecutarlo, aunque no hay cifras publicadas para esas plataformas.
- Compatibilidad con GPU de consumo: si, el modelo esta disenado para ejecutarse en GPU de consumo via WebGPU en Chrome, Edge, Firefox o Safari actuales.
- Opciones de despliegue: runtime `ganlive` dentro del reproductor web del autor (https://gustavecortal.com/ganlive/), que carga `engine/program.json` y `engine/weights8.bin`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo GAN de imagen.
- Latencia y throughput: aproximadamente 130 fps en Edge y Firefox sobre Intel Arc A770, lo que equivale a unos 7,7 ms por imagen en ese hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Contexto / entrada | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ganlive-resin | R3GAN2, latente 64 | 768x512 | sin prompt, latente de 64 dimensiones | Frechet DINOv2 862 | MIT | Hugging Face + reproductor web WebGPU |
| ganlive-amber | R3GAN2 (familia ganlive) | 1536x1024 | sin prompt | Frechet DINOv2 1506 | MIT (segun repositorio) | Hugging Face |
| ganlive-lichen | R3GAN2 (familia ganlive) | 3072x2048 | sin prompt | no disponible | no disponible en la informacion | Hugging Face |
| Modelos de difusion texto-imagen (p. ej. FLUX.2-klein-4B) | Difusion | variable | prompt textual | no comparable | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos incondicionales de la misma categoria en la informacion proporcionada; la comparativa se limita a los hermanos de la familia ganlive y al autoencoder de FLUX.2 citado como referencia tecnica.

## Limitaciones y advertencias
- Personas, rostros y edificios aparecen a menudo deformados, segun el propio autor; el modelo no es adecuado para generacion fotorrealista de figuras humanas o arquitectura.
- Es un modelo incondicional: no acepta prompts de texto, por lo que no se puede dirigir la generacion semanticamente, solo explorar el espacio latente.
- La calidad se ha medido unicamente con una distancia de Frechet sobre DINOv2 frente a 5.469 fotografias del autor; no hay evaluacion con FID estandar ni con conjuntos publicos, lo que limita la comparabilidad con otros generadores.
- El decodificador es un sustituto pequeno del autoencoder de FLUX.2, entrenado para imitarlo, por lo que puede introducir artefactos no presentes en el decodificador original.
- El modelo esta entrenado con fotografias personales del autor: el sesgo de dominio (lugares, objetos y texturas de su entorno) sera elevado y puede no generalizar a otros estilos visuales.
- Depende de WebGPU en el navegador; en equipos sin soporte WebGPU o con controladores desactualizados no funcionara.
- La licencia MIT permite uso comercial y modificaciones, pero el modelo se distribuye en un formato de pesos propio (`weights8.bin`) cuyo esquema de carga puede requerir el runtime `ganlive`; no se documenta compatibilidad con otros runtimes.
- No hay informacion sobre sesgos demograficos, de genero o culturales, ni sobre la presencia de personas identificables en el conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB reportado, por lo que conviene verificar la integridad y el contenido real de los archivos antes de integrarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/gustavecortal/ganlive-resin
- Reproductor web (WebGPU): https://gustavecortal.com/ganlive/
- Paper R3GAN2: https://arxiv.org/abs/2612.25388
- Autoencoder de referencia FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo hermano ganlive-amber: https://huggingface.co/gustavecortal/ganlive-amber
- Modelo hermano ganlive-lichen: https://huggingface.co/gustavecortal/ganlive-lichen
