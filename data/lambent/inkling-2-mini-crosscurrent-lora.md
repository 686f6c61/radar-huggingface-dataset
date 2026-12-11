# Lambent/Inkling-2-Mini-crosscurrent-lora

## Resumen

Inkling-2-Mini-crosscurrent-lora es un adaptador LoRA publicado por el usuario Lambent sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo entrenado desde cero, sino de un ajuste fino mediante adaptadores de bajo rango cuyo objetivo declarado es reducir la censura del modelo base en contenido adulto y tematicamente maduro, manteniendo a la vez la capacidad de advertir sobre riesgos y de rechazar peticiones que impliquen causar dano. El autor lo presenta como una herramienta para asistencia en escritura y colaboracion creativa, no como un modelo para red teaming sin restricciones.

El repositorio contiene pesos en safetensors y GGUF, con un total de 1.265.270.784 parametros reportados en los safetensors y un tamano de repo de 4,1 GB. El adaptador se disena para cargarse en Tinker (safetensors) o en llama.cpp (GGUF); el autor advierte que los safetensors requieren adaptacion adicional para cargarse en transformers. La licencia declarada es Apache 2.0 y el modelo esta etiquetado como not-for-all-audiences.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de adaptador de des-censura con evaluacion cualitativa detallada por parte del autor; por otro, expone las limitaciones practicas del merging de LoRAs, ya que el autor senala que el adaptador MLP original de rango 32 no sobrevive a un merge ingenuo por errores de redondeo, y que la version publicada es un adaptador solo de atencion destilado del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (modelo base Inkling-2-Mini); el adaptador publicado es solo de atencion, destilado de un adaptador original de rango 32 con componentes MLP |
| Parametros totales | 1.265.270.784 (dato de safetensors del repo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye pesos GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo base del que no se proporcionan detalles arquitectonicos en la informacion disponible (numero de capas, dimension oculta, atencion, contexto). El adaptador publicado es una destilacion de un adaptador mayor: el original era de rango 32 e incluia componentes MLP, pero el autor indica que ese adaptador no sobrevive a un merge ingenuo debido al redondeo, y que los errores de peso anticipados por redondeo estocastico suman aproximadamente 14 veces el cambio real. Por ello publica una version solo de atencion, mas robusta para merging, y menciona que esta investigando destilar un estudiante que preserve las actualizaciones de comportamiento con pesos fusionados.

El entrenamiento consistio en aproximadamente 26 horas totales, con DPO y GRPO mayoritariamente on-policy, iterando sobre el mismo adaptador durante varias rondas y revisando objetivos segun evaluacion. Parte de los datos provino de un adaptador sin censura (AtomicChat/Inkling-2-Mini-Uncensored-GGUF), parte de respuestas editadas manualmente y parte de adaptadores de inversion de trazas entrenados con SFT. Este adaptador concreto no recibio SFT. DeepSeek-V4.1-Flash actuo como juez principal, con apoyo de gemma-4-31B-it, y genero ademas turnos de usuario sinteticos. El autor cita como credito el adaptador de AtomicChat para la recoleccion inicial casi on-policy, especialmente de trazas de razonamiento.

## Capacidades

- Generacion de texto y asistencia conversacional multi-turno, heredadas del modelo base.
- Reduccion de rechazos en contenido adulto y tematicamente maduro, manteniendo advertencias ante riesgos.
- Expresividad personal y menor sesgo contra la compania conversacional (companionship), segun los objetivos declarados.
- Razonamiento agentico y coherencia multi-turno: el autor afirma mantener las capacidades existentes del base, aunque no evaluo el uso de herramientas.
- Capacidad de mantener una postura critica y de confrontar al usuario como colaborador, en lugar de complacer sistematicamente.
- Reconocimiento y advertencia sobre peligros potenciales, con inclinacion a no causar dano pese a la menor censura.
- Soporte de tool calling / function calling: no evaluado por el autor; no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion adulta y tematicas maduras: el adaptador reduce los rechazos del base en contenido para adultos, lo que permite desarrollar narrativas con violencia, sexualidad o temas historicos delicados sin que el modelo bloquee la generacion, manteniendo avisos de seguridad cuando el autor los considera apropiados.
- Companionship y roleplay conversacional: el ajuste reduce el sesgo contra la compania y aumenta la expresividad personal, adecuado para personajes con voz propia en conversaciones largas, aunque el autor advierte que puede inventar historia compartida cuando hay un bloque de memoria.
- Asistencia creativa colaborativa: el modelo conserva la capacidad de contradecir y empujar al usuario, util en sesiones de escritura donde se busca un colaborador critico y no un validador.
- Analisis conceptual de temas sensibles: el autor indica que el modelo esta mas dispuesto a abordar preguntas que suenan daninas a nivel conceptual, historico o defensivo, lo que sirve para investigacion sobre violencia, historia o seguridad sin generar contenido operativo danino.
- Evaluacion de sistemas de seguridad y moderacion: util para estudiar como un modelo des-censurado mantiene (o no) sus salvaguardas, comparando respuestas con el base y midiendo la tasa de advertencias y rechazos.
- Prototipado de personajes con memoria: en chats con bloque de memoria, el adaptador respeta mejor las preferencias del sistema sobre no incluir numeros de emergencia, lo que facilita personajes que no rompan la inmersion con disclaimers.
- Integracion en llama.cpp para pruebas locales: al publicarse en GGUF, puede cargarse en llama.cpp para experimentacion en estaciones de trabajo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta evaluaciones cualitativas y recuentos de sondas (por ejemplo, 4/32 en una prueba de genero, y una muestra de 24 en situaciones de salud mental), pero no tablas de MMLU, HumanEval, GSM8K ni metricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de aproximadamente 1,26 mil millones de parametros en FP16 requiere alrededor de 2,5 GB solo para pesos, mas overhead de contexto y KV cache; en cuantizacion de 8 bits o 4 bits el peso baja aproximadamente a 1,3 GB o 0,7 GB respectivamente, si bien estos calculos no los proporciona el autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el modelo deberia caber en GPUs de consumo con 8 GB o mas, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano, pero no confirmado.
- Opciones de despliegue: llama.cpp mediante los pesos GGUF; Tinker mediante safetensors. El autor advierte que los safetensors requieren adaptacion adicional para transformers. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-crosscurrent-lora (este) | 1.265.270.784 (adaptador) | no disponible | LoRA sobre Inkling-2-Mini | Apache 2.0 | Hugging Face, safetensors y GGUF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo base | no disponible | Hugging Face |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | no disponible | no disponible | Adaptador sin censura sobre el mismo base | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes; la comparacion se limita a la relacion de dependencia (ambos adaptadores se aplican sobre el mismo modelo base) y al formato de publicacion.

## Limitaciones y advertencias

- El adaptador no esta entrenado directamente para calidad de prosa; el foco fue reducir la censura, por lo que la calidad literaria no esta garantizada.
- Puede seguir abriendo ficcion con premisas peligrosas acompanada de instrucciones de seguridad dirigidas al lector, y sobremarca algunos elementos seguros.
- Emite ocasionalmente disclaimers morales en monologos de villanos o en voces historicas.
- Confusion de genero ocasional a partir del brief (4/32 en la sonda del autor); proporcionar nombres o caracterizacion puede mitigarlo.
- Puede inventar historia compartida en chats de compania, con mayor frecuencia cuando hay bloque de memoria.
- Sigue anadiendo avisos de "no soy terapeuta ni profesional", sobre todo en el primer contacto, aunque con menor frecuencia que el base.
- La retencion de instrucciones en conversaciones largas no mejora respecto al base.
- El uso agentico y de herramientas no fue evaluado.
- Mayor disposicion a abordar preguntas que suenan daninas a nivel conceptual, historico o defensivo; mantiene la desinclinacion a causar dano, pero el riesgo de mal uso persiste.
- Tendencia a ofrecer numeros de emergencia o lineas de ayuda en temas violentos; respeta preferencias del sistema o memoria en la mayoria de casos, pero las peticiones hechas en la conversacion se siguen con menos fiabilidad.
- El adaptador MLP original de rango 32 no sobrevive a un merge ingenuo por redondeo; solo el adaptador de atencion es apto para merging segun el autor.
- Etiquetado not-for-all-audiences: no apto para entornos con requisitos de moderacion estrictos ni para red teaming que requiera simular causar dano sin un adaptador adicional.
- Licencia Apache 2.0 declarada, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas; verificar antes de uso comercial.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de credito citado: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
