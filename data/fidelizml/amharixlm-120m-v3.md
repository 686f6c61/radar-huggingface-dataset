# fidelizML/AmhariXLM-120M-v3

## Resumen

AmhariXLM-120M-v3 es un modelo de lenguaje de 121 millones de parámetros desarrollado por el equipo fidelizML, diseñado específicamente para el ecosistema educativo etíope. A diferencia de la mayoría de modelos multilingües, que tratan el amárico como un idioma residual con menos del 0,1% de los tokens de entrenamiento, este modelo se entrena desde cero sobre material curricular etíope (textos escolares de grados 1 a 12, Wikipedia en amárico y pares de preguntas y respuestas educativas). El resultado es un modelo nativo en amárico y inglés que cabe en 233 MB y funciona en CPU sin conexión.

La propuesta de valor es la eficiencia extrema en un contexto de recursos limitados: 35 tokens por segundo en CPU, aproximadamente 1,1 GB de memoria pico y licencia Apache 2.0 sin restricciones. Incorpora un tokenizador SentencePiece nativo de 24.000 tokens que representa el silabario etíope de forma eficiente (2 tokens para "ትምህርት ቤት" frente a unos 24 en modelos centrados en inglés), lo que reduce drásticamente el coste computacional.

El modelo se presenta como una alternativa práctica a los grandes modelos propietarios en escuelas, ONG y administraciones etíopes, donde el acceso a GPU o APIs de pago es inviable. Está pensado para tutoría, traducción y resolución de problemas matemáticos de nivel escolar, con un modo de razonamiento explícito que muestra los pasos intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal, decoder-only) |
| Parametros totales | 121.082.880 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repo; el autor reporta inferencia en CPU con ~1,1 GB pico) |
| Idiomas soportados | Amárico (am), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 121 millones de parámetros y un tokenizador SentencePiece de 24.000 tokens entrenado de forma nativa para el silabario etíope. El contexto máximo es de 1024 tokens. El entrenamiento se realizó desde cero (no es un fine-tune de un modelo centrado en inglés) sobre textos curriculares etíopes de grados 1 a 12, Wikipedia en amárico y pares de preguntas y respuestas alineados con el currículo, seguido de una fase de ajuste supervisado (SFT). La model card menciona un diseño "nativo para razonamiento": el modelo genera trazas internas delimitadas por etiquetas think antes de emitir la respuesta final, lo que permite inspeccionar el procedimiento seguido en problemas matemáticos y científicos. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en amárico e inglés con calidad educativa.
- Traducción bidireccional amárico-inglés con una precisión reportada del 96% en el conjunto interno de evaluación.
- Razonamiento matemático de nivel escolar: operaciones aritméticas combinadas, redondeo, cálculo de cambio, decimales, porcentajes y ecuaciones de uno y dos pasos.
- Conocimiento curricular de ciencias (biología, física, química) con un 88% de acierto en la suite interna.
- Modo de razonamiento explícito mediante etiquetas think, que muestra los pasos intermedios antes de la respuesta.
- Cumplimiento de formato del 98%: respuestas estructuradas y sin bucles degenerados.
- Ejecución totalmente offline tras la descarga, sin dependencia de API ni conexión a internet.
- Inferencia en CPU con un rendimiento de 35,4 tokens por segundo.

## Casos de uso

