# KvcHub/Ki-Complete-1.5B

## Resumen

Ki Complete 1.5B es un modelo de autocompletado de codigo para editores, desarrollado por KvcHub como fine-tune de Qwen2.5-Coder-1.5B. Su proposito no es la generacion de codigo conversacional, sino resolver un problema muy concreto: escribir la sugerencia gris que aparece mientras se escribe en el editor y detenerse en el punto correcto. Alimenta la extension Ki Complete para VS Code y editores basados en Open VSX como Antigravity, y esta disenado para ejecutarse localmente en el ordenador del usuario.

El modelo parte de la arquitectura transformer de Qwen2.5-Coder-1.5B (1.543.714.304 parametros) y se ha ajustado mediante LoRA de rango 64 sobre todas las capas de atencion y MLP, con 74 millones de parametros entrenables. La innovacion principal no esta en la arquitectura sino en el formato de entrenamiento: 120.000 "momentos de editor" construidos exactamente como los envia llama.cpp mediante su endpoint `/infill`, con distribucion calibrada entre completar una linea, abrir un bloque, escribir en linea nueva o no escribir nada.

Es relevante ahora porque demuestra que un modelo de 1.5B bien ajustado puede superar a su base en tareas de autocompletado real, con latencias de 228 ms en un Apple M5 Pro y un consumo de memoria de aproximadamente 2 GB en Q8_0. Frente a soluciones en la nube, ofrece privacidad total del codigo y funcionamiento sin conexion, con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) con fine-tune LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta contexto largo, pero la ficha no lo confirma para este fine-tune) |
| Tipos de cuantizacion | Q8_0 (1,65 GB) y Q4_K_M (986 MB); adapter LoRA en precision original |
| Idiomas soportados | Ingles (codigo y comentarios principalmente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y Q4_K_M) y safetensors (adapter LoRA en `adapter/`) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-1.5B: un transformer decoder-only con atencion causal estandar. KvcHub no modifica la arquitectura, sino que aplica un LoRA de rango 64 sobre todas las capas de atencion y MLP, con 74 millones de parametros entrenables, que posteriormente se fusiona en los pesos GGUF. El entrenamiento se realizo con loss unicamente sobre el codigo faltante, lo que ensena al modelo a producir solo el fragmento necesario y detenerse.

Los datos de entrenamiento consisten en 120.000 ejemplos con la distribucion exacta que envia llama.cpp: 41% a mitad de linea, 35% en linea nueva, 9% huecos de hasta tres lineas y 15% casos donde no falta nada. Una cuarta parte incluye fragmentos de otros archivos del mismo proyecto como contexto. El codigo procede de archivos con licencias permisivas (MIT, Apache-2.0, BSD, ISC y similares) en 15 lenguajes del dataset `codeparrot/github-code-clean`, mas aproximadamente un 10% de proyectos propios de KvcHub, excluyendo tests y copias cercanas. El entrenamiento duro 989 pasos (unas 10 horas en un Apple M5 Pro, cerca de 40.000 ejemplos vistos) y la validation loss en proyectos no vistos bajo de 0,681 a 0,578.

