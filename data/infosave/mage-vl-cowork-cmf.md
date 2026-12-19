# infosave/Mage-VL-Cowork-cmf

## Resumen

Mage-VL-Cowork-cmf es la version cuantizada en formato CMF del modelo Microsoft Mage-VL-Cowork, un modelo de vision-lenguaje de 4 mil millones de parametros orientado a agentes que operan un ordenador a traves de la pantalla y la terminal. El modelo base combina el codificador visual OneVision, que procesa capturas de pantalla a resolucion nativa, con un modelo de lenguaje Qwen3-4B que razona mediante etiquetas think y llama a las herramientas `computer_use` y `bash`. Segun la model card, alcanza un 66,0 % en OSWorld-Verified.

La contribucion de esta ficha es el empaquetado en archivos CMF unicos que se ejecutan con `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de machine learning. Soporta GPUs NVIDIA, AMD e Intel mediante Vulkan/DX12, Apple silicon mediante Metal y ejecucion en CPU. Se ofrecen dos cuantizaciones: `q8_2f` (8 bits en el modelo de lenguaje, 16 bits en el codificador visual, 5,10 GB) y `q4tp` (4 bits en el modelo de lenguaje, 16 bits en el codificador visual, 2,98 GB).

Es relevante porque permite desplegar un agente de computer-use en hardware de consumo (unos 4-6 GB de VRAM en GPU o Apple silicon con 16-24 GB de memoria unificada) sin dependencias de Python, lo que simplifica la integracion en entornos de produccion y en maquinas de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador OneVision + LLM Qwen3-4B (transformer) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (8 bits LLM, 16 bits vision), q4tp (4 bits LLM, 16 bits vision) |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (archivos unicos para cortiq) |

## Arquitectura y entrenamiento

El modelo base Microsoft Mage-VL-Cowork es un modelo de vision-lenguaje para agentes de computer-use. El codificador visual es OneVision, que procesa capturas de pantalla a resolucion nativa; una captura de 2206x1048 se convierte en 9108 parches y 2277 tokens de lenguaje. El modelo de lenguaje es Qwen3-4B, que razona con etiquetas think antes de actuar y emite llamadas a herramientas `computer_use` y `bash`. Las coordenadas se expresan en una rejilla de 0 a 999.

En esta version cuantizada, el codificador visual y el merger se mantienen en 16 bits y se ejecutan en float32 en ambos archivos. Segun la model card, el preprocesado y las filas entregadas al modelo de lenguaje coinciden con Transformers float32 (coseno 1,000000 en CPU por fila, por encima de 0,999 con las unidades matriciales de GPU). La cuantizacion `q8_2f` preserva la generacion greedy respecto a Transformers 4.57.3 float32 (48 tokens greedy de una descripcion de imagen); `q4tp` produce el mismo contenido con otras palabras. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (image-text-to-text).
- Comprension de capturas de pantalla a resolucion nativa mediante el codificador OneVision.
- Modo de razonamiento previo a la accion mediante etiquetas think (el pensamiento consume tokens de `--max-tokens`).
- Llamada a herramientas: `computer_use` y `bash`, con llamadas devueltas en JSON dentro de etiquetas tool_call.
- Operacion de agentes de computer-use: clics, escritura, gestion de ventanas y comandos de terminal.
- Soporte de multiples imagenes en una misma peticion (por ejemplo, comparar cambios entre capturas).
- Capacidad de limitar la resolucion de entrada con `--image-max-pixels` para reducir tokens y acelerar el codificador.
- Multilingue en ingles, ruso y chino.
- Servidor compatible con OpenAI (`/v1/chat/completions`) con imagenes por URL HTTP(S), data URL o ruta local.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe una captura de pantalla y ejecuta acciones mediante `computer_use` para tareas como abrir carpetas, cerrar dialogos o rellenar formularios, con coordenadas en rejilla 0-999.
- Agentes de terminal: mediante la herramienta `bash`, puede ejecutar comandos para tareas de administracion o scripting guiadas por el estado de la pantalla.
- Pruebas de interfaz automatizadas: integrado en un pipeline que captura la pantalla tras cada accion y verifica el resultado visual, util para regresiones de UI.
- Asistencia remota y soporte tecnico: el agente puede guiar o ejecutar pasos sobre la pantalla del usuario, con soporte multilingue en en, ru y zh.
- Automatizacion de hojas de calculo y ofimatica: la model card muestra el ejemplo de fusionar celdas A1:D1 en budget.xlsx y guardar el archivo.
- Monitorizacion de cambios en pantalla: con multiples imagenes en una peticion (`--image a.png --image b.png`) puede responder que ha cambiado entre dos capturas.
- Despliegue en equipos sin Python: gracias a cortiq (Rust) y a los archivos CMF unicos, puede ejecutarse en escritorios Windows, macOS o Linux con GPU Vulkan/DX12/Metal o solo CPU.

## Benchmarks y rendimiento

Rendimiento del modelo base:

| Benchmark | Resultado |
|---|---|
| OSWorld-Verified | 66,0 % |

Perplejidad en wikitext-2 (primeros 2048 tokens):

| Version | Perplejidad |
|---|---|
| Transformers float32 (original) | 121,8 |
| `q8_2f` | 125,6 |
| `q4tp` | 128,7 |

Rendimiento de inferencia con cortiq 0.8.51 en NVIDIA A40 (48 GB, Vulkan), `cortiq bench`:

| Archivo | Decodificacion (tok/s) | Prompt de 2k tokens (tok/s) | Decodificacion con 2k de contexto (tok/s) |
|---|---:|---:|---:|
| `q8_2f` | 66,8 | 855 | 53,2 |
| `q4tp` | 90,2 | 863 | 64,9 |

Rendimiento en Apple M4 (Metal):

| Archivo | Decodificacion (tok/s) | Lectura de prompt de 2k (tok/s) |
|---|---:|---:|
| `q8_2f` | 17,4 | 147 |
| `q4tp` | 36 | 295 |

Codificador visual: 4,8 s para una captura de 2206x1048 en A40; 0,69 s para 512x512 y 10,8 s para 2206x1048 en Apple M4. Un servidor `cortiq serve` responde a una imagen de 512x512 en 1,7 s hasta el primer token.

## Requisitos de hardware

- VRAM estimada: `q8_2f` unos 6 GB de memoria de GPU; `q4tp` unos 4 GB.
- GPU recomendadas: NVIDIA A40 (48 GB) validada en los benchmarks; cualquier GPU NVIDIA, AMD o Intel con Vulkan o DX12.
- Apple silicon: Metal por defecto; en un Mac con 16-24 GB de memoria unificada el archivo de 4 bits (`q4tp`) es la opcion practica.
- CPU: ejecucion posible con `CMF_GPU=0`.
- Despliegue: motor `cortiq` (CLI y servidor compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- En Linux headless con Vulkan se requieren los paquetes `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y `XDG_RUNTIME_DIR=/tmp`.
- Latencia y throughput: ver la seccion de benchmarks (66,8-90,2 tok/s de decodificacion en A40; 17,4-36 tok/s en Apple M4).

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia interna, el propio modelo base en Transformers float32 sirve de linea base: `q8_2f` mantiene la generacion greedy identica y una perplejidad de 125,6 frente a 121,8 del original, mientras que `q4tp` reduce el tamano a 2,98 GB con una perplejidad de 128,7.

