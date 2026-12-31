# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF es un modelo derivado (fine-tune y cuantizado en GGUF) del Qwen 4 35B-A3B, un modelo Mixture of Experts con unos 35.000 millones de parámetros totales de los que solo 3.000 millones están activos por token (A3B). Lo desarrolla DavidAU, autor de la comunidad de Hugging Face, y lo publica bajo licencia Apache 2.0. El modelo base es DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, que a su vez parte de la familia Qwen4.

El problema que resuelve es ofrecer una versión de Qwen 4 con modos de instrucción y razonamiento seleccionables dinámicamente (instruct, low, high y xhigh reasoning), además de una colección de "constructs" de IA y AGI para tareas concretas como agentes, programación, enseñanza o brainstorming. Es relevante porque permite activar potencia de razonamiento bajo demanda desde el prompt o la API sin cambiar de modelo.

Técnicamente es un modelo multimodal (pipeline image-text-to-text, requiere el archivo mmproj), con ventana de contexto declarada de hasta 1 millón de tokens, soporte multilingüe en 16 idiomas y cuantizaciones GGUF de tipo GSQ-RCO y NEO con "hot swapping" del tensor ngram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 1 millon de tokens (maximo declarado); 32k minimo recomendado |
| Tipos de cuantizacion | GGUF: GSQ-RCO (4 cuantizaciones, p. ej. IQ2_S), NEO y Q4_K_M; hot swapping de ngram en q4_0, q5_0, Q8_0 y BF16 |
| Idiomas soportados | 16: ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 archivos por cuantizacion, mas archivo mmproj para imagenes) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts (MoE) propiedad de la familia Qwen4, con unos 35.000 millones de parametros totales y 3.000 millones activos por token (35B-A3B). Sobre esa base, DavidAU aplica la metodologia "Turbo Brilliance V2.0 200x", que introduce 200+ modos de instruccion y razonamiento: 54 modos instruct, 54 de low reasoning, 54 de high reasoning, 54 de xhigh reasoning, ademas de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs. Los modos se activan dinamicamente por chat, prompt o API y soportan los 4 modos de razonamiento nativos de Qwen 4.

No hay informacion sobre el numero de tokens de entrenamiento del modelo base publicado en el material disponible. Si se indica que el fine-tune Turbo Brilliance 200x V2.0 fue actualizado a la version 2.01 para corregir errores menores, y que el modelo soporta etiquetas think de razonamiento. El modelo es multimodal en entrada (imagen-texto) mediante el archivo mmproj. Tambien incorpora un sistema interactivo que se activa escribiendo "help" en un chat nuevo.

## Capacidades

- Generacion de texto y razonamiento en 4 modos (instruct, low, high, xhigh reasoning), seleccionables dinamicamente.
- Soporte de tool calling y function calling (recomendado con cuantizaciones Q6 o Q8 y modo high).
- Soporte de agentes mediante los "Agent AI Construct" y "AGI versions", con razonamiento multi-paso.
- Capacidades multilingues en 16 idiomas.
- Capacidad de entrada de imagenes (image-text-to-text) via archivo mmproj.
- 54 modos de instruccion, 54 de razonamiento low, 54 high y 54 xhigh.
- Constructs especializados: Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder.
- Escritura creativa y roleplay orientados a todos los generos.
- Sistema de ayuda interactiva activado con la palabra "help".
- Decodificacion rapida: mas de 200 tokens/s en Q4_K_M segun el autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas gracias a una ventana de contexto configurable de 32k hasta 1 millon de tokens y a sus modos de razonamiento low para respuestas rapidas.
- Generacion de codigo en produccion: el modo "Coder AI Construct" y el soporte de tool calling permiten integrarlo en pipelines de generacion y revision de codigo, con cuantizaciones Q6/Q8 para mayor precision.
- Agentes autonomos: los Agent AI Construct y construcciones AGI permiten orquestar tareas multi-paso con llamadas a herramientas, aunque el autor advierte que debe probarse cuidadosamente y puede reducir la velocidad.
- Ensenanza y tutoria: el "Universal Teacher AI Construct" esta disenado para explicaciones pedagogicas, aprovechando los 16 idiomas y los modos de razonamiento ajustables segun el nivel del alumno.
- Escritura creativa y roleplay: los modos de instruccion y las construcciones de creatividad cubren novela, cuentos y ficcion en todos los generos, con control de temperatura de 0,5 a 1.
- Analisis multimodal de documentos e imagenes: al ser image-text-to-text con archivo mmproj, permite procesar capturas, diagramas o imagenes junto a texto.
- Brainstorming empresarial: el "Brainstorm Business AI Construct" puede generar ideas y sintesis de negocio con ventanas de contexto de 100k o mas.
- Razonamiento intensivo bajo demanda: el modo xhigh permite tareas complejas (analisis, matematicas, planificacion) cuando se necesita maxima calidad sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento mencionado es la velocidad de inferencia: aproximadamente 200 tokens/s con Q4_K_M y entre 170 y 195 tokens/s en una GPU RTX 5090, segun el autor.

