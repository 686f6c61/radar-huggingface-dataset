# mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF es la version cuantizada en formato GGUF del modelo AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0, un ajuste fino de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). El modelo base parte de Qwen4, el linaje de modelos abiertos de Alibaba, y ha sido post-entrenado por AnyuLabs para tareas conversacionales, generacion de codigo, uso de herramientas y vision. Esta publicacion concreta la realiza mradermacher, un conocido generador de cuantizaciones GGUF para la comunidad de inferencia local.

El modelo declara 56.376.690.560 parametros totales en pesos safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, un patron tipico de MoE disperso. Esta discrepancia entre el nombre comercial y el recuento real de parametros conviene tenerla en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizacion GGUF, con soporte multimodal (archivos mmproj) y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun tags qwen4_moe |
| Parametros totales | 56.376.690.560 (pesos safetensors); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B segun nomenclatura A3B (no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (anunciado); mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con enrutamiento disperso que activa solo una fraccion de los parametros por token. El nombre "35B-A3B" indica 35 mil millones de parametros totales y aproximadamente 3 mil millones activos, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El recuento real de parametros reportado (56,4 mil millones) es superior al nominal, probablemente por la inclusion de embeddings y capas compartidas.

El post-entrenamiento lo realiza AnyuLabs sobre el modelo Qwen4 base, orientandolo a conversacion, codigo, uso de herramientas y vision. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si se aplicaron innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Generacion y asistencia de codigo, segun el tag coding.
- Uso de herramientas y function calling, segun el tag tool-use.
- Capacidades multimodales (vision) mediante los archivos mmproj incluidos en el repositorio.
- Razonamiento y resolucion de tareas de varios pasos, coherente con un modelo post-entrenado para conversacion.
- Soporte bilingue declarado (en, zh); no se anuncia soporte de castellano.

## Casos de uso

- Asistente de codigo en local: el modelo puede autocompletar y explicar codigo en un IDE o pipeline, ejecutandose con cuantizacion Q4_K_M (36,7 GB) en una GPU de 48 GB o en configuracion multi-GPU, sin depender de servicios en la nube.
- Atencion al cliente bilingue (en/zh): adecuado para empresas con operaciones en mercados angloparlantes y chinos, gestionando conversaciones multi-turno.
- Procesamiento de documentos con imagenes: gracias al modulo mmproj, puede extraer informacion de capturas, formularios o diagramas combinando vision y texto.
- Agentes automatizados con tool calling: integrable en flujos que requieran llamadas a APIs o funciones externas, con razonamiento de varios pasos.
- Generacion de codigo en produccion: su licencia Apache 2.0 permite integrarlo en herramientas comerciales de desarrollo sin restricciones de atribucion adicionales.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: la disponibilidad de cuantizaciones desde Q2_K (25,7 GB) facilita pruebas en hardware modesto antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB (Q2_K), 35-37 GB (Q4_K_S/Q4_K_M), 41-42 GB (Q5_K), 52 GB (Q6_K), 60 GB (Q8_0). Anadir aproximadamente 0,7-1,0 GB para el modulo mmproj si se usa vision.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB) para cuantizaciones Q4 o superiores.
- En GPU de consumo: Q4_K_M (36,7 GB) no cabe en una unica RTX 4090 (24 GB); requiere multi-GPU o el uso de Q2_K/Q3_K en una sola tarjeta de 24 GB, con perdida de calidad. Una RTX 3090/4090 puede ejecutar Q2_K o Q3_K_S con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base admite transformers y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelo base AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 56,4B totales | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste sobre Qwen4, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte garantizado de castellano ni de otros idiomas.
- Longitud de contexto no documentada: conviene verificar experimentalmente el limite real antes de disenar flujos con contextos largos.
- Discrepancia entre nombre comercial (35B) y parametros reales (56,4B): planificar el hardware segun el recuento real, no segun la etiqueta.
- Cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; la model card recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base de Qwen4 por si anaden restricciones adicionales.
- No hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion, lo que puede afectar a la calidad frente a versiones ponderadas de otros modelos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Modelo base: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