| Version | Tamano | Perplejidad wikitext-2 | Greedy = original |
|---|---:|---:|---|
| Transformers float32 | no disponible | 121,8 | referencia |
| `q8_2f` | 5,10 GB | 125,6 | si |
| `q4tp` | 2,98 GB | 128,7 | no (mismo contenido, otras palabras) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; al ser un modelo orientado a agentes, conviene validar las acciones ejecutadas sobre el sistema.
- Idiomas: solo se declaran en, ru y zh; no hay soporte declarado para castellano.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia: apache-2.0, permisiva para uso comercial; el modelo base tambien es apache-2.0.
- La cuantizacion `q4tp` no reproduce exactamente la generacion greedy del original (mismo contenido con otras palabras), lo que puede afectar a la reproducibilidad en tareas sensibles.
- El modo de razonamiento con etiquetas think consume tokens de `--max-tokens`; hay que presupuestar en consecuencia.
- El uso como agente requiere pasar el system prompt y el esquema de herramientas del release (`MAGE_HYBRID_SYSTEM_PROMPT` en la model card original); sin ellos el comportamiento puede degradarse.
- Las coordenadas de `computer_use` usan una rejilla 0-999, no pixeles; es necesario mapearlas en la integracion.
- Requiere cortiq 0.8.51 o superior; el formato CMF no es compatible con motores de inferencia habituales.
- La resolucion de imagen se puede limitar con `--image-max-pixels` (el procesador del release admite hasta 4 M pixeles); reduirla acelera el codificador pero puede perder detalle.
- La model card advierte que es un modelo de agentes, no un modelo de lenguaje de prosa (perplejidad 121,8 frente a valores tipicos de LLM de texto).

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Mage-VL-Cowork-cmf
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- Repositorio CMF: https://github.com/infosave2007/cmf
- Scripts de paridad: https://github.com/infosave2007/cmf/tree/master/scripts/four
- Releases de binarios: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
