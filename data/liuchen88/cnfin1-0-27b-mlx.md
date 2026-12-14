# liuchen88/CnFin1.0-27B-MLX

## Resumen

CnFin1.0-27B es un modelo de lenguaje especializado en crédito corporativo y operaciones financieras del mercado chino, desarrollado por el usuario liuchen88. Se construye mediante un ajuste fino con LoRA sobre el modelo base Qwen3.8-27B y está orientado a producir decisiones de aprobación crediticia en tres estados: aprobación, aprobación condicionada y rechazo, además de cubrir conocimiento financiero amplio (préstamos minoristas y a pymes, descuento de efectos, liquidación, leasing y factoring, préstamos sindicados, banca de inversión, custodia, gestión de activos improductivos, cumplimiento y detección de fraude).

La versión publicada en este repositorio es la compilación nativa en MLX, en precisión BF16 sin cuantizar, pensada para ejecutarse en Apple Silicon mediante LM Studio o mlx-lm. El modelo base aporta una arquitectura híbrida de 64 capas que combina atención lineal tipo SSM con atención completa, una ventana de contexto de 262.144 tokens y una torre de visión derivada de Qwen3-VL, lo que permite procesar capturas de estados financieros, facturas o licencias de actividad como entrada multimodal.

Su relevancia radica en la especialización vertical: aplica un formato de salida de acta de comité de crédito (resumen de la solicitud, opinión de revisión, aprobación de la facilidad, condiciones previas y gestión posterior) sobre un modelo de 27B parámetros con capacidades multimodales, algo poco habitual en el ecosistema de modelos financieros abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: transformer híbrido de 64 capas (48 capas SSM/atención lineal + 16 capas de atención completa, intercaladas cada 4), con torre de visión Qwen3-VL (ViT de 27 capas) y proyector Merger |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Esta compilación es BF16 sin cuantizar; existe una versión GGUF en el repositorio hermano CnFin1.0-27B-GGUF (tipos de cuantización GGUF concretos no disponibles) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 fragmentos, cabecera con `{"format": "mlx"}`), index JSON, tokenizer y chat template en jinja |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3.8-27B, un transformer híbrido con 64 capas en el que 48 capas emplean mecanismos de atención lineal/SSM y 16 capas usan atención completa intercaladas cada cuatro capas. La dimensión oculta es 5120, el vocabulario de 248.320 tokens, la atención usa GQA con 24 cabezas de consulta y 4 de clave/valor con head_dim de 256. La torre de visión corresponde al codificador Qwen3-VL (ViT de 27 capas) con un proyector Merger, y los nombres de tensores se conservan como `vision_tower.*` para que LM Studio detecte la capacidad de visión.

El ajuste fino se realizó con LoRA de rango 32, escala 32, alpha 1024 y dropout 0,2, aplicado únicamente a las últimas 16 capas (capas 48 a 63), con 124 módulos objetivo: proyecciones gate/up/down del MLP en las 16 capas, proyecciones de atención lineal (in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj) en las 12 capas SSM del tramo y proyecciones q/k/v/o de atención completa en las 4 capas full attention de ese intervalo. El entrenamiento se ejecutó con mlx-lm sobre Apple Silicon en bfloat16, con enmascaramiento del prompt (solo se calcula la pérdida sobre la respuesta del asistente), tasa de aprendizaje 1,4e-6 con decaimiento coseno en un ciclo de 281 actualizaciones y warmup de 15, 2.250 iteraciones con batch efectivo de 16 (batch 2 × grad_accum 8), longitud de secuencia de 1.536 durante el entrenamiento y checkpoints cada 250 pasos (se usa el de 2.250). Los datos de entrenamiento son instrucciones de aprobación crediticia empresarial con salidas de decisión en tres estados.

## Capacidades

