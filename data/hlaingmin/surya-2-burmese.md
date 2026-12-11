# hlaingmin/surya-2-burmese

## Resumen

Surya 2 Burmese es un ajuste fino del modelo de OCR Surya OCR 2 de Datalab, especializado en la lectura de texto birmano (my) en libros escaneados y documentos impresos. Lo desarrolla el usuario hlaingmin y se distribuye en formato GGUF cuantizado a 8 bits para su uso con llama.cpp. El modelo conserva la arquitectura y el proyector de visión originales de Surya 2, y solo se han reentrenado los pesos, incluida la capa de predicción multi-token, mediante LoRA.

El modelo resuelve un problema concreto: la tasa de error de Surya 2 al leer texto birmano en condiciones reales (escaneos, fotografías, copias en color y en 1 bit). Según la model card, reduce los errores de letra un 61 % en un conjunto de 106 páginas no vistas durante el entrenamiento, comparado con Surya 2 tal como lo distribuye Datalab. Es relevante para digitalización de fondos bibliográficos birmanos y textos en pali, un nicho con pocas herramientas de OCR de calidad.

Con 585 millones de parámetros y un repositorio de 0,6 GB, el modelo está pensado para ejecutarse en hardware de consumo. La licencia es la AI Pubs Open RAIL-M License (Modified) de Datalab, con restricciones de uso comercial que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Surya OCR 2, con proyector de visión y capa de predicción multi-token (MTP) |
| Parametros totales | 585.561.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (GGUF, 625 MB); los pesos originales de 16 bits no se distribuyen en este repo |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | ai-pubs-open-rail-m-modified (AI Pubs Open RAIL-M License, Modified) |
| Formato de pesos | GGUF (surya-2-burmese-1.gguf); requiere surya-2-mmproj.gguf del modelo original |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2 de Datalab, un sistema de OCR multimodal que combina un codificador de visión con un modelo de lenguaje para generar la transcripción de la página. En este ajuste fino solo cambian los pesos: el tokenizador, el prompt, el formato de respuesta y el proyector de visión son los de Surya 2. Se ha reentrenado también la capa de predicción multi-token, que permite el borrador especulativo de tokens durante la decodificación.

El entrenamiento se realizó con LoRA. La mayor parte de las páginas de entrenamiento se generaron a partir de texto y se compusieron con múltiples tipografías birmanas, en versiones limpias, en color, fotografiadas y escaneadas en 1 bit, con el texto escrito exactamente como aparece en cada página. El resto son páginas de libros impresos y escaneos corregidos a mano. Una pequeña proporción de páginas en inglés, leídas por el propio Surya 2, preserva la capacidad de lectura en inglés del modelo base. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas: genera la transcripción del texto visible en la página.
- Lectura de texto birmano en múltiples condiciones: páginas limpias, en color, fotografiadas, escaneadas en 1 bit y escaneadas en gris.
- Lectura de texto en inglés, preservada del modelo base.
- Procesamiento de texto en pali (los benchmarks incluyen 70 páginas de textos en pali).
- Decodificación especulativa mediante capa de predicción multi-token, que acelera la inferencia en GPUs NVIDIA con la build CUDA de llama.cpp.
- Integración con llama.cpp mediante llama-server y el flag `--jinja`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalización de fondos bibliográficos birmanos: el modelo lee páginas de libros escaneados y genera texto exportable, adecuado para bibliotecas y archivos que necesitan convertir colecciones en birmano a texto buscable.
- Corrección de OCR sobre escaneos de baja calidad: al reducir un 51 % los errores en copias escaneadas en 1 bit, es útil en procesos donde los originales son fotocopias o microfilmes degradados.
- Procesamiento local en el escritorio del usuario: la aplicación Kyaukse lo ejecuta en Windows y Linux sobre el propio ordenador, lo que permite leer libros sin enviar las imágenes a un servidor externo.
- Investigación sobre textos en pali: los benchmarks incluyen 70 páginas de textos en pali, por lo que encaja en proyectos de estudio de literatura budista.
- Lectura de documentos con tipografías birmanas variadas: al haberse entrenado con múltiples tipografías, es adecuado para materiales impresos con fuentes diversas.
- Digitalización en hardware de consumo: con 625 MB y ejecución en una RTX 3050 de 6 GB, permite montar un pipeline de OCR en equipos modestos sin GPU de datacenter.
- Preservación de contenido en inglés: al conservar la lectura en inglés del modelo base, sirve para documentos bilingües birmano-inglés.

