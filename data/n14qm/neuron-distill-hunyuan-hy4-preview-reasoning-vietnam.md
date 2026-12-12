# N14QM/Neuron-distill-hunyuan-Hy4-preview-reasoning-VietNam

## Resumen

Neuron-distill-hunyuan-Hy4-preview-reasoning-VietNam es un modelo de lenguaje de 4.022 millones de parametros publicado por el usuario N14QM en Hugging Face. Se trata de un fine-tune del modelo base Neura-Tech-AI/Neuron-4B-Instruct, orientado a mejorar el razonamiento en vietnamita mediante un corpus de destilacion generado automaticamente con Hunyuan HY4 Preview. El modelo resuelve el problema de dotar a un modelo pequeno de capacidades de razonamiento matematico y cientifico en un idioma de bajos recursos como el vietnamita, a un coste de inferencia muy contenido.

La arquitectura subyacente corresponde a la familia Qwen3 (etiqueta `qwen3` en el repositorio), con 4.022 millones de parametros totales y pesos en safetensors y GGUF. El entrenamiento se realizo con QLoRA (r=64, alpha=128) acelerado con Unsloth, una sola epoca, LR de 1e-4 y contexto de 3072 tokens. El autor advierte explicitamente de sobreajuste a matematicas y ciencia, olvido catastrofico en conversacion general y riesgo de alucinacion por el uso de plantillas automaticas.

El modelo es relevante por su tamano reducido (apto para GPU de consumo) y por publicar versiones GGUF cuantizadas desde Q2_K hasta f16, lo que facilita su despliegue local. La licencia Apache 2.0 permite uso comercial, aunque las limitaciones documentadas por el propio autor desaconsejan su uso en produccion sin una evaluacion previa rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (contexto de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, f16; safetensors en precision original |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Neura-Tech-AI/Neuron-4B-Instruct, un transformer decoder-only de 4B parametros etiquetado como `qwen3`. Sobre esa base se aplico un fine-tune QLoRA con rango 64 y alpha 128, acelerado mediante Unsloth, con una sola epoca, tasa de aprendizaje 1e-4, batch de 16 y contexto de 3072 tokens, empleando early stopping. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su origen.

El corpus de destilacion se genero con Hunyuan HY4 Preview: el contenido textual y de razonamiento lo produjo ese modelo, mientras que el formato y la plantilla se empaquetaron con un script Python basado en plantillas. De 150.000 muestras iniciales se conservaron 141.282 tras un filtrado grueso de caracteres extranos y errores JSON. No se menciona el uso de RLHF ni DPO. La innovacion principal es el propio proceso de destilacion de razonamiento a un modelo de 4B, aunque el autor reconoce que la generacion por plantillas introduce artefactos de formato.

## Capacidades

- Generacion de texto y razonamiento en vietnamita, con enfasis en matematicas y ciencia.
- Razonamiento matematico paso a paso, aunque el autor advierte que el modelo puede fallar en calculo mental y recomienda pedirle que escriba los pasos.
- Generacion de codigo basica, aunque degradada por falta de datos de instruccion general.
- Capacidades multilingues limitadas a vietnamita e ingles; se documenta contaminacion ocasional con caracteres chinos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- No dispone de vision ni audio.
- No se documenta un modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Tutoria de matematicas en vietnamita: el modelo puede resolver problemas paso a paso para estudiantes, aprovechando su especializacion en razonamiento matematico y cientifico, siempre que se le indique que muestre el desarrollo.
- Generacion de explicaciones cientificas divulgativas en vietnamita: util para crear material educativo de fisica o quimica a nivel escolar, dado el sesgo del entrenamiento hacia estas areas.
- Prototipado local en GPU de consumo: con la version Q4_K_M (unos 2,5 GB) puede ejecutarse en portatiles con GPU modesta para experimentar con razonamiento en vietnamita sin coste de API.
- Investigacion sobre destilacion de razonamiento: sirve como caso de estudio de fine-tune QLoRA con datos sinteticos y de sus patologias (sobreajuste, olvido catastrofico).
- Traduccion tecnica asistida ingles-vietnamita en dominios cientificos: puede apoyar la redaccion de resumenes tecnicos, con revision humana obligatoria por el riesgo de alucinacion.
- Filtrado y clasificacion de problemas matematicos: su familiaridad con enunciados de matematicas permite etiquetar o agrupar ejercicios en un corpus educativo vietnamita.
- Base para futuros fine-tunes: al estar en Apache 2.0 y con pesos abiertos, puede servir de punto de partida para experimentos que corrijan sus carencias conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con Q4_K_M, 2,8 GB con Q5_K_M, 4,2 GB con Q8_0 y 8 GB con f16; en safetensors en bf16/fp16 se requieren unos 8 GB mas overhead.
- GPU recomendadas: cualquier GPU con 6 GB o mas para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para precision completa o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (importando el GGUF), vLLM y TGI con los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuron-distill-hunyuan-Hy4-preview-reasoning-VietNam | 4,02B | 3072 (entrenamiento) | vi, en | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Neura-Tech-AI/Neuron-4B-Instruct (modelo base) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-4B (familia de referencia) | 4B | no disponible en esta ficha | multilingue | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio de datos: el modelo esta sobreajustado a matematicas y ciencia por el predominio de estas areas en el corpus.
- Olvido catastrofico: puede fallar en saludos, conversacion general y tareas de codigo sencillas por falta de datos de instruccion.
- Alucinacion: el uso de plantillas automaticas puede producir errores de formato y razonamientos inventados.
- Contaminacion linguistica: puede mezclar caracteres chinos; se recomienda usar un system prompt en vietnamita.
- Calculo mental poco fiable: el autor recomienda pedir al modelo que escriba los pasos.
- Contexto limitado a 3072 tokens durante el entrenamiento, insuficiente para documentos largos.
- Soporte de tool calling, agentes y vision no documentado.
- Aunque la licencia Apache 2.0 permite uso comercial, las limitaciones documentadas desaconsejan produccion sin evaluacion previa.
- Modelo experimental: el autor anuncia una reversion del dataset en futuras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/N14QM/Neuron-distill-hunyuan-Hy4-preview-reasoning-VietNam
- Modelo base: https://huggingface.co/Neura-Tech-AI/Neuron-4B-Instruct