## Requisitos de hardware

- Q4_K_M: cabe en una GPU consumer de 24 GB (p. ej. RTX 4090/5090) con unos 14 GB de offload a SSD; con 100k de contexto (BF16 no comprimido) necesita aproximadamente 23,3 GB de VRAM.
- IQ2_S: cabe en una GPU de 16 GB con el mismo esquema de offload, con contexto de 50k a 100k tokens sin comprimir.
- El autor reporta velocidades de 170 a 195 tokens/s en RTX 5090 con Q4_K_M.
- La cuantizacion Q4_K_M ofrece mas de 200 tokens/s segun el autor (en hardware equivalente).
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Unsloth Studio.
- Importante: actualizar la version de llama.cpp o la aplicacion de IA antes de ejecutar.
- Para tool calling se recomienda minimo Q6 o Q8; IQ4xs/Q4km pueden funcionar en algunos casos.
- Los cuantizados GSQ-RCO y NEO tienen dos archivos por GGUF: el segundo se carga en SSD/RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-200x (este) | 56.376.690.560 en metadatos (nombre 35B) | 3B | Hasta 1M | Apache 2.0 | GGUF en Hugging Face |
| Qwen4 35B-A3B (base) | 35B | 3B | No disponible en la informacion | Apache 2.0 (heredada) | Disponible en Hugging Face |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x | 35B | 3B | No disponible en la informacion | Apache 2.0 | Disponible en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables concretos en la informacion disponible; los dos modelos de la tabla son el modelo base y el modelo fuente del cuantizado.

## Limitaciones y advertencias

- No se han publicado datos de sesgos ni de evaluacion de seguridad en la informacion disponible; al ser un fine-tune comunitario sobre Apache 2.0, hereda el comportamiento del modelo base sin evaluacion independiente publicada.
- Riesgo de alucinacion no cuantificado; el uso de modos de razonamiento no garantiza veracidad.
- El autor recomienda ventanas de contexto de 100k o mas para casos complejos y mult-turno; el maximo de 1M puede degradar la precision.
- El desajuste entre el nombre (35B) y los metadatos de parametros (56.376.690.560) debe verificarse antes de planificar hardware.
- El uso de tool calling requiere cuantizaciones altas (Q6/Q8); con Q4 o inferiores la precision puede caer.
- Los Agent AI Construct y AGI Construct pueden reducir la velocidad de generacion; el autor recomienda probarlos antes de produccion.
- Es necesario usar una version actualizada de llama.cpp o de la aplicacion de IA; versiones antiguas pueden fallar.
- El modelo requiere descargar el archivo mmproj para procesar imagenes.
- El despliegue en GPU de 16-24 GB implica offload parcial a SSD/RAM, lo que puede afectar la latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-200x-INST-REASON-AI-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs del autor: https://huggingface.co/DavidAU/support
- Apoyo al autor: https://buymeacoffee.com/davidbelton