- Tutoría escolar offline en aulas sin conexión: el modelo se ejecuta en portátiles de bajo coste o Raspberry Pi 5 y ofrece explicaciones paso a paso de matemáticas y ciencias adaptadas al currículo etíope, sin necesidad de red ni de GPU.
- Traducción de material didáctico amárico-inglés: con un 96% de precisión en la suite interna, sirve para convertir guías docentes y exámenes entre ambos idiomas manteniendo terminología curricular.
- Asistente de estudio para estudiantes de primaria y secundaria: resuelve ecuaciones y problemas aritméticos mostrando el desarrollo en etiquetas think, lo que permite al alumno y al profesor revisar el razonamiento.
- Despliegue en dispositivos de gama baja (teléfonos Android con 8 GB de RAM, a 3-5 tokens por segundo): aplicaciones móviles de repaso y práctica de ejercicios sin coste de API.
- Integración en plataformas educativas de ONG y ministerios: al ser Apache 2.0, puede redistribuirse a cualquier número de escuelas y embeberse en aplicaciones comerciales o institucionales sin facturación en dólares ni límites de uso.
- Generación de preguntas y respuestas de repaso a partir de textos curriculares: el modelo puede producir ejercicios y soluciones estructuradas para profesores que preparan material de evaluación.
- Preprocesamiento y normalización numérica en pipelines educativos: el esquema de tokenización numérica por pares de dígitos permite procesar cantidades y resultados de forma consistente en herramientas de corrección automática.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una suite interna de 155 preguntas de contenido (decodificación greedy, `repetition_penalty=1.05`):

| Categoria | Resultado |
|---|---|
| Traducción amárico-inglés | 24/25 (96%) |
| Ciencias (biología, física, química) | 35/40 (88%) |
| Matemáticas (primaria y álgebra) | 70/90 (78%) |
| Precisión de contenido combinada | 129/155 (83%) |
| Cumplimiento de formato | 162/165 (98%) |
| Velocidad en CPU (Kaggle) | 35,4 tokens/s |
| Memoria pico en CPU | ~1,1 GB |

El autor afirma que el modelo supera a AmhariXLM-0.5B-v2 (564M parámetros) en traducción al amárico, álgebra y ciencias, siendo 4,7 veces más pequeño y más rápido en CPU. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la inferencia en CPU consume aproximadamente 1,1 GB de memoria pico.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU.
- CPU: funciona en portátiles estándar (i5 o Ryzen 5) a unos 30 tokens/s, en Raspberry Pi 5 a 5-10 tokens/s y en teléfonos Android con 8 GB de RAM a 3-5 tokens/s.
- Cabe en cualquier GPU de consumo, pero su diseño prioriza el despliegue sin acelerador.
- Opciones de despliegue: transformers con `LlamaForCausalLM` y SentencePiece, según el ejemplo de uso de la model card; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 35,4 tokens/s medidos en CPU de Kaggle; memoria de unos 2 GB en portátil estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AmhariXLM-120M-v3 | 121M | 1024 | am, en | Apache 2.0 | Nativo en amárico, CPU, offline |
| AmhariXLM-0.5B-v2 | 564M | No disponible | am, en | No disponible | Mayor recall factual según el autor; 4,7 veces más grande |
| Modelos multilingües centrados en inglés | Variable | Variable | Muchos | Variable | Amárico por debajo del 0,1% de tokens; tokenizador ineficiente para escritura etíope |

La comparación con modelos multilingües genéricos se basa en las afirmaciones cualitativas de la model card; no se dispone de datos cuantitativos comparativos adicionales.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens; el autor recomienda situar la pregunta en los primeros 400 tokens de prompts largos.
- Menor recall factual que el modelo de 564M en preguntas difíciles (capitales, acrónimos, fechas); el propio autor recomienda AmhariXLM-0.5B-v2 para esos casos.
- Riesgo de alucinación inherente a un modelo de 121M entrenado sobre un corpus acotado; las respuestas deben verificarse en contextos de evaluación formal.
- Los benchmarks son una suite interna de 155 preguntas del propio autor, no estándares independientes; deben interpretarse con cautela.
- Cobertura lingüística reducida a amárico e inglés; no se reporta soporte de otras lenguas etíopes.
- No se detallan sesgos específicos ni la composición exacta del dataset, lo que dificulta auditar posibles sesgos curriculares o regionales.
- Licencia Apache 2.0 sin restricciones para uso comercial, pero sin garantías del autor sobre exactitud en producción.
- No se documentan integraciones con motores de inferencia optimizados (vLLM, llama.cpp) ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fidelizML/AmhariXLM-120M-v3
- Modelo complementario AmhariXLM-0.5B-v2: https://huggingface.co/fidelizML/AmhariXLM-0.5B-v2
