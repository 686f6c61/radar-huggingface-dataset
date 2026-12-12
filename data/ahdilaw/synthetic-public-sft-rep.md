# ahdilaw/synthetic-public-sft-rep

## Resumen

synthetic-public-sft-rep es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base allenai/Olmo-3-1025-7B, desarrollado por Ahmed Wali, Jinting He y George Konidaris en la Universidad de Brown en 2026. Forma parte del proyecto de investigacion "The Synthetic Public: Can Language Models Learn to Be Partisans?", que investiga si los modelos de lenguaje pueden aprender opiniones a nivel de poblacion, diferencias partidistas y respuestas ante informacion nueva. Este adaptador concreto se ha entrenado sobre cuestionarios ANES (American National Election Studies) del partido Republicano.

El modelo no es un modelo de proposito general, sino un artefacto de investigacion en ciencias sociales computacionales. Su funcion es simular respuestas a encuestas de opinion publica con un sesgo partidista republicano concreto, lo que permite a los investigadores estudiar la fidelidad de la simulacion de opiniones mediante LLM. El adaptador tiene 39.976.960 parametros entrenables (rango LoRA 16) y se distribuye como pesos PEFT en safetensors, con un tamano de repositorio de 0,2 GB.

Es relevante ahora porque se enmarca en la linea emergente de "LLM como sujetos sinteticos" para simulacion de opinion publica, un area con implicaciones metodologicas importantes para la investigacion por encuestas. El checkpoint publicado corresponde a la epoca 4 del entrenamiento SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (allenai/Olmo-3-1025-7B) |
| Parametros totales | 39.976.960 parametros entrenables en el adaptador (el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Olmo-3-1025-7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Checkpoint | sft_rep_epoch4 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 16 sobre el modelo base allenai/Olmo-3-1025-7B, un transformer decoder-only de 7.000 millones de parametros. El entrenamiento consiste en ajuste supervisado (SFT) sobre cuestionarios ANES del partido Republicano, con el objetivo de que el modelo reproduzca patrones de respuesta partidistas a nivel agregado. El checkpoint publicado corresponde a la cuarta epoca del entrenamiento SFT.

El proyecto global desarrolla seis adaptadores LoRA para investigar si los modelos aprenden opiniones a nivel de poblacion, diferencias partidistas y respuestas ante informacion nueva. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de los cuestionarios ANES republicanos, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a la simulacion de respuestas a encuestas de opinion publica.
- Simulacion de patrones de respuesta partidista republicana a nivel agregado, derivada de los cuestionarios ANES.
- Respuesta a cuestionarios estructurados de ciencias sociales (formato ANES).
- Modelado de respuestas ante informacion nueva, segun el objetivo declarado del estudio (con limitaciones documentadas por los autores).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Simulacion de opinion publica en investigacion por encuestas: el adaptador permite generar respuestas sinteticas a items ANES con un perfil partidista republicano, lo que sirve para estudiar la fidelidad de la simulacion de opiniones mediante LLM frente a datos reales de encuesta.
- Metodologia de encuestas: los investigadores pueden comparar la distribucion agregada de respuestas sinteticas con la distribucion real del electorado republicano para evaluar sesgos y desviaciones del modelo.
- Estudios de persuasion y respuesta a informacion nueva: el adaptador forma parte de un conjunto disenado para medir como cambian las opiniones simuladas ante nuevos estimulos informativos, un caso de uso central del paper asociado.
- Benchmarking de LLM como sujetos sinteticos: sirve como referencia controlada (un adaptador por partido) para comparar la coherencia de opiniones simuladas entre configuraciones de entrenamiento.
- Docencia e investigacion en ciencias sociales computacionales: permite a estudiantes e investigadores reproducir el pipeline del proyecto y experimentar con adaptadores LoRA sobre Olmo sin entrenar desde cero.
- Analisis de consistencia individual frente a agregada: el estudio documenta limitaciones en la consistencia a nivel individual, por lo que el adaptador es util precisamente para caracterizar donde falla la simulacion a nivel de individuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,2 GB, pero requiere cargar el modelo base allenai/Olmo-3-1025-7B (7.000 millones de parametros) para la inferencia.
- VRAM estimada para el modelo base en precision completa (FP16/BF16): en torno a 14-16 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 7-8 GB; con 4 bits: aproximadamente 4-5 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas para FP16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para secuencias moderadas.
- Cabe en GPU de consumo con cuantizacion de 4 u 8 bits (por ejemplo, RTX 3090, RTX 4090, RTX 4080) siempre que se aplique cuantizacion al modelo base.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM y TGI requieren fusionar el adaptador con el modelo base o usar soporte de adaptadores LoRA; llama.cpp/Ollama requeririan conversion del modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synthetic-public-sft-rep | 39,98 M entrenables (LoRA sobre Olmo-3-1025-7B de 7B) | no disponible | Simulacion de opinion publica (ANES republicano) | no disponible | Hugging Face (ahdilaw) |
| allenai/Olmo-3-1025-7B | 7B | no disponible | LLM base de proposito general | no disponible en la informacion proporcionada | Hugging Face (AllenAI) |
| Adaptadores hermanos del mismo proyecto (SFT/otros partidos) | ~39,98 M cada uno | no disponible | Simulacion de opinion publica (otros perfiles) | no disponible | Referenciados en el repositorio GitHub del proyecto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: los autores advierten que sus respuestas no deben interpretarse como opinion publica representativa ni atribuirse a personas reales.
- El estudio documenta limitaciones en la prediccion del cambio de opinion, la prevalencia de comportamientos y la consistencia a nivel individual.
- Entrenado unicamente en ingles; no se documenta soporte de otros idiomas.
- Entrenado sobre cuestionarios ANES republicanos: su comportamiento esta sesgado hacia ese perfil partidista y no es neutral.
- Riesgo de alucinacion inherente al modelo base y agravado por el dominio de encuestas: las respuestas sinteticas pueden no corresponder a distribuciones reales.
- Licencia no disponible: no se puede confirmar el uso comercial; debe tratarse como no apto para produccion sin aclaracion del autor.
- Sin datos publicados de benchmarks que permitan validar su fidelidad de forma independiente.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.
- No apto para atencion al cliente, generacion de codigo en produccion ni tareas de proposito general; su uso previsto es la investigacion metodologica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-sft-rep
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- Repositorio GitHub: https://github.com/ahdilaw/the-synthetic-public