La innovacion tecnica destacable es el uso del formato fill-in-the-middle nativo de Qwen2.5-Coder con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`, junto con la capacidad de incluir contexto de otros archivos mediante `file_sep`. El modelo termina sus respuestas con `endoftext` o `fim_pad`, lo que permite al servidor de inferencia saber exactamente cuando detenerse. Ademas, el entrenamiento incluye ejemplos negativos (15% sin nada que completar) para reducir drasticamente las sugerencias innecesarias.

## Capacidades

- Autocompletado de codigo en linea (fill-in-the-middle) con formato compatible con el endpoint `/infill` de llama.cpp.
- Completado de linea: termina la linea que el usuario esta escribiendo y se detiene.
- Completado de bloque: escribe el bloque completo cuando una linea lo abre (por ejemplo, tras `def`, `if` o `{`).
- Escritura en linea nueva: genera la siguiente linea cuando el cursor esta en una linea vacia.
- Abtencion: no escribe nada cuando no falta codigo, con solo un 3% de respuestas con lineas extra no solicitadas (frente al 65% del modelo base).
- Contexto multiarchivo: puede recibir fragmentos de otros archivos del proyecto como contexto mediante `file_sep`.
- Soporte de 15 lenguajes de programacion en el entrenamiento (Python, JavaScript, HTML, shell y otros).
- Compatible con PEFT para cargar el adapter LoRA sobre el modelo base en Hugging Face Transformers.
- No soporta tool calling, agentes ni razonamiento multi-paso: esta especializado exclusivamente en autocompletado.

## Casos de uso

- Autocompletado en el editor: el caso principal. El modelo se integra en la extension Ki Complete o directamente via `llama-server` y genera la sugerencia gris mientras se escribe, con latencias de aproximadamente 0,1 segundos al reutilizar cache en la misma linea.
- Desarrollo en maquinas con 8 GB de RAM: la variante Q4_K_M (986 MB, aproximadamente 1,3 GB de memoria) permite autocompletado local en portatiles modestos sin GPU dedicada, manteniendo un 88,8% de acierto en HumanEval de una linea.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local, el codigo nunca sale del ordenador, lo que lo hace adecuado para empresas con politicas estrictas sobre propiedad intelectual o sectores regulados.
- Trabajo sin conexion: util en entornos air-gapped, desarrollo en remoto o situaciones con conectividad limitada donde las soluciones en la nube no estan disponibles.
- Integracion en pipelines de CI/CD para generacion de tests o documentacion: el modelo puede usarse via API local de llama.cpp para tareas de completado en herramientas internas, aunque su especializacion limita su uso a completados cortos.
- Prototipado de extensiones de editor: al estar disponible como GGUF y como adapter PEFT, sirve como base para construir herramientas de asistencia al codigo que necesiten un modelo pequeno y rapido embebido en el editor.
- Educacion y aprendizaje: estudiantes que escriben codigo pueden recibir sugerencias contextuales sin depender de servicios externos ni enviar sus ejercicios a terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor en tareas no vistas durante el entrenamiento, evaluados con la logica de sugerencia propia de Ki Complete sobre llama.cpp:

| Metrica | Qwen2.5-Coder-1.5B | Ki Complete 1.5B |
|---|---|---|
| HumanEval-Infilling, una linea faltante (1.033 casos): tests pasan | 88,4% | 89,4% |
| HumanEval-Infilling, varias lineas faltantes (1.000 casos): tests pasan | 50,8% | 53,4% |
| HumanEval-Infilling, hueco que empieza a mitad de linea (164 casos): tests pasan | 42,7% | 40,9% |
| Codigo real (700 puntos): resto de la linea exacto | 30,9% / 39,7% | 36,0% / 44,0% |
| Igual, con fragmentos de archivos relacionados como contexto | 33,7% / 41,1% | 38,6% / 45,1% |
| Respuestas con lineas extra no solicitadas | 65% | 3% |
| Tokens escritos por sugerencia | 65 | 12 |
| Espera tipica por sugerencia (Apple M5 Pro) | 586 ms | 228 ms |

En la variante Q4_K_M (Ki Complete Small), los resultados son: HumanEval una linea 88,8%, varias lineas 51,3%, codigo real exacto 34,0% / 42,6% (frente a 89,4%, 53,4%, 36,0% / 44,0% en Q8_0).

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2 GB para Q8_0 (1,65 GB de pesos) y aproximadamente 1,3 GB para Q4_K_M (986 MB de pesos).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente, incluidas GTX 1050, RTX 3050 o integradas modernas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer y en CPUs modernas. La variante Q4_K_M esta pensada explicitamente para equipos con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint `/infill`), Ollama (a traves de GGUF), y PEFT + Transformers para el adapter LoRA. No se menciona soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput: 228 ms de espera tipica por sugerencia en Apple M5 Pro con Q8_0, y aproximadamente 0,1 segundos al reutilizar cache en la misma linea. El comando recomendado usa `-b 1024 -ub 1024 --cache-reuse 256` para optimizar la reutilizacion de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ki Complete 1.5B | 1,54B | no disponible | Autocompletado de codigo (FIM) | Apache-2.0 | GGUF y LoRA en Hugging Face |
| Qwen2.5-Coder-1.5B | 1,54B | no disponible en esta ficha | Generacion de codigo general | Apache-2.0 | Hugging Face |
| Ki Complete 7B | no disponible | no disponible | Autocompletado de codigo (FIM) | no disponible | Hugging Face (hermano mayor de KvcHub) |

Frente a su modelo base, Ki Complete 1.5B mejora en HumanEval de una linea (89,4% frente a 88,4%), varias lineas (53,4% frente a 50,8%) y codigo real (36,0% frente a 30,9%), ademas de reducir drasticamente las respuestas innecesarias (3% frente a 65%) y los tokens por sugerencia (12 frente a 65). Su hermano mayor, Ki Complete 7B, es descrito por el autor como mas preciso pero mas lento, aunque no se proporcionan especificaciones detalladas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de 1.5B: fuerte completando lineas y bloques cortos, pero mas debil que modelos grandes en la nube para codigo multi-linea largo.
- Entrenado para terminar lineas y detenerse, por lo que rinde ligeramente peor que el modelo base cuando se le piden huecos que empiezan y terminan en puntos aleatorios a mitad de linea (40,9% frente a 42,7% en HumanEval-Infilling de hueco a mitad de linea).
- Entrenado principalmente con codigo y comentarios en ingles; el rendimiento en otros idiomas naturales no esta garantizado.
- Aunque los archivos de entrenamiento se escanearon en busca de claves y tokens y el modelo no los reproduce (no es mas propenso a escribirlos que el modelo base), existe riesgo residual de que genere cadenas con forma de secreto en contextos de codigo.
- La extension Ki Complete nunca sugiere una cadena con forma de clave que no este ya en el archivo del usuario, pero esa garantia es de la extension, no del modelo en si cuando se usa directamente.
- Es un modelo especializado: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe usarse como sustituto de un modelo conversacional.
- La licencia Apache-2.0 permite uso comercial, pero al ser una version modificada de Qwen2.5-Coder-1.5B se deben mantener los avisos de atribucion correspondientes.
- No se han publicado datos sobre sesgos especificos del fine-tune; los sesgos del modelo base pueden persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KvcHub/Ki-Complete-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Hermano mayor Ki Complete 7B: https://huggingface.co/KvcHub/Ki-Complete-7B
- Extension en Visual Studio Marketplace: https://marketplace.visualstudio.com/items?itemName=KvcHub.ki-complete&ssr=false#overview
- Extension en Open VSX: https://open-vsx.org/extension/kvchub/ki-complete
- Descarga del .vsix (v0.3.0): https://kvchub.com/downloads/ki-complete-0.3.0.vsix
- Sitio web de KvcHub: https://kvchub.com/#ki-complete
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/github-code-clean
