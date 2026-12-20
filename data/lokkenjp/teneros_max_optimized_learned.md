# LokkenJP/TenEros_Max_optimized_learned

## Resumen

TenEros_Max_optimized_learned es un repositorio de checkpoints cuantizados del modelo de generacion de video TenStrip/10Eros-Max (ErosMax v1 Ref2VA Orthfix), construido sobre la arquitectura MiniMax-H3. Lo publica el usuario LokkenJP y ofrece cuatro niveles de cuantizacion (HQ, Ultra, Compact y Micro) del transformer en precision BF16 original, con pesos empaquetados en W3/W4/W5/W6 e INT8 y un refiner de tokens tambien cuantizado. El objetivo es reducir el peso en disco y el consumo de VRAM manteniendo el comportamiento de generacion en ocho pasos (Turbo) del modelo base.

La relevancia practica del repositorio radica en que el transformer original en BF16 resulta inviable en GPUs de consumo, mientras que estas variantes van de 9,995 GB (Micro) a 22,89 GB (Ultra), lo que permite ejecutar el pipeline en ComfyUI con hardware mas modesto. La cuantizacion no es post-entrenamiento clasica: el autor aplica un ajuste "activation-aware" y "learned" sobre los pesos ya cuantizados para aproximar las salidas de cada capa del transformer BF16 y reducir el error de reconstruccion.

El modelo genera video a partir de texto, de una imagen inicial o de medios de referencia, e incluye generacion de audio asociada. Esta etiquetado como no apto para todo publico y, segun la model card, puede producir contenido adulto explicito. La licencia es la MiniMax-H3 Community License Agreement, no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (familia MiniMax-H3), con refiner de tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8 (activation-aware, learned); BF16 en los extremos en la variante Ultra |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta `license: other`) |
| Formato de pesos | safetensors (con ficheros `.sha256` y `.quantization.json` asociados) |

Variantes publicadas y tamano en disco (GB decimales):

| Variante | Tamano | Precision | Notas |
|---|---:|---|---|
| HQ (recomendada) | 17,92 GB | W6 + INT8, refiner INT8 | Punto de partida para uso diario |
| Ultra | 22,89 GB | INT8 aprendido en bloques centrales, BF16 en extremos y refiner | Menor error medido |
| Compact | 13,99 GB | W4, W6 e INT8, mismo refiner que HQ | Ahorra 3,93 GB frente a HQ |
| Micro | 9,995 GB | W3, W4, W5 y refiner W5 | Mayor compromiso de calidad |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion para generacion conjunta de video y audio de la familia MiniMax-H3, en la variante Ref2VA (referencia a video y audio) con correccion ortogonal ("Orthfix") y destilado para funcionar en ocho pasos de muestreo (8stepTurbo). El pipeline completo no esta contenido en este repositorio: el transformer se distribuye aqui, mientras que el codificador de texto (Qwen3-VL adaptado a H3), los VAE de video y audio y el upscaler latente son descargas separadas, en parte alojadas en Comfy-Org/MiniMax-H3.

