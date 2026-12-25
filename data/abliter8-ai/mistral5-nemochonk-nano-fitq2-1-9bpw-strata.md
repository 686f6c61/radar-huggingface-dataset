# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA es un checkpoint cuantizado de tipo FITQ2 a 1,9 bits por peso (bpw), distribuido en formato Strata, derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario abliter8-ai como build experimental de pesos ("weights preview") destinado a pruebas de hardware Linux, concretamente sobre GPUs Radeon mediante el motor Strata. El paquete principal ocupa 24,50 GiB y se acompaña de un "draft head" opcional de 0,82 GiB (s125.strata) para predicción multi-token.

La relevancia de esta ficha es acotada pero clara: muestra el estado del arte en compresión agresiva de modelos MoE de gran tamaño (95B nominales, 7B activos) para intentar ejecutarlos en hardware de consumo, incluidas GPU AMD Vulkan/ROCm. No obstante, el propio autor califica el build como experimental: la sección de conocimiento de su evaluación de 94 prompts obtuvo 30/40 frente a un objetivo de 32/40, y el resto de secciones sigue en evaluación. No se publican datos de licencia, idiomas, pipeline ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

El repo no contiene el modelo en un formato estándar (safetensors o GGUF), sino un pack propietario Strata que requiere un motor compatible con FITQ2; los pesos son solo el contenido del repositorio, sin código de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Mistral/NemoChonk MoE, segun los tags "moe" y "nemochonk") |
| Parametros totales | 95B nominales (segun el nombre del base model; la ficha de este derivado no los declara) |
| Parametros activos | 7B (segun el nombre del base model) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 1,9 bpw (formato FITQ2/Strata, no GGUF/safetensors); tensores residuales de rango 3; draft head s125.strata |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Strata (.strata); pack principal Mistral5-Nemochonk-Nano-FITQ2-1.9bpw.strata (24,50 GiB) + s125.strata (0,82 GiB) + SHA256SUMS |
| Tamano del repositorio | 27,2 GB |
| Evaluacion propia del autor | 30/40 en la seccion de conocimiento de una evaluacion de 94 prompts (objetivo 32/40); resto de secciones en evaluacion |
| Metricas de cuantizacion (trazas de respuesta retenidas) | Perplejidad 1,76736; KLD mediana 0,025721; KLD media 0,133071 frente a la referencia MXFP4/BF16 |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la model card: solo se indica que está basada en mistralai/NemoChonk-Nano-95B-A7B-Preview, con tags de "moe" y "nemochonk" y un naming que sugiere un modelo sparse de mezcla de expertos con 95B parámetros totales y 7B activos. Este checkpoint es un proceso de cuantización y redistribución de pesos, no un entrenamiento nuevo: se aplica una cuantización FITQ2 de 1,9 bpw con tensores residuales de rango 3 para reducir el error. El repo incluye además un head auxiliar (s125.strata) para predicción multi-token opcional, lo que en la práctica permite decodificación especulativa/drafting dentro del ecosistema Strata.

El autor documenta métricas de cuantización sobre un "held-out response trace" comparado con la referencia MXFP4/BF16: perplejidad 1,76736, KLD mediana 0,025721 y KLD media 0,133071. Estas cifras describen la cuantización subyacente antes de la ejecución específica del motor. El base pack deja opcional el LoRA BreadChonk (chleba/breadchonk-nano-95b-lora), con la advertencia explícita de no superponerlo sobre un modelo ya fusionado ("premerged loaf"). No se detallan datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de atención más allá de la propia cuantización FITQ2/Strata.

## Capacidades

- Generación de texto: hereda las capacidades del modelo base, aunque la model card no las documenta explícitamente.
- Razonamiento y conocimiento general: evaluado solo parcialmente (sección de conocimiento: 30/40 en una evaluación de 94 prompts; el resto de secciones sigue en evaluación).
- Predicción multi-token opcional mediante el draft head s125.strata (acompañado del pack principal).
- Compatibilidad con motores que entiendan FITQ2 y Strata; no se describe compatibilidad con vLLM, llama.cpp u Ollama.
- Modo "thinking": no disponible en la información; no se mencionan etiquetas think.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.
- LoRA opcional BreadChonk sobre el pack base (no superponer sobre versiones premerged).

## Casos de uso

- Pruebas de hardware Radeon/Linux: el propio autor ofrece un repositorio de test (strata-fitq2-radeon) para verificar el funcionamiento en GPU con soporte Strata; este build está pensado precisamente como "weights preview" para validar ese tipo de hardware.
- Evaluación de cuantización a 1,9 bpw: investigadores interesados en medir el impacto de compresión agresiva (perplejidad y KLD frente a MXFP4/BF16) pueden reproducir el pipeline FITQ2 sobre sus propias trazas de evaluación.
- Investigación sobre decodificación especulativa con draft head: el archivo s125.strata permite probar generación multi-token con el pack principal, que es un caso de uso típico de reducción de latencia en modelos MoE grandes.
- Prototipado de pipelines de inferencia en formatos no estándar: equipos que desarrollen o extienden motores de inferencia pueden usar este checkpoint para validar parsers FITQ2/Strata y la gestión de tensores residuales de rango 3.
- Experimentación con LoRA opcional: al mantenerse la opción de cargar BreadChonk sobre el pack base, es un caso adecuado para probar combine de cuantización + adaptador sin fusionar pesos.
- Validación de integridad de distribución: el paquete incluye SHA256SUMS y un flujo de descarga con hf download; es útil como referencia para pipelines de verificación de artefactos grandes (27,2 GB).
- Benchmarking interno de calidad de cuantización: la evaluación de 94 prompts con secciones (conocimiento, 30/40) sirve como caso práctico de diseño de suites propias de evaluación para builds cuantizados no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la evaluación parcial interna (30/40 en la sección de conocimiento de una evaluación de 94 prompts, con objetivo 32/40) y las métricas de cuantización (perplejidad 1,76736, KLD mediana 0,025721, KLD media 0,133071 frente a MXFP4/BF16). No hay MMLU, HumanEval, GSM8K ni comparaciones con modelos conocidos.

