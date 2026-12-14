# mradermacher/Mirai-3.0-70B-GGUF

## Resumen

Mirai-3.0-70B-GGUF es la version cuantizada en formato GGUF del modelo Mirai-3.0-70B, desarrollado originalmente por Blackroot y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de gran tamano (aproximadamente 70.500 millones de parametros) orientado al roleplay y a la conversacion, distribuido como un merge experimental de otros modelos. La version aqui documentada es una compilacion de cuantizaciones estaticas pensadas para su uso con llama.cpp y herramientas compatibles.

El modelo base esta etiquetado como "experimental", "indie" y "merge", lo que indica que no procede de un laboratorio consolidado ni de un pipeline de entrenamiento documentado publicamente, sino de la combinacion de pesos de modelos previos. Esta orientado principalmente a la generacion de texto conversacional en ingles, con enfasis en escenarios de roleplay.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 70B en hardware mas modesto gracias a las cuantizaciones disponibles (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB), si bien la ausencia de documentacion sobre el entrenamiento, la licencia y los benchmarks limita seriamente su evaluacion rigurosa y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; modelo base etiquetado como merge) |
| Parametros totales | 70.553.706.560 (aproximadamente 70,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 481,3 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Blackroot/Mirai-3.0-70B. Las etiquetas del repositorio indican que se trata de un "merge" (combinacion de pesos de otros modelos) de caracter "experimental" e "indie". El recuento de parametros (70.553.706.560) es coherente con un transformer denso de la familia 70B, pero no se confirma la arquitectura exacta ni si incorpora innovaciones como atencion lineal, decodificacion especulativa o mezcla de expertos.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), y existe una variante adicional con cuantizaciones ponderadas/imatrix en el repositorio Mirai-3.0-70B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay.
- Conversaciones multi-turno (la ventana de contexto no esta documentada).
- Capacidades de razonamiento, codigo y matematicas: no documentadas ni verificadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Roleplay conversacional: el modelo esta etiquetado explicitamente para roleplay, por lo que su uso previsto es la simulacion de personajes en conversaciones multi-turno en ingles.
- Prototipado de chatbots narrativos: util para experimentar con generacion de ficcion interactiva en local mediante llama.cpp.
- Investigacion sobre modelos merge: sirve como caso de estudio de modelos combinados de la comunidad, comparando su comportamiento con el de sus componentes.
- Pruebas de cuantizacion: las distintas variantes (Q2_K a Q8_0) permiten evaluar el impacto de la cuantizacion en la calidad de generacion sobre un modelo de 70B.
- Despliegue local en hardware de gama alta: con cuantizaciones Q4_K_M (42,6 GB) puede ejecutarse en estaciones con suficiente VRAM o RAM.
- Generacion de texto creativo en ingles: cuentos, dialogos y guiones, siempre con revision humana dada la falta de benchmarks.
- Evaluacion comparativa de infraestructura: util para medir throughput y latencia de llama.cpp con modelos de 70B cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 26,5 GB; Q3_K_S 31,0 GB; Q3_K_M 34,4 GB; Q3_K_L 37,2 GB; IQ4_XS 38,4 GB; Q4_K_S 40,4 GB; Q4_K_M 42,6 GB; Q5_K_S 48,8 GB; Q5_K_M 50,0 GB; Q6_K 58,0 GB (en dos partes); Q8_0 75,1 GB (en dos partes).
- GPU recomendadas: para Q4_K_M se necesita al menos 48 GB de VRAM (A6000, A100 80GB, H100); para Q8_0 se requiere una A100 80GB o H100.
- GPU de consumo: las cuantizaciones mas bajas (Q2_K, Q3_K_S) caben en configuraciones con 24-32 GB de VRAM (RTX 3090/4090 con 24 GB no bastan para Q3_K_S sin offloading; Q2_K de 26,5 GB tampoco cabe integramente en 24 GB). Es posible usar offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Los archivos Q6_K y Q8_0 estan divididos en dos partes que deben concatenarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mirai-3.0-70B-GGUF | ~70,5B | no disponible | no disponible | GGUF | Merge experimental orientado a roleplay |
| Llama 3.1 70B Instruct | 70B | 128K | Llama 3.1 Community | safetensors, GGUF | Modelo consolidado con benchmarks publicos |
| Qwen 2.5 72B Instruct | 72B | 128K | Apache 2.0 (segun variante) | safetensors, GGUF | Alternativa open con documentacion extensa |

La comparacion es limitada porque no existen datos publicos de rendimiento de Mirai-3.0-70B; los modelos alternativos citados cuentan con evaluaciones estandarizadas y licencias claras.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si se permite el uso comercial; debe consultarse el repositorio del modelo base antes de cualquier despliegue productivo.
- Ausencia total de benchmarks: no hay evidencia objetiva de calidad, razonamiento o seguridad.
- Modelo etiquetado como "experimental" y "merge": el comportamiento puede ser inconsistente y no esta respaldado por un pipeline de entrenamiento documentado.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta verificado.
- Riesgo elevado de alucinacion y de contenido inapropiado en contextos de roleplay sin filtros adicionales.
- Ventana de contexto desconocida: no se puede planificar su uso en tareas que requieran contexto largo.
- El repo ocupa 481,3 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Los archivos Q6_K y Q8_0 estan partidos en dos y requieren concatenacion previa a su uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mirai-3.0-70B-GGUF
- Modelo base: https://huggingface.co/Blackroot/Mirai-3.0-70B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mirai-3.0-70B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mirai-3.0-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
