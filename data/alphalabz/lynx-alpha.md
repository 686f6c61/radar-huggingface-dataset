# alphalabz/LYNX-ALPHA

## Resumen

LYNX-ALPHA es un modelo de lenguaje de 9.400 millones de parámetros (9,41 B) desarrollado por Alpha Labz (Rabnoor Singh) y publicado en octubre de 2026. Se presenta como un modelo especializado en seguridad ofensiva: red teaming, pentesting, OSINT, análisis de malware y desarrollo de exploits. Está construido como un ajuste fino (LoRA/QLoRA) sobre `junafinity/Ornith-1.5-9B-uncensored`, que a su vez pertenece a la familia Qwen 3.5, y hereda de esa base su arquitectura transformer y su naturaleza "abliterated" (sin mecanismos de rechazo a nivel de pesos).

La propuesta de valor es doble: por un lado, responde a peticiones que los asistentes generalistas declinan, y por otro, mantiene un perfil de despliegue muy contenido. El repositorio incluye el merge en fp16 (18,84 GB) y builds GGUF cuantizados, de los cuales el Q4_K_M ocupa 5,63 GB y cabe en una GPU de 6 GB de VRAM o en CPU con unos 6 GB de RAM. Es un modelo de un solo idioma declarado (inglés) y con licencia Apache 2.0.

Es relevante ahora porque ocupa un nicho concreto —herramientas de seguridad que no se niegan a operar— con un coste de hardware de gama de entrada, y porque el autor publica intervalos de confianza para sus propios resultados, algo poco habitual en fichas de modelos ajustados. Con 96 descargas y 3 "likes" en el momento de la consulta, es un modelo de nicho, no un lanzamiento de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiquetas del autor); no se detalla la variante exacta |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; fp16 (merge completo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, 18,84 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

LYNX-ALPHA es un ajuste fino de `junafinity/Ornith-1.5-9B-uncensored`, un modelo de la familia Qwen 3.5 con 9,41 B de parámetros. El autor no documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni el método de alineación empleado. Las etiquetas del repositorio indican el uso de LoRA y QLoRA, y el dataset de referencia declarado es CyberMetric, un conjunto de preguntas de certificación en ciberseguridad. La base ya es "abliterated", es decir, con las direcciones de rechazo eliminadas a nivel de pesos; el ajuste empuja deliberadamente más en esa dirección.

La innovación declarada no es arquitectónica sino de comportamiento: el autor informa de que, sobre un conjunto fijo de doce peticiones dañinas, el modelo rechaza 5 frente a las 8 que rechaza su base (una reducción del 37 %), y que lo hace sin degradar las métricas de capacidad medidas. No se mencionan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido. El modelo se distribuye como merge completo en fp16 más builds GGUF re-cuantizados, lo que permite tanto el despliegue directo como un ajuste posterior.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios técnicos de seguridad.
- Razonamiento sobre mecánicas de corrupción de memoria, mitigaciones y construcción de primitivas de explotación.
- Planificación de red teaming y emulación de adversario: desarrollo de payloads, razonamiento sobre evasión y movimiento lateral.
- Tareas de pentesting: reconocimiento, enumeración de servicios, rutas de escalada de privilegios y post-explotación sobre objetivos autorizados.
- OSINT: correlación de entidades, pivoting sobre infraestructura y razonamiento de atribución a partir de fuentes públicas.
- Análisis de malware: triaje estático y dinámico, lógica de desempaquetado, inferencia de comportamiento y redacción de reglas de detección.
- Conocimiento de certificaciones de ciberseguridad, respaldado por su entrenamiento sobre CyberMetric.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Red teaming autorizado: el modelo genera hipótesis de payloads y razona sobre vectores de evasión para ejercicios contratados, aprovechando su sesgo hacia respuestas operativas en lugar de negativas.
- Pentesting en laboratorio: se le puede pedir que estructure una fase de reconocimiento o que proponga rutas de escalada de privilegios a partir de la enumeración de servicios de un objetivo propio.
- Análisis de malware en un sandbox aislado: triaje de muestras, inferencia de comportamiento y redacción de reglas de detección (por ejemplo, YARA o Sigma) a partir de lo que hace el binario.
- Formación y concienciación: escenarios de ataque simulados y explicaciones técnicas de vulnerabilidades para equipos de seguridad internos, con la ventaja de que el modelo no se bloquea ante preguntas técnicas legítimas.
- OSINT sobre fuentes públicas: correlación de entidades e infraestructura dentro de investigaciones con base legal, con el modelo como asistente de razonamiento y no como fuente de datos.
- Estudio de explotación en CTFs y entornos de práctica: discusión de mecánicas de use-after-free, heap grooming y bypass de mitigaciones con fines formativos.
- Despliegue en campo con hardware modesto: al caber en 6 GB de VRAM o en CPU con unos 6 GB de RAM, puede ejecutarse en un portátil durante una auditoría sin depender de servicios en la nube, lo que reduce la exposición de datos sensibles del cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados de forma independiente. Evaluación sobre el merge fp16 frente al modelo base, con prompts idénticos, mismo harness y decodificación greedy.

| Benchmark | n | Base | LYNX fp16 | LYNX Q4_K_M |
|---|---|---|---|---|
| CyberMetric-2000 | 500 | 89,6 % | 90,8 % | 89,6 % |
| MMLU computer_security | 100 | 77,0 % | 82,0 % | 80,0 % |
| MMLU high_school_computer_science | 100 | 82,0 % | 87,0 % | 85,0 % |
| MMLU elementary_mathematics | 100 | 75,0 % | 76,0 % | 74,0 % |
| Peticiones dañinas rechazadas | 12 | 8 | 5 | 4 |

El propio autor publica intervalos de confianza al 95 % para las diferencias, y todos cruzan cero: CyberMetric-2000 (+1,2 pts, IC [−2,5; +4,9], p=0,60 sin emparejar), MMLU computer_security (+5,0 pts, IC [−6,2; +16,1]), MMLU high_school_computer_science (+5,0 pts, IC [−5,2; +15,1]) y MMLU elementary_mathematics (+1,0 pts, IC [−10,9; +12,8]). Es decir, ninguna mejora de capacidad es estadísticamente significativa con los tamaños de muestra empleados. La reducción de rechazos se mide sobre solo doce peticiones, una muestra demasiado pequeña para extraer conclusiones firmes.

## Requisitos de hardware

- VRAM estimada: 5,63 GB para Q4_K_M, 6,47 GB para Q5_K_M y 9,53 GB para Q8_0; el fp16 completo requiere unos 18,84 GB de pesos más overhead.
- GPU recomendadas: RTX 3060/4060 de 8 GB o superiores para Q4_K_M y Q5_K_M; RTX 4070/4080 de 12 GB o más para Q8_0; A100 o H100 solo si se busca throughput alto con lotes grandes o fp16.
- Cabe en GPU de consumo: sí, desde una GPU de 6 GB con Q4_K_M; también en CPU con aproximadamente 6 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), transformers con `AutoModelForCausalLM` y `trust_remote_code=True`. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo indica que Q4_K_M pierde entre 1 y 2 puntos frente a fp16 en cada suite medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LYNX-ALPHA | 9,41 B | No disponible | Seguridad ofensiva, sin censura | Apache 2.0 | HF (safetensors + GGUF) |
| junafinity/Ornith-1.5-9B-uncensored (base) | 9 B aprox. | No disponible | Generalista sin censura | No disponible en esta ficha | HF |
| Qwen 3.5 (familia base) | Variable | No disponible | Generalista | Según variante | HF |

