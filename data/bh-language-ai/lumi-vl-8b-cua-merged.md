# BH-Language-AI/lumi-vl-8b-cua-merged

## Resumen

LUMI-VL-8B-CUA es un modelo vision-lenguaje especializado en GUI grounding y agentes de uso de ordenador (computer-use agents, CUA), desarrollado por BH-Language-AI. Se construye como un adaptador LoRA fusionado sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9.409.813.744 parametros (9,41 B), 32 capas, dimension oculta 4096 y una ventana de contexto de 262.144 tokens. El modelo recibe una captura de pantalla mas una instruccion en lenguaje natural y devuelve exclusivamente un punto de pulsacion normalizado en JSON, con coordenadas en el rango 0-1000.

El problema que resuelve es concreto: convertir una instruccion como "pulsa el boton de guardar" en una accion ejecutable sobre una interfaz grafica, algo critico para automatizacion de escritorio, testing de interfaces y agentes autonomos. Frente al modelo base, que practicamente no produce salidas parseables en esta tarea (2,5 % de acierto en ScreenSpot-Pro), el adaptador eleva la precision hasta el 51,25 % en la misma prueba con resolucion de 2 MP, y hasta el 64,5 % en la evaluacion propia del autor con 4 MP.

Es relevante ahora porque la linea de computer-use esta madurando rapido y este repositorio se mantiene por reproducibilidad: el autor ha migrado sus mejores resultados medidos a un sistema en cascada (gama-cascade-sspro) que alcanza el 85,71 % en las 1.581 anotaciones completas de ScreenSpot-Pro. Este modelo individual sigue siendo el punto de partida documentado y verificable de esa linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto), base Qwen3.5-9B; adaptador LoRA fusionado |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | No aplica (no es MoE); parametros entrenables del adaptador: 116,4 M (1,22 %) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion y computo en bf16; pesos publicados en bf16 (~18,8 GB); despliegue documentado con base en 8-bit |
| Idiomas soportados | No disponible (prompt de sistema de entrenamiento en serbio; sin listado oficial de idiomas) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 32 |
| Dimension oculta | 4096 |
| Resolucion de imagen recomendada | max_pixels = 2.097.152 (2 MP); hasta 4 MP en evaluacion propia |
| Tamano del repositorio | 18,8 GB |
| Descargas | 126 |
| Fecha de creacion | 2026-11-20 |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal basado en Qwen3.5-9B, con 32 capas y dimension oculta 4096, que procesa conjuntamente imagen y texto y genera una respuesta corta en formato JSON con la accion `tap`. Sobre esa base se entreno un adaptador LoRA con rango 64, alpha 128, dropout 0,05 y 7 modulos de proyeccion, que posteriormente se fusiono en los pesos (por eso el repositorio no requiere PEFT). El entrenamiento se hizo en 4-bit NF4 con doble cuantizacion y computo en bf16 sobre 2x NVIDIA L40S.

El entrenamiento tuvo dos etapas. La etapa 1 duro 6.437 pasos con un maximo de 1.048.576 pixeles, optimizador AdamW con schedule coseno y learning rate de 1e-4 a 1e-5, batch efectivo de 16 (8 de acumulacion x 2 GPU) y limite de secuencia de 2.048. La etapa 2 duro 1.200 pasos con 2.097.152 pixeles maximos, learning rate 5e-5 y limite de secuencia de 3.400. El conjunto de datos son 102.974 muestras de GUI grounding procedentes de mezclas Jedi, UI-Vision y GTA1, con el punto de pulsacion JSON como unico objetivo de respuesta. La innovacion practica no esta en la arquitectura sino en el diseno de la tarea: salida estrictamente estructurada, coordenadas normalizadas a 0-1000 y prompt de sistema fijo, lo que hace la salida directamente parseable por un agente.

## Capacidades

- GUI grounding: localiza un elemento descrito en lenguaje natural sobre una captura de pantalla y devuelve `{"tool":"tap","args":{"x":<0-1000>,"y":<0-1000>}}`.
- Computer-use: disenado como primitiva de accion para agentes que operan interfaces de escritorio y navegador.
- Vision-lenguaje: procesa imagenes de alta resolucion (2 MP recomendados, hasta 4 MP en evaluacion) con texto superpuesto denso.
- Salida estructurada: formato JSON fijo y verificable, sin necesidad de postprocesado complejo (aunque se recomienda detener la generacion en `}}`).
- Contexto largo: ventana de 262k tokens, util para historiales de interaccion o prompts con multiples capturas.
- Multilingue: no hay listado oficial; el prompt de sistema de entrenamiento esta en serbio y el modelo base es multilingue, pero no se documenta el rendimiento por idioma.
- No documentado: tool calling generico, function calling fuera del esquema `tap`, razonamiento multi-paso nativo, vision mas alla de capturas, audio.

## Casos de uso

