# mradermacher/Auren-BF16-i1-GGUF

## Resumen

Auren-BF16-i1-GGUF es la publicacion de cuantizaciones GGUF en formato imatrix (i1) del modelo Auren, desarrollado por Zapdev-Labs, realizada por el usuario mradermacher. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.070.385.152 parametros totales, etiquetado por el autor como especializado en revision de seguridad (security-review) y asociado a las etiquetas inkling-2 e inkling2_loop.

El repositorio reune mas de veinte variantes de cuantizacion GGUF con tamanos que van de 8,7 GB (IQ1_S) a 23,6 GB (Q6_K), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. La model card indica que se trata de un modelo con capacidad de vision, aunque los ficheros mmproj no se incluyen en este repositorio sino en el repositorio estatico hermano.

La relevancia actual radica en que ofrece una via practica de ejecucion local de un modelo MoE de 26B con licencia Apache 2.0, algo poco frecuente en modelos de ese tamano, y con cuantizaciones optimizadas mediante imatrix que mejoran la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun etiquetas del autor |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas en formato i1 con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en BF16) |

## Arquitectura y entrenamiento

La informacion disponible indica que Auren es un modelo de arquitectura mixture-of-experts (MoE) con 26.070.385.152 parametros totales, etiquetado con los identificadores inkling-2 e inkling2_loop, lo que sugiere un diseno de bucle o iteracion interna, aunque no se detalla su funcionamiento. El modelo base se distribuye en BF16 en el repositorio Zapdev-Labs/Auren-BF16 y esta orientado, segun las etiquetas, a tareas de revision de seguridad (security-review) y conversacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Las cuantizaciones i1 de este repositorio se generaron con ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Razonamiento y revision de seguridad (security-review) como dominio destacado por el autor.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico hermano (mradermacher/Auren-BF16-GGUF).
- Arquitectura MoE, que en teoria permite activar solo un subconjunto de parametros por token, aunque no se especifica el numero de parametros activos.
- Soporte de ejecucion mediante llama.cpp y otros motores compatibles con GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Revision de seguridad de codigo en local: el modelo esta etiquetado como security-review y puede ejecutarse en GGUF con cuantizaciones Q4_K_M o Q5_K_M en una GPU de consumo, permitiendo analizar repositorios sin enviar codigo a servicios externos.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable con llama.cpp, se puede integrar en estaciones de trabajo aisladas para tareas conversacionales y de analisis sobre datos sensibles.
- Prototipado rapido en portatiles con GPU: las cuantizaciones IQ2/IQ3 (9,7-14,3 GB) permiten probar un MoE de 26B en GPUs de 12-16 GB de VRAM, algo inviable con el modelo en BF16 (mas de 50 GB).
- Analisis de imagenes en local: con los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto para tareas de descripcion o revision visual, siempre que el motor GGUF soporte vision.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y mas de veinte variantes, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para elegir el punto optimo entre tamano y rendimiento.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI, utiles para sustituir modelos en servicios existentes.
- Generacion de cuantizaciones propias: el fichero imatrix incluido (0,2 GB) permite generar cuantizaciones personalizadas con llama.cpp para ajustar tamano y calidad a un hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - IQ1_S: ~8,7 GB
  - IQ2_M: ~10,8 GB
  - IQ3_M: ~13,0 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 24 GB como RTX 4090, RTX 3090 o A5000; para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB con IQ3_M o inferiores; en GPUs de 12 GB con IQ2_M o IQ3_XS.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requeririan el modelo base en BF16.
- Latencia y throughput estimados: no disponible.
- Nota: el modelo en BF16 requiere mas de 50 GB de VRAM, por lo que las cuantizaciones GGUF son la via practica para hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Auren-BF16-i1-GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF (i1 imatrix) | Vision, security-review, solo ingles |
| Mixtral 8x7B | 46,7 B (MoE, ~12,9 B activos) | 32K | Apache 2.0 | GGUF, safetensors | Referencia MoE abierta, multilingue |
| Qwen2.5-32B | 32,5 B (denso) | 128K | Apache 2.0 | GGUF, safetensors | Denso, multilingue, sin vision en la variante base |
| Gemma 2 27B | 27,2 B (denso) | 8K | Gemma Terms | GGUF, safetensors | Denso, licencia no Apache |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de Auren para comparar calidad. Auren destaca por ser MoE con licencia Apache 2.0 y capacidad de vision, pero su soporte linguistico se limita al ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado solo en ingles, es probable que presente sesgos culturales anglosajones.
- Riesgo de alucinacion: no se han publicado evaluaciones; como todo modelo generativo, existe riesgo, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2_K_S) donde el autor advierte de "very low quality" o "for the desperate".
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, por lo que no se debe asumir una ventana larga sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Zapdev-Labs/Auren-BF16 por si anade condiciones adicionales.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M degradan la calidad de forma notable segun las notas del autor; para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj para vision no estan en este repositorio sino en el estatico. El repositorio ocupa 311,6 GB en total, por lo que hay que descargar solo el fichero deseado. No hay benchmarks publicados que avalen el rendimiento en tareas concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Auren-BF16-i1-GGUF
- Modelo base: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Auren-BF16-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Auren-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil del cuantizador: https://huggingface.co/mradermacher
