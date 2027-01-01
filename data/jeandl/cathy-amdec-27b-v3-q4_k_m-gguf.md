# Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-27B-v3 es un modelo derivado y especializado en seguridad funcional, calidad industrial y metodología AMDEC (AMDEC Produit/DFMEA, Process/PFMEA y Moyen/MFMEA, alineado con buenas prácticas AIAG-VDA e IEC 60812). Lo publica el usuario Jeandl en Hugging Face como cuantización GGUF Q4_K_M del modelo base Qwen/Qwen3.6-27B, con cerca de 27.320 millones de parámetros en peso completo y una ventana de contexto de 16.384 tokens según la configuración recomendada de llama.cpp.

La versión v3 incorpora razonamiento nativo con etiquetas think, modo multimodal (visión) mediante un proyector F16 separado y un enfoque explícito de cadrage interactivo: el modelo formula preguntas concretas cuando la petición es breve o incompleta en lugar de inventar requisitos fuera de alcance. También refuerza la disciplina técnica del dominio: distinción estricta entre unidades como N/mm, N·m/° y MΩ/kV, rechazo de escenarios físicamente incoherentes y columnas normalizadas G | F | D | IPR.

Es relevante ahora porque empaqueta en un único repositorio GGUF listo para Ollama y llama.cpp un asistente de ingeniería de calidad con razonamiento estructurado, capacidad de procesar fotos y planos, y una licencia permisiva Apache 2.0, algo poco frecuente en modelos verticales de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen/Qwen3.6-27B); no se detalla la variante exacta en la model card |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor empleado en la configuración recomendada `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; proyector de visión F16 (`mmproj`) |
| Idiomas soportados | Frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama-cpp`, `ollama`) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 17,9 GB |
| Descargas / likes | 741 descargas, 1 like |
| Fechas | Creado el 2026-12-25; actualizado el 2026-12-30 |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento: no se indica volumen de tokens, composición del dataset, ni si se utilizaron técnicas de alineación como RLHF o DPO. Lo que sí se describe es el modelo base (Qwen/Qwen3.6-27B) y una especialización posterior orientada a dominios de calidad industrial, con refuerzo de disciplina técnica en unidades, terminología AMDEC y estructura de tablas (G | F | D | IPR).

La innovación destacable de la v3 es la combinación de tres elementos: razonamiento explícito mediante etiquetas think, antes de redactar el modelo verifica fronteras del sistema, controles existentes y unidades físicas; comportamiento de cadrage interactivo, que le lleva a preguntar cuando falta información en lugar de completar huecos de forma creativa; y soporte multimodal a través de `mmproj-cathy-amdec-27b-v3-f16.gguf`, que permite adjuntar fotos de puestos de montaje, vistas explosionadas y esquemas. La model card menciona mejoras en lógica causal, coherencia física y manejo de tablas largas con más de 30 modos distintos.

## Capacidades

