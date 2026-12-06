# bachdgvn/bfind-siglip2-text

## Resumen

bfind-siglip2-text es el codificador de texto del modelo SigLIP 2 base/256 de Google, destilado y optimizado por el desarrollador bachdgvn para la aplicación de búsqueda local de fotos y vídeos bfind. Se trata de una versión reducida del text tower original de `google/siglip2-base-patch16-256`, convertida a ONNX y con el vocabulario recortado de 256.000 a 89.669 tokens, lo que reduce el tamano del fichero de 443 MB a 123 MB y el consumo de RAM de busqueda de 1,2-2,2 GB a unos 190 MB.

El modelo resuelve el problema de ejecutar busqueda semantica imagen-texto en un portatil convencional sin GPU dedicada, manteniendo practicamente intacta la calidad de recuperacion. Conserva el vocabulario completo para vietnamita, ingles y chino (incluidos todos los tokens con caracteres CJK), por lo que el tokenizador produce exactamente la misma segmentacion que el original en esos idiomas.

Es relevante porque demuestra una tecnica de compresion (poda de vocabulario cerrada bajo las fusiones BPE, mas cuantizacion por bloques de 8 bits de la tabla de embeddings) que permite desplegar un encoder multimodal de 400M de parametros en entornos de bajos recursos. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (text tower de SigLIP 2, vision-language encoder) |
| Parametros totales | no disponible (el text tower de SigLIP 2 base ronda los 400M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de entrada (maximo 63 ids + eos) |
| Tipos de cuantizacion | Pesos q4f16 originales; tabla de embeddings en bloques de 8 bits (block size 32) |
| Idiomas soportados | vietnamita, ingles, chino (vocabulario recortado a estos tres) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`text_model_bfind.onnx`, 122.733.559 bytes) + tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es el text tower de SigLIP 2 base/256, un transformer de codificacion de texto que proyecta frases a un espacio de embeddings alineado con el vision tower mediante aprendizaje contrastivo. No se ha reentrenado: las modificaciones respecto al original son puramente estructurales. Primero, se poda el vocabulario de 256.000 a 89.669 tokens, conservando el texto en minusculas de vietnamita e ingles mas todos los tokens que contienen algun caracter CJK; el conjunto es cerrado bajo las fusiones BPE del tokenizador, de modo que la segmentacion es identica a la del vocabulario completo. Los ids se renumeran de forma densa, salvo los ids 0-3 (pad, eos, bos, unk) que mantienen su numero.

Segundo, la tabla de embeddings de tokens se almacena en bloques de 8 bits (tamano de bloque 32) y se lee mediante el operador `GatherBlockQuantized` de ONNX Runtime. Solo se sustituyeron el inicializador de embeddings y el nodo Gather que lo lee; el resto de pesos son byte a byte los q4f16 originales. El resultado es un fichero de 123 MB frente a 443 MB. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que el modelo hereda el entrenamiento del SigLIP 2 original de Google (Tschannen et al., 2025).

## Capacidades

- Codificacion de texto para busqueda semantica imagen-texto (text-to-image retrieval) en modo zero-shot.
- Clasificacion de imagenes zero-shot mediante comparacion de embeddings texto-imagen.
- Soporte multilingue en vietnamita, ingles y chino, con tokenizacion identica al vocabulario completo en esos idiomas.
- Generacion de embeddings normalizados L2 (`pooler_output`) listos para similitud coseno.
- Ejecucion en CPU via ONNX Runtime (dominio `com.microsoft`), sin necesidad de GPU.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.

## Casos de uso

