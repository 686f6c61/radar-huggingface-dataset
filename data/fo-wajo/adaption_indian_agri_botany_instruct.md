# fo-wajo/adaption_indian_agri_botany_instruct

## Resumen
Adaption Indian Agri Botany Instruct es un adaptador LoRA (PEFT) publicado por el usuario fo-wajo (Akshay Wagh) sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un conjunto de pesos de adaptacion de aproximadamente 0,4 GB que se cargan sobre el modelo base para especializarlo en dominios de agricultura, botanica, ciencia y gobernanza con enfasis en el contexto indio. Se ha entrenado mediante SFT (supervised fine-tuning) con la herramienta AutoScientist de Adaption Labs.

El interes del adaptador reside en su especializacion vertical: el 47 % de los datos de entrenamiento corresponde a agricultura y el 20 % a ciencia, lo que lo orienta a asistentes conversacionales de dominio agronomico. Al ser un LoRA sobre un modelo de 4B parametros, el coste de despliegue es bajo y puede combinarse con el modelo base en infraestructura de consumo.

La relevancia es limitada por su naturaleza experimental: cero descargas y cero likes en el momento de la consulta, licencia "other" sin detalle y evaluacion unicamente con una win rate del 46 % frente al modelo base en el dominio general, lo que indica que la especializacion no mejora de forma clara el rendimiento general. Debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,4 GB; base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (segun la model card) |
| Licencia | other (sin detalle en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se entrena con SFT sobre Qwen/Qwen3.5-4B utilizando LoRA con rango r=64, alpha=128 y dropout de 0,05. Los modulos entrenables son k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj, es decir, las proyecciones de atencion y del bloque MLP del transformer base. Se usan 5 epochs, batch size maximo, learning rate 1,5e-4 con scheduler coseno, warmup ratio de 0,05, weight decay de 0,01, max_grad_norm de 1 y min_lr_ratio de 0,15. El formato de datos es chat y no se entrena sobre las entradas (train_on_inputs=false).

El conjunto de entrenamiento consta de 19.543 filas con la siguiente distribucion: agricultura 47 %, ciencia 20 %, gobernanza 7 %, educacion academica 5 %, escritura-edicion-comunicacion 5 %, cultura 2 %, codigo 2 %, matematicas 2 %, arquitectura-diseno 2 %, empresa 2 %, how-to 2 % e idioma 0 %. No se documenta el numero total de tokens, la composicion linguistica detallada ni si hubo etapas de RLHF o DPO; el pipeline declarado es unicamente SFT con AutoScientist. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen3.5-4B.
- Especializacion en contenido agronomico y botanico: el 47 % de los datos de entrenamiento es de agricultura y el 20 % de ciencia.
- Cobertura secundaria de gobernanza, educacion, comunicacion, cultura, codigo, matematicas y empresa, aunque con proporciones muy bajas (2-7 %).
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: la model card declara unicamente ingles (en); no se documenta soporte de hindi ni de otras lenguas indias.
- Capacidades especiales (thinking mode, vision, audio): no documentadas para el adaptador.

## Casos de uso
- Asistente agronomico de consulta: el adaptador puede responder preguntas sobre cultivos, suelos y practicas agricolas en ingles, aprovechando que casi la mitad del corpus de entrenamiento es de agricultura. Adecuado para prototipos de ayuda a agricultores angloparlantes.
- Bot de divulgacion botanica: responde consultas sobre identificacion de plantas, taxonomia y cuidados, apoyandose en el bloque de ciencia (20 %) del dataset.
- Soporte educativo en ciencias agrarias: puede generar explicaciones y material de estudio para estudiantes, dado el 5 % de datos de educacion academica.
- Consultas de gobernanza y normativa agraria: el 7 % de datos de gobernanza permite abordar preguntas sobre politicas y regulacion del sector, siempre con verificacion humana.
- Generacion de contenido divulgativo: redaccion de articulos y fichas tecnicas sobre agricultura, apoyandose en el bloque de escritura-edicion-comunicacion.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,4 GB), sirve como punto de partida para especializaciones posteriores en dominios agrarios concretos sin reentrenar el modelo completo.
- Experimentacion academica: util como caso de estudio de SFT con AutoScientist sobre un modelo de 4B y para reproducir la configuracion de hiperparametros publicada.

## Benchmarks y rendimiento
La model card unicamente reporta una evaluacion de win rate frente al modelo base en un conjunto de test retenido, sin detallar el benchmark ni el numero de muestras.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 46 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El 46 % de win rate general indica que el adaptador no supera de forma consistente al modelo base en el dominio general.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador pesa 0,4 GB y se suma al modelo base Qwen3.5-4B. En fp16 el modelo base requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones por tamano, no datos publicados.
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers + peft (merge_and_unload segun la model card), vLLM o TGI tras fusionar el adaptador, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaption Indian Agri Botany Instruct | 4B (base) + LoRA | no disponible | Agricultura y botanica | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Generalista | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA de dominio publico sobre modelos de 3-7B | 3-7B | variable | Variable | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas especificas de dominio agronomico en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador solo declara soporte de ingles; no cubre hindi ni otras lenguas indias pese a su orientacion al contexto indio.
- Win rate del 46 % frente al modelo base en el dominio general: no hay evidencia de mejora general y puede degradar respuestas fuera del dominio agronomico.
- Riesgo de alucinacion en recomendaciones agricolas: errores en dosis de fertilizantes, plagas o calendarios de cultivo pueden tener consecuencias reales; requiere supervision experta.
- Corpus de entrenamiento pequeno (19.543 filas) y muy desequilibrado: codigo, matematicas y empresa cuentan con solo un 2 % cada uno.
- Licencia "other" sin texto detallado: no se puede confirmar el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Cero descargas y cero likes: sin validacion por parte de la comunidad, sin issues ni reportes de calidad.
- No se documentan sesgos, evaluaciones de seguridad ni filtros de contenido.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la mayoria de referencias, lo que sugiere metadatos poco fiables o generados automaticamente; conviene verificar la procedencia.
- No se documenta tool calling ni capacidades de agente; no asumir que funcionan sin probarlas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fo-wajo/adaption_indian_agri_botany_instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (herramienta de entrenamiento): https://adaptionlabs.ai