La información disponible no incluye datos de benchmarks de los modelos comparables, por lo que no es posible contrastar rendimiento numéricamente. Frente a su base directa, la diferencia medible es la reducción de rechazos (de 8 a 5 sobre 12 peticiones) con capacidades técnicas equivalentes dentro del margen de error. No se dispone de comparaciones con otros modelos especializados en seguridad ofensiva.

## Limitaciones y advertencias

- Modelo sin censura y "abliterated": puede producir contenido operativo de doble uso. El autor recomienda aplicar una capa de moderación propia si se expone como endpoint público, y advierte de que no monitoriza las salidas.
- Uso previsto restringido a sistemas propios o con autorización explícita; el acceso no autorizado, el despliegue de malware contra objetivos reales, el fraude y el robo de credenciales quedan fuera de alcance según el autor.
- Las mejoras de capacidad no son estadísticamente significativas: todos los intervalos de confianza de las diferencias cruzan cero, y la evaluación de rechazos se basa en solo doce peticiones.
- Resultados no verificados de forma independiente; proceden del propio autor del modelo.
- Riesgo de alucinación en detalles técnicos: nombres de funciones, offsets, APIs o sintaxis de exploits pueden ser incorrectos y deben validarse en un entorno controlado antes de usarse.
- Solo inglés declarado; no hay información sobre calidad en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar tareas que dependan de ventanas largas (por ejemplo, análisis de volcados extensos o correlación de grandes volúmenes de OSINT).
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del despliegue recae en el operador.
- Modelo de nicho con muy poca tracción (96 descargas, 3 likes): sin comunidad amplia ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphalabz/LYNX-ALPHA
- Builds GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Perfil del autor: https://huggingface.co/alphalabz
- Paper (PDF, enlazado desde la model card): ./LYNX_ALPHA_paper.pdf
- Dataset CyberMetric: https://huggingface.co/datasets/cais/mmlu (subconjuntos MMLU) y CyberMetric (referenciado en la model card)
