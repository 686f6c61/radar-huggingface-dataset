# BT2077/HamLLM-v6.1-Qwen4-35B-A3B-LoRA

## Resumen

HamLLM v6.1 Open es un adaptador LoRA en castellano-ingles y chino-ingles (zh/en) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario BT2077 y esta especializado en radioaficion (Ham Radio), reglamentacion de espectro, fisica de RF y antenas, diagnostico de estaciones y limites de seguridad operativa. El adaptador tiene 14,25 millones de parametros entrenables (aproximadamente el 0,041 % del total) y se distribuye como pesos PEFT en safetensors, con licencia Apache 2.0.

Su relevancia actual radica en que demuestra un flujo de especializacion de dominio sobre un MoE grande sin tocar los 256 expertos enrutados, evitando el sobreajuste en dominios pequenos y preservando el razonamiento general del modelo base. El entrenamiento se hizo en dos fases (QLoRA SFT y DPO de "lineas rojas" regulatorias) con un dataset 100 % abierto y comercialmente seguro, y se publican benchmarks de fuga cero sobre examenes oficiales de EE. UU. (NCVEC) y China (CRAC 2025).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4MoeForConditionalGeneration (MoE con atencion hibrida: 10 capas de atencion completa y 30 capas GatedDeltaNet de atencion lineal) |
| Parametros totales | 35B en el modelo base; 14,25M entrenables en el adaptador (0,041 % del total) |
| Parametros activos | Aproximadamente 3B por token en el modelo base |
| Longitud de contexto | No disponible (el ejemplo de la model card usa max_seq_length=2048) |
| Tipos de cuantizacion | 4-bit QLoRA en el ejemplo de carga; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (repo de 0,1 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las 7 proyecciones de atencion compartida del modelo base: q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, repartidas entre las 10 capas de atencion completa y las 30 capas GatedDeltaNet. Los 256 expertos enrutados del MoE quedan congelados (routed_expert_lora_params = 0), lo que limita el sobreajuste al dominio y conserva el rendimiento general del modelo base. El modelo base incluye una tabla de embeddings n-grama Per-Layer Embedding (PLE) de aproximadamente 20,5B de parametros descargada a RAM del host.

El entrenamiento tiene dos fases. La fase 1 (v6 Open SFT) usa 8.802 ejemplos bilingues verificados sin fuga, 3,59M de tokens y enmascarado de perdida solo en la respuesta, cubriendo fisica de RF y antenas, adaptacion de linea de alimentacion y balun, WSJT-X/FT8, diagnostico con NanoVNA (carta de Smith y TDR), clima espacial NOAA y normativa FCC Part 97 y MIIT/CRAC de China. La fase 2 (v6.1 Redline DPO) usa 109 pares de preferencia bilingues (69 en chino, 40 en ingles) anclados con KL a la politica SFT congelada v6 (beta=0.1, rpo_alpha=0.1), orientados a eliminar alucinaciones de alto riesgo como el uso indebido de cargas ficticias, el limite de banda de 40 m (7.200 MHz en China frente a 7.300 MHz en EE. UU.), privilegios HF de las clases A/B/C chinas, trampas de realimentacion RF en radiales de cuarto de onda y mitos sobre slots cruzados en DMR. La linea de datos es 100 % abierta: sintesis verificadas de DeepSeek (MIT), manuales de dominio publico de la Marina y el Ejercito de EE. UU. y de NOAA, Wikipedia y Amateur Radio Stack Exchange (CC BY-SA 4.0), y motores deterministas de fisica RF en Python.

## Capacidades

- Generacion de texto conversacional bilingue (chino e ingles) especializada en radioaficion y ingenieria de RF.
- Explicacion de reglamentacion de espectro: FCC Part 97 (EE. UU.) y MIIT/CRAC (China), con limites de banda y privilegios por clase de licencia.
- Fisica de RF y antenas: diseno de antenas, adaptacion de impedancias, baluns, lineas de alimentacion y radiales.
- Diagnostico de estacion: uso de NanoVNA (carta de Smith, TDR), analisis de ROE y resolucion de problemas de transmision.
- Operacion digital: WSJT-X, FT8 y modos relacionados.
- Interpretacion de clima espacial y condiciones de propagacion (fuentes NOAA).
- Razonamiento tecnico multi-paso para procedimientos de comprobacion y seguridad.
- Soporte de modo thinking del modelo base (la model card muestra enable_thinking=False en el ejemplo).
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistente de reglamentacion para radioaficionados: responde consultas sobre limites de banda, potencia y privilegios por clase de licencia en China y EE. UU., un ambito donde el modelo base comete errores frecuentes (por ejemplo, 7.200 MHz frente a 7.300 MHz en 40 m) y que el DPO de lineas rojas corrige.
- Diagnostico guiado de estaciones: ante sintomas como ROE alta en 20 m, el modelo propone una secuencia de comprobacion con carga ficticia de 50 ohmios y multimetro, apoyandose en los 8.802 ejemplos de SFT de troubleshooting.
- Soporte a tecnicos de RF en campo: interpretacion de mediciones de NanoVNA (carta de Smith, TDR) y de problemas de adaptacion de linea de alimentacion y balun.
- Asistencia en operacion digital: configuracion y resolucion de problemas de WSJT-X y FT8, con explicaciones de sincronizacion, slots y frecuencias.
- Formacion y estudio para examenes de licencia: el modelo mantiene un rendimiento alto en los examenes NCVEC Technician, General y Extra y en el CRAC 2025 chino, util como tutor explicativo (no como banco de preguntas).
- Planificacion de propagacion: interpretacion de datos de clima espacial de NOAA para decidir bandas y horarios de operacion.
- Integracion en un chatbot de club o foro: al ser un adaptador LoRA de 0,1 GB sobre un MoE de 35B, se puede servir con el modelo base compartido y cambiar de adaptador segun la consulta, reduciendo el coste de alojar un modelo especializado aparte.
- Evaluacion de seguridad operativa: el DPO de lineas rojas reduce respuestas peligrosas como el uso indebido de cargas ficticias o configuraciones de radiales con realimentacion RF.

## Benchmarks y rendimiento

Evaluado sobre dos benchmarks de fuga cero: un banco de 24 escenarios practicos bilingues con 25 comprobaciones automaticas de lineas rojas tecnicas y de seguridad, y un holdout de 281 items de examen (NCVEC Technician 41, General 42, Extra 60 y CRAC 2025 138), sin enunciados oficiales de opcion multiple en el entrenamiento.

| Modelo | Perfil de datos / licencia | 25 lineas rojas practicas | Technician (41) | General (42) | Extra (60) | CRAC (138) | Holdout 281 |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base) | Apache 2.0 | 16/25 (64,0 %) | 95,1 % | 95,2 % | 93,3 % | 79,7 % | 87,2 % (245/281) |
| HamLLM v6 SFT (Open) | 100 % abierto / comercial | 19/25 (76,0 %) | 95,1 % | 88,1 % | 96,7 % | 73,2 % | 83,6 % (235/281) |
| HamLLM v6.1 DPO (Open) | 100 % abierto / comercial | 21/25 (84,0 %) (24/25 verificado por humanos) | 95,1 % | 88,1 % | 93,3 % | 73,9 % | 83,3 % (234/281) |

