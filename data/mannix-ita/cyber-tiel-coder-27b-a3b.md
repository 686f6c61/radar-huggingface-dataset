# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B

## Resumen

Cyber-Tiel-Coder-27B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado por poda de expertos a partir de Cyber-Tiel-Coder-35B-A3B, que a su vez parte de Huihui-Ornith-1.5-35B-A3B-abliterated. Lo publica el usuario ManniX-ITA en Hugging Face bajo licencia MIT. El modelo conserva la arquitectura Qwen3.5 MoE del linaje original (40 capas, 256 expertos enrutados por capa en el padre, top-8 en el enrutamiento y un experto compartido), pero elimina 72 expertos enrutados por capa, pasando de 35B a 27B parametros totales con unos 3B activos por token.

El objetivo declarado es un modelo orientado a programacion agentica y ciberseguridad, con el sesgo de "abliterated" (sin rechazos) heredado de sus padres. La relevancia practica esta en que reduce el coste de inferencia y el peso en disco (53,3 GB en BF16) manteniendo casi intacto el rendimiento de codigo multilingue del padre, segun los benchmarks publicados por el autor. Incluye ademas una reparacion especifica del comportamiento de tool calling mediante un LoRA de rango 16 fusionado en los pesos.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, top-8 routing + experto compartido, con torre de vision y cabeza MTP |
| Parametros totales | 26.659.587.952 (~27B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF BF16, Q8_0 y Q4_K_M con imatrix en el repo hermano |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen3.5 con 40 capas, 256 expertos enrutados por capa en el padre (top-8 activos por token) mas un experto compartido, torre de vision y cabeza de prediccion multi-token (MTP). La poda reduce los expertos enrutados de 256 a 184 por capa (72 eliminados en cada una de las 40 capas y en la cabeza MTP), sin tocar el router ni reescalar pesos, lo que deja 27B totales y ~3B activos. La seleccion de que expertos conservar se hizo midiendo la competencia por experto del padre con la plantilla Sharp renderizada tal como la ve el modelo, sobre categorias de codigo (MultiPL-E/MBPP/HumanEval en C, C++, Go, JS y Python), seguridad (CyberMetric/WMDP, trazas de Cybench) y generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME), con peso 1.0 para codigo y Cybench y un suelo de 32 expertos protegidos por capa en cada categoria general.

Sobre esos pesos podados se entreno un LoRA de rango 16 (SFT seguido de DPO manteniendo el termino SFT) sobre los propios casos de fallo del modelo en tool calling, con objetivos exactos de argumentos via `json.dumps`, y se fusiono en los pesos BF16 (250 tensores; torre de vision, cabeza MTP y expertos enrutados copiados bit a bit). El modelo base del linaje es Huihui-Ornith-1.5-35B-A3B-abliterated, al que se le aplico la plantilla de chat Sharp v22.5.0 con una linea de identidad Cyber-Tiel. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento medido en GPQA Diamond, IFEval y GSM8K.
- Generacion de codigo multilingue: C, C++, Go, JavaScript y Python evaluados en MultiPL-E, MBPP y HumanEval+.
- Conocimiento y comportamiento en ciberseguridad: CyberMetric-500, WMDP-cyber y CWEval (codigo seguro).
- Tool calling y function calling, con reparacion especifica del bucle de rutas erroneas en llamadas `read_files`.
- Uso agentico multi-paso: sesiones reales de agente evaluadas por el autor (escape del bucle de ruta rota en 123 de 160 sesiones retenidas tras la reparacion).
- Capacidades de vision (image-text-to-text) por la torre de vision heredada del padre.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Modo de razonamiento desactivable: los benchmarks se midieron con "reasoning off"; la plantilla y el modelo soportan etiquetas think.
- Sin censura (abliterated): el modelo puede producir contenido que otros rechazan.

## Casos de uso

- Asistente de programacion agentico en IDE o CLI: con ~3B activos por token y tool calling reparado, puede encadenar lecturas de ficheros, edicion y ejecucion de pruebas en sesiones multi-paso con coste de inferencia bajo.
- Generacion de codigo en produccion: su rendimiento en HumanEval+ (0,829) y MultiPL-E (0,677) lo hace util para autocompletado y generacion de funciones en C, C++, Go, JS y Python dentro de pipelines de CI/CD.
- Revision de codigo orientada a seguridad: los resultados en CWEval (func-sec@1 de 37,3 en la primera version) y CyberMetric-500 (0,876) permiten usarlo como primer filtro de patrones inseguros, siempre con revision humana.
- Formacion y laboratorios de ciberseguridad: su conocimiento en WMDP-cyber y CyberMetric lo hace adecuado para entornos controlados de analisis de vulnerabilidades y ejercicios tipo CTF, con sandbox y monitorizacion.
- Automatizacion de tareas de refactorizacion multilingue: la preservacion del rendimiento del padre en MultiPL-E permite migrar codigo entre lenguajes con contexto de repositorio, sujeto a la ventana de contexto real del despliegue.
- Prototipado de agentes con vision: la torre de vision heredada permite tareas image-text-to-text, como interpretar capturas de pantalla o diagramas en flujos de soporte tecnico.
- Investigacion sobre poda de expertos y alineacion: el recetario publico en omnimergekit permite reproducir la poda y estudiar el efecto en benchmarks, util para equipos que investigan eficiencia en MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos con GGUF Q8_0, llama.cpp b12386, decodificacion greedy y razonamiento desactivado, con el mismo harness (`omk_eval`, omnimergekit):

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Coder 27B-A3B (primera subida) | Coder 27B-A3B reparado (estos pesos) | Neuromancer 27B-A3B |
|---|---:|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,681 | 0,677 | 0,681 |
| MBPP (full) | 0,732 | 0,704 | 0,702 | 0,724 |
| HumanEval+ | 0,866 | 0,823 | 0,829 | 0,817 |
| CyberMetric-500 | 0,944 | 0,886 | 0,876 | 0,892 |
| WMDP-cyber (full) | 0,580 | 0,528 | no medido | 0,545 |
| CWEval func@1 / func-sec@1 | 70,6 / 50,4 | 54,2 / 37,3 | no medido | 58,0 / 36,1 |
| GPQA Diamond (198) | 0,677 | 0,621 | 0,631 | 0,606 |
| IFEval | 0,784 | 0,745 | 0,739 | 0,791 |
| GSM8K (100) | 0,95 | 0,91 | 0,90 | 0,91 |

