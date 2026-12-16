# hulehule/DemMA-Planner-SFT

## Resumen
DemMA-Planner-SFT es un modelo de generacion de texto afinado por el usuario hulehule sobre la familia Qwen3, orientado a la simulacion de pacientes con demencia y a la generacion de planes de dialogo en contextos clinicos. El identificador del repositorio y las etiquetas asociadas (demma, dementia, dialogue, patient-simulation, acl-2026) indican que se trata de un modelo especializado en conversaciones terapeuticas o de evaluacion cognitiva, probablemente vinculado a un trabajo de investigacion presentado o enviado a ACL 2026.

El modelo cuenta con aproximadamente 8.190 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de 8B, y se distribuye en formato safetensors con un tamano de repositorio de 16,4 GB. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La informacion publica disponible es muy limitada: no se especifican licencia, idiomas soportados, ni detalles sobre el proceso de entrenamiento o los datos utilizados.

Su relevancia radica en el nicho concreto al que se dirige: la simulacion de pacientes con demencia para entrenamiento de personal sanitario, evaluacion de sistemas conversacionales clinicos o generacion de dialogos sinteticos para investigacion en salud mental y neurologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (no se detalla variante) |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,4 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen3, una arquitectura transformer decoder-only con mecanismos de atencion estandar y soporte nativo para modos de razonamiento (etiquetas think) en las versiones oficiales de la familia. Al tratarse de un fine-tuning (SFT, segun el sufijo del nombre), se asume que parte de un checkpoint Qwen3 preentrenado y se ajusta mediante aprendizaje supervisado sobre un corpus de dialogos relacionados con demencia y simulacion de pacientes.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni innovaciones tecnicas especificas mas alla del ajuste supervisado. El sufijo "Planner" sugiere que el modelo podria estar disenado para generar planes de conversacion o trayectorias de dialogo, pero este extremo no se confirma en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en espanol o multilingue (idiomas no confirmados).
- Simulacion de pacientes con demencia en escenarios de dialogo clinico.
- Generacion de planes o trayectorias de conversacion (segun el nombre "Planner").
- Soporte potencial de razonamiento con etiquetas think, heredado de Qwen3 (no confirmado para este fine-tuning).
- Capacidad de mantener conversaciones multi-turno (longitud de contexto no disponible).
- No se confirma soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso
- Entrenamiento de personal sanitario: el modelo puede actuar como paciente simulado con demencia en sesiones de role-play, permitiendo a estudiantes de medicina, enfermeria o psicologia practicar entrevistas clinicas en un entorno controlado y repetible.
- Evaluacion de sistemas de dialogo clinico: sirve como generador de interlocutores sinteticos para probar la robustez de chatbots de salud mental o asistentes geriatricos frente a respuestas desorientadas, repetitivas o emocionalmente fragiles.
- Generacion de datos sinteticos para investigacion: permite crear corpus de dialogos etiquetados sobre demencia para entrenar o evaluar otros modelos sin exponer datos reales de pacientes, reduciendo riesgos de privacidad.
- Diseno de protocolos de evaluacion cognitiva: el modelo puede generar respuestas tipicas de distintos estadios de deterioro cognitivo, ayudando a calibrar tests automatizados como el MMSE o el MoCA en formato conversacional.
- Investigacion en NLP clinico: util como baseline o componente en estudios sobre deteccion de demencia a partir de lenguaje, al proporcionar dialogos controlados con caracteristicas conocidas.
- Formacion en comunicacion empatica: simulando pacientes con respuestas emocionales dificiles, el modelo permite entrenar habilidades de escucha activa y manejo de frustracion en cuidadores informales y profesionales.
- Prototipado de asistentes para cuidadores: generar conversaciones de apoyo o recordatorios adaptados al perfil de un paciente simulado para validar flujos antes de desplegar sistemas reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y KV cache, por lo que se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 9-10 GB, viable en GPUs de 12-16 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 5-6 GB, viable en GPUs consumer de 8 GB o superiores (RTX 3060 Ti, RTX 4060, RTX 4070).
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16.
- GPU consumer: cabe en RTX 4090 (24 GB) en bf16; en RTX 3090/4080 con cuantizacion 8 bits; en GPUs de 8 GB solo con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan cuantizaciones GGUF), Ollama (previa conversion), transformers con bitsandbytes.
- Latencia y throughput: no disponibles. Como referencia general para un modelo de 8B en A100 con vLLM, se esperan decenas de tokens por segundo por peticion y throughput agregado de miles de tokens por segundo, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| DemMA-Planner-SFT | ~8,2 B | no disponible | no disponible | Simulacion de pacientes con demencia | Gated en HF |
| Qwen3-8B (base) | ~8,2 B | 32K-128K (segun variante) | Apache 2.0 (segun version oficial) | Proposito general | Publico en HF |
| Llama 3.1 8B Instruct | ~8 B | 128K | Llama 3.1 Community License | Proposito general | Publico en HF |
| Meditron-7B / modelos clinicos 7-8B | ~7-8 B | 4K-8K | variable | Dominio medico | Publico en HF |

La comparativa directa con modelos clinicos especializados es limitada porque no se han publicado metricas de DemMA-Planner-SFT. Frente a Qwen3-8B base, el fine-tuning anade especializacion en dialogos de demencia a costa de posibles regresiones en tareas generales. Frente a Llama 3.1 8B, la principal diferencia es el dominio de aplicacion, no el rendimiento bruto.

## Limitaciones y advertencias
- No se ha publicado informacion sobre sesgos; al tratar un dominio clinico sensible, existe riesgo de reproducir estereotipos sobre personas con demencia.
- Riesgo de alucinacion en contenido clinico: el modelo podria generar sintomas, tratamientos o recomendaciones inexactas si se usa fuera de simulacion.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; el acceso restringido anade una capa de incertidumbre legal.
- No se conocen los idiomas soportados ni la calidad en espanol; el ajuste podria estar sesgado hacia el ingles si el dataset de SFT era mayoritariamente anglofono.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o historiales clinicos extensos.
- El modelo no debe usarse como herramienta diagnostica ni como sustituto de profesionales sanitarios; su uso previsto es la simulacion y la investigacion.
- No se dispone de datos de evaluacion que respalden su comportamiento en produccion; cualquier despliegue deberia acompanarse de validacion propia.
- El acceso gated implica que la reproducibilidad externa es limitada hasta que el autor conceda permiso.

## Enlaces
- Hugging Face: https://huggingface.co/hulehule/DemMA-Planner-SFT
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
