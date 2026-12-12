# mradermacher/Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF es una cuantizacion GGUF, generada con imatrix, del modelo igorls/Qwen4-35B-A3B-Unbound-v1.0, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4. El trabajo de cuantizacion lo mantiene mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base incorpora etiquetas que sugieren un ajuste orientado a "surgical-alignment" y contenido auditable, ademas de la marca "not-for-all-audiences".

La relevancia de esta publicacion es practica: ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K) para que pueda ejecutarse en hardware de consumo, algo imposible con los pesos originales. El nombre indica 35B de parametros totales y 3B activos, aunque el dato real de safetensors del repositorio base asciende a 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta. La model card menciona que se trata de un modelo de vision, con archivos mmproj en el repositorio estatico.

La licencia declarada es Apache 2.0 y el unico idioma indicado es el ingles. No se dispone de informacion sobre contexto maximo, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el nombre del modelo); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (mas archivo imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el repositorio base |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo MoE con etiquetas que apuntan a "surgical-alignment" y "auditable", lo que sugiere un proceso de alineacion selectiva orientado a la trazabilidad del comportamiento. El nombre indica 35B de parametros totales con 3B activos, aunque el recuento real de safetensors del modelo base es de 56.376.690.560 parametros, por lo que la cifra del nombre no debe tomarse como definitiva. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.).

El trabajo de cuantizacion de mradermacher emplea cuantizaciones i1 generadas con un archivo imatrix, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. La model card indica que se trata de un modelo de vision, con posibles archivos mmproj alojados en el repositorio estatico (mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF). No hay informacion sobre la arquitectura interna del modelo base mas alla de su caracter MoE.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con soporte mediante archivos mmproj.
- Razonamiento de multiples pasos y uso como agente: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.
- Alineacion "quirurgica" y comportamiento auditable, segun las etiquetas del autor del modelo base.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones IQ2 a Q4 permiten ejecutar el modelo en GPUs con 24-48 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos originales en safetensors.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y la licencia Apache 2.0 facilitan integrar el modelo en productos internos sin restricciones de uso comercial.
- Experimentacion con modelos MoE: permite estudiar el comportamiento de un MoE de gran tamano total y pocos parametros activos en entornos con recursos limitados.
- Analisis de imagenes en local: si se descargan los archivos mmproj del repositorio estatico, el modelo puede emplearse para tareas de vision en entornos sin conexion.
- Evaluacion de alineacion y auditabilidad: las etiquetas "surgical-alignment" y "auditable" lo hacen candidato para investigar tecnicas de alineacion selectiva y trazabilidad de respuestas.
- Fine-tuning ligero sobre cuantizaciones: el archivo imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto con llama.cpp.
- Pruebas de robustez y seguridad: la marca "not-for-all-audiences" sugiere contenido no filtrado, util para estudiar comportamientos del modelo en condiciones adversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21-26 GB para cuantizaciones IQ1/IQ2, 27-32 GB para IQ3, 32-37 GB para IQ4, 41-42 GB para Q5 y 52 GB para Q6_K.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) solo para cuantizaciones IQ1/IQ2 con posible offload a RAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones IQ1 e IQ2, y en GPUs de 32 GB o mas con IQ3/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los archivos mmproj requieren un runtime con soporte de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0 (i1-GGUF) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3.8-9B-Distill-uncensored-heretic (GGUF) | 9B | no disponible | no disponible | GGUF en Hugging Face |

La comparativa se limita a modelos de la misma familia de cuantizaciones de mradermacher, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; el rendimiento en castellano no esta garantizado.
- La etiqueta "not-for-all-audiences" indica que el modelo puede generar contenido no filtrado o inapropiado; no es adecuado para aplicaciones orientadas al publico general sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero habitual en modelos de este tipo.
- Discrepancia entre el nombre (35B) y el recuento real de parametros (56,4B); conviene verificar el modelo base antes de dimensionar infraestructura.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- No hay informacion sobre sesgos conocidos, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