## Benchmarks y rendimiento

Errores de letra en 106 páginas no vistas durante el entrenamiento (36 de libros, 70 de textos en pali), cada una leída como cinco copias; no se cuentan espacios ni saltos de línea:

| Copia | Surya 2 | Este modelo | Menos errores |
|---|---:|---:|---:|
| Limpia | 1.838 | 606 | 67 % |
| En color | 1.802 | 603 | 67 % |
| Fotografiada | 1.905 | 713 | 63 % |
| Escaneada en 1 bit | 3.899 | 1.918 | 51 % |
| Escaneada en gris | 1.872 | 616 | 67 % |
| Total | 11.316 | 4.456 | 61 % |

Surya 2 entró en bucle o dejó sin leer 16 de estas copias; este modelo, 4. En páginas escaneadas reales de libros no vistos por ninguno de los dos, un recuento ciego encontró este modelo correcto en 118 lugares y Surya 2 en 31.

Tiempo de lectura de 32 páginas en una NVIDIA RTX 3050 (6 GB): 446 s con decodificación especulativa frente a 921 s de Surya 2; 793 s frente a 946 s con la build Vulkan de llama.cpp en la misma tarjeta. La cuantización a 8 bits queda dentro del 2 % de los errores de letra de los pesos de 16 bits en las páginas de validación (5 % en cualquier tipo de copia).

## Requisitos de hardware

- VRAM estimada: el modelo de 625 MB en 8 bits más el proyector de visión; cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: NVIDIA RTX 3050 (6 GB) validada por el autor; cualquier GPU consumer con 6 GB o más debería ser suficiente.
- Cabe en GPU de consumo: sí, con 6 GB o más de VRAM.
- Opciones de despliegue: llama.cpp build b12633 o superior, con `llama-server -m surya-2-burmese-1.gguf --mmproj surya-2-mmproj.gguf --jinja`. En builds CUDA de NVIDIA se puede añadir `--spec-type draft-mtp` para decodificación especulativa.
- Latencia y throughput: 446 s para 32 páginas en RTX 3050 con CUDA y drafting; 793 s con Vulkan. En otras builds el drafting no aportó mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Surya 2 Burmese (este) | 585 M | my, en | GGUF 8 bits | AI Pubs Open RAIL-M Modified | Ajuste fino para birmano; 61 % menos errores de letra que Surya 2 |
| Surya OCR 2 (Datalab) | no disponible | no disponible | no disponible | AI Pubs Open RAIL-M Modified | Modelo base; peor rendimiento en birmano según la model card |
| Otros modelos de OCR | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Licencia restrictiva: la AI Pubs Open RAIL-M License (Modified) impide el uso, salvo personal o de investigación, a organizaciones con más de 5 millones de dólares de ingresos brutos o financiación en el año anterior, o que ofrezcan un producto o servicio que compita con Datalab. Para usos más amplios hay que negociar licencia con Datalab.
- El modelo no es una publicación de Datalab y Datalab no lo respalda.
- Solo se distribuyen pesos en 8 bits; no hay versión de 16 bits en el repositorio.
- El alcance idiomático se limita a birmano e inglés; no se documentan otros idiomas.
- Riesgo de alucinación y de errores de lectura en páginas con tipografías, ruido o condiciones no cubiertas por el entrenamiento; los benchmarks se basan en páginas de libros y textos en pali, no en todo tipo de documentos.
- Surya 2 entró en bucle o dejó páginas sin leer en 16 de 530 copias evaluadas; este modelo en 4, por lo que persiste un riesgo residual de bucles o lecturas incompletas.
- La decodificación especulativa con `--spec-type draft-mtp` solo aporta mejoras en builds CUDA de NVIDIA según el autor.
- Requiere llama.cpp b12633 o superior para leer la capa de predicción multi-token.
- No se dispone de información sobre sesgos específicos del modelo más allá de los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hlaingmin/surya-2-burmese
- Modelo base Surya OCR 2: https://huggingface.co/datalab-to/surya-ocr-2
- Datalab: https://www.datalab.to/
- Aplicación Kyaukse: https://kyaukse.app
- Licencia (LICENSE en el repositorio): https://huggingface.co/hlaingmin/surya-2-burmese/blob/main/LICENSE
