# mfrederico/demoscene-app-small

## Resumen

demoscene-app-small es un conjunto de tres adaptadores LoRA con cabezas de clasificación asociados al modelo base Qwen/Qwen3.5-0.8B, publicados por el usuario mfrederico. No se trata de un modelo conversacional al uso: los adaptadores emiten "registros" numéricos desde la capa 12 del decodificador que describen la estructura de una pequeña aplicación (páginas, modelo de datos y controlador), y un programa en CPU valida esos registros y devuelve respuestas a la misma capa. El objetivo es convertir una descripción en lenguaje natural de una herramienta en un artefacto de interfaz ejecutable por un visor nativo y un exportador web.

El proyecto forma parte del repositorio demoscene-machine y se organiza en tres especialistas: páginas (componentes y etiquetas), modelo de datos (tablas, campos, opciones y enlaces) y controlador (cableado entre componentes y campos). Cada carpeta incluye el adaptador LoRA (rango 32, 79 MB), el fichero de cabezas y las métricas de la evaluación con la que se guardó el checkpoint.

Es relevante como ejemplo de integración de adaptadores PEFT con cabezas personalizadas y de un bucle de validación externo en CPU, más que por su rendimiento bruto. El modelo base es de 0,8 mil millones de parámetros y los adaptadores no funcionan de forma útil en transformers estándar ni en llama.cpp, ya que su salida se interpreta en una capa intermedia concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B, con cabezas de clasificación leídas en la capa 12 |
| Parametros totales | No disponible (modelo base de 0,8B; adaptadores LoRA de rango 32, 79 MB cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) y heads.pt (cabezas en PyTorch) |

## Arquitectura y entrenamiento

El sistema se compone de tres adaptadores LoRA de rango 32 sobre Qwen/Qwen3.5-0.8B, cada uno acompañado de un fichero de cabezas (heads.pt) y de un metrics.json con la evaluación del checkpoint conservado. La salida no es texto libre: se lee en la capa 12 del decodificador como pequeñas magnitudes numéricas, reservando las palabras únicamente para nombres y etiquetas. Un programa en CPU verifica cada registro y responde en la misma capa, lo que constituye un bucle de validación externo durante la inferencia.

Los tres especialistas cubren páginas (componentes de una página con sus etiquetas), modelo de datos (tablas, campos, opciones y enlaces entre tablas) y controlador (cables que indican qué componente lee o escribe qué campo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card no documenta innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de estructuras de interfaz a partir de una descripción en lenguaje natural de una herramienta pequeña.
- Especialista de páginas: emite componentes de una página con sus etiquetas.
- Especialista de modelo de datos: emite tablas, campos, opciones y enlaces entre tablas.
- Especialista de controlador: emite el cableado entre componentes y campos (qué componente lee o escribe qué campo).
- Integración con un validador en CPU que comprueba los registros y realimenta la capa 12.
- Ejecución de los registros mediante un visor nativo y un exportador web.
- No soporta tool calling ni function calling en el sentido habitual.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado rápido de herramientas internas: a partir de una descripción en chat, el especialista de páginas y el de modelo de datos generan la estructura inicial de una aplicación pequeña que se revisa y ajusta manualmente.
- Generación asistida de formularios y tablas de datos: el especialista de modelo de datos produce tablas, campos y enlaces que el validador en CPU comprueba antes de exportar.
- Cableado automático de interfaces: el especialista de controlador conecta componentes con campos de datos, útil para esbozar la lógica de lectura y escritura de una pantalla.
- Validación de especificaciones: el bucle de comprobación en CPU permite detectar registros incoherentes antes de que lleguen al visor o al exportador web.
- Exportación web de prototipos: los registros validados se pueden volcar mediante el exportador web del repositorio para obtener una versión navegable del artefacto.
- Investigación sobre adaptadores con cabezas en capas intermedias: sirve como referencia para experimentos que leen la salida en la capa 12 y realimentan el modelo desde un proceso externo.
- Docencia y demostraciones de PEFT: los tres adaptadores y sus métricas permiten ilustrar el entrenamiento y la evaluación de especialistas sobre un modelo base pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye evaluaciones propias sobre peticiones generadas:

| Especialista | Metrica | Resultado |
|---|---|---|
| Controlador | Cables correctos en páginas generadas | 72 de 80 |
| Controlador | Cables correctos con un cable dañado camino de la CPU | 72 de 80 (mismo resultado) |
| Controlador | Peticiones sobre cuatro páginas reales | 13 de 14 según lo pedido |
| Páginas | Páginas generadas exactamente correctas | Aproximadamente tres cuartas partes |
| Modelo de datos | Modelos de datos exactamente correctos | Aproximadamente la mitad (el más débil) |

El autor advierte que estas cifras proceden de decenas de páginas y no de un benchmark formal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el modelo base es de 0,8B y los adaptadores LoRA ocupan 79 MB cada uno, por lo que la huella es reducida, pero no se documentan requisitos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí por el tamaño del modelo base, aunque no se confirma en la documentación.
- Opciones de despliegue: no funciona de forma útil en transformers estándar ni en llama.cpp; requiere el flujo del repositorio demoscene-machine (carpetas ui/ckpt_chat2, ui/ckpt_model2 y ui/ckpt_ctl8 y ejecución de ui/chat.py).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA con cabezas leídas en capa intermedia para generación de interfaces).

## Limitaciones y advertencias

- Los adaptadores no producen resultados útiles en transformers estándar ni en llama.cpp; su salida solo tiene sentido con el intérprete de la capa 12 y el validador en CPU del repositorio.
- La redacción de la petición influye mucho: una petición larga con una frase por componente cablea menos componentes que una instrucción concisa como "make it all work".
- El especialista de páginas no sabe dibujar diseños de tipo lista-y-detalle y confunde algunos campos.
- El especialista de controlador ocasionalmente cablea elementos que no se pidieron.
- El especialista de modelo de datos es el más débil: solo alrededor de la mitad de los modelos generados salen exactamente correctos.
- Las métricas provienen de decenas de páginas, no de un benchmark reproducible.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al no ser un modelo conversacional, el riesgo se traslada a estructuras de interfaz incorrectas que el validador debe filtrar.
- Licencia Apache-2.0, la misma que el modelo base, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfrederico/demoscene-app-small
- Repositorio del proyecto: https://github.com/mfrederico/demoscene-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
