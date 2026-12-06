# looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3 es un paquete de pesos cuantizados y convertidos para el motor de inferencia Basalt, preparado por el usuario looch a partir del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba). No se trata de un modelo nuevo: no hay entrenamiento, fine-tuning ni mezcla de pesos, sino una conversion sin perdida de los tensores ya cuantizados por Unsloth en formato UD-Q4_K_XL al formato de paquete propietario de Basalt (pack v2). El objetivo es permitir que una unica GPU de consumo Ada con 16 GB de VRAM (RTX 4060 Ti) pueda servir un modelo MoE de 35B parametros con ventanas de contexto que van desde 16K hasta 1M tokens.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que explica que quepa en 16 GB tras cuantizacion de 4 bits. El paquete incluye la cabeza MTP (multi-token prediction) propia de Qwen4, los embeddings por capa (PLE), el bloque `hc8` y la torre de vision extraida byte a byte del mmproj original. El archivo resultante pesa 38 071 502 743 bytes (35,46 GiB) y se distribuye como un unico fichero `.basalt` de 17 secciones.

La relevancia actual radica en que demuestra un caso practico de inferencia de un MoE grande en hardware de consumo, con perfiles medidos de contexto y velocidad, y con soporte de decodificacion especulativa via MTP. La licencia Apache-2.0 del modelo base se mantiene en el paquete convertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP, PLE y torre de vision |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 16K a 1M tokens segun perfil (16 384; 32 768; 262 144; 524 288; 786 432; 1 048 576) |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, Unsloth); KV cache int8, k8v4 o q4_0 segun perfil |
| Idiomas soportados | Multilingue (model card base: multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack v2 (`.basalt`); no es GGUF universal, no carga en llama.cpp |

## Arquitectura y entrenamiento

El paquete se basa en Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, disenado para equilibrar capacidad y coste de inferencia. Incluye una cabeza MTP (multi-token prediction) que el motor Basalt usa para decodificacion especulativa, embeddings por capa (PLE), un bloque `hc8` y una torre de vision (mmproj, clip GGUF v3, 334 tensores) que se conserva para los perfiles con vision activada. La conversion a formato Basalt se realizo con `convert.py --compat-bf16 --no-vision` y es sin perdida respecto al GGUF cuantizado de origen: se almacenan los mismos tensores cuantizados en el layout que lee Basalt.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO, ya que la model card del paquete no lo detalla y no se ha proporcionado la del modelo base. La innovacion tecnica destacable de este paquete no esta en el entrenamiento sino en el despliegue: siete perfiles predefinidos que combinan contexto, tipo de KV cache, profundidad de MTP y vision, con decodificacion especulativa y guardado/restauracion de estado en disco para conversaciones largas.

## Capacidades

- Generacion de texto multilingue (el modelo base declara soporte multilingue).
- Razonamiento y generacion de codigo: los perfiles medidos incluyen pruebas de decodificacion sobre codigo y JSON.
- Salida estructurada JSON: perfil BALANCED medido a 114,3 tok/s en decodificacion JSON.
- Razonamiento agentico multi-paso: perfil BALANCED medido a 102,3 tok/s en modo agentico; perfil HYBRID-32K con auditoria de herramientas de 18,91 s.
- Tool calling / function calling: soportado por el motor, aunque la model card advierte de errores de entrega de tool-calls en los perfiles de 768K y 1M que requirieron un recordatorio en el prompt.
- Vision: activada en los perfiles FAST y BALANCED (coste aproximado del 2% en decodificacion) y desactivada en los perfiles largos.
- Contexto largo: hasta 1M tokens en perfiles experimentales, con prefill medido de 2 043,3 tok/s a 1 048 045 tokens.
- Decodificacion especulativa mediante cabeza MTP con profundidades de 0 a 4 segun perfil.
- Guardado y restauracion de estado en disco para continuar conversaciones de 512K (5,01 GB, 2,43 s guardar, 1,47 s restaurar).

## Casos de uso

- Atencion al cliente automatizada: el perfil BALANCED ofrece 32K de contexto con vision activa y 114,3 tok/s en JSON, adecuado para conversaciones multi-turno con salida estructurada hacia un backend.
- Generacion de codigo en produccion: el perfil FAST alcanza 99,6 tok/s en decodificacion de codigo con 16K de contexto y MTP de profundidad 2, suficiente para autocompletado e integracion en pipelines de CI/CD via API compatible con OpenAI.
- Analisis de documentos largos: el perfil LONG procesa prompts de 261 916 tokens a 42,1 tok/s, util para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Agentes con tool calling: el perfil HYBRID-32K (74,3 tok/s, auditoria de herramientas de 18,91 s) permite orquestar agentes que llaman a APIs externas en flujos multi-paso.
- Procesamiento de imagenes y texto combinados: los perfiles FAST y BALANCED con vision activa permiten describir capturas, extraer datos de formularios escaneados o responder preguntas sobre imagenes.
- Conversaciones de muy largo recorrido con continuacion en disco: el perfil ULTRA-512K guarda el estado (5,01 GB) y lo restaura en 1,47 s, lo que facilita retomar sesiones de analisis de 500K tokens sin reprocesar el prompt.
- Despliegue en estacion de trabajo de un solo usuario: con una RTX 4060 Ti de 16 GB, 32 GB de RAM y ~45 GB de disco, se puede servir el modelo localmente con concurrencia 1 para prototipado y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona mediciones de velocidad de inferencia en una maquina de referencia (RTX 4060 Ti 16 GB, Ryzen 7 7800X3D, 32 GB DDR5, Windows 11, driver 616.64):

| Perfil | Contexto | KV | MTP | Vision | Medicion |
|---|---:|---|---:|---|---|
| Qwen4-FAST | 16 384 | int8 | 2 | dinamica | 99,6 tok/s (codigo), 99,5 (JSON), 91,5 (prosa en ruso) |
| Qwen4-BALANCED | 32 768 | k8v4 | 3 | dinamica | 114,3 tok/s (JSON), 102,3 (agentico) |
| Qwen4-LONG | 262 144 | k8v4 | 4 | off | 42,1 tok/s con prompt de 261 916 tokens |
| Qwen4-ULTRA-512K | 524 288 | k8v4 | 0 | off | prefill en frio de 523 710 tokens: 233,89 s; guardado 5,01 GB / 2,43 s; restaurar 1,47 s; repetir 17,54 s |
| Qwen4-HYBRID-32K | 32 768 | k8v4 | 2 | off | 74,3 tok/s decodificacion, 18,91 s auditoria de herramientas |
| Qwen4-ULTRA-768K | 786 432 | q4_0 | 0 | off | experimental: 785 904 tokens, prefill 2 290,5 tok/s, 354,58 s |
| Qwen4-ULTRA-1M | 1 048 576 | q4_0 | 0 | off | experimental: 1 048 045 tokens, prefill 2 043,3 tok/s, 525,25 s |

Estas cifras corresponden a ejecuciones unicas en su mayoria y no son garantia para otro hardware, prompts o builds.

## Requisitos de hardware

- VRAM: 16 GB en GPU NVIDIA Ada (RTX 4060 Ti 16 GB es la tarjeta medida). Menos VRAM no aloja los expertos; mas no se probo.
- RAM del sistema: 32 GB; el motor reserva 6 GiB y el lanzador detiene el servidor por debajo de 3 GiB libres.
- Disco: ~45 GB libres para el paquete, mas hasta 16 GB para conversaciones de 512K aparcadas.
- Sistema operativo: Windows 11 x64, bibliotecas CUDA 13 en modo usuario, Microsoft VC++ 2015-2022 x64, Python 3.12 o superior, pagefile gestionado por el sistema (no desactivar).
- GPU recomendadas: RTX 4060 Ti 16 GB (medida); cualquier GPU Ada con 16 GB o mas deberia poder cargarlo, aunque no se ha probado.
- Despliegue: motor Basalt (release `gpu-inference-lab-engine-win-x64-cuda13-v1.zip`), servidor con API compatible con OpenAI en `http://127.0.0.1:18246/v1`. No es compatible con llama.cpp, Ollama, vLLM ni TGI, al no ser GGUF universal.
- Latencia y throughput: ver tabla de perfiles; decodificacion de 42 a 114 tok/s segun perfil y contenido; prefill de hasta 2 290 tok/s en 768K.
- Concurrencia: 1; una segunda peticion paralela no cabe en 16 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B ni de sus alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se comparan solo los aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3 (este paquete) | 35B totales / 3B activos | 16K a 1M segun perfil | Basalt pack v2 | Apache-2.0 | Hugging Face (repo de looch) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors / GGUF (via Unsloth) | Apache-2.0 | Hugging Face (Qwen) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Hugging Face (Unsloth) |

No se conocen modelos comparables adicionales con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo nuevo ni un GGUF universal: solo carga en el motor Basalt, no en llama.cpp, Ollama, vLLM ni TGI.
- Los perfiles de 768K y 1M son experimentales; se observaron errores de entrega de tool-calls que requirieron un recordatorio en el prompt para que las ejecuciones medidas pasaran. Una repeticion a 768K difirio de la respuesta en frio en un solo caracter.
- La continuacion por estado en disco a 512K se probo una sola vez, de extremo a extremo, en una tarea sintetica.
- La velocidad de drafting MTP depende del contenido; las profundidades de los perfiles son el mejor valor medido por contexto, no una garantia.
- Concurrencia limitada a 1: no admite peticiones paralelas en 16 GB.
- La vision solo esta activa en FAST y BALANCED; en los perfiles largos esta desactivada.
- Las mediciones provienen de un build concreto del motor Basalt (un commit mas dos parches de gramatica); otro build puede dar cifras distintas.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni evaluaciones de calidad del modelo base en la documentacion proporcionada; al ser un modelo generativo, persiste el riesgo de alucinacion y de sesgos heredados del entrenamiento original.
- El rendimiento en otros idiomas distintos del ingles y el ruso (unico medido en prosa) no esta documentado.
- Requiere pagefile activo y un minimo de 3 GiB de RAM libre; el lanzador detiene el servidor si no se cumple.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Repositorio de investigacion con mediciones y resultados negativos: https://github.com/zefstones/gpu-inference-lab
- Releases del motor: https://github.com/zefstones/gpu-inference-lab/releases
