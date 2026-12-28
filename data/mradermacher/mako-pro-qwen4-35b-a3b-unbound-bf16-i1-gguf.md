# mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF es una cuantizacion GGUF de tipo i1 (weighted/imatrix) publicada por mradermacher sobre el modelo SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16, un modelo derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). El sufijo "35B-A3B" indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos.

El modelo original combina caracteristicas del ecosistema Qwen4 (MoE, BF16, soporte multimodal mediante proyector de vision) con una maniobra de merge por "delta-transplant" y la marca "Unbound", orientada a reforzar capacidades de codigo y conversacion. Esta ficha describe la variante GGUF, cuyo proposito practico es permitir ejecucion local y en servidores de bajo presupuesto mediante llama.cpp y derivados, con un abanico de cuantizaciones desde IQ1_S (20,1 GB) hasta Q6_K y superiores.

La relevancia es practica: el repositorio pesa 687,6 GB por acumular todas las variantes, pero cada fichero individual permite ajustar el compromiso calidad-velocidad-memoria. La licencia Apache 2.0 y la disponibilidad de ficheros imatrix hacen que sea utilizable en entornos comerciales, aunque el rendimiento degradado de las cuantizaciones extremas debe tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4; modelo multimodal con proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la denominacion comercial indica ~35B |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; dato no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 weighted/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL (small) |
| Idiomas soportados | Ingles (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base esta en BF16/Safetensors con libreria transformers |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos de la familia Qwen4 en precision BF16, con 56,37 mil millones de parametros totales y alrededor de 3 mil millones activos por token (deducido del identificador 35B-A3B). Incluye componentes multimodales (proyecto de vision) que en las publicaciones GGUF se distribuyen como ficheros mmproj en el repositorio estatico. La model card menciona tecnicas de merge y "delta-transplant" combinadas con el prefijo "Unbound", lo que sugiere una fusion de pesos de modelos derivados para potenciar codificacion y conversacion, aunque no se documenta la metodologia exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de RLHF, DPO o RL con verificadores. Tampoco se detalla el esquema de atencion, la ventana de contexto ni posibles innovaciones como decodificacion especulativa o atencion lineal. Las cuantizaciones publicadas son de tipo imatrix/weighted, construidas con un fichero imatrix (0,5 GB) que guia la asignacion de bits por tensor.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat.
- Capacidades de programacion avanzadas segun los tags `coding` del repositorio.
- Soporte multimodal declarado (vision) mediante ficheros mmproj en el repositorio estatico.
- Razonamiento multi-paso y flujos conversacionales, si bien la model card no documenta el modo de razonamiento ni etiquetas think.
- Integracion con endpoints compatibles (tag `endpoints_compatible`), lo que permite desplegarlo tras APIs tipo OpenAI.
- Ejecucion local mediante llama.cpp y Ollama, al estar en formato GGUF.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistencia de programacion local: el modelo puede usarse con llama.cpp u Ollama para autocompletar y revisar codigo en entornos de desarrollo sin conexion, gracias al tag `coding` y a las cuantizaciones Q4_K_M (36,7 GB) que equilibran calidad y velocidad.
- Generacion de codigo en pipelines internos: con el tag `endpoints_compatible`, puede servirse detras de una API compatible con OpenAI y consumirse desde scripts de CI/CD para generar pruebas unitarias o documentacion tecnica.
- Chat conversacional en ingles para equipos internos: la variante Q4_K_S (35,3 GB) ofrece un compromiso razonable de calidad para atender a usuarios internos con cuantizacion de 4 bits sobre hardware de 48 GB.
- Analisis de imagenes con capacidades multimodales: aunque la model card advierte que los ficheros mmproj residen en el repositorio estatico, el modelo puede usarse para extraer descripciones de imagenes en tareas de documentacion o soporte.
- Prototipado de investigacion en MoE: investigadores que necesiten experimentar con modelos de gran tamano pero presupuesto de VRAM limitado pueden usar variantes IQ2/IQ3 (22-31 GB) para validar pipelines de evaluacion.
- Maquetas de asistentes tecnicos especializados en ingles: la licencia Apache 2.0 permite modificarlo y redistribuirlo en productos internos o comerciales, dado que no hay restricciones explicitas en la model card.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un rango amplio de ficheros (20 a >40 GB), lo que permite construir benchmarks propios de degradacion de calidad frente a la precision BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la cuantizacion (sumando pesos y overhead de contexto y cache KV, no calculado en detalle):
  - IQ1_S: ~20,1 GB de pesos.
  - IQ2_M: ~24,4 GB.
  - Q3_K_M: ~29,6 GB.
  - Q4_K_S: ~35,3 GB.
  - Q4_K_M: ~36,7 GB.
  - Q5_K_M y superiores: por encima de 40 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, H200; RTX A6000 48 GB y RTX 6000 Ada 48 GB permiten Q4_K_S/Q4_K_M con margen estrecho. Una RTX 4090 de 24 GB solo puede alojar variantes IQ1/IQ2 con contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con IQ1/IQ2; en RTX 5090 o GPU de 32 GB con IQ3; en GPUs de 48 GB con Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere integracion con backends tipo vLLM si se convierte el formato, aunque no se detalla.
- Latencia y throughput: no disponible en la informacion proporcionada. La naturaleza MoE (~3B activos) deberia favorecer un throughput elevado en comparacion con un denso de 35B, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-Unbound (esta ficha, GGUF) | 56,38 B / ~3 B (MoE) | no disponible | Apache 2.0 | GGUF i1 y estatico en Hugging Face |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16 (base) | 56,38 B / ~3 B (MoE) | no disponible | Apache 2.0 | BF16 en Hugging Face |
| Modelo derivado GGUF estatico (misma serie) | 56,38 B / ~3 B (MoE) | no disponible | Apache 2.0 | GGUF estatico en Hugging Face |
| Alternativas comparables de tamano MoE similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la busqueda proporcionada; la comparativa se limita a las variantes de la misma serie.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ingles, es previsible sesgo hacia contenido anglosajon.
- Riesgo de alucinacion: inherente a modelos de lenguaje del tamano indicado y agravado en cuantizaciones extremas (IQ1_S, IQ1_M, Q2_K_S), donde el propio autor advierte "very low quality" o "for the desperate".
- Limitacion de idioma: el tag de idiomas es solo `en`; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documenta el origen de los datos de entrenamiento ni si existen obligaciones adicionales derivadas de los modelos fusionados.
- Caveats de produccion: el modelo es un merge derivado ("delta-transplant"), sin verificacion independiente de calidad; conviene realizar evaluaciones propias antes de usarlo en entornos criticos.
- Ficheros mmproj: las capacidades de vision dependen de ficheros separados alojados en el repositorio estatico y no en el repositorio i1 principal.
- Tamanos de repositorio: descargar el repositorio completo implica 687,6 GB; en la practica conviene descargar unicamente la cuantizacion deseada.

## Enlaces

- Modelo GGUF i1: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Repositorio estatico (incluye mmproj): https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-Unbound-BF16
- Pagina del autor con vista general: https://hf.tst.eu/model#Mako-Pro-Qwen4-35B-A3B-Unbound-BF16-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
