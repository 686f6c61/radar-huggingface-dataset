# mradermacher/Q-Med-GGUF

## Resumen

Q-Med-GGUF es la version cuantizada en formato GGUF del modelo Q-Med, desarrollado originalmente por el usuario swapnillo y convertido a GGUF por mradermacher, un conocido creador de cuantizaciones para la comunidad de llama.cpp y Ollama. Se trata de un modelo de lenguaje de aproximadamente 3.086 millones de parametros (3,08B), orientado a tareas conversacionales y con un enfoque declarado hacia el ambito medico, aunque la model card original no detalla la composicion del dataset de entrenamiento ni el proceso de alineamiento.

El modelo base Q-Med parte presumiblemente de una arquitectura transformer decoder-only, pero la informacion disponible no especifica la arquitectura exacta, la longitud de contexto nativa ni los datos de entrenamiento. El repositorio unicamente documenta el proceso de cuantizacion estatica (sin imatrix) y ofrece un rango de cuantizaciones que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que facilita su despliegue en hardware de consumo.

La relevancia de esta ficha radica en que permite evaluar rapidamente si el modelo encaja en un caso de uso concreto: su tamano compacto lo hace apto para inferencia en GPU de consumo, pero la ausencia de benchmarks publicados, de licencia explicita y de documentacion sobre el entrenamiento obliga a tratarlo con cautela en entornos de produccion. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio Q-Med-i1-GGUF del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only; no confirmado en la model card) |
| Parametros totales | 3.085.938.688 (3,08B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers presumiblemente safetensors, no confirmado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Q-Med. Por el numero de parametros (3,08B) y la libreria declarada (transformers), se trata con alta probabilidad de un transformer decoder-only de escala pequena, pero no se confirma en la model card ni en los metadatos. Tampoco se especifica si emplea atencion con RoPE, GQA, activaciones SwiGLU u otras optimizaciones habituales en modelos de esta escala.

Respecto al entrenamiento, no hay datos publicados sobre el numero de tokens, la composicion del dataset, la posible mezcla de datos medicos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card del repositorio GGUF es puramente operativa: describe el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y remite a la model card del modelo base para cualquier detalle adicional. No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Orientacion declarada al dominio medico por el nombre del modelo (Q-Med), aunque sin documentacion que lo respalde.
- Soporte de inferencia via llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de castellano.
- No se documentan capacidades de razonamiento multi-paso ni de codigo o matematicas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPU de consumo con cuantizaciones Q4_K_M (2,0 GB), lo que permite iterar rapidamente en local sin infraestructura dedicada.
- Experimentacion academica con modelos pequenos en dominio medico: util como linea base para comparar con modelos medicos de mayor tamano, siempre que se validen las respuestas con supervision experta.
- Despliegue en dispositivos con recursos limitados: la cuantizacion Q2_K (1,4 GB) permite ejecucion en portatiles o mini-PC sin GPU dedicada, a costa de una perdida de calidad notable.
- Generacion de borradores de texto en ingles para revision humana: adecuado para tareas de redaccion asistida donde el coste computacional es prioritario sobre la calidad absoluta.
- Educacion y demos: su tamano reducido facilita incluirlo en talleres o tutoriales sobre cuantizacion GGUF y despliegue con llama.cpp.
- Filtrado o clasificacion de texto en pipelines ligeros: con 3B parametros puede usarse para tareas auxiliares de preprocesado, aunque sin benchmarks que garanticen su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,4 GB (Q2_K) y 6,3 GB (f16), segun la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para f16 y para mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles; dependen del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Q-Med-GGUF | 3,08B | no disponible | no disponible | GGUF | Orientacion medica, solo ingles |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicados |
| Llama 3.2-3B | 3,21B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Multilingue, tool calling, benchmarks publicados |
| Phi-3.5-mini | 3,82B | 131.072 tokens | MIT | safetensors, GGUF | Multilingue, contexto largo |

La comparativa se ofrece a titulo orientativo: Q-Med carece de benchmarks y licencia publicados, por lo que la eleccion frente a alternativas con documentacion completa debe basarse en validacion propia.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad en tareas medicas ni generales.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; consultar la model card del modelo base swapnillo/Q-Med antes de cualquier despliegue productivo.
- Solo ingles declarado: no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinacion elevado en dominio medico: un modelo de 3B sin documentacion de alineamiento clinico no debe usarse para decisiones medicas sin supervision experta.
- Contexto desconocido: la longitud de ventana no esta documentada, lo que impide planificar conversaciones multi-turno largas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de genero, raza o dominio.
- Cuantizaciones de baja calidad (Q2_K, Q3_K) degradan notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Modelo con muy pocas descargas (87) y cero likes: comunidad practicamente inexistente, sin garantias de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Q-Med-GGUF
- Modelo base: https://huggingface.co/swapnillo/Q-Med
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Q-Med-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Q-Med-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
