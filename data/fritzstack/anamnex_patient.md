# FritzStack/anamnex_patient

## Resumen

FritzStack/anamnex_patient es un modelo de generacion de texto derivado de Qwen/Qwen3.5-4B mediante un adaptador LoRA, orientado a la simulacion de pacientes en contextos medicos (etiqueta `simulated-patient`). Lo publica el usuario FritzStack en Hugging Face y su proposito declarado es servir como paciente simulado conversacional, probablemente para entrenamiento de personal sanitario, evaluacion de sistemas de triaje o generacion de dialogos clinicos sinteticos.

El modelo se distribuye en formato transformers con pesos safetensors y un tamano de repositorio de 8,4 GB, lo que sugiere que incluye los pesos fusionados o el modelo base completo junto con el adaptador. La model card publicada es practicamente vacia: solo contiene el frontmatter YAML y el titulo, sin descripcion tecnica, datos de entrenamiento ni resultados de evaluacion.

Su relevancia es limitada y experimental: se trata de un fine-tuning comunitario con 43 descargas y 0 likes, sin licencia declarada ni idiomas especificados. Debe tratarse como un artefacto de investigacion preliminar, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B; detalles de la arquitectura base no disponibles) |
| Parametros totales | No disponible (el modelo base Qwen3.5-4B indica aproximadamente 4B, pero el recuento del adaptador no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se adapta mediante LoRA (tag `lora`) con un proceso etiquetado como `distillation`. No se especifica en la informacion disponible ni el rango del adaptador, ni los datos de entrenamiento, ni el numero de tokens, ni si se aplico RLHF, DPO o destilacion supervisada desde un modelo profesor.

La unica innovacion tecnica implicita es el uso de LoRA sobre un modelo base de 4B para especializarlo en el rol de paciente simulado, lo que reduce el coste de entrenamiento frente a un fine-tuning completo. No hay informacion sobre tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en el rol de paciente simulado en escenarios medicos.
- Dialogo multi-turno (capacidad heredada del modelo base, aunque no se documenta el contexto efectivo).
- Fine-tuning especializado para respuestas propias de un paciente en una consulta clinica.
- Capacidades de razonamiento, codigo y matematicas heredadas de Qwen3.5-4B, pero no verificadas tras el ajuste LoRA.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Entrenamiento de estudiantes de medicina: el modelo actua como paciente virtual en simulaciones de anamnesis, permitiendo practicar entrevistas clinicas repetibles sin pacientes reales.
- Evaluacion de sistemas de triaje: se integra como interlocutor que describe sintomas y responde a preguntas del sistema evaluado, generando dialogos controlados para medir la precision del triaje.
- Generacion de dialogos clinicos sinteticos: produce conversaciones medico-paciente para aumentar datasets de entrenamiento de otros modelos, siempre que se revise la calidad y se evite el sesgo.
- Pruebas de regresion de chatbots sanitarios: sirve como usuario simulado en pipelines de evaluacion automatizada para detectar fallos en la gestion de sintomas o en la escalada a profesionales.
- Investigacion en comunicacion clinica: permite estudiar patrones de respuesta del paciente ante distintas formulaciones de preguntas, con la ventaja de que el rol es reproducible.
- Formacion en habilidades de entrevista: se usa en entornos de simulacion con contexto acotado, aunque la falta de documentacion sobre contexto y licencia obliga a validar primero su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un modelo de aproximadamente 4B en fp16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 8 bits o 4 bits puede bajar a rangos de 4-6 GB y 2-4 GB respectivamente; estos valores son estimaciones generales para modelos de ese tamano, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas en cuantizacion, pero no hay datos confirmados del autor.
- Opciones de despliegue: transformers (unica libreria declarada). No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FritzStack/anamnex_patient | ~4B (base Qwen3.5-4B, no verificado) | No disponible | Paciente simulado medico (LoRA) | No disponible | Hugging Face, 43 descargas |
| Qwen/Qwen3.5-4B | ~4B | No disponible en esta ficha | Modelo generalista base | No disponible en esta ficha | Hugging Face |
| Alternativas de paciente simulado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con otros modelos especializados en simulacion de pacientes.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay descripcion, datos de entrenamiento, evaluacion ni instrucciones de uso.
- Licencia no disponible: no se puede asumir permiso para uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue.
- Idiomas no especificados: no se garantiza el comportamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada: el rendimiento en conversaciones largas es incierto.
- Riesgo de alucinacion clinica: un paciente simulado puede generar sintomas o historiales incoherentes o medicamente implausibles; requiere revision humana.
- Sesgos desconocidos: al no documentarse el dataset de destilacion o ajuste, no se pueden evaluar sesgos demograficos ni clinicos.
- Uso sanitario: no es un dispositivo medico ni sustituye la supervision de profesionales; su uso en formacion o investigacion debe ser supervisado.
- Popularidad muy baja (43 descargas, 0 likes) y sin verificacion de la comunidad: tratar como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/FritzStack/anamnex_patient
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
