# mradermacher/llamalicious3.2-3B-GGUF

## Resumen

llamalicious3.2-3B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo llamalicious3.2-3B, desarrollado originalmente por el usuario haveanidia y cuantizado por mradermacher. Se trata de un modelo de lenguaje de tipo transformer con 3.212.749.888 parametros (aproximadamente 3,2 mil millones), afinado mediante SFT (supervised fine-tuning) sobre el dataset marcuscedricridia/alpine1.1-multireq-instructions. El modelo base declara el ecosistema Unsloth, TRL y Llama, lo que sugiere un fine-tuning eficiente sobre una arquitectura de la familia Llama.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM muy bajos, desde aproximadamente 1,5 GB en Q2_K hasta 6,5 GB en f16. Esto lo hace accesible para experimentacion local, prototipado rapido y despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

No obstante, la informacion publicada es escasa: no se detallan la longitud de contexto, la composicion exacta del dataset de entrenamiento, los resultados de benchmarks ni las capacidades especificas del modelo. La model card se limita a listar los archivos de cuantizacion y a remitir a la documentacion generica de mradermacher sobre uso de GGUF. El modelo esta etiquetado unicamente para ingles y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun tags; detalles no disponibles) |
| Parametros totales | 3.212.749.888 (aproximadamente 3,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |
| Tamano del repo | 29,3 GB (incluye todas las cuantizaciones) |
| Dataset de entrenamiento | marcuscedricridia/alpine1.1-multireq-instructions |
| Metodo de ajuste | SFT (supervised fine-tuning) con Unsloth y TRL |
| Modelo base | haveanidia/llamalicious3.2-3B |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Llama (tag `llama`) y que fue afinado mediante SFT usando las librerias Unsloth y TRL. Unsloth es una herramienta de fine-tuning optimizada en memoria y velocidad para modelos de la familia Llama, lo que sugiere que el entrenamiento se realizo sobre una arquitectura transformer decoder-only estandar. El dataset de instrucciones utilizado es marcuscedricridia/alpine1.1-multireq-instructions, orientado a instrucciones multirrequerimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, la posible aplicacion de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del repositorio GGUF es exclusivamente la de un cuantizador: describe los archivos generados y remite a la documentacion generica de mradermacher, sin aportar detalles sobre el entrenamiento del modelo original. Las cuantizaciones son estaticas; no se ofrecen variantes ponderadas o imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y el pipeline de text-generation.
- Ajuste por instrucciones (SFT) sobre un dataset de instrucciones multirrequerimiento, lo que sugiere capacidad para seguir instrucciones compuestas.
- Compatibilidad con text-generation-inference (TGI) y transformers, segun los tags del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a las cuantizaciones Q4_K_S y Q4_K_M (2,0-2,1 GB), el modelo puede ejecutarse en portatiles con GPU de consumo para validar flujos de chat antes de escalar a modelos mayores.
- Experimentacion academica con fine-tuning: al ser un modelo de 3,2 B con licencia Apache 2.0, sirve como base para reproducir experimentos de SFT sobre datasets de instrucciones sin restricciones de licencia.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q2_K (1,5 GB) permite inferencia en GPUs con 2 GB o incluso en CPU mediante llama.cpp, util para demos y entornos embebidos.
- Generacion de texto por lotes en ingles: el formato GGUF con Q8_0 (3,5 GB) ofrece buena calidad para tareas de generacion masiva de texto donde no se requiere el maximo rendimiento.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir el impacto de la cuantizacion en la perplejidad y calidad de salida sobre un mismo modelo.
- Integracion en pipelines de TGI: el tag text-generation-inference permite desplegar el modelo en infraestructura de serving estandar para pruebas de carga y latencia.
- Base para tareas de instrucciones compuestas: el dataset de entrenamiento (multireq-instructions) sugiere utilidad en escenarios donde el usuario plantea varias peticiones en un mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,5 GB; Q3_K_S 1,6 GB; Q3_K_M 1,8 GB; Q3_K_L 1,9 GB; IQ4_XS 1,9 GB; Q4_K_S 2,0 GB; Q4_K_M 2,1 GB; Q5_K_S 2,4 GB; Q5_K_M 2,4 GB; Q6_K 2,7 GB; Q8_0 3,5 GB; f16 6,5 GB.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM es suficiente para las cuantizaciones Q4-Q5; una RTX 3060, RTX 4060 o superior permite ejecutar Q8_0 con holgura. Para f16 se recomienda una GPU con 8 GB o mas (RTX 3070/4060 Ti en adelante). En entornos profesionales, A100 o H100 no son necesarias para este tamano, aunque pueden usarse para servir multiples instancias.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas para cuantizaciones Q4 en adelante; las variantes Q2 y Q3 caben en GPUs con 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), transformers con soporte GGUF. La model card remite a las instrucciones de TheBloke para el uso de archivos GGUF y la concatenacion de archivos multiparte.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 3,2 B, se espera una latencia baja en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| llamalicious3.2-3B-GGUF | 3,2 B | No disponible | Apache 2.0 | GGUF | 12 cuantizaciones, solo ingles |
| Llama 3.2 3B Instruct | 3,2 B | 128k (segun documentacion oficial de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Modelo oficial, multilingue, ampliamente evaluado |
| Qwen2.5 3B Instruct | 3,1 B | 32k (segun documentacion oficial de Qwen) | Apache 2.0 | Safetensors, GGUF | Multilingue, buenos resultados en benchmarks publicos |
| Phi-3.5-mini | 3,8 B | 128k (segun documentacion oficial de Microsoft) | MIT | Safetensors, GGUF | Orientado a razonamiento y codigo |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de su documentacion oficial publica; no se dispone de benchmarks del modelo llamalicious para una comparacion cuantitativa. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Informacion muy limitada: la model card no documenta contexto, benchmarks, composicion del dataset ni capacidades especificas, lo que dificulta evaluar su calidad real frente a alternativas.
- Solo ingles declarado: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un modelo pequeno (3,2 B) afinado con SFT sobre un dataset de instrucciones no documentado en detalle, es previsible una tasa de alucinacion superior a la de modelos mayores; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M se marcan explicitamente como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Sin cuantizaciones ponderadas/imatrix: la model card indica que no estan disponibles en el momento de la publicacion, lo que puede afectar la calidad en tamanos pequenos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que el modelo base haveanidia/llamalicious3.2-3B mantiene la misma licencia y que el dataset de entrenamiento no impone restricciones adicionales.
- Sin garantias de soporte: el modelo lo publica un cuantizador independiente (mradermacher) sobre un modelo de un autor individual (haveanidia), sin respaldo de una organizacion grande.
- Fecha de actualizacion del repositorio (2026-12-14) posterior a la de creacion (2025-04-03): conviene verificar si hubo cambios en los archivos o en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llamalicious3.2-3B-GGUF
- Modelo base: https://huggingface.co/haveanidia/llamalicious3.2-3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#llamalicious3.2-3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/marcuscedricridia/alpine1.1-multireq-instructions
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