- Generación de texto y razonamiento financiero especializado en crédito corporativo chino.
- Clasificación de decisiones crediticias en tres estados: aprobación, aprobación condicionada y rechazo, con justificación estructurada.
- Redacción de actas de comité de crédito con secciones fijas: resumen de la solicitud, opinión de revisión, aprobación de la facilidad, condiciones previas y gestión posterior.
- Cobertura de dominios financieros: préstamos minoristas y micro-pymes, descuento de efectos, liquidación, leasing y factoring, préstamos sindicados, banca de inversión, custodia, gestión de activos improductivos, sucesión patrimonial, banca digital, cumplimiento y antifraude.
- Entrada multimodal: procesa imágenes de estados financieros, facturas, licencias de actividad y documentos similares mediante la torre de visión.
- Capacidad conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Soporte bilingüe chino-inglés.
- No se documenta soporte explícito de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Pre-evaluación de solicitudes de crédito corporativo: el modelo recibe los datos financieros de la empresa (ratio de endeudamiento, liquidez corriente, cobertura) y emite una decisión en tres estados con condiciones asociadas, adecuado por su entrenamiento específico en instrucciones de aprobación.
- Revisión asistida de documentación financiera multimodal: se introducen capturas de estados financieros, facturas o licencias de actividad como imágenes y el modelo extrae y razona sobre ellas gracias a la torre de visión Qwen3-VL.
- Generación de borradores de actas de comité de crédito: produce el documento estructurado completo (resumen, opinión, aprobación, condiciones previas, gestión posterior) que un analista revisa y firma, reduciendo el tiempo de redacción.
- Formación y simulación de analistas de crédito: sirve como banco de pruebas para escenarios de aprobación condicionada frente a rechazo, mostrando la lógica de condiciones como reducción de importe, garantías adicionales o pago tutelado.
- Clasificación y triaje de carteras de solicitudes: con 262.144 tokens de contexto puede procesar lotes de expedientes en una sola sesión y clasificar por estado de decisión para priorizar la revisión humana.
- Asistencia en cumplimiento y antifraude: detección de hechos negativos (impagos, listas de morosos, ejecuciones, quiebras) y generación de motivos de rechazo documentados.
- Consulta de conocimiento financiero sectorial: resolución de dudas sobre factoring, leasing, préstamos sindicados o custodia en chino e inglés para equipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica un mínimo de 64 GB en Mac para esta compilación BF16.
- El repositorio ocupa 17,6 GB, aunque la model card declara ~54,7 GB en 11 fragmentos BF16; la discrepancia debe verificarse al descargar.
- Plataforma objetivo: Apple Silicon (macOS, Metal) mediante MLX.
- Ejecución recomendada: LM Studio (activar Flash Attention, n_ctx desde 32768) o mlx-lm (`mlx_lm.load --model ./CnFin1.0-27B-MLX`).
- Para GPUs NVIDIA no se documenta soporte en esta compilación; la versión GGUF del repositorio hermano permitiría despliegue con llama.cpp/Ollama, aunque sus requisitos concretos no están disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CnFin1.0-27B-MLX | 27B | 262.144 | Crédito corporativo chino, multimodal | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3.8-27B (base) | 27B | 262.144 | Propósito general, multimodal | no disponible en la información | Hugging Face |
| Alternativas financieras abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de error en la clasificación de tres estados, especialmente en muestras límite entre aprobación condicionada y aprobación o rechazo; el autor lo declara como apoyo a la decisión y no sustituye al aprobador humano.
- No validado para empresas fuera de la jurisdicción china ni para sectores especiales.
- Requiere al menos 64 GB de memoria unificada en Mac para la versión BF16.
- Solo cubre chino e inglés; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en un dominio regulado donde una decisión errónea tiene consecuencias legales y financieras.
- El proyecto no constituye asesoramiento financiero, compromiso de crédito ni opinión legal.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las decisiones crediticias recae en el implementador.
- El entrenamiento con LoRA limitado a las últimas 16 capas puede reducir la adaptación en capas tempranas; no se documenta evaluación de este efecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liuchen88/CnFin1.0-27B-MLX
- Repositorio GGUF hermano: CnFin1.0-27B-GGUF (referenciado en la model card, URL no disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- LM Studio: https://lmstudio.ai