- Automatizacion de escritorio: un agente captura la pantalla, envia la instruccion y el modelo devuelve el punto exacto a pulsar; encaja en pipelines RPA donde antes habia selectores fragiles.
- Testing de interfaces: generar acciones sobre aplicaciones reales para pruebas end-to-end, con la ventaja de que la salida JSON es determinista y facil de registrar.
- Atencion al cliente con navegador: agentes que rellenan formularios o pulsan botones en portales web internos a partir de instrucciones en lenguaje natural.
- Accesibilidad: interpretar la pantalla y asistir a usuarios con dificultades motoras traduciendo ordenes verbales en coordenadas de clic.
- Extraccion de datos de aplicaciones legacy: localizar campos y botones en software sin API (ERP, CAD, herramientas de escritorio) para automatizar flujos repetitivos.
- Verificacion de acciones: combinado con un bucle de zoom y Set-of-Mark, el autor reporta objetivos de texto practicamente deterministas (5/5 al primer intento) y objetivos visuales cercanos al 99 % antes del fallback humano.
- Agentes multi-paso con contexto largo: usar los 262k tokens de contexto para mantener el historial de pantallas y acciones en tareas de varios pasos.

## Benchmarks y rendimiento

ScreenSpot-Pro, subconjunto held-out de 400 muestras (salvo donde se indica n):

| Configuracion | Precision |
|---|---|
| Qwen3.5-9B base sin adaptador, 1 MP | 2,5 % (mayoritariamente salida no parseable) |
| Adaptador etapa 1, 1 MP | 39,0 % |
| Adaptador etapa 1, 2 MP (n=120) | 45,8 % |
| Adaptador etapa 2, 1 MP | 40,5 % |
| Adaptador etapa 2, 2 MP | 51,25 % |
| Servidor desplegado (base 8-bit + adaptador, 2 MP, n=120) | 51,7 % (base: 7,5 %; 0 salidas no parseables frente a 87/120 del base) |
| Evaluacion propia, ScreenSpot-Pro, 400 muestras, 4 MP | 64,5 % |

Precision por aplicacion a 2 MP: eviews 95 %, excel 70 %, android_studio 49 %, blender 47 %, macos_common 46 %, davinci 46 %, windows_common 45 %, linux_common 45 %, autocad 38 %.

Evaluacion en escritorio real (2026-11-22): 85-92 % en objetivos con texto de interfaz visible (20 muestras); 5/5 al primer intento en objetivos de texto con bucle de verificacion UIA/OCR.

Nota: el 85,71 % (1.355/1.581) de ScreenSpot-Pro corresponde al sistema en cascada gama-cascade-sspro, no a este modelo individual.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 18,8 GB de pesos, mas overhead de activaciones y procesamiento de imagen; se recomienda 24 GB o mas.
- VRAM con base en 8-bit: reduce el peso a unos 9-10 GB, opcion usada por el autor en el servidor desplegado (2 MP).
- GPU recomendadas: NVIDIA L40S (hardware de entrenamiento), A100, H100 para produccion; RTX 4090 (24 GB) es viable en bf16 con cuidado de memoria.
- Consumer GPU: cabe en RTX 4090 en bf16; en GPUs de 16 GB requiere cuantizacion adicional (no documentada oficialmente).
- Despliegue: transformers con `AutoProcessor` y `AutoModelForImageTextToText`, `device_map="cuda"`, `torch_dtype="bfloat16"`; compatible con endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion obligatoria: fijar `image_processor.max_pixels = 2097152`; bajar a 1 MP cuesta unos 11 puntos de precision en ScreenSpot-Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-8B-CUA | 9,41 B | 262k | 51,25 % (2 MP, 400 muestras); 64,5 % (4 MP) | other | Hugging Face |
| Qwen3.5-9B base | 9,41 B | 262k | 2,5 % (1 MP) | no disponible | Hugging Face |
| gama-cascade-sspro (cascada de 3 modelos) | no disponible | no disponible | 85,71 % (1.581 anotaciones) | no disponible | Hugging Face |

No se dispone de datos de otros modelos de GUI grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento debil en aplicaciones CAD y especializadas: autocad 38 %, android_studio 49 %, blender 47 %; el autor identifica la falta de datos de alta resolucion en esos dominios como siguiente palanca.
- Sensible a la resolucion: pasar de 2 MP a 1 MP cuesta unos 11 puntos de precision.
- Salida repetitiva: puede emitir tokens especiales o de relleno repetidos tras la respuesta (decodificados como `!`); hay que detener la generacion en `}}` o truncar tras el objeto JSON balanceado.
- Alcance limitado: solo devuelve la accion `tap`; no se documentan otras acciones (scroll, escritura, arrastre) ni tool calling generico.
- Idiomas: no hay listado oficial; el prompt de sistema de entrenamiento esta en serbio y no se documenta el rendimiento multilingue.
- Licencia "other" sin texto detallado: verificar condiciones de uso comercial antes de produccion.
- Riesgo de alucinacion: en interfaces densas o con elementos ambiguos puede devolver coordenadas plausibles pero incorrectas; se recomienda bucle de verificacion (zoom, Set-of-Mark) y fallback humano.
- Sesgos: no documentados por el autor; al entrenarse sobre mezclas de capturas de interfaces, puede estar sesgado hacia los estilos visuales de esas fuentes.
- Repositorio mantenido por reproducibilidad: los resultados de referencia actuales del autor estan en gama-cascade-sspro, no en este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Sistema en cascada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio y scorer del benchmark: https://github.com/gamai-io/cua
- DOI del benchmark de GUI grounding: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