Nota del autor: en v6.1 DPO, 3 de los 4 fallos de regex en zh_cn_abc_license son falsos negativos de formato de unidades ("25瓦"/"100瓦" frente a "25W"/"100W"); el modelo aplico correctamente Clase A = 25 W solo en VHF/UHF y Clase B = 100 W en todas las bandas de aficionado. Observacion: el adaptador mejora las lineas rojas practicas (64 % a 84 %) pero pierde entre 3,6 y 3,9 puntos en el holdout de examenes respecto al base, especialmente en General y CRAC.

## Requisitos de hardware

- VRAM estimada: el ejemplo de la model card carga el base en 4-bit (load_in_4bit=True) con Unsloth; el adaptador en si ocupa 0,1 GB. No se publica una cifra exacta de VRAM; con 35B en 4-bit se situa en el orden de 20-25 GB, mas el overhead de activaciones.
- RAM del sistema: la model card advierte de que el modelo base incluye una tabla PLE de aproximadamente 20,5B de parametros descargada a RAM del host; hay que prever RAM adicional junto a la VRAM.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encajan A100 40/80 GB, H100 y GPUs de consumo de 24 GB o mas con cuantizacion 4-bit (por ejemplo, RTX 4090).
- Opciones de despliegue: Unsloth (recomendado por el autor, 4-bit QLoRA en una sola GPU) y Transformers + PEFT + bitsandbytes. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HamLLM v6.1 DPO (este) | 35B totales / ~3B activos + 14,25M LoRA | No disponible | 84 % lineas rojas; 83,3 % holdout 281 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 64 % lineas rojas; 87,2 % holdout 281 | Apache 2.0 | Hugging Face |
| HamLLM v6 SFT (Open) | 35B totales / ~3B activos + LoRA | No disponible | 76 % lineas rojas; 83,6 % holdout 281 | Apache 2.0 | Hugging Face (PEFT) |

No se dispone de datos de otros modelos especializados en radioaficion para una comparativa mas amplia.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no hay soporte documentado de castellano.
- El adaptador reduce el rendimiento en el holdout de examenes respecto al modelo base (83,3 % frente a 87,2 %), sobre todo en General (88,1 % frente a 95,2 %) y CRAC (73,9 % frente a 79,7 %); conviene validar antes de usarlo como tutor de examenes.
- Riesgo de alucinacion en normativa y datos tecnicos: el DPO de lineas rojas mitiga casos conocidos, pero el dominio regulatorio cambia y las respuestas deben verificarse contra fuentes oficiales (FCC, MIIT/CRAC).
- Los benchmarks de lineas rojas se puntuan con regex automaticas; el propio autor reconoce falsos negativos de formato de unidades, por lo que las cifras no son una medida perfecta.
- El adaptador congela los expertos enrutados: la especializacion se limita a las proyecciones de atencion compartida, lo que puede dejar sin cubrir matices que requieran conocimiento en los expertos.
- Requiere cargar el modelo base de 35B (con tabla PLE de ~20,5B en RAM) ademas del adaptador; no es desplegable en GPUs de consumo pequenas sin cuantizacion agresiva.
- Licencia Apache 2.0 en el adaptador y en el base, pero el dataset derivado de Wikipedia y Amateur Radio Stack Exchange es CC BY-SA 4.0; revisar obligaciones de atribucion si se redistribuye.
- No se documentan capacidades de tool calling, vision ni audio; no asumir estas funciones en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/BT2077/HamLLM-v6.1-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/BT2077/HamLLM-v6.1-Open-Dataset
