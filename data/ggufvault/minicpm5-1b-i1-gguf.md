# ggufvault/MiniCPM5-1B-i1-GGUF

## Resumen

MiniCPM5-1B-i1-GGUF es la version cuantizada en formato GGUF del modelo base openbmb/MiniCPM5-1B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 1.080.632.832 parametros (aproximadamente 1,08B) con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 131.072 tokens, orientado a generacion de texto conversacional, tool calling y despliegue en dispositivos locales.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) calibradas con la metodologia iMatrix y una corpus de calibracion hibrido (chat, tool calling, codigo y cadena de pensamiento), lo que permite ejecutar un modelo de 1B con contexto largo en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El modelo esta distribuido bajo licencia Apache 2.0, soporta ingles y chino, emplea plantilla de chat ChatML compatible con modo de razonamiento y sigue el esquema de tool calling con etiquetas XML. El repositorio ocupa 2,4 GB y acumula 2.320 descargas desde su creacion el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.080.632.832 (aprox. 1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer decoder-only de tipo LlamaForCausalLM, con 1,08B de parametros densos (no Mixture of Experts). La plantilla de chat es ChatML, tomada del modelo base openbmb/MiniCPM5-1B, con 9.061 caracteres y lista para `--jinja`, e incluye tokens de parada `<|im_end|>` y `<|im_start|>`.

Los datos de entrenamiento del modelo base, segun los metadatos del repositorio, incluyen openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math y openbmb/UltraData-SFT-2605. La model card del modelo base menciona un pipeline de RL en dos etapas (imagen `rl_two_stage_overview.png`), aunque no se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los metodos concretos de alineacion. Las cuantizaciones de esta edicion se calibraron con el corpus `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y CoT compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`) y aplican proteccion de tensores (`sota_protect`) con salida y embeddings en Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 131.072 tokens.
- Tool calling / function calling con formato XML (`<function name="...">` con parametros y soporte de CDATA para valores multilinea).
- Soporte de modo de razonamiento mediante plantilla ChatML "thinking-ready" (etiquetas think en la plantilla; no se documenta el comportamiento interno).
- Razonamiento matematico y de cadena de pensamiento, reforzado por la inclusion de gsm8k en la calibracion.
- Generacion de codigo y manejo de instrucciones de programacion (corpus python_code_instructions_18k_alpaca).
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en dispositivo (on-device) y edge AI gracias al tamano reducido y a las cuantizaciones IQ.
- Compatibilidad con motores llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el modelo gestiona dialogos multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos o documentos extensos cargados en memoria sin salir del equipo.
- Agente de automatizacion con tool calling: la plantilla ChatML con bloque `<tools>` y llamadas `<function>` permite integrar el modelo en pipelines que invocan APIs o funciones de sistema, con capacidad de encadenar varias llamadas.
- Generacion de codigo asistida en IDE: el modelo puede completar y explicar fragmentos de codigo en Python y otros lenguajes, ejecutandose en local mediante Ollama o llama.cpp sin depender de la nube.
- Resolucion de problemas matematicos paso a paso: la combinacion de modo de razonamiento y entrenamiento sobre UltraData-Math y gsm8k lo hace adecuado para tutoria o verificacion de ejercicios.
- Procesamiento de documentos largos en el borde: con 128K de contexto puede resumir, extraer entidades o responder preguntas sobre contratos, informes o registros de sesiones extensos en entornos con recursos limitados.
- Chatbot de atencion al cliente en chino o ingles: su bajo coste de inferencia y su plantilla ChatML estandar facilitan desplegarlo en servidores modestos o en dispositivos empotrados.
- Prototipado de agentes multi-paso en investigacion: el modelo sirve como baseline ligero para experimentar con razonamiento encadenado y uso de herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye imagenes del leaderboard publico de MiniCPM5-1B (radar de capacidades por dominio y leaderboard publico) y del pipeline de RL en dos etapas, pero no se proporcionan valores numericos de benchmarks en la informacion disponible. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,7 GB en IQ3_M, 0,7-0,8 GB en IQ4_XS y 0,8-0,9 GB en IQ4_NL, sin contar la cache KV, que crece con el contexto (hasta 131.072 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para contexto corto; para contexto muy largo se recomienda una GPU con 8-16 GB (RTX 3060, RTX 4070, RTX 4090) o inferencia en CPU con suficiente RAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los archivos GGUF son compatibles con la libreria transformers mediante el runtime GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-i1-GGUF (este) | 1,08B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion de tensores |
| MiniCPM5-1B-GGUF (ggufvault) | 1,08B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K estaticas estandar del mismo modelo base |
| openbmb/MiniCPM5-1B | 1,08B | 131.072 | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar; referencia de benchmarks |
| Otros modelos de 1B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucionacion: propio de modelos de 1B; conviene validar salidas en tareas factuales o de codigo en produccion.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el contexto de 131.072 tokens es teorico y su uso efectivo depende de la memoria disponible y de la degradacion habitual en ventanas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats de produccion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision frente al modelo base; la calibracion se realizo con un corpus generico (bartowski_v6) que puede no representar dominios muy especializados. La plantilla de chat debe usarse con `--jinja` para que el tool calling funcione correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-1B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Cuantizaciones K estaticas: https://huggingface.co/ggufvault/MiniCPM5-1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Leaderboard publico (imagen): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_en.png
- Radar de capacidades (imagen): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/public_leaderboard_radar_en.png
- Pipeline de RL en dos etapas (imagen): https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/rl_two_stage_overview.png