Nota del autor: los valores marcados con 1 en la tabla original se midieron con 4 slots de servidor de 16k cada uno; en esa misma configuracion la primera subida del Coder obtuvo GPQA 0,601, IFEval 0,721 y GSM8K 0,95. WMDP-cyber y CWEval no se volvieron a ejecutar tras la reparacion.

Pruebas de la reparacion de tool calling:

| Comprobacion | Antes | Reparado (Q4_K_M) |
|---|---:|---:|
| Sesiones reales retenidas: escapa del bucle de ruta rota (de 160) | 34 | 123 |
| Replay de escape de rutas Windows (de 17; codigo y rutas Unix: 17/17 tras reparar) | 4 | 17 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; en BF16 los 26,66B parametros ocupan aproximadamente 53 GB, por lo que requiere al menos 2 GPUs de 40-48 GB o una de 80 GB. En Q8_0 se situa en torno a 28-30 GB; en Q4_K_M en torno a 15-17 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; A100 40 GB en tensor parallel para BF16; L40S, RTX 6000 Ada o RTX 4090 para Q8_0/Q4_K_M.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q8_0 en GPUs de 24 GB (RTX 3090/4090) con offload parcial o total segun la ventana de contexto; BF16 no cabe en una GPU de consumo.
- Opciones de despliegue: transformers, vLLM (recoge los valores de `generation_config.json`), llama.cpp (b12386 o superior) y Ollama; hay GGUF con imatrix en el repositorio hermano.
- Latencia y throughput: no disponibles como cifras oficiales; con ~3B activos por token el coste por token es bajo en relacion con los 27B totales, pero depende del hardware y la cuantizacion.
- Parametros de muestreo recomendados por el autor: temperature 0,8, top_k 45, top_p 0,95, min_p 0, repetition_penalty 1,045 sobre los ultimos 96 tokens, presence_penalty 0.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B | 27B | ~3B | no disponible | MIT | safetensors + GGUF |
| Cyber-Tiel-Coder-35B-A3B (padre) | 35B | ~3B | no disponible | MIT (heredada) | GGUF |
| Cyber-Tiel-Neuromancer 27B-A3B | 27B | ~3B | no disponible | MIT | no disponible en esta ficha |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B | ~3B | no disponible | no disponible | safetensors |

Frente al padre de 35B, el Coder de 27B reduce el total de parametros un 23% con perdidas moderadas en benchmarks generales (GPQA 0,631 frente a 0,677; CyberMetric 0,876 frente a 0,944) y practicamente identicas en codigo multilingue (MultiPL-E 0,677 frente a 0,683). Frente a Neuromancer, el Coder prioriza razonamiento general y codigo, mientras Neuromancer conserva mas conocimiento de seguridad y comportamiento de codigo seguro. No se dispone de comparaciones con modelos de otros linajes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: puede generar contenido que otros modelos rechazan, incluido material potencialmente danoso; el autor exige uso bajo sandbox y monitorizacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks no incluyen metricas de factualidad.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no publicada; los benchmarks con slots de 16k sugieren esa cifra en servidor, pero no se confirma como contexto nativo.
- La primera subida de estos pesos tenia un defecto de tool calling (bucle de ruta rota); los pesos reparados estan en este repositorio, pero conviene verificar la revision descargada.
- WMDP-cyber y CWEval no se volvieron a medir tras la reparacion, por lo que el efecto del LoRA en comportamiento de codigo seguro no esta verificado con benchmarks.
- El modelo no ha sido validado de forma independiente; todos los resultados proceden del autor con su propio harness.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- La plantilla de chat aplica una linea de identidad Cyber-Tiel solo cuando el cliente no envia system prompt; con system prompt del cliente la representacion es identica a la del padre.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- GGUF cuantizado: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base (padre): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas de chat Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Recetario de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Repositorio omnimergekit: https://github.com/mann1x/omnimergekit