- Busqueda local de fotos en un portatil: la aplicacion bfind indexa las imagenes con el vision tower y consulta con este text encoder para recuperar fotos por descripcion en lenguaje natural, con un consumo de RAM de unos 190 MB.
- Busqueda de video offline: permite consultar fotogramas indexados mediante descripciones textuales en vietnamita, ingles o chino sin conexion a internet.
- Clasificacion zero-shot de imagenes en pipelines de etiquetado: se comparan los embeddings de la imagen con embeddings de etiquetas candidatas para asignar categorias sin entrenamiento especifico.
- Filtrado y organizacion de bibliotecas fotograficas personales: agrupar o recuperar imagenes por contenido semantico en dispositivos de gama baja.
- Aplicaciones de escritorio de gestion documental con imagenes: busqueda por texto sobre capturas, escaneos o miniaturas en entornos sin GPU.
- Prototipado rapido de sistemas de recuperacion multimodal: al ser ONNX y ligero, sirve para validar pipelines de retrieval antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de recuperacion texto-imagen (text-to-image) en Crossmodal-3600 (3.600 imagenes, una caption por idioma), con los mismos embeddings de vision q4. Metricas R@1 / R@5 / R@10:

| Modelo de texto | Vietnamita | Ingles | Chino |
|---|---|---|---|
| Original q4f16 (256k tokens) | 0,610 / 0,855 / 0,914 | 0,546 / 0,807 / 0,878 | 0,417 / 0,686 / 0,772 |
| Este modelo (90k tokens) | 0,611 / 0,854 / 0,914 | 0,544 / 0,807 / 0,877 | 0,417 / 0,684 / 0,772 |

La degradacion es marginal (diferencias de 0,001-0,002 en R@5 y R@10), lo que confirma que la poda de vocabulario y la cuantizacion de embeddings no afectan de forma apreciable a la calidad en los tres idiomas soportados.

## Requisitos de hardware

- RAM estimada: unos 190 MB para la busqueda, frente a 1,2-2,2 GB del modelo original.
- Tamano en disco: 123 MB el modelo ONNX mas 4,6 MB el tokenizador.
- GPU: no requiere GPU; esta disenado para ejecucion en CPU en un portatil convencional.
- Cabe en cualquier equipo consumer; no se especifican modelos de GPU recomendados porque el caso de uso es CPU.
- Despliegue: ONNX Runtime >= 1.20 (necesario por el dominio `com.microsoft` y el operador `GatherBlockQuantized`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bfind-siglip2-text | no disponible (text tower base) | 64 tokens | vi, en, zh | Apache 2.0 | ONNX (123 MB) |
| google/siglip2-base-patch16-256 | no disponible (base) | 64 tokens | multilingue | Apache 2.0 | safetensors / ONNX |
| onnx-community/siglip2-base-patch16-256-ONNX (q4f16) | no disponible | 64 tokens | multilingue | Apache 2.0 | ONNX (443 MB) |

La ventaja frente a las alternativas es el menor tamano (123 MB frente a 443 MB) y menor RAM (190 MB frente a 1,2-2,2 GB) con calidad practicamente identica, a costa de limitar el vocabulario a vietnamita, ingles y chino.

## Limitaciones y advertencias

- Solo soporta vietnamita, ingles y chino; el texto en otros idiomas se tokenizara de forma degradada o incorrecta al haberse podado el vocabulario.
- Entrada limitada a 64 tokens (63 ids + eos); textos mas largos deben truncarse.
- Es unicamente un encoder de texto: no genera texto ni razona; requiere emparejarse con el vision tower (`onnx/vision_model_q4.onnx`) para funcionar.
- Requiere ONNX Runtime >= 1.20; versiones anteriores no soportan el operador de embeddings cuantizados.
- El texto debe pasarse en minusculas y sin tokens especiales, con eos anadido y padding a 64.
- Riesgo de sesgo heredado del SigLIP 2 original de Google, no evaluado de forma independiente en esta version.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (seccion 4b) respecto al modelo original.
- No se han publicado resultados de benchmarks mas alla de Crossmodal-3600 en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bachdgvn/bfind-siglip2-text
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Vision tower emparejado: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- Paper de SigLIP 2: Tschannen et al., *SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features*, 2025 (referenciado en la model card; no se proporciona URL directa).
