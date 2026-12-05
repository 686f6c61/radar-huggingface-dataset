# mradermacher/PhoneAgent-0.8B-i1-GGUF

## Resumen

PhoneAgent-0.8B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base alexc09/PhoneAgent-0.8B. Se trata de un modelo conversacional de pequeno tamano (752.393.024 parametros segun los pesos en safetensors del modelo original) orientado a tareas de agente telefonico, es decir, gestion de interacciones conversacionales en el contexto de llamadas o asistencia por voz. El repositorio no incluye informacion sobre el pipeline, los idiomas ni la licencia del modelo original.

El interes de esta publicacion radica en que ofrece variantes cuantizadas con imatrix (importancia matricial) en un rango muy amplio de precisiones, desde IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en hardware muy modesto, incluso en CPU o GPUs de consumo con poca VRAM. Al tratarse de un modelo de menos de mil millones de parametros, las cuantizaciones de 4 bits ocupan apenas unos cientos de megabytes, lo que facilita su despliegue en entornos con recursos limitados.

No obstante, la informacion disponible es muy escasa: no se detalla la arquitectura exacta, el dataset de entrenamiento, los idiomas soportados ni los resultados de benchmarks. Esta ficha se limita a los datos verificables del repositorio y del modelo base referenciado, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin confirmar) |
| Parametros totales | 752.393.024 (segun safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE, segun datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo original en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base alexc09/PhoneAgent-0.8B. Por el nombre y el tamano (aproximadamente 0,75 mil millones de parametros) se trata presumiblemente de un transformer decoder-only de pequena escala, pero este dato no esta confirmado en la informacion proporcionada. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La unica innovacion tecnica documentada en este repositorio es el uso de cuantizacion con imatrix (importancia matricial), que pondera la cuantizacion segun la relevancia de los pesos para preservar la calidad en precisiones bajas. El autor indica que se generaron cuantizaciones ponderadas con imatrix del modelo original, lo que mejora la fidelidad respecto a cuantizaciones uniformes, especialmente en los niveles IQ1 e IQ2.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos de agente telefonico.
- Gestion de conversaciones multi-turno: por su proposito (PhoneAgent), se espera que maneje interacciones dialogicas, aunque no se detalla la longitud de contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Agente telefonico automatizado: el modelo puede gestionar conversaciones de atencion telefonica basica, como recepcion de llamadas, toma de datos o derivacion a un humano, gracias a su naturaleza conversacional y a su reducido tamano que permite despliegue en tiempo real.
- Asistente de voz embebido: al caber en cuantizaciones de pocos cientos de megabytes, puede integrarse en dispositivos con recursos limitados (Raspberry Pi, telefonos, sistemas empotrados) para asistencia por voz local.
- Prototipado rapido de agentes conversacionales: util para desarrolladores que necesitan iterar sobre flujos de dialogo sin depender de infraestructura GPU grande, usando llama.cpp u Ollama en local.
- Filtrado y clasificacion de llamadas: el modelo puede usarse para categorizar intenciones en transcripciones de llamadas y enrutar al departamento adecuado, con latencia baja gracias a su tamano.
- Pruebas de concepto en entornos sin conectividad: su despliegue en CPU permite ejecutar asistentes conversacionales en escenarios offline o con requisitos de privacidad estrictos.
- Generacion de respuestas guionizadas en call centers: puede redactar respuestas dentro de un guion predefinido para agentes humanos, reduciendo el tiempo de respuesta, aunque requiere validacion por las limitaciones de calidad de un modelo de 0,8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 0,75 mil millones de parametros, las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) ocupan del orden de 400-500 MB, y las de 6 bits (Q6_K) en torno a 600-700 MB; las de 1-2 bits (IQ1_S, IQ2_M) quedan por debajo de 300 MB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones de 4 bits; una RTX 3060, RTX 4060 o superior ofrece margen holgado. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es posible usar vLLM o TGI si se convierte o se sirve el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PhoneAgent-0.8B (este, via mradermacher) | ~0,75B | no disponible | no disponible | GGUF | Cuantizaciones imatrix amplias (IQ1 a Q6) |
| Qwen2.5-0.5B-Instruct | ~0,49B | 32k (segun model card publica) | Apache 2.0 | safetensors, GGUF | Alternativa pequena multilingue con licencia permisiva |
| Llama 3.2 1B Instruct | ~1,2B | 128k (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto y ecosistema, licencia con restricciones |
| SmolLM2-1.7B-Instruct | ~1,7B | 8k (segun model card publica) | Apache 2.0 | safetensors, GGUF | Mayor capacidad, licencia permisiva |

Nota: los datos de los modelos comparativos provienen de sus model cards publicas y pueden variar; la comparacion con PhoneAgent-0.8B es aproximada dado que no se dispone de benchmarks de este ultimo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se puede evaluar el sesgo del modelo.
- Riesgo de alucinacion: elevado en modelos de este tamano (menos de mil millones de parametros), especialmente en tareas de razonamiento o conocimiento factual; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de contexto e idioma: se desconoce la ventana de contexto y los idiomas soportados; el uso en produccion requiere validacion previa.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es imprescindible consultar el modelo base alexc09/PhoneAgent-0.8B antes de desplegarlo.
- Caveat para produccion: las cuantizaciones de 1-2 bits (IQ1_S, IQ2_M) degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior. Ademas, el repositorio no incluye informacion sobre el pipeline ni sobre evaluaciones, lo que limita la confianza en el modelo para tareas criticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/PhoneAgent-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-0.8B
