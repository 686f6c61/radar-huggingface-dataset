# ggufvault/IBM-granite-4.1-8b-heretic-GGUF

## Resumen

IBM-granite-4.1-8b-heretic-GGUF es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo heretic-org/IBM-granite-4.1-8b-heretic, una variante "abliterated" o decensored del modelo IBM granite-4.1-8b de 8.380 millones de parámetros. Lo publica el usuario ggufvault, que actúa como cuantizador, no como autor del modelo original. El objetivo del repositorio es facilitar el despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El modelo subyacente es un transformer causal de la familia Granite (arquitectura GraniteForCausalLM) con una ventana de contexto de 131.072 tokens, lo que lo sitúa en la categoría de modelos pequeños de contexto largo. La variante "heretic" elimina los mecanismos de rechazo del modelo original: según las cifras del propio autor, pasa de 409/416 rechazos en el modelo base a 5/416, con una divergencia KL de 0,0285 respecto al original. Esa modificación es el principal motivo de interés, y también su principal riesgo.

El interés actual del repositorio es doble: por un lado, ofrece pesos listos para ejecutar en hardware de consumo con cuantizaciones K-quant estándar; por otro, documenta el fenômeno de las variantes abliterated sobre modelos abiertos de IBM, que están bajo licencia Apache 2.0. El repositorio ocupa 27,3 GB y acumula 654 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal denso) |
| Parámetros totales | 8.380.551.168 (8,38B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticas); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generados con llama.cpp); el modelo base en transformers usa safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Granite 4.1 de IBM, con 8,38B de parámetros y ventana de contexto de 131.072 tokens. La model card del repositorio GGUF no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original de IBM; esa información no está disponible en la documentación proporcionada.

La capa de modificación relevante es la "abliteración" realizada por heretic-org: se interviene sobre las direcciones de activación asociadas al rechazo para reducir la tasa de negativas del modelo. El autor reporta una divergencia KL de 0,0285 frente al modelo original, lo que indica una alteración moderada de la distribución de salida, y una caída de rechazos de 409/416 a 5/416. La cuantización de ggufvault se hizo con llama.cpp mediante K-quants estáticas y una corpus de calibración híbrido denominado bartowski_v6, que combina Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca. El chat template Jinja2 se copia literalmente del modelo base e incluye soporte para herramientas (bloques `<tools>` y `<tool_call>`) y para documentos (`<documents>`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja2 embebida en el GGUF.
- Soporte de tool calling / function calling mediante el formato XML `<tool_call>` con argumentos en JSON, definido en el chat template.
- Soporte de respuesta aumentada con documentos: el template incluye un bloque `<documents>` para adjuntar contexto y forzar respuestas alineadas con las fuentes.
- Razonamiento de cadena de pensamiento (CoT): el corpus de calibración incluye GSM8K, lo que sugiere capacidad matemática básica, aunque no se publican resultados de benchmarks.
- Generación de código: el corpus de calibración incluye instrucciones de código Python, pero no hay evaluación publicada.
- Capacidad multilingüe: no disponible; la model card no declara idiomas.
- Modo "sin censura": la variante heretic reduce drásticamente los rechazos (5/416 frente a 409/416), lo que habilita respuestas que el modelo original declinaría.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: con 131.072 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentos de producto adjuntos mediante el bloque `<documents>` del template.
- Asistente local con acceso a herramientas: el soporte de tool calling en formato `<tool_call>` permite integrarlo en agentes que consulten APIs, bases de datos o sistemas de ficheros, ejecutándose en una sola GPU de consumo.
- Procesamiento de documentos largos en local: resumen, extracción de entidades y preguntas sobre contratos o informes de decenas de miles de tokens sin enviar datos a la nube, gracias a la ventana de 128K.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama, puede integrarse en pipelines de desarrollo sin exposición de código propietario a terceros.
- Investigación sobre alineación y seguridad: la variante heretic es un objeto de estudio útil para medir el efecto de la abliteración sobre la tasa de rechazos y la calidad de las respuestas, con métricas publicadas (KL 0,0285, rechazos 5/416).
- Evaluación de cuantizaciones: el repositorio permite comparar Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base para medir la degradación por cuantización en tareas de chat, código y matemáticas.
- Despliegue en estaciones de trabajo sin GPU dedicada: las versiones Q4_K_M y Q5_K_M caben en RAM de sistema y permiten inferencia en CPU con llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card solo publica métricas del modelo base heretic respecto al original de IBM, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización.

| Métrica | Este modelo (heretic) | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definición) |
| Rechazos | 5/416 | 409/416 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,38B parámetros): aproximadamente 9 GB en Q8_0, 7 GB en Q6_K, 6 GB en Q5_K_M y 5 GB en Q4_K_M, más overhead de contexto KV (que crece con los 131.072 tokens de ventana).
- GPU recomendadas: A100 40GB o H100 para contexto completo de 128K; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores con Q4_K_M o Q5_K_M; en GPUs de 8 GB solo con cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas mencionadas en la model card); también es compatible con endpoints por el tag endpoints_compatible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IBM-granite-4.1-8b-heretic-GGUF (este) | 8,38B | 131.072 | Apache 2.0 | Variante abliterated, rechazos 5/416 |
| ibm-granite/granite-4.1-8b | 8,38B | 131.072 | Apache 2.0 | Modelo original de IBM, rechazos 409/416 |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | Llama 3.1 Community | Alternativa popular de misma escala; no es abliterated |
| Mistral 7B Instruct v0.3 | 7,24B | 32.768 | Apache 2.0 | Menor contexto, licencia permisiva |

La comparación con Llama 3.1 8B y Mistral 7B es por escala y categoría; no se dispone de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo responderá a peticiones que el original declinaría, lo que puede producir contenido inapropiado, peligroso o contrario a políticas de uso en producción.
- La divergencia KL de 0,0285 indica que la distribución de salida se ha alterado; puede haber degradación en tareas que dependían de los filtros eliminados.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad; el tamaño de 8B y la ausencia de benchmarks estándar impiden cuantificar el riesgo.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingüe fuera del inglés.
- La licencia Apache 2.0 del repositorio cubre los pesos cuantizados, pero el uso comercial de una variante abliterated puede entrar en conflicto con políticas de moderación de la plataforma donde se despliegue.
- El repositorio tiene 0 likes y 654 descargas: es un artefacto reciente y poco validado por la comunidad.
- El tamaño del repo (27,3 GB) incluye varias cuantizaciones; conviene descargar solo el fichero necesario.
- No se publican requisitos de hardware ni latencias medidas; las estimaciones de VRAM son cálculos a partir del número de parámetros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
