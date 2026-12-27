# jejeso/SmolLM2-135M-FI-Instruct

## Resumen

SmolLM2-135M-FI-Instruct es un ajuste fino en finés del modelo base SmolLM2-135M de HuggingFaceTB, publicado por el usuario jejeso. Se trata de un modelo causal de generacion de texto de 135 millones de parametros (30 capas, dimension oculta de 576) adaptado al finés mediante LoRA sobre el modelo original, con el objetivo de ofrecer respuestas conversacionales en finés siguiendo instrucciones.

El modelo resuelve un problema concreto: disponer de un asistente conversacional en finés de tamano muy reducido que pueda ejecutarse en hardware modesto. El ajuste se realizo con un dataset propio de 2747 ejemplos en finés repartidos en 12 categorias (charla, conocimiento general, matematicas, traduccion, escritura, instrucciones cotidianas, codigo, procesamiento de texto, conversacion multiturno, seguridad, listas y juego de roles).

Su relevancia actual es limitada pero didactica: demuestra que es posible ajustar un modelo de 135M con una implementacion LoRA en NumPy puro (sin PyTorch) y obtener un chat funcional en finés con un coste computacional minimo. Las evaluaciones cualitativas publicadas por el autor muestran resultados muy irregulares, con respuestas correctas en tareas simples (por ejemplo, 17 + 25 = 42) y degeneraciones notables en otras (repeticiones, respuestas incoherentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia SmolLM2), 30 capas, dimension oculta 576 |
| Parametros totales | 135 millones (segun model card; 4 884 480 parametros entrenables en el adaptador LoRA, 3,63 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; el modelo base soporta 8192 |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16; el autor no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA incrustado en el modelo base; adaptador original en la carpeta `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-135M, un transformer causal de 30 capas y dimension oculta 576. El ajuste se realizo mediante LoRA con rango 16, alpha 32 y modulos objetivo todas las proyecciones lineales, aplicado sobre el modelo base. El adaptador se entreno con una implementacion propia en NumPy puro, sin PyTorch, lo que constituye la innovacion tecnica principal del proyecto.

Los datos de entrenamiento provienen del dataset jejeso/suomi-instruct-2747, con 2747 ejemplos (2591 de entrenamiento y 156 de evaluacion) en formato de mensajes estilo OpenAI, repartidos en 12 categorias: matemáticas (936), traduccion (719), procesamiento de texto (314), conocimiento (226), escritura (92), codigo (87), charla (86), instrucciones cotidianas (74), listas (67), juego de roles (66), seguridad (47) y conversacion (33). Se realizo una unica epoca con tasa de aprendizaje maxima de 1,5e-3, calentamiento y decaimiento coseno, durante 1296 pasos de optimizacion y aproximadamente 463,7 minutos de entrenamiento. La perdida se calculo solo sobre las respuestas del asistente (incluido el token de fin de turno). La perdida de entrenamiento final fue de 0,1484 y la de evaluacion, de 1,8523. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en finés siguiendo el formato ChatML (etiquetas `im_start` e `im_end`).
- Respuesta a instrucciones simples: saludos, preguntas factuales basicas, operaciones aritmeticas sencillas.
- Traduccion basica al finés (con calidad muy limitada segun los ejemplos publicados).
- Generacion de texto breve tipo haiku o listas, con calidad irregular.
- Procesamiento de texto y conversacion multiturno dentro del limite de 256 tokens.
- Codigo en grado muy elemental (categoria presente en el dataset con 87 ejemplos, sin evaluacion publicada).
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: solo finés, segun la model card.

## Casos de uso

- Prototipado de asistentes conversacionales en finés en entornos con recursos muy limitados: el modelo cabe en cualquier CPU moderna y permite validar pipelines de chat con formato ChatML antes de escalar a modelos mayores.
- Educacion y aprendizaje sobre ajuste fino: sirve como ejemplo completo y reproducible de LoRA implementado en NumPy, util para cursos o talleres sobre entrenamiento de modelos de lenguaje.
- Clasificacion y etiquetado ligero de texto en finés: con prompts cortos (dentro de los 256 tokens), puede usarse para respuestas cerradas en tareas de procesamiento de texto, siempre con validacion humana.
- Generacion de plantillas y respuestas cortas en aplicaciones de bajo riesgo: mensajes de bienvenida, confirmaciones, pequenas listas o resumenes de una frase.
- Traduccion asistida de frases muy cortas en herramientas internas, como primera pasada que luego revisa un humano, dado que el dataset contiene 719 ejemplos de traduccion.
- Demostraciones y articulos tecnicos sobre modelos pequenos en lenguas minoritarias: documenta el proceso completo desde el dataset hasta el despliegue en Transformers.
- Pruebas de integracion en CI para pipelines de modelos generativos, por su baja huella de memoria y tiempos de carga reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye unicamente ejemplos cualitativos del conjunto de evaluacion, con resultados mixtos: acierta "17 + 25 = 42" pero falla en la capital de Finlandia, en un haiku y en recetas, con repeticiones y texto degenerado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 (tamano del repositorio); en cuantizaciones de 8 o 4 bits no documentadas por el autor seria aun menor, pero no hay pesos cuantizados publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU sin GPU dedicada, dado el tamano de 135M parametros.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3050, RTX 4090) y en sistemas embebidos con suficiente RAM.
- Opciones de despliegue: Transformers en PyTorch (codigo de ejemplo incluido en la model card) y PEFT para cargar el adaptador. No se han publicado pesos en formato GGUF, por lo que llama.cpp, Ollama o LM Studio no son utilizables con el repositorio tal cual.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento del adaptador tardo aproximadamente 463,7 minutos, dato que no se traduce directamente en latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento / ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jejeso/SmolLM2-135M-FI-Instruct | 135M | 256 en entrenamiento (8192 en base) | LoRA en NumPy sobre SmolLM2-135M | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HuggingFaceTB/SmolLM2-135M | 135M | 8192 | Preentrenamiento original | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 135M | 8192 | Ajuste de instrucciones oficial | Apache 2.0 | Hugging Face |

La ventaja del modelo de jejeso frente a SmolLM2-135M-Instruct es el soporte especifico de finés y el formato ChatML con instrucciones en ese idioma; su principal debilidad es el contexto efectivo de 256 tokens y la calidad mucho menor observada en los ejemplos. Los modelos de mayor tamano ajustados al finés (como variantes de 1 a 7 mil millones de parametros) no estan documentados en la informacion disponible y no se comparan.

## Limitaciones y advertencias

- Modelo muy pequeno (135M parametros): produce errores factuales frecuentes, repeticiones y texto incoherente, como se ve en los propios ejemplos del autor.
- Ventana efectiva de 256 tokens en entrenamiento: conversaciones multiturno y prompts largos exceden rapidamente el limite; el autor recomienda preguntas cortas y conversaciones de pocos turnos.
- Conocimiento limitado y no actualizado; no debe usarse para datos criticos ni como fuente de verdad.
- No es un asesor medico, legal ni financiero; el autor lo desaconseja explicitamente para decisiones criticas.
- Sesgos: no documentados en la model card; el dataset se describe como verificado pero sin analisis de sesgo.
- Riesgo alto de alucinacion en preguntas de conocimiento general, con ejemplos claros en la propia model card.
- Licencia Apache 2.0, compatible con uso comercial; el modelo base (SmolLM2-135M) y el dataset comparten la misma licencia.
- No existen pesos GGUF ni cuantizaciones publicadas, lo que limita el despliegue fuera de PyTorch/Transformers.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/SmolLM2-135M-FI-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
