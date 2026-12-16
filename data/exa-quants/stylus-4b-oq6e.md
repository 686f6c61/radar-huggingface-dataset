# exa-quants/Stylus-4B-oQ6e

## Resumen

Stylus 4B oQ6e es una cuantización de 6 bits del modelo Stylus 4B, desarrollado por exalandru y redistribuido por exa-quants. Se trata de un reescritor de prompts especializado: recibe una idea en bruto, potencialmente en cualquier idioma, junto con el nombre del modelo generativo de destino, y devuelve únicamente el prompt final con el formato que ese destino espera (párrafo descriptivo, etiquetas, caption estructurado o JSON).

El modelo está construido sobre arquitectura Gemma 4 y cuenta con 4.000 millones de parámetros. Su propósito es actuar como capa intermedia entre el usuario y modelos de generación de imagen, vídeo, audio y música, cubriendo 34 destinos distintos con reglas de formato específicas para cada uno. Está integrado como reescritor de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer.

Esta variante oQ6e está cuantizada con la librería MLX para Apple Silicon, lo que permite ejecutar el modelo en local en un portátil. La licencia Apache 2.0 facilita su uso comercial y su integración en productos propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) |
| Parámetros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ6e (6 bits por peso, formato oQ/oQe) |
| Idiomas soportados | no disponible (la model card indica que acepta entradas en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Stylus 4B se basa en la arquitectura Gemma 4, un transformer de 4.000 millones de parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación principal del modelo no es arquitectónica, sino de especialización: está entrenado para reescribir peticiones en bruto en prompts con el formato exacto que esperan 34 modelos generativos de destino (imagen, vídeo, música y canción). El modo de razonamiento está desactivado en la plantilla de chat, de modo que el modelo produce directamente el prompt sin preámbulo ni explicaciones.

Esta variante oQ6e aplica una cuantización de 6 bits por peso mediante el formato oQ/oQe de exa-quants, orientado a MLX y Apple Silicon. El repositorio ocupa 6,3 GB.

## Capacidades

- Reescritura de prompts para 34 modelos de destino de imagen, vídeo, música y canción, cada uno con su formato propio.
- Acepta ideas de entrada en cualquier idioma y produce el prompt en el formato requerido por el destino.
- Salida limpia: únicamente el prompt, sin preámbulo, explicación ni advertencias.
- Generación de texto conversacional: si se pregunta sin línea `Target:`, responde sobre sí mismo y sobre la Quantum Suite.
- Soporte de formatos de salida variados: párrafo descriptivo, listas de etiquetas, captions estructurados y JSON.
- No escribe parámetros de generación (relación de aspecto, duración, semilla) dentro del prompt; esos se pasan directamente al modelo de destino.
- Modo de razonamiento desactivado en la plantilla de chat.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea breve y Stylus la expande a un párrafo descriptivo detallado con composición, iluminación, paleta y estilo, listo para pegar en el modelo de destino.
- Creación de prompts para vídeo: con destinos como ltx, Stylus transforma una descripción escueta en un prompt de vídeo con la estructura temporal y de movimiento que el modelo espera, respetando el presupuesto de 1.100 tokens.
- Composición musical y de canciones: con destinos de música y canción, genera prompts con la estructura y el vocabulario técnico adecuados, con un presupuesto de hasta 1.400 tokens.
- Prompts en JSON para pipelines automatizados: para los destinos que requieren JSON, Stylus produce la estructura exacta, lo que permite encadenar la salida directamente a un pipeline de generación sin postprocesado.
- Integración en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como reescritor de prompts integrado, descargándolo desde la hoja de modelos sin configuración adicional.
- Traducción y adaptación de ideas multilingües: un usuario puede escribir en francés, español o cualquier idioma y obtener el prompt en el formato y el idioma que espera el modelo de destino.
- Ejecución local en portátil: al estar cuantizado a 6 bits en MLX, permite reescribir prompts sin conexión y sin coste de API en equipos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,3 GB en disco; la memoria unificada necesaria para inferencia es del orden de esa cifra más el overhead de contexto y caché KV.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato pensado para GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; con 16 GB o más hay margen holgado.
- Opciones de despliegue: mlx-lm directamente en Python; oMLX u otro servidor con API compatible con OpenAI; integración nativa en las apps Quantum.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| exa-quants/Stylus-4B-oQ6e | 4B (sin verificar) | no disponible | Apache 2.0 | safetensors (MLX, 6 bits) | Hugging Face |
| exa-quants/Stylus-4B-oQ4e | 4B (sin verificar) | no disponible | Apache 2.0 | safetensors (MLX, 4,801 bits/peso, 4,48 GB) | Hugging Face |
| exalandru/Stylus-4B | 4B | no disponible | Apache 2.0 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que en la información disponible no aparecen modelos de reescritura de prompts comparables de otros autores.

## Limitaciones y advertencias

- El recuento de parámetros de 4B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La longitud de contexto no está documentada.
- El modo de razonamiento está desactivado en la plantilla de chat; activarlo en un cliente no tiene efecto.
- Con temperatura alta (como el valor por defecto de 1 en muchos clientes) el modelo empieza a inventar detalles; se recomienda temperatura 0,2 o 0 para resultados reproducibles.
- Para el destino `anima` es necesario aplicar una penalización de repetición de 1,1 sobre los últimos 64 tokens.
- Los parámetros de generación (relación de aspecto, duración, semilla) no se incluyen en el prompt y deben pasarse al modelo de destino.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ6e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del proyecto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