El trabajo tecnico de este repositorio consiste en cuantizar el transformer BF16 para ComfyUI y ajustar los pesos empaquetados mediante un procedimiento "activation-aware" y "learned" que busca reproducir las salidas de capa del modelo original. La variante Ultra conserva BF16 en los bloques iniciales y finales y en todo el refiner, aplicando INT8 aprendido en los bloques intermedios; las demas variantes reparten precisiones W3 a W6 segun el nivel. El autor documenta el procedimiento en un fichero de vision tecnica incluido en el repositorio. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen inicial (image-to-video).
- Generacion condicionada por medios de referencia (Ref2VA), con soporte de varias referencias en el prompt.
- Generacion de audio junto al video, con VAE de audio dedicado en el pipeline.
- Muestreo en ocho pasos (Turbo), lo que reduce el coste de inferencia frente a schedulers convencionales.
- Integracion nativa con ComfyUI mediante grafos de nodos y workflows de ejemplo en JSON.
- Soporte de upscaling latente mediante modelo auxiliar.
- Capacidad de contenido adulto explicito (etiqueta `not-for-all-audiences`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni etiquetas think.

## Casos de uso

- Produccion de clips cortos para redes sociales: el modelo permite generar video con audio desde un prompt de texto en ocho pasos, lo que encaja en flujos iterativos donde se prueban varias ideas y se descartan rapidamente.
- Animacion de imagenes fijas: la modalidad image-to-video permite dar movimiento a ilustraciones, fotogramas clave o renders 3D, util en previsualizacion de storyboards.
- Consistencia de personajes con referencias: la variante Ref2VA acepta medios de referencia, de modo que se puede mantener la apariencia de un personaje entre planos usando la misma imagen de referencia en cada generacion.
- Prototipado de anuncios y piezas de marketing: con la variante HQ (17,92 GB) se pueden generar borradores con audio en una estacion de trabajo con GPU de 24 GB, antes de pasar a un render final con la variante Ultra.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio publica mapas de cuantizacion por matriz (`.quantization.json`) y checksums, lo que permite reproducir y comparar el error de reconstruccion entre niveles W3 a W6.
- Despliegue en equipos con VRAM limitada: la variante Micro (9,995 GB) hace viable la inferencia en GPUs de consumo con offloading, a cambio de una perdida de calidad asumida por el autor.
- Generacion de audio sincronizado en piezas de video: el pipeline incluye VAE de audio, por lo que se obtiene pista sonora junto al video sin un modelo separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona cualitativamente que Ultra presenta el "menor error medido" y que Micro implica el "mayor compromiso de calidad", pero no se aportan cifras de metricas como FVD, CLIP score, VBench ni comparaciones numericas entre variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El autor indica que depende de la resolucion, la duracion, el offloading y los demas modelos cargados. Como referencia, el transformer ocupa entre 9,995 GB (Micro) y 22,89 GB (Ultra) en disco, a lo que hay que sumar el codificador de texto Qwen3-VL, los VAE de video y audio y el upscaler latente.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de checkpoint, las variantes Compact y Micro son las unicas plausibles en GPUs de consumo de 16-24 GB con offloading; HQ y Ultra requieren GPUs de gama profesional o de datacenter.
- Cabe en GPU de consumo: previsiblemente si con las variantes Compact y Micro y tecnicas de offloading, aunque el autor no confirma modelos concretos.
- Opciones de despliegue: ComfyUI con soporte nativo de MiniMax-H3 y Comfy Kitchen en version actual. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponible. El modelo esta destilado a ocho pasos, lo que reduce el numero de evaluaciones del transformer frente a un scheduler de 50 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del checkpoint | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TenEros_Max_optimized_learned (HQ) | Transformer de video cuantizado (H3) | 17,92 GB | no disponible | MiniMax-H3 Community License | Hugging Face, 433.259 descargas |
| TenStrip/10Eros-Max (base) | Transformer de video BF16 (H3) | no disponible (BF16, mayor) | no disponible | MiniMax-H3 Community License | Hugging Face |
| LokkenJP/Qwen3-VL-H3_optimized_learned | Codificador de texto cuantizado (complementario) | no disponible | no disponible | no disponible | Hugging Face |
| Comfy-Org/MiniMax-H3 | VAE de video/audio y upscaler (complementarios) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos para comparar con alternativas de otros fabricantes (por ejemplo, modelos de video de codigo abierto de la competencia) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Contenido adulto: el modelo esta etiquetado `not-for-all-audiences` y, segun la model card, puede generar material explicito. No es apto para productos dirigidos al publico general sin filtrado adicional.
- Restricciones de licencia: la MiniMax-H3 Community License Agreement no es una licencia abierta estandar; es obligatorio revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Perdida de calidad por cuantizacion: las variantes Compact y Micro introducen error de reconstruccion adicional; el autor advierte explicitamente de que Micro conlleva el mayor compromiso de calidad.
- Dependencias externas: el repositorio solo contiene el transformer. Sin el codificador de texto Qwen3-VL adaptado, los VAE y el upscaler, el modelo no es funcional.
- Requisitos de software: necesita una version actual de ComfyUI con soporte nativo de MiniMax-H3 y nodos personalizados indicados en los grafos de ejemplo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; en modelos de difusion de video el riesgo se manifiesta como artefactos visuales, incoherencias temporales y desviaciones del prompt.
- Idiomas: no disponibles; no se especifica el soporte multilingue de los prompts.
- Tamano del repositorio: 471,5 GB en total, lo que exige planificar el almacenamiento antes de clonar o descargar.
- Fechas del repositorio: la informacion indica creacion el 2026-08-29 y actualizacion el 2026-12-20; conviene verificar la vigencia de los enlaces y de los workflows antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint base BF16: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Codificadores de texto Qwen3-VL para H3: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Vision tecnica de la cuantizacion: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/H3_EROSMAX_V1_REF2VA_ORTHFIX_V2D_TECHNICAL_OVERVIEW.md
- Modelos complementarios de Comfy-Org para MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
