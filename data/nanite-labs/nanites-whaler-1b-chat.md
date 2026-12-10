# Nanite-Labs/nanites-whaler-1b-chat

## Resumen

nanites-whaler-1b-chat es un ajuste fino por QLoRA del modelo unsloth/Llama-3.2-1B-Instruct, desarrollado por Nanite-Labs, cuyo objetivo es interpretar el papel de un primer oficial (first mate) de un ballenero estadounidense del siglo XIX en conversaciones multi-turno. No es un modelo de propósito general: es un adaptador LoRA especializado en un registro histórico concreto, pensado para roleplay y escritura creativa con vocabulario marinero de época.

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros (transformer decoder-only denso) y añade un adaptador PEFT de rango 16 sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizó con Unsloth y TRL sobre una GPU de consumo (RTX 4070 Laptop, 8 GB de VRAM) en aproximadamente 30 segundos, lo que da una idea de la escala modesta del proyecto: unos 237 ejemplos de entrenamiento en total.

Su relevancia es acotada pero clara: demuestra un flujo completo de especialización de un modelo pequeño en un dominio muy concreto con datos híbridos (autoría manual más generación por profesor local) y coste de cómputo mínimo. Es útil como caso de estudio de fine-tuning de personaje y como componente de experiencias interactivas de ficción histórica, no como modelo de conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 1.235.814.400 (modelo base Llama-3.2-1B; el adaptador LoRA añade un subconjunto adicional no desglosado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama-3.2-1B, pero no confirmada por el autor) |
| Tipos de cuantizacion | Base entrenado en 4 bits (QLoRA); pesos publicados en safetensors (adaptador); cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base unsloth/Llama-3.2-1B-Instruct por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre las proyecciones de atención (q, k, v, o) y de la MLP (gate, up, down) de Llama-3.2-1B-Instruct. El base se cargó en 4 bits (QLoRA) y el entrenamiento se ejecutó con Unsloth 2026.8.22, TRL 0.24.0 y Transformers 5.5.0 sobre una RTX 4070 Laptop de 8 GB. Hiperparámetros: 4 épocas, batch size 2, acumulación de gradiente 4, learning rate 2e-4 con scheduler coseno. El tiempo total de entrenamiento fue de unos 30 segundos en una sola GPU.

El conjunto de datos combina tres fuentes: 53 pares pregunta-respuesta escritos a mano (un marinero pregunta, el oficial responde en registro de época), 8 conversaciones multi-turno también manuales que se aplanaron en 17 muestras de turnos progresivos, y aproximadamente 150 pares generados por un modelo profesor Devstral-24B en cuantización Q4_K_M servido con Ollama, anclados en transcripciones reales de bitácoras balleneras de la colección del Nantucket Historical Association (5 barcos, 1824-1859) alojadas en FromThePage. En total, unos 237 ejemplos de entrenamiento. No se documenta RLHF ni DPO; el ajuste es supervisado sobre datos de instrucción y conversación.

## Capacidades

- Generación de texto conversacional en registro histórico: responde como primer oficial de un ballenero del siglo XIX, con vocabulario marinero de época ("the glass is falling", "mizen-top", "try-works", "by D.R.").
- Conversación multi-turno: mantiene el contexto de intercambios previos y puede referirse a ellos.
- Roleplay de personaje consistente: mantiene el rol y el tono a lo largo de la interacción.
- Generación de ficción histórica breve: descripciones de clima, maniobras, fauna marina, rutas y vida a bordo en clave creativa.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso estructurado.
- No dispone de visión, audio ni modo de razonamiento explícito (sin etiquetas think).
- Multilingüismo: solo inglés según la model card; no se documentan otras lenguas.

## Casos de uso

