# mrtint0729/kanana-1.5-2.1b-diary-dpo-gguf

## Resumen
kanana-1.5-2.1b-diary-dpo-gguf es una cuantizacion GGUF afinada mediante SFT y DPO sobre el modelo base kakaocorp/kanana-1.5-2.1b-instruct-2505, desarrollado por el usuario mrtint0729 para el producto Alpharium (Pocketlog). El modelo esta especializado en la generacion de entradas de diario en coreano para dispositivos on-device, es decir, ejecucion local en movil o hardware de bajos recursos. Con 2.086.984.704 parametros y un fichero de pesos de aproximadamente 1,17 GiB en cuantizacion IQ4_NL, esta disenado para ocupar poco espacio y funcionar con llama.cpp.

La relevancia de esta ficha radica en que ilustra un caso de especializacion estrecha: partir de un modelo instruct pequeno (2.1B) y aplicar un pipeline de ajuste SFT mas DPO con restricciones gramaticales para forzar un formato de salida concreto. El resultado no es un modelo de proposito general, sino un generador de diario con parametros de muestreo y de runtime fijados por el autor (temperature 0.60, top_p 0.90, top_k 40, n_ctx 2048, flash attention activada).

La licencia Apache-2.0 heredada del modelo base permite uso comercial, aunque el alcance real del modelo queda limitado al coreano y a la tarea de diario. El repositorio acumula 1438 descargas y no tiene likes, lo que sugiere un uso interno o de nicho mas que una adopcion comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de kakaocorp/kanana-1.5-2.1b-instruct-2505); detalles de atencion no disponibles |
| Parametros totales | 2.086.984.704 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (n_ctx recomendado por el autor en runtime) |
| Tipos de cuantizacion | IQ4_NL (fichero publicado pocketlog-diary-v3.0.0.gguf); otras cuantizaciones no disponibles |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 1.252.273.184 bytes (1194.3 MiB / 1.166 GiB) |
| MD5 del fichero | 040c071f1432630f9960d69d2ab44229 |
| Etiqueta de version | model-v3.0.0 |
| Muestreo recomendado | temperature 0.60, top_p 0.90, top_k 40, n_predict 512 |
| Restriccion gramatical | root ::= [^A-Za-z]* |

## Arquitectura y entrenamiento
El modelo parte de kakaocorp/kanana-1.5-2.1b-instruct-2505, un transformer decoder-only de 2.1B parametros de Kakao Corp. orientado a instrucciones en coreano. Sobre esa base, el autor aplica un pipeline de dos fases: primero SFT (supervised fine-tuning) para adaptar el modelo a la generacion de entradas de diario, y despues DPO (direct preference optimization) para alinear las respuestas con preferencias de estilo y contenido. La model card referencia el experimento EXP-042 y la version de datos v6.7 con DPO en epoca 1.0, lo que indica un ajuste acotado y controlado.

La innovacion tecnica principal no esta en la arquitectura, sino en las restricciones de decodificacion: la gramatica root ::= [^A-Za-z]* impide que el modelo emita caracteres latinos, forzando salida exclusivamente en hangul y signos no alfabeticos latinos. Esto reduce derivas de idioma en un modelo pequeno. El autor tambien fija flash attention y un contexto de 2048 tokens para el runtime, coherente con el uso en dispositivos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la arquitectura de atencion.

## Capacidades
- Generacion de texto en coreano especializada en entradas de diario con estilo personal.
- Ajuste por preferencias (DPO) para alinear tono y formato de las entradas.
- Salida restringida por gramatica GBNF para evitar caracteres latinos.
- Ejecucion on-device mediante llama.cpp con cuantizacion IQ4_NL.
- Conversacion de un solo turno orientada a la tarea de diario (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al coreano segun la model card.

## Casos de uso
- Generacion de diario personal en aplicaciones moviles: el modelo produce entradas en coreano a partir de notas o eventos del dia, con un fichero de 1,17 GiB que cabe en almacenamiento de movil y se ejecuta con llama.cpp sin conexion.
- Funcion offline en apps de bienestar: al ser on-device, permite registrar y redactar diarios sin enviar datos personales a la nube, lo que reduce riesgo de privacidad.
- Prototipado rapido de funciones de escritura asistida: el pipeline SFT+DPO sirve como referencia para adaptar modelos pequenos a un dominio concreto con presupuesto de computo bajo.
- Integracion en Pocketlog/Alpharium: el autor publica el modelo como componente del producto, con parametros de muestreo y gramatica ya calibrados para produccion.
- Experimentacion con decodificacion restringida: la gramatica root ::= [^A-Za-z]* es un ejemplo practico de como forzar idioma y formato en modelos de 2B.
- Despliegue en hardware embebido o Raspberry Pi: el tamano y la cuantizacion IQ4_NL permiten inferencia en CPU con contexto de 2048 tokens.
- Evaluacion de DPO en dominios estrechos: util para investigadores que quieran comparar SFT frente a SFT+DPO en tareas generativas acotadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 1,2-1,5 GiB para el fichero IQ4_NL, mas overhead de contexto (2048 tokens) y de runtime; en la practica, entre 2 y 3 GiB de memoria.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060); tambien A100/H100 para despliegues por lotes, aunque el modelo esta pensado para edge.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas, y en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda flash attention y n_ctx 2048 para el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kanana-1.5-2.1b-diary-dpo-gguf | 2,09B | 2048 (runtime) | ko | Apache-2.0 | GGUF IQ4_NL | Especializado en diario, on-device |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | 2,1B | no disponible | ko (principal) | Apache-2.0 | safetensors | Modelo base instruct, proposito general |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | multilingue | Apache-2.0 | safetensors, GGUF | Alternativa generalista multilingue |
| Gemma-2-2B-it | 2,6B | 8192 | multilingue | Gemma license | safetensors, GGUF | Alternativa generalista con licencia no Apache |

La comparativa con Qwen2.5-1.5B-Instruct y Gemma-2-2B-it es orientativa por tamano; no hay datos de rendimiento de este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Modelo de nicho: solo genera entradas de diario en coreano; no es adecuado para tareas generales de codigo, matematicas o razonamiento.
- Contexto corto: 2048 tokens limita conversaciones largas y documentos extensos.
- Riesgo de alucinacion: como todo modelo de 2B, puede inventar detalles; en un diario personal esto puede generar contenido ficticio si el prompt es ambiguo.
- Sesgos: no se documentan evaluaciones de sesgo; el ajuste DPO puede amplificar el estilo del dataset de preferencias del autor.
- Restriccion de idioma por gramatica: la regla root ::= [^A-Za-z]* impide salida en alfabeto latino, lo que rompe cualquier uso que requiera terminos en ingles o numeros con letras.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas.
- Sin soporte documentado de tool calling ni agentes; no apto para pipelines que requieran function calling.
- Repositorio con 0 likes y autoria individual: menor garantia de mantenimiento y soporte que un modelo de laboratorio establecido.
- No hay benchmarks publicados, por lo que la calidad real frente al modelo base no esta cuantificada.

## Enlaces
- Hugging Face: https://huggingface.co/mrtint0729/kanana-1.5-2.1b-diary-dpo-gguf
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Fichero GGUF v3.0.0: https://huggingface.co/mrtint0729/kanana-1.5-2.1b-diary-dpo-gguf/resolve/model-v3.0.0/pocketlog-diary-v3.0.0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
