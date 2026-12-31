# ggufvault/s2-pro-i1-GGUF

## Resumen
`ggufvault/s2-pro-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `fishaudio/s2-pro`, generado por el usuario `ggufvault` mediante `llama.cpp` con el metodo iMatrix (perfiles no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M`). El proposito es hacer desplegable localmente el modelo original en entornos de inferencia de usuario final como Ollama, LM Studio, Jan, Open WebUI y el propio `llama.cpp`, con la plantilla de chat ChatML de Qwen y soporte de llamadas a herramientas.

El modelo base pertenece a la familia `fish_qwen3_omni` y esta etiquetado tanto como `text-generation` como `text-to-speech`, lo que indica que el peso original esta orientado a generacion de voz y texto conversacional. Los metadatos del Hub indican 4.032.298.496 parametros en los pesos completos, mientras que la model card declara `4.56B`; ambos datos se recogen tal cual aparecen. Esta ficha describe exclusivamente los artefactos GGUF cuantizados del repositorio.

Es relevante ahora porque permite ejecutar un modelo omni de la familia Qwen3 en hardware de consumo con cuantizaciones agresivas de 3 y 4 bits, protegiendo tensores de salida y embeddings en `Q8_0` para limitar la degradacion. La licencia es `other`, por lo que la reutilizacion comercial dependera de las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (transformer omni, segun etiqueta `fish_qwen3_omni`) |
| Parametros totales | 4.032.298.496 segun metadatos del Hub; 4.56B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en `ggufvault/s2-pro-GGUF` |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento
La arquitectura indicada es `fish_qwen3_omni`, perteneciente a la familia Qwen3 Omni de la que deriva el modelo base de Fish Audio. La plantilla de chat embebida en el GGUF es ChatML con soporte de modo de razonamiento (`reasoning_content` y etiquetas think) y con formateo XML para `tool_call` y `tool_response`, lo que confirma que el modelo base fue entrenado con plantillas de instrucciones de tipo Qwen. No hay informacion disponible en el repositorio sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO o tecnicas de alineacion en el modelo original.

El proceso de cuantizacion de este repositorio emplea el metodo iMatrix de `llama.cpp` con proteccion de tensores de salida y embeddings en `Q8_0`, usando el perfil `sota_protect` y el corpus de referencia `bartowski_v6`. El corpus de calibracion se describe como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)" y mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion reportados son `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens. No se documentan innovaciones de inferencia adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML y modo de razonamiento opcional mediante etiquetas think.
- Llamadas a funciones y herramientas: la plantilla Jinja embebida soporta `tools`, `tool_call` y `tool_response`, con JSON serializado.
- Razonamiento de tipo cadena de pensamiento en el campo `reasoning_content`, segun la plantilla de chat.
- Soporte multilingue declarado en 8 idiomas: chino, ingles, japones, coreano, espanol, portugues, arabe y ruso.
- Capacidad de sintesis de voz (text-to-speech) heredada del modelo base, segun las etiquetas `text-to-speech` del repositorio; no se detalla en la informacion disponible que variantes GGUF concretas la incluyan.
- Compatibilidad con endpoints y runtime de `llama.cpp`, Ollama y LM Studio, con la etiqueta `endpoints_compatible`.

## Casos de uso
- Asistentes conversacionales locales en escritorio: el GGUF se carga en LM Studio u Ollama con la plantilla ChatML embebida y permite mantener dialogos multi-turno sin conexion, algo util para entornos con requisitos de privacidad.
- Agentes de escritorio con llamadas a herramientas: la plantilla con `tools`, `tool_call` y `tool_response` permite construir bucles agente-herramienta dentro de aplicaciones locales que hablen el protocolo de chat de Qwen.
- Prototipado de razonamiento paso a paso: el campo `reasoning_content` y las etiquetas think del template permiten separar la traza de razonamiento de la respuesta final en pipelines de evaluacion.
- Generacion de codigo asistida en IDE local: la cuantizacion IQ4_NL con IQ3_M en hardware modesto hace viable un asistente de codigo offline integrado en editores o extensiones de escritorio.
- Sintesis de voz y aplicaciones de accesibilidad: el model card etiqueta el modelo base como `text-to-speech` en la familia `fish_qwen3_omni`, lo que abre escenarios de lectura de texto, narracion y asistencia vocal, siempre que el runtime GGUF soporte las salidas de audio.
- Servicios multilingues para 8 idiomas: atencion al cliente automatizada en espanol, portugues, arabe o ruso con un unico modelo, reduciendo la infraestructura frente a despliegues por idioma.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 4,0-4,5 B de parametros, IQ4_NL e IQ4_XS ocupan aproximadamente 2,3-2,7 GB de pesos; IQ3_M alrededor de 1,8-2,1 GB. Hay que sumar la cache KV, que depende de la longitud de contexto no publicada.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM es suficiente para las cuantizaciones IQ4; modelos como RTX 3060, RTX 4060, RTX 4070 o superiores funcionan con holgura. Para IQ3_M bastan GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en GPUs de 6 GB o mas para IQ4 y de 4 GB o mas para IQ3_M, aunque el margen depende de la cache KV.
- Opciones de despliegue: `llama.cpp` (runtime de referencia), Ollama, LM Studio, Jan y Open WebUI, segun la model card. Tambien es compatible con la libreria transformers para cargar GGUF, aunque con soporte mas limitado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/s2-pro-i1-GGUF | ~4,0-4,5 B | no disponible | sin benchmarks publicados | other | HF Hub, GGUF IQ |
| ggufvault/s2-pro-GGUF | ~4,0-4,5 B | no disponible | sin benchmarks publicados | other | HF Hub, K-quants estaticos |
| fishaudio/s2-pro (base) | ~4,0-4,5 B | no disponible | sin benchmarks publicados | other | HF Hub, pesos originales |
| Otros GGUF Qwen3 4B | ~4 B | no disponible | no disponible | Apache 2.0 (Qwen3) | HF Hub |

## Limitaciones y advertencias
- La licencia es `other`: antes de usar en produccion hay que revisar los terminos del modelo base `fishaudio/s2-pro`, que no se detallan en el repositorio cuantizado.
- El modelo esta cuantizado a 3 y 4 bits; IQ3_M puede degradar tareas de razonamiento o codigo frente a los pesos originales, aunque la proteccion en `Q8_0` de embeddings y salida mitiga parte de la perdida.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de robustez del modelo base; no hay informacion disponible al respecto.
- Riesgo de alucinacion no evaluado en los datos proporcionados.
- La longitud de contexto no se declara en el repositorio; no se puede garantizar el rendimiento en conversaciones largas.
- La capacidad de text-to-speech esta etiquetada, pero no se confirma si las variantes IQ3/IQ4 conservan la salida de audio o si requieren runtimes especificos.
- El modelo base es un modelo derivado de Fish Audio; cualquier uso comercial debe verificar las restricciones de licencia del autor original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Cuantizaciones K-quants alternativas: https://huggingface.co/ggufvault/s2-pro-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
