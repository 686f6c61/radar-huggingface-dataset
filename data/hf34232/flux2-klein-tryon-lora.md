# hf34232/flux2-klein-tryon-lora

## Resumen

`flux2-klein-tryon-lora` es un adaptador LoRA de prueba virtual (virtual try-on) publicado por el usuario hf34232 sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusión de imagenes de aproximadamente 3.887 millones de parametros (el adaptador entrena solo 11,8 millones, un 0,30 % del total). El adaptador recibe dos imagenes —una persona con la zona de ropa enmascarada en gris y una prenda— y genera una imagen de la persona vistiendo esa prenda, manteniendo cara, tono de piel, pose y fondo.

El autor lo entreno en una unica GPU A100 en Google Colab durante unas dos horas a partir de 1.250 pares de imagenes sinteticas del dataset Glance VTON Synthetic Pairs, de dominio muy acotado (parte superior masculina). Sobre 50 pares no vistos, el LoRA reduce el error LPIPS de 0,299 a 0,194 y el desplazamiento de color de la prenda (Delta E CIEDE2000) de 5,844 a 2,281 respecto al modelo base con la misma configuracion de muestreo.

Es relevante mas como experimento reproducible de fine-tuning ligero que como solucion productiva: el repositorio tiene 0 descargas y 0 likes, no se ha validado con fotos reales ni con prendas no occidentales, y su rendimiento cae cuando se cambia una prenda por otra distinta de la original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre modelo base de difusion FLUX.2 klein 4B, con VAE de FLUX.2 para latentes |
| Parametros totales | Aproximadamente 3.887 M (modelo base); adaptador LoRA: 11,8 M (0,30 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | No disponible (no es un modelo textual; los prompts son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos LoRA de diffusers; no se indica formato explicito de fichero en la informacion disponible |

## Arquitectura y entrenamiento

El adaptador se anade mediante LoRA de rango 16 sobre el modelo de difusion `FLUX.2-klein-base-4B`, que permanece congelado; solo se entrenan 11,8 millones de parametros. El entrenamiento emplea flow matching: se anade ruido a la foto real y el modelo aprende la direccion desde la imagen limpia hacia el ruido, tomando como referencias la imagen de la persona con la ropa tapada con gris (valor 128) y la imagen de la prenda. Los latentes se precalcularon con el VAE de FLUX.2 una sola vez antes del entrenamiento.

Datos y configuracion: 1.250 pares de imagenes sinteticas de prendas superiores masculinas (aproximadamente el 10 % del conjunto de entrenamiento del dataset Glance VTON Synthetic Pairs), cada par con foto de prenda, foto de persona vistiendola y mascara de la ropa. La ropa de la persona se pinto en gris para evitar que el modelo copiase la prenda desde la propia foto de la persona. Parametros de entrenamiento: 1.500 pasos, tamano de lote 4, optimizador AdamW con tasa de aprendizaje 1e-4, prompt ocultado en el 10 % de los pasos, imagenes de 576 × 768, duracion aproximada de 2 horas en una A100. La perdida de validacion bajo de 0,312 a 0,271 y seguia descendiendo lentamente al finalizar.

## Capacidades

- Generacion de imagen condicionada por dos referencias visuales (persona y prenda) para la tarea de prueba virtual de ropa.
- Uso con `Flux2KleinPipeline` de diffusers (`diffusers==0.37.1`), cargando los pesos LoRA con `load_lora_weights`.
- Condicionamiento por prompt textual en ingles (el prompt recomendado describe la instruccion de vestir a la persona con la prenda de la segunda imagen).
- Alta fidelidad tonal en el caso de evaluacion: reduce el desplazamiento de color de la prenda en el 94 % de las imagenes y el de tono de piel en el 82 %.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, audio ni capacidad de multiples turnos: es exclusivamente un modelo de generacion de imagen.
- No se documenta soporte multilingue de prompts ni capacidades fuera del dominio de ropa superior masculina.

## Casos de uso

- Evaluacion de prendas en tiendas online: dado un modelo de producto y una foto de la persona, generar una previsualizacion con la prenda puesta; es adecuado porque el LoRA es ligero (11,8 M de parametros) y se puede cargar sobre el mismo pipeline del modelo base sin reentrenar.
- Prototipado de catalogos de moda sobre imagenes sinteticas: el adaptador fue entrenado con pares sinteticos generados con Flux Dev, por lo que encaja en pipelines de generacion de catalogo ya sinteticos, siempre que se verifiquen los terminos de Flux Dev.
- Investigacion sobre fine-tuning de difusion en un solo GPU: el repositorio incluye `training_notebook.ipynb`, configuracion completa (rank 16, 1.500 pasos, AdamW 1e-4) y curva de perdida, lo que permite reproducir el experimento en una A100 de Colab en unas dos horas.
- Pruebas comparativas de metricas perceptivas: sirve como referencia para medir LPIPS, SSIM y Delta E frente al modelo base con el mismo ruido inicial y los mismos ajustes de muestreo.
- Filtrado previo en herramientas de asesoria de imagen: puede usarse para generar varantes de vestuario sobre una persona concreta antes de una revision humana, siempre que la prenda coincida con la que ya vestia la persona en la imagen de prueba.
- Demostraciones academicas de virtual try-on en imagen de resolucion media (576 × 768): adecuado para articulos o prototipos, no para produccion con clientes reales, dado que no se ha probado con fotos reales.

## Benchmarks y rendimiento

Evaluacion sobre 50 pares no vistos durante el entrenamiento, con los mismos ajustes y el mismo ruido inicial para el modelo base y el LoRA. En esta prueba cada persona recupera la prenda que ya llevaba puesta, por lo que existe una foto real de referencia. El desplazamiento de color se mide como Delta E (CIEDE2000).

| Metrica | Que comprueba | Modelo base | LoRA | Imagenes mejoradas |
|---|---|---|---|---|
| LPIPS (menor es mejor) | Parecido con la foto real | 0,299 | 0,194 | 100 % |
| SSIM (mayor es mejor) | Formas y bordes coinciden | 0,668 | 0,723 | 100 % |
| Cambio de color de la prenda (menor es mejor) | El color de la camiseta es correcto | 5,844 | 2,281 | 94 % |
| Cambio de tono de piel (menor es mejor) | El color de la cara no ha cambiado | 2,050 | 1,406 | 82 % |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas estandar (MMLU, HumanEval, GSM8K y similares), al no tratarse de un modelo de lenguaje. Perdida de validacion: 0,312 al inicio y 0,271 al final del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible numericamente; el modelo base tiene 3.887 M de parametros y la model card documenta ejecucion en `cuda` con `torch_dtype=torch.bfloat16`.
- El entrenamiento se realizo en una unica GPU A100 (Google Colab) con lote de 4 e imagenes de 576 × 768.
- No se confirma si cabe en GPU de consumo (RTX 4090 y similares); el autor no aporta datos al respecto.
- Opciones de despliegue documentadas: `Flux2KleinPipeline` de diffusers (`diffusers==0.37.1`), cargando el LoRA con `load_lora_weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo en la informacion disponible).
- Latencia y throughput: la unica referencia temporal es el entrenamiento (unas 2 horas en A100 para 1.500 pasos); no se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flux2-klein-tryon-lora | LoRA 11,8 M sobre base de 3.887 M | Entrenado a 576 × 768 | LPIPS 0,194 frente a 0,299 del base en 50 pares | apache-2.0 (ver condiciones del dataset) | Repositorio publico con 0 descargas |
| FLUX.2-klein-base-4B | 3.887 M | No disponible | LPIPS 0,299 en la prueba del autor | No disponible en la informacion proporcionada | Modelo base publico en Hugging Face |
| Otras soluciones de virtual try-on | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada otros adaptadores LoRA de prueba virtual comparables para este modelo base.

## Limitaciones y advertencias

- El caso dificil (poner una prenda distinta de la que llevaba la persona) no esta medido por las metricas publicadas; en pruebas cualitativas se observan mangas largas convertidas en cortas, perdida de logos pequenos en el pecho, cambios en letras impresas y que el borde inferior sigue la forma de la ropa anterior. En algunos de estos casos el modelo base funciono mejor.
- Entrenado solo con imagenes sinteticas de prenda superior masculina; no se ha probado con fotos reales ni con ropa de India (kurtas y similares).
- Requiere una mascara de ropa: la zona de ropa de la imagen de la persona debe pintarse en gris (128, 128, 128) antes de la inferencia.
- Sesgos: el dominio de entrenamiento esta sesgado a prendas superiores masculinas y sinteticas, por lo que el rendimiento fuera de ese dominio no esta respaldado.
- Riesgo de alucinacion visual: distorsion de patrones, texto y detalles de la prenda, segun los ejemplos de fallo del autor.
- Licencia: el adaptador se publica como apache-2.0, pero el dataset Glance VTON Synthetic Pairs es CC BY 4.0 y sus imagenes se generaron con Flux Dev, cuyos terminos deben revisarse antes de cualquier uso comercial.
- Caveat de produccion: el repositorio registra 0 descargas y 0 likes, con validacion limitada a 50 pares, por lo que no hay evidencia de estabilidad en escenarios reales.
- La perdida de validacion seguia descendiendo al terminar el entrenamiento, lo que sugiere que el modelo esta infraentrenado respecto a lo que seria posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf34232/flux2-klein-tryon-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset: https://huggingface.co/datasets/glanceai/VTON-Synthetic-Pairs
- Notebook de entrenamiento: training_notebook.ipynb (en el repositorio del modelo)
- Ejemplos e imagenes de fallo: example_1.jpg, example_2.jpg, failure_example.jpg y loss.png (en el repositorio del modelo)