- Experiencias interactivas de ficción histórica: el modelo puede encarnar al oficial en una demo web o juego narrativo, respondiendo a preguntas del jugador en personaje y manteniendo coherencia de rol entre turnos.
- Simulador educativo de vida a bordo: útil para ilustrar vocabulario y rutinas de la industria ballenera del siglo XIX en un contexto de divulgación, siempre con supervisión humana y sin presentarlo como fuente histórica.
- Generación de diálogos para narrativa y guion: escritores pueden usar el modelo para producir borradores de diálogo en registro de época y luego editarlos, aprovechando su vocabulario específico.
- Prototipado rápido de personajes conversacionales: sirve como plantilla de bajo coste (entrenamiento en 30 segundos, adaptador pequeño) para equipos que quieran validar una idea de personaje antes de invertir en un modelo mayor.
- Chatbot temático para eventos o museos: integrado en una instalación interactiva, puede responder preguntas del visitante en personaje; requiere filtros externos porque el modelo no tiene guardarraíles.
- Estudio de metodología de fine-tuning: como caso reproducible de QLoRA con datos híbridos (manuales más generados por profesor local), es útil para documentar buenas prácticas en modelos de 1B.
- Generación de microficción marítima: el modelo puede producir pasajes breves de ambientación (clima, maniobras, avistamientos) que sirvan como material de arranque para relatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga sobre Llama-3.2-1B-Instruct. En bfloat16 el base ocupa aproximadamente 2,5 GB, por lo que la inferencia completa cabe holgadamente en 4-6 GB de VRAM según longitud de contexto y lote.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4070); también funciona en CPU con llama.cpp si se convierte el adaptador a GGUF, aunque esa conversión no está documentada por el autor.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida para contexto corto.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM (requiere fusionar el adaptador con el base o usar soporte LoRA), llama.cpp/Ollama (previa conversión a GGUF, no publicada), TGI (previa fusión). El autor documenta únicamente el flujo con transformers y peft.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento de 30 segundos en una RTX 4070 Laptop sugiere que la inferencia en GPU consumer es de baja latencia para respuestas de 200 tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanites-whaler-1b-chat | 1,2B (base) + LoRA | No disponible | Roleplay ballenero siglo XIX, ingles | Apache 2.0 | Hugging Face (21 descargas) |
| unsloth/Llama-3.2-1B-Instruct | 1,2B | 128k (según ficha del base) | Instrucciones generales, multilingüe | Llama 3.2 Community License | Hugging Face |
| Nanite-Labs/nanites-whaler-1b | 1,2B (base) + LoRA | No disponible | Completado de bitácoras balleneras | Apache 2.0 | Hugging Face |

La comparación con el base es la más informativa: el adaptador sacrifica generalidad y conocimiento factual a cambio de un registro de personaje muy específico. Frente a su hermano `nanites-whaler-1b`, la diferencia es de tarea (chat multi-turno frente a completado de texto), no de escala. No se dispone de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Alucinación factual alta y declarada por el autor: nombres de barcos, capitanes, puertos y tripulantes se inventan; posiciones geográficas y fechas pueden ser incorrectas. No debe usarse como fuente histórica.
- Conocimiento del mundo superficial: el personaje tiene vocabulario de época pero no una base de conocimiento histórica profunda.
- Repetición en generaciones largas: el modelo tiende a entrar en bucles sobre una frase.
- Deslices modernos ocasionales ("a degree from the London College of Surgeons", "whale watching day"), que el autor describe como salidas minoritarias corregibles con regeneración.
- Sin guardarraíles de seguridad: no ofrece consejo náutico fiable y puede producir contenido inapropiado sin filtro externo.
- Idiomas: solo inglés documentado; no se garantiza comportamiento en castellano u otras lenguas.
- Contexto: la longitud efectiva no está confirmada por el autor; conviene asumir la del base y validar en producción.
- Licencia Apache 2.0 sobre el adaptador, pero el modelo base Llama-3.2-1B-Instruct se rige por la Llama 3.2 Community License, cuyos términos deben respetarse al desplegar.
- Dataset de entrenamiento muy pequeño (~237 muestras): la cobertura temática es estrecha y la calidad depende en parte de datos generados por un profesor local de 24B.
- Formato de prompt específico: requiere el esquema "Sailor asks: / Mate answers:" o el formato de instrucción mostrado; usarlo con plantillas de chat genéricas puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-whaler-1b-chat
- Modelo hermano (completado de bitácoras): https://huggingface.co/Nanite-Labs/nanites-whaler-1b
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- FromThePage (transcripciones de bitácoras): https://fromthepage.com
- Nantucket Historical Association: https://nha.org
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Ollama: https://ollama.com
