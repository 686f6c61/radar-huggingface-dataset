# namansoniii/field-coder

## Resumen

Field Coder 3B es un conjunto de adaptadores LoRA publicados en formato GGUF para el modelo base Qwen2.5-Coder-3B-Instruct, desarrollados por Naman Soni (namansoniii) para Infinite, una estación de trabajo audiovisual libre y de código abierto. El modelo resuelve un problema muy acotado: interpretar instrucciones en lenguaje natural y traducirlas en ediciones concretas sobre el motor de Infinite (sintetizadores y efectos de sonido, shaders de píxel, primitivas y modificadores 3D, y cambios en el grafo de nodos). La inferencia se ejecuta en local, sin cuenta ni clave de API, y el autor indica que funciona en un Mac con 8 GB de memoria.

Técnicamente no es un modelo entrenado desde cero, sino cuatro adaptadores LoRA de rango 32 y alpha 64 aplicados sobre todas las capas lineales de Qwen2.5-Coder-3B-Instruct, cada uno especializado por área (unificado, sonido, visual y 3D). El modelo base se distribuye cuantizado en 4 bits (Q4_K_M, 2,1 GB) y los adaptadores se convierten a GGUF para llama.cpp (build b12774). La relevancia actual reside en su enfoque de dominio estrecho: un modelo de 3B parámetros, ejecutable en hardware de consumo, que supera a un modelo en la nube de gama alta en una tarea concreta (edición de grafos de nodos) gracias a un ajuste fino supervisado sobre datos verificados por el propio motor.

La licencia es el principal condicionante: los adaptadores heredan la Qwen Research License, que restringe el uso a investigación y evaluación, sin permitir uso comercial sin autorización de Alibaba Cloud. El proyecto Infinite y el código de Field Coder son, en cambio, MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptadores LoRA de rango 32 y alpha 64 sobre capas lineales |
| Parámetros totales | 3B (modelo base); los adaptadores LoRA añaden un conjunto reducido de pesos adicionales (tamaño exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server; contexto nativo del base no confirmado en la información) |
| Tipos de cuantización | Base en Q4_K_M (4 bits); adaptadores en GGUF (cuantización de los LoRA no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso solo para investigación y evaluación; no comercial) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parámetros, sobre el que se aplican cuatro adaptadores LoRA independientes: `3b-unified_sft` (entrenado en todas las áreas y usado para ediciones de grafo de nodos y tareas no enrutadas), `3b-sound` (sintetizadores y efectos Field), `3b-visual` (shaders Field Pixel) y `3b-3d` (Field Primitive y Modifier). Cada adaptador es de rango 32 y alpha 64 sobre todas las capas lineales, y se convierte a GGUF para su uso con llama.cpp. Infinite selecciona un adaptador por tarea según el área de la misma.

El entrenamiento consistió en ajuste fino supervisado (SFT) sobre aproximadamente 3600 pares verificados. Cada respuesta fue compilada y comprobada por el propio motor de Infinite (nivel y clipping de sonido, tono, disposición y movimiento de imagen, cambios de nodos) antes de conservarse, lo que actúa como filtro de calidad. Los datos se generaron a partir del motor y la documentación de Infinite y se decontaminaron contra todas las tareas de benchmark. El entrenamiento se realizó en una única GPU L4. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de código específico para los lenguajes de Infinite: sintaxis Field para sonido, shaders de píxel, primitivas y modificadores 3D, y ediciones de parche sobre el grafo de nodos.
- Traducción de instrucciones en lenguaje natural a ediciones verificables sobre el motor audiovisual.
- Edición de grafos de nodos, área donde el modelo rinde mejor (10 de 15 tareas superadas).
- Generación de sonido (6 de 8 tareas superadas) y, en menor medida, de imagen (4 de 8) y 3D (2 de 8).
- Ejecución local y offline, sin dependencia de servicios en la nube.
- Capacidad multilingüe limitada al inglés.
- No se documentan soporte de tool calling, function calling, modo de razonamiento extendido, visión ni audio como entradas; el modelo genera texto que describe ediciones.

## Casos de uso

- Edición asistida de grafos de nodos en Infinite: el usuario describe un cambio en el parche y Field Coder genera la edición correspondiente; es su punto más fuerte (10 de 15 tareas) y el adaptador `3b-unified_sft` está pensado para ello.
- Creación de sintetizadores y efectos de sonido: a partir de una descripción textual, el modelo escribe la definición Field del sintetizador o efecto, que Infinite compila y verifica antes de aplicar.
- Ajuste de shaders de píxel: el adaptador `3b-visual` propone modificaciones de shader para cambios de color, disposición o movimiento, con validación posterior por el motor.
- Modificación de formas 3D: el adaptador `3b-3d` genera cambios sobre primitivas y modificadores, aunque el autor reconoce debilidad en esta área y el chat de Infinite retiene esas tareas.
- Flujo de trabajo offline en hardware modesto: al ejecutarse en un Mac de 8 GB sin cuenta ni coste por edición, es adecuado para entornos educativos, talleres o creación audiovisual en local.
- Investigación sobre codificadores de dominio pequeño: los adaptadores son útiles fuera de Infinite para estudiar el ajuste fino de modelos de 3B en lenguajes específicos de dominio con verificación automática.
- Integración en pipelines de creación audiovisual: mediante `llama-server` con `--lora`, se puede levantar un servidor local que reciba instrucciones y devuelva ediciones para su validación.

