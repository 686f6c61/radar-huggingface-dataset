# meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una cuantizacion GGUF del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, un derivado afinado de la familia Qwen3.6 con la capa de alineacion de seguridad retirada (uncensored). Lo publica el usuario meltingfeet como repositorio de respaldo (backup) con fecha fijada en el nombre, y esta pensado para su uso con llama.cpp y runtimes compatibles con GGUF.

El modelo conserva la arquitectura Mixture-of-Experts del Qwen3.6 original, con aproximadamente 34.660 millones de parametros totales y unos 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite inferencia relativamente economica pese al tamano del repositorio. Incorpora ademas capacidad multimodal image-text-to-text, es decir, acepta imagenes junto con texto como entrada.

Es relevante para desarrolladores que quieran desplegar localmente un modelo MoE multimodal sin filtros de contenido y con pesos ya cuantizados, aunque conviene tener en cuenta que se trata de un repositorio de respaldo de un tercero, con acceso restringido, cero descargas registradas y sin documentacion tecnica propia mas alla de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, multimodal (image-text-to-text) |
| Parametros totales | 34.660.610.688 (~34,66 B) |
| Parametros activos | ~3 B (sufijo A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 58,4 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas Mixture-of-Experts: de los ~34,66 B de parametros totales solo se activan aproximadamente 3 B por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamano. La variante anade un adaptador o torre de vision para tareas image-text-to-text, segun indica el pipeline declarado en la model card.

El linaje es HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, un fine-tune "uncensored" y "aggressive" del Qwen3.6-35B-A3B base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del proceso de cuantizacion (salvo el uso de imatrix). Tampoco hay datos sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredado de la familia Qwen3.6.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Soporte multilingue declarado: ingles, chino y otros idiomas.
- Comportamiento sin alineacion de seguridad (uncensored), lo que permite respuestas sin rechazo en temas sensibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible (la model card no lo menciona).
- Capacidades de agente multi-paso: no disponible.

## Casos de uso

- Despliegue local de un MoE multimodal: gracias a sus ~3 B de parametros activos, puede ejecutarse en estaciones de trabajo con GPU consumer usando llama.cpp u Ollama, manteniendo acceso a un modelo de 34 B en calidad efectiva.
- Analisis de imagenes en pipelines internos: al ser image-text-to-text, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en entornos controlados.
- Investigacion sobre alineacion y seguridad: al ser una variante uncensored, es util para estudiar comportamientos del modelo sin rechazos y comparar con la version alineada.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde los filtros estandar resultan limitativos, siempre con revision humana.
- Prototipado de asistentes conversacionales bilingues (en/zh) en local, sin depender de APIs externas.
- Experimentacion academica con modelos MoE cuantizados: evaluacion de calidad frente a cuantizaciones densas equivalentes y estudio del efecto de imatrix.
- Bases para fine-tuning posterior sobre GGUF o sobre el modelo base en safetensors, si se necesita especializar en un dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 58,4 GB en GGUF; una cuantizacion Q4_K_M de un modelo de ~34,66 B suele requerir en torno a 20-24 GB de VRAM, y Q8 cerca de 36-40 GB. Los valores exactos por nivel no estan disponibles.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas; RTX 4090 (24 GB) o RTX 3090 para Q4; multiples GPU consumer en paralelo para niveles superiores.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones bajas (Q4 o inferiores), y en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requieren pesos safetensors, no disponibles aqui.
- Latencia y throughput: no disponibles; al activar solo ~3 B por token, se espera un throughput notablemente superior al de un denso de 34 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis GGUF) | ~34,66 B totales / ~3 B activos | no disponible | apache-2.0 | GGUF | Multimodal, uncensored, repo de respaldo |
| Qwen3.6-35B-A3B (base) | ~34,66 B / ~3 B activos | no disponible | no disponible en esta ficha | safetensors | Version alineada original |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~34,66 B / ~3 B activos | no disponible | no disponible en esta ficha | safetensors | Modelo base directo de esta cuantizacion |
| Alternativas MoE ~30 B de otras familias | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Repositorio de respaldo con cero descargas y cero likes: sin validacion de la comunidad, sin garantias de mantenimiento y con riesgo de retirada.
- Variante uncensored: no incorpora filtros de seguridad; puede generar contenido ofensivo, ilegal o peligroso. No apta para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: el soporte declarado se centra en ingles y chino; el rendimiento en castellano no esta verificado.
- Contexto maximo: no disponible; no se debe asumir la ventana del Qwen3.6 base sin confirmacion.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base y de los pesos originales antes de uso comercial.
- Es una cuantizacion: puede degradar ligeramente la calidad frente a los pesos safetensors originales, especialmente en niveles bajos.
- Sin documentacion tecnica propia: la model card se limita a etiquetas; no hay informacion sobre dataset, entrenamiento ni evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
