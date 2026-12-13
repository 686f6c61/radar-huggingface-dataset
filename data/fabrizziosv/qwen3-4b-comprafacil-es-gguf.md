# FabrizzioSV/qwen3-4b-comprafacil-es-GGUF

## Resumen

qwen3-4b-comprafacil-es-GGUF es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 de Alibaba, especializado en el dominio de compras y distribucion de productos "comprafacil", y orientado a conversaciones en castellano. Lo desarrolla el usuario FabrizzioSV y se distribuye unicamente en formato GGUF, lo que lo hace directamente desplegable con llama.cpp, Ollama y herramientas compatibles con la API de llama-cpp. El ajuste se realizo con Unsloth, segun indica la propia model card.

El modelo parte de una arquitectura transformer densa de 4.022.468.096 parametros (aproximadamente 4B), lo que lo situa en la gama de modelos pequenos que pueden ejecutarse en hardware de consumo. El repositorio ocupa 2,5 GB e incluye una unica cuantizacion Q4_K_M, junto con un Modelfile de Ollama para facilitar el despliegue.

Su relevancia es acotada: se trata de un modelo de nicho, sin descargas ni likes en el momento de la consulta, sin licencia declarada y sin informacion publicada sobre idiomas, benchmarks o dataset de entrenamiento. Resulta util como ejemplo de fine-tuning ligero de Qwen3 para un dominio vertical en castellano, pero su evaluacion en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en el repo) |
| Idiomas soportados | no disponible (orientado a castellano por el ajuste) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,5 GB |
| Herramienta de conversion | Unsloth |
| Compatibilidad | llama.cpp, llama-cpp, Ollama, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con aproximadamente 4B parametros. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens empleados, ni si se aplicaron tecnicas de RLHF o DPO. Unicamente se indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth, una libreria de entrenamiento optimizada que permite fine-tuning mas rapido y con menor consumo de memoria.

No se especifica la tecnica de ajuste (LoRA, QLoRA, full fine-tuning), el rango de adaptadores, la tasa de aprendizaje ni la composicion del corpus "comprafacil-es". Tampoco se documenta si se preservaron las capacidades originales del modelo base, como el modo de razonamiento con etiquetas think, ni si se realizo alguna fase de alineacion adicional. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto conversacional en castellano, orientada al dominio de compras y distribucion de productos.
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen3-4B-Instruct.
- Soporte de plantillas Jinja para chat (indicado por el flag --jinja en los ejemplos de uso).
- Compatibilidad con tool calling y function calling segun las capacidades del modelo base (no verificado en el ajuste).
- Capacidades multilingues del modelo base potencialmente preservadas, aunque no documentadas.
- Posible modo de razonamiento con etiquetas think heredado de Qwen3, sin confirmar en la model card.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de atencion al cliente en comercio electronico: el modelo puede gestionar conversaciones multi-turno sobre pedidos, devoluciones y catalogo de productos, aprovechando el ajuste especifico en el dominio "comprafacil".
- Clasificacion y enrutamiento de consultas de compradores: dado su tamano reducido, puede desplegarse en local para etiquetar tickets de soporte por categoria de producto o tipo de incidencia.
- Generacion de descripciones de producto: el ajuste de dominio permite redactar fichas y textos comerciales en castellano con terminologia especifica del sector.
- Chatbot embebido en tienda online: al ejecutarse con Ollama o llama.cpp en hardware modesto, puede integrarse en un backend sin depender de APIs externas.
- Prototipado rapido de asistentes de venta: su formato GGUF y su Modelfile de Ollama permiten levantar un entorno de pruebas en minutos para validar flujos conversacionales.
- Extraccion de datos estructurados de conversaciones: con tool calling, puede transformar mensajes de clientes en campos estructurados (producto, cantidad, direccion) para sistemas de gestion de pedidos.
- Soporte interno para agentes de compras: como modelo pequeno y economico, puede actuar como primer nivel de un pipeline multi-agente antes de derivar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB con la cuantizacion Q4_K_M incluida (el archivo pesa aproximadamente 2,5 GB y requiere margen para el contexto).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama mediante el Modelfile incluido, y servidores compatibles con la API de llama-cpp.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del contexto empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-4b-comprafacil-es-GGUF | 4.022.468.096 | no disponible | GGUF (Q4_K_M) | no disponible | Ajuste de nicho en castellano para compras |
| Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 (segun el modelo base) | Modelo original de Alibaba, capacidades generales |
| Llama 3.2 3B Instruct | ~3B | 128K | safetensors, GGUF | Llama 3.2 Community License | Alternativa generalista de tamano similar |
| Gemma 3 4B IT | ~4B | 128K | safetensors, GGUF | Gemma Terms of Use | Alternativa generalista con soporte multimodal |

La comparativa se basa en caracteristicas generales de los modelos citados; no se dispone de datos de rendimiento del ajuste que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- No hay informacion sobre el dataset de ajuste, por lo que se desconocen sesgos introducidos y la calidad de la alineacion.
- Riesgo de alucinacion propio de modelos de 4B, especialmente en tareas de razonamiento complejo o datos factuales de productos.
- El ajuste de nicho puede degradar capacidades generales del modelo base (codigo, matematicas, conocimiento general) si el corpus de fine-tuning fue muy especifico.
- Sin benchmarks publicados ni evaluaciones independientes; el rendimiento real es desconocido.
- Unicamente se ofrece cuantizacion Q4_K_M; no hay versiones de mayor precision ni safetensors del ajuste.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad.
- La model card menciona un comando para modelos multimodales, pero no se documenta ninguna capacidad de vision; conviene tratarlo como posible error de plantilla.

## Enlaces

- Hugging Face: https://huggingface.co/FabrizzioSV/qwen3-4b-comprafacil-es-GGUF
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen3-4B-Instruct-2507: no disponible en la informacion proporcionada
- Paper, blog o demo del ajuste: no disponible