| Metrica | Valor | Contexto |
|---|---|---|
| Evaluacion de conocimiento | 30/40 | Seccion de la evaluacion interna de 94 prompts; objetivo 32/40; resto de secciones en evaluacion |
| Perplejidad | 1,76736 | Traza de respuesta retenida frente a MXFP4/BF16 |
| KLD mediana | 0,025721 | Traza de respuesta retenida frente a MXFP4/BF16 |
| KLD media | 0,133071 | Traza de respuesta retenida frente a MXFP4/BF16 |
| Throughput | No se reclama rendimiento alguno en RX 7900 XTX ni RX 6800 | Declarado explicitamente por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack principal ocupa 24,50 GiB y el draft head 0,82 GiB; en la práctica se requiere capacidad de memoria al menos en el orden de ~25-26 GiB de pesos (más overhead del motor y del contexto, no cuantificado en la ficha).
- GPU objetivo según la model card: pruebas planteadas para Radeon RX 7900 XTX y RX 6800 con el repositorio strata-fitq2-radeon; el autor aclara que no se reclama ningún throughput concreto en esas tarjetas.
- Cabe en GPU de consumo: con 24,50 GiB de pesos es ajustado en tarjetas de 24 GB (p. ej. RX 7900 XTX) y no cabe en 16 GB (RX 6800) sin mecanismos de offload no documentados; las advertencias sobre esta cuestión son del propio autor al calificar el build como experimental.
- Opciones de despliegue: requiere un motor "FITQ2-aware Strata"; no se mencionan vLLM, TGI, llama.cpp ni Ollama, y el formato no es GGUF.
- Latencia y throughput estimados: no disponibles; el autor prohíbe explícitamente interpretar el build como benchmark de RX 7900 XTX/RX 6800.
- Verificación de integridad: recomendada mediante sha256sum -c SHA256SUMS tras descargar con hf download.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA (este) | 95B nominales / 7B activos (según el base model) | no disponible | FITQ2, 1,9 bpw, formato Strata; 24,50 GiB + dummy head 0,82 GiB | no disponible | repo HF público, 0 descargas, 0 likes; build experimental | Evaluación interna 30/40 en conocimiento; perplejidad/KLD frente a MXFP4/BF16; sin throughput reclamado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B nominales / 7B activos | no disponible | formato original del base model (no SPECIFICADO en la ficha) | no disponible | referenciado como base_model del repo | no disponible en la informacion |
| chleba/breadchonk-nano-95b-lora (LoRA opcional) | LoRA sobre el modelo base | no disponible | LoRA opcional sobre el pack base o premerged | no disponible | repo HF enlazado en la model card | no disponible en la informacion |

Alternativas adicionales de la misma categoría (modelos MoE de gran tamaño muy cuantizados, p. ej. aproximaciones a 1,5-2 bpw en GGUF/EXL2) no se han proporcionado en la información disponible, por lo que no es posible comparar cifras concretas.

## Limitaciones y advertencias

- Build experimental ("weights preview"): el propio autor lo declara como prueba de hardware Linux, no como lanzamiento estable.
- Evaluación incompleta: solo la sección de conocimiento está evaluada (30/40 frente a objetivo 32/40); el resto de secciones sigue en evaluación, de modo que no hay garantías globales de calidad.
- No apto como referencia de throughput: no se reclama rendimiento en RX 7900 XTX ni RX 6800.
- Dependencia de motor: requiere un motor FITQ2/Strata específico; no hay evidencia de compatibilidad con vLLM, llama.cpp, TGI u Ollama, lo que limita su portabilidad.
- Formato no estándar: no es safetensors ni GGUF; los pesos van en un pack .strata con tensores residuales de rango 3, lo que puede complicar integraciones estándar.
- Licencia no disponible: sin licencia explícita, el uso comercial y la redistribución no están garantizados; debe tratarse como uso de investigación hasta aclaración.
- Idiomas no disponibles: no hay declaración de soporte multilingüe ni evaluación lingüística.
- Riesgo de alucinación: inherente a los LLM; además, la cuantización a 1,9 bpw introduce error adicional medido respecto a MXFP4/BF16 (KLD media 0,133).
- Riesgo de doble aplicación de LoRA: no debe superponerse BreadChonk sobre un checkpoint ya premerged.
- Tamaño de descarga considerable (27,2 GB) y con SHA256SUMS; conviene verificar integridad.
- Contexto máximo no declarado: no se puede asumir ventana larga para agentes o atención al cliente sin consultar al modelo base, del que no hay datos aquí.
- Cero descargas y cero likes en el momento de la ficha: sin validación comunitaria observable.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Repositorio de test de hardware (Radeon): https://github.com/abliter8-ai/strata-fitq2-radeon
- LoRA opcional BreadChonk: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo base referenciado: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card; no se ha proporcionado URL directa)
- Paper, blog o demo oficiales: no disponibles en la información recibida.