## Benchmarks y rendimiento

Evaluación sobre 39 tareas redactadas a partir de la documentación de nodos de Infinite y excluidas del entrenamiento. Una tarea se considera superada solo si Infinite valida el resultado (sonido, imagen, forma o cambio de nodo correctos).

| Modelo (mismas 39 tareas, mismas comprobaciones, mismo contexto) | Ejecución | Superadas | Sonido | Imagen | 3D | Grafo de nodos |
|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | Nube, de pago | 30 (77%) | 8/8 | 7/8 | 7/8 | 8/15 |
| Field Coder 3B | Local, gratis | 22 (56%) | 6/8 | 4/8 | 2/8 | 10/15 |
| Field Coder 1.5B (no publicado) | Local, gratis | 17 (44%) | 5/8 | 2/8 | 2/8 | 8/15 |

El autor advierte que, con 39 tareas, la tasa real de Field Coder 3B podría situarse entre el 41% y el 71% (intervalo de confianza del 95%). La compilación GGUF publicada supera 22 de 39 también en Linux, y toda compilación debe superar al menos 21 antes de publicarse.

Rendimiento medido en un servidor Linux de GitHub, solo CPU:

| Medida | Mediana | Percentil 90 (más lento) |
|---|---|---|
| Primer token | 2,3 s | 9,9 s |
| Comprobación de la edición | 0,5 s | 8,7 s |
| Tarea hasta edición comprobada | 19,7 s | 41,5 s |

En Mac se ejecuta en GPU con 4 segundos por edición antes de devolver la tarea; en Windows y Linux dispone de 30 segundos en CPU.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo base Q4_K_M ocupa 2,1 GB; con los adaptadores LoRA y el contexto de 8192 tokens, el consumo total es moderado y cabe en equipos con 8 GB de memoria (el autor confirma un Mac de 8 GB).
- GPU recomendadas: no se especifican; en Mac se usa la GPU integrada. Para mayor velocidad en servidores, cualquier GPU con al menos 4-6 GB de VRAM libre debería bastar (estimación no confirmada por el autor).
- Cabe en GPU de consumo: sí, dado el tamaño de 3B en 4 bits; no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (build b12774) mediante `llama-server -m qwen2.5-coder-3b-instruct-q4_k_m.gguf --lora 3b-sound.gguf -c 8192`; dentro de Infinite, mediante Settings > Extensions > Field Coder en macOS, Windows (x64, ARM64) y Linux.
- Latencia y throughput: primer token 2,3 s de mediana en CPU; tarea completa hasta edición comprobada 19,7 s de mediana en CPU; 4 s por edición en Mac con GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en las 39 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Field Coder 3B | 3B + LoRA | 8192 (configuración de ejemplo) | 22/39 (56%) | Qwen Research (no comercial) | GGUF en Hugging Face |
| Claude Haiku 5.5 | No disponible | No disponible | 30/39 (77%) | Propietaria | Nube, de pago |
| Field Coder 1.5B (no publicado) | 1,5B | No disponible | 17/39 (44%) | No disponible | No publicado |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No disponible en la información | No evaluado en estas tareas | Qwen Research / Apache 2.0 según variante (no confirmado) | Hugging Face |

La comparación más relevante es con Claude Haiku 5.5: Field Coder pierde en conjunto (56% frente a 77%) y sobre todo en imagen y 3D, pero lo supera en edición de grafos de nodos (10/15 frente a 8/15). Frente a su base Qwen2.5-Coder-3B-Instruct, el ajuste fino aporta especialización en los lenguajes de Infinite, aunque no se ofrecen cifras del base en estas tareas.

## Limitaciones y advertencias

- Débil en ediciones de imagen y 3D (4/8 y 2/8 respectivamente); el chat de Infinite retiene esas tareas.
- Entrenado exclusivamente para los lenguajes de Infinite; no es un modelo de programación general.
- Puede generar código que compila pero cuyo resultado visual o sonoro es incorrecto; por eso Infinite valida cada edición antes de aplicarla.
- Solo soporta inglés.
- Licencia Qwen Research: uso exclusivo para investigación y evaluación; el uso comercial requiere licencia de Alibaba Cloud. Los adaptadores son derivados de Qwen2.5-Coder-3B-Instruct y heredan esa licencia.
- El benchmark es propio del autor (39 tareas) y no de terceros; el intervalo de confianza del 56% es amplio (41%-71%), por lo que la cifra debe tomarse con cautela.
- Riesgo de alucinación inherente a un modelo de 3B: puede proponer ediciones plausibles pero inválidas, mitigado por la verificación del motor.
- Sin datos publicados sobre sesgos; al estar entrenado con datos generados por el motor y la documentación de Infinite, el dominio de sesgo es limitado pero no evaluado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namansoniii/field-coder
- Página del proyecto con capturas: https://infinitedevices.org/field-coder.html
- Sitio de Infinite: https://infinitedevices.org
- Repositorio de Infinite (MIT): https://github.com/n1m21n/Infinite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GGUF del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
