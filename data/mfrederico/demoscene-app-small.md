# mfrederico/demoscene-app-small

## Resumen

`demoscene-app-small` es un conjunto de tres adaptadores LoRA (con cabezas de salida específicas) entrenados sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario mfrederico. No es un modelo de chat convencional: forma parte del proyecto "demoscene-machine", un constructor de aplicaciones que interpreta descripciones en lenguaje natural y genera "records" estructurados desde la capa 12 del decodificador. Cada adaptador se especializa en una parte del proceso: páginas (componentes de UI y etiquetas), modelo de datos (tablas, campos, opciones y enlaces) y controlador (cableado entre componentes y campos).

El modelo está diseñado para ejecutarse junto a un programa en CPU que valida los records y devuelve respuestas a la misma capa intermedia, y con un visor nativo y un exportador web que consumen esos records. Es relevante porque explora una vía poco común: usar adaptadores LoRA de rango 32 para convertir un modelo pequeño (0.8B) en un generador de especificaciones estructuradas de aplicaciones, en lugar de generar código o texto libre.

El repositorio ocupa 0.3 GB, se distribuye bajo licencia Apache-2.0 (la misma que el modelo base) y se publica en formato PEFT/safetensors. Los adaptadores no producen resultados útiles en transformers estándar ni en llama.cpp: su salida se lee en la capa 12 del decodificador como números pequeños, con palabras solo para nombres y etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 32) con cabezas de salida sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el modelo base es de 0.8B; cada carpeta LoRA ocupa 79 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y `heads.pt` (PyTorch) por especialista |

## Arquitectura y entrenamiento

El modelo se compone de tres adaptadores LoRA independientes, cada uno con su propia cabeza de salida y sus métricas de evaluación:

- `page/`: especialista en páginas (componentes de una página con sus etiquetas).
- `data-model/`: especialista en modelo de datos (tablas, campos, opciones y enlaces entre tablas).
- `controller/`: especialista en controlador (cables o "wires": qué componente lee o escribe qué campo). Incluye un archivo marcador `controller/recheck` que el shell de chat busca.

Cada carpeta contiene `lora/` (rango 32, 79 MB), `heads.pt` y `metrics.json` con la evaluación en la que se conservó el checkpoint. La innovación técnica principal es el punto de lectura: la salida se extrae de la capa 12 del decodificador como números pequeños, y solo los nombres y etiquetas se expresan como palabras. Un programa en CPU valida cada record y responde a la misma capa, cerrando el bucle. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de records estructurados para tres dominios: páginas de UI, modelo de datos y controlador.
- Interpretación de descripciones en lenguaje natural para construir herramientas pequeñas (por ejemplo, una aplicación de gestión de reparaciones).
- Producción de componentes de página con etiquetas.
- Definición de tablas, campos, opciones y enlaces entre tablas.
- Cableado de componentes a campos (qué componente lee o escribe qué campo).
- Integración con un programa validador en CPU que comprueba cada record y devuelve respuestas a la capa 12.
- Exportación a aplicación web mediante un exportador incluido en el proyecto.
- Visualización nativa mediante un visor incluido en el proyecto.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Construcción de herramientas internas pequeñas: a partir de dos líneas de chat (por ejemplo, `page1: track repair jobs: customer, device, price, done, notes` y `/wire page1: if I click on a record in the list it loads it for edit`), el modelo genera los records de página, modelo de datos y controlador que el exportador web convierte en una aplicación funcional.
- Generación de formularios y listados: el especialista de páginas produce componentes con etiquetas; es adecuado para prototipos de CRUD donde el layout es sencillo (aunque no puede dibujar layouts de lista y detalle).
- Modelado de datos rápido: el especialista `data-model` define tablas, campos, opciones y enlaces; útil para esbozar el esquema de una aplicación antes de escribir código manual.
- Cableado de interacciones: el especialista `controller` genera los wires entre componentes y campos; en las evaluaciones del autor acertó todos los wires en 72 de 80 páginas generadas, incluso con un wire dañado en el camino a la CPU.
- Validación automática de especificaciones: el programa en CPU comprueba cada record y responde a la capa 12, lo que permite un bucle de corrección sin intervención humana.
- Experimentación en investigación: el enfoque de leer la salida en una capa intermedia como números pequeños, con palabras solo para nombres y etiquetas, es un caso de estudio para adaptadores LoRA que controlan la estructura de la salida en modelos pequeños.
- Evaluación de adaptadores especializados: los `metrics.json` por checkpoint permiten reproducir la evaluación del autor sobre páginas generadas y comparar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta evaluaciones propias sobre páginas generadas, conservadas en los `metrics.json` de cada checkpoint:

| Especialista | Metrica | Resultado |
|---|---|---|
| Controller | Wires correctos en páginas generadas | 72 de 80 (y el mismo resultado con un wire dañado en el camino a la CPU) |
| Controller | Solicitudes sobre cuatro páginas reales | 13 de 14 salieron como se pidió |
| Pages | Páginas generadas exactamente correctas | Aproximadamente tres cuartas partes |
| Data model | Modelos de datos generados exactamente correctos | Aproximadamente la mitad (el más débil de los tres) |

El autor advierte que estas cifras provienen de decenas de páginas, no de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0.8B y cada adaptador LoRA ocupa 79 MB, por lo que la huella es pequeña, pero no se documentan cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (0.8B) y de los adaptadores, aunque no se documenta.
- Opciones de despliegue: el autor indica explícitamente que los adaptadores no funcionan en transformers estándar ni en llama.cpp. El despliegue previsto es el repositorio `demoscene-machine`: colocar las carpetas como `ui/ckpt_chat2` (page), `ui/ckpt_model2` (data-model) y `ui/ckpt_ctl8` (controller) y ejecutar `.venv/bin/python ui/chat.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA especializados en generación de especificaciones de UI y modelo de datos sobre un modelo base pequeño).

## Limitaciones y advertencias

- Los adaptadores no producen resultados útiles en transformers estándar ni en llama.cpp; requieren el pipeline específico del proyecto (lectura en la capa 12 y validador en CPU).
- La redacción importa: una solicitud larga con una frase por componente cablea menos componentes que una instrucción breve como "make it all work".
- El especialista de páginas no puede dibujar layouts de lista y detalle y escribe mal algunos campos.
- El controlador ocasionalmente cablea algo que no se pidió.
- El especialista de modelo de datos es el más débil: solo aproximadamente la mitad de los modelos de datos generados salen exactamente correctos.
- Las métricas provienen de decenas de páginas, no de un benchmark; no hay garantía de generalización.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinación más allá de los errores de generación descritos.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mfrederico/demoscene-app-small
- Repositorio del proyecto: https://github.com/mfrederico/demoscene-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
