# Gabriel/diffu-moss-above

## Resumen

diffu-moss-above es un ajuste fino completo del transformador de difusión (DiT) de MOSS-Image-Base, publicado por el usuario Gabriel en Hugging Face. No es un modelo de texto a imagen de propósito general: es un modelo de dibujo especializado en generar páginas completas de archivo sintéticas con escritura manuscrita sueca de los siglos XVI a XIX, imitando el aspecto y la pluma de una página de muestra aportada como referencia.

El modelo forma parte del proyecto diffu, una herramienta orientada a la creación de datos sintéticos para reconocimiento de escritura manuscrita a nivel de página (HTR). El flujo de trabajo recibe un diseño de página (un fichero PAGE/ALTO o las cajas de las líneas en JSON), el texto exacto que debe escribirse en cada línea y una página de muestra; como salida produce una imagen de página junto con sus etiquetas ALTO y PAGE exactas, lo que permite entrenar sistemas de transcripción sin anotación manual.

La innovación principal frente a su predecesor diffu-moss-r6b es la colocación de la muestra: los tokens de la página de referencia se sitúan justo encima de la página dibujada (referencia "above") en lugar de superpuestos, y además el modelo se entrenó para tomar la caligrafía de la muestra, emparejando cada ventana de una página con otra ventana de la misma página. Trabaja a 2 megapíxeles y solo distribuye los pesos del DiT (5.082.308.608 parámetros, bfloat16), reutilizando el codificador de texto, tokenizador, VAE y scheduler de MOSS-Image-Base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de MOSS-Image, implementado como `diffu_moss.transformer.MossTransformer` en diffu |
| Parámetros totales | 5.082.308.608 (solo el DiT; el codificador de texto y el VAE de MOSS-Image-Base no se incluyen) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por prompt de layout y tokens de imagen de la muestra) |
| Tipos de cuantización | bfloat16 en los pesos publicados; MXFP8 experimental (compute capability 10.0 o superior), no recomendado por el autor |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`), más `config.json` y `export.json`; librería diffusers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del DiT de MOSS-Image-Base, un transformer de difusión para generación de imágenes condicionada por texto. La diferencia arquitectónica clave es el parámetro `reference_place: above` en `config.json`: los tokens de la imagen de referencia (la página de muestra) se colocan en la secuencia en las posiciones inmediatamente superiores a la página dibujada, donde caerían las líneas anteriores a la primera de la página, en lugar de superponerse token a token como hace el pipeline original de MOSS-Image. El codificador de texto, el tokenizador, el VAE y el scheduler son los de MOSS-Image-Base sin modificar.

El entrenamiento se realizó sobre páginas de 2 megapíxeles (frente a aproximadamente 1 MP de r6b), con tres pasadas sobre los datos y una reducción progresiva de la tasa de aprendizaje al final. Cada ventana de una página se emparejó como muestra con otra ventana de la misma página (mismo escribano y misma hoja), de modo que el modelo aprendió a extraer la pluma exclusivamente de la muestra. Los pesos publicados corresponden a la media móvil exponencial (decay 0.999) en el último paso, el 10.257. El autor documenta además optimizaciones de inferencia: guiado solo en la primera mitad de los pasos, compilación anticipada de los bloques conjuntos y compilación en carga, con ganancias medidas de entre 1,5x y 1,74x por paso.

## Capacidades

- Generación de imágenes de páginas de archivo completas a 2 MP con escritura manuscrita sintética en sueco de los siglos XVI a XIX.
- Condicionamiento por layout: lee un prompt de tipo MOSS Layout con un ítem de texto por línea, su texto exacto y su caja delimitadora.
- Transferencia de estilo de escritura: toma papel, tinta y caligrafía de una página de muestra (escaneo JPEG o PNG) aportada como tokens de imagen adicionales.
- Producción de etiquetas exactas: genera junto a la imagen las anotaciones ALTO y PAGE correspondientes a las líneas dibujadas.
- Generación de datos sintéticos para entrenamiento de sistemas HTR a nivel de página.
- Control de la escala de escritura de la muestra mediante `sample_size: legible`.
- No soporta tool calling, agentes, visión general, audio ni modos de razonamiento; es un modelo de difusión text-to-image especializado.

## Casos de uso

- Generación de corpus sintéticos para HTR: el modelo dibuja páginas completas con sus etiquetas ALTO y PAGE exactas, lo que permite entrenar modelos de reconocimiento de escritura histórica sin coste de anotación manual.
- Aumento de datos de archivo: a partir de un escaneo real de muestra se pueden generar múltiples páginas con la misma mano y papel, ampliando un conjunto pequeño de documentos suecos de los siglos XVI-XIX.
- Prueba de pipelines de transcripción: sirve para validar de extremo a extremo un sistema de transcripción de página completa con datos cuya verdad fundamental se conoce con exactitud.
- Reconstrucción de layouts: dado un fichero PAGE/ALTO de un documento real, el modelo puede redibujar la misma estructura con otra caligrafía de referencia, útil para estudiar la robustez de un reconocedor frente a variaciones de escritor.
- Investigación en análisis de documentos históricos: generación controlada de páginas con cajas de línea conocidas para evaluar segmentadores y detectores de líneas.
- Creación de material docente y de demostración: páginas de archivo sintéticas con texto conocido para cursos de paleografía o de procesamiento de documentos, sin necesidad de derechos sobre originales.
- Experimentación con difusión condicionada por referencia: el ajuste con `reference_place: above` sirve como caso de estudio de colocación de tokens de referencia en transformers de difusión.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Sí documenta mediciones internas de fidelidad de la tinta y de velocidad de inferencia:

| Métrica | Valor |
|---|---|
| Distancia de color de tinta a la muestra (Delta E), guidance 3.0 | 11,0 |
| Distancia de color de tinta a la muestra (Delta E), guidance 2.5 | 7,8 |
| Distancia de color de tinta a la muestra (Delta E), guidance 2.0 | 5,2 |
| Distancia de color de tinta a la muestra (Delta E), guidance 1.5 | 3,2 |
| Grosor de trazo frente a la muestra, guidance 3.0 | 1,23x |
| Grosor de trazo frente a la muestra, guidance 1.5 | 1,06x |
| Tiempo por página guiada, DGX Spark (bfloat16, bloques compilados) | 160 s (frente a 231 s sin compilar) |
| Página de 8 pasos en ZeroGPU | 14-15 s |
| Aceleración por paso con `--compile-blocks` | 1,74x |
| Aceleración por paso con proyecciones MXFP8 | 2,41x (no recomendado: altera tinta y letras) |

## Requisitos de hardware

- VRAM estimada: los pesos del DiT en bfloat16 ocupan 10,2 GB; a ello hay que sumar el codificador de texto, el VAE y el scheduler de MOSS-Image-Base y las activaciones a 2 MP, por lo que se recomienda una GPU con al menos 24 GB para inferencia cómoda.
- GPU recomendadas: A100, H100 y DGX Spark (mediciones del autor); tarjetas Blackwell (compute capability 10.0 o superior) para las optimizaciones de compilación y MXFP8.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en tarjetas de 16 GB o menos haría falta cuantización, no documentada por el autor.
- Despliegue: no se usa con vLLM, llama.cpp, Ollama ni TGI; requiere el repositorio diffu (commit `b8e07de` o posterior) con los comandos `diffu-moss-init` y `diffu-generate`, y opcionalmente `diffu-moss-aoti` para compilación anticipada. El plugin de SGLang de MOSS-Image no es compatible.
- Latencia: 160 s por página guiada a 2 MP en DGX Spark con bloques compilados; 14-15 s por página de 8 pasos en ZeroGPU; el guiado solo en la primera mitad de los pasos reduce el tiempo un 26-27 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-moss-above | 5.082 M (DiT) | 2 MP | Páginas de archivo sintéticas con muestra "above" | Apache 2.0 | Hugging Face (Gabriel) |
| diffu-moss-r6b | no disponible en la información | ~1 MP | Páginas de archivo sintéticas con muestra superpuesta | Apache 2.0 (según su card) | Hugging Face (Gabriel) |
| MOSS-Image-Base | no disponible en la información | no disponible | Texto a imagen general | no disponible en la información | Hugging Face (OpenMOSS-Team) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo genera escritura manuscrita en sueco; no es multilingüe ni un modelo de texto a imagen general.
- Requiere una página de muestra para transferir papel, tinta y caligrafía; sin ella el comportamiento no está documentado.
- El guiado por defecto (3.0) produce tinta demasiado oscura y trazo un 23 % más grueso que la muestra; el autor recomienda `--guidance 2`.
- La colocación de la muestra es incompatible con el pipeline original de MOSS-Image, con la configuración de r6b y con el plugin de SGLang: usar esos caminos introduce entradas para las que el modelo no fue entrenado.
- Las proyecciones MXFP8 alteran la tinta y las letras; el autor no las recomienda todavía.
- No hay datos publicados sobre sesgos, tasa de alucinación (entendida como texto mal dibujado) ni evaluación con muestras de otro escribano a guiados bajos.
- El repositorio solo contiene el DiT; es imprescindible descargar MOSS-Image-Base en la revisión indicada para obtener el codificador de texto, tokenizador, VAE y scheduler.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad histórica o paleográfica de las páginas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-moss-above
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo predecesor: https://huggingface.co/Gabriel/diffu-moss-r6b
- Repositorio diffu: https://github.com/Borg93/diffu2
- Documentación de inferencia de diffu: `docs/INFERENCE.md` dentro del repositorio anterior
- No se han encontrado en la búsqueda web otros enlaces relevantes (papers, blogs o demos) para este modelo.