- Generación de texto en francés e inglés con registro técnico de ingeniería de calidad.
- Razonamiento explícito con etiquetas think antes de emitir la respuesta final.
- Modo conversacional con preguntas de aclaración cuando la demanda es corta o incompleta.
- Redacción y análisis de AMDEC en sus tres variantes: producto (DFMEA), proceso (PFMEA) y medio (MFMEA), conforme a AIAG-VDA e IEC 60812.
- Estructuración de tablas de análisis con columnas normalizadas G | F | D | IPR y distinción entre palancas de reducción de frecuencia (Réduit F) y de detección (Réduit D).
- Verificación de coherencia física y de unidades (N/mm frente a N·m/° frente a MΩ/kV).
- Capacidad multimodal de imagen a texto: análisis de fotografías, esquemas y planos.
- Soporte de generación parametrizada mediante archivos `system` y `params` incluidos en el repositorio.
- Integración directa con Ollama y llama.cpp.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Redacción de DFMEA para un componente mecánico: el modelo estructura modos de fallo, efectos, causas, controles existentes y puntuaciones G/F/D/IPR, con preguntas de aclaración si faltan datos del producto.
- Elaboración de PFMEA en línea de montaje: respeta la arquitectura de producto fijada y separa explícitamente las palancas de reducción de frecuencia y de detección.
- Análisis de MFMEA de utillaje y medios de producción: aplica la misma lógica causal y verifica unidades y controles existentes antes de redactar.
- Revisión técnica de planes y esquemas: mediante el proyector de visión F16, el modelo puede interpretar vistas explosionadas o fotografías de puesto de trabajo y proponer modos de fallo relevantes.
- Auditoría de coherencia de tablas AMDEC ya existentes: con la ventana de 16.384 tokens puede procesar tablas con más de 30 modos y detectar incoherencias de unidades o de estructura de columnas.
- Asistencia a ingenieros de calidad en formación: el comportamiento de cadrage interactivo convierte al modelo en un interlocutor que obliga a explicitar fronteras de sistema y controles existentes.
- Generación de documentación técnica en francés para clientes o proveedores del sector industrial, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe mejoras cualitativas en lógica causal, coherencia física y manejo de tablas largas, pero no aporta cifras comparativas de MMLU, HumanEval, GSM8K ni de evaluaciones específicas del dominio AMDEC.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 17 GB para los pesos del modelo principal, más unos 0,9 GB del proyector de visión F16, y overhead de contexto KV en función de la ventana usada (la configuración recomendada activa `-ctk q8_0 -ctv q8_0` para reducir memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para uso cómodo con contexto largo.
- Consumidor: cabe en GPUs con 24 GB (RTX 4090, RTX 3090) si se limita el contexto; con 16 GB será necesario reducir ventana o descargar parte de las capas a CPU.
- Despliegue: llama.cpp (`llama-server`) con soporte de `--mmproj` para visión, y Ollama (`ollama run hf.co/Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF`) para texto.
- La model card recomienda `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.05` y `--chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cathy-AMDEC-27B-v3 (Q4_K_M GGUF) | 27,3 B | 16.384 tokens (config. recomendada) | AMDEC / calidad industrial, multimodal | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen3.6-27B (base) | 27 B aprox. | No disponible | Propósito general | Según repositorio base | Hugging Face |
| Otros modelos especializados en FMEA | No disponible | No disponible | FMEA / calidad | No disponible | No disponible |

La comparación cuantitativa con benchmarks frente a alternativas no está disponible en la información proporcionada. Frente a su modelo base, Cathy-AMDEC-27B-v3 añade especialización de dominio, razonamiento explícito y soporte de visión, a costa de una distribución en cuantización Q4_K_M.

## Limitaciones y advertencias

- Idiomas: la model card solo declara francés e inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto limitado a 16.384 tokens en la configuración recomendada, lo que condiciona el tamaño de las tablas y de las conversaciones multi-turno.
- Riesgo de alucinación no evaluado con benchmarks; el modo de cadrage interactivo reduce, pero no elimina, la posibilidad de inventar requisitos si el usuario fuerza una respuesta sin aportar datos.
- La cuantización Q4_K_M puede degradar la precisión en tareas sensibles a unidades, cifras o tablas numéricas complejas; además el propio modelo depende de reglas explícitas para evitar errores como inventar escenarios de electrocución en baja tensión (TBT) o requisitos de estanqueidad IP no solicitados.
- La arquitectura y el proceso de entrenamiento no están documentados, por lo que no se pueden auditar sesgos de composición del dataset.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar `NOTICE` y `LICENSE` del repositorio por atribuciones del modelo base.
- No se documenta soporte de tool calling ni de uso en agentes autónomos; no asumir estas capacidades en producción sin tests propios.
- Modelo con muy pocas descargas (741) y un solo like: escasa validación comunitaria hasta la fecha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Documentación de Ollama para modelos de Hugging Face: https://docs.ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
