# Berk-Bey/OTAK-3-Coder-110M

## Resumen

OTAK-3 Coder 110M es un modelo de lenguaje pequeno (SLM) de tipo decoder-only basado en la arquitectura LlamaForCausalLM, desarrollado por Yusuf Berk Genç bajo la marca YBG13 y publicado en Hugging Face bajo el identificador `Berk-Bey/OTAK-3-Coder-110M`. Esta disenado como asistente local de programacion en Python para turco, con un enfoque en generacion de codigo verificable y planificacion estructurada mediante etiquetas think. Su relevancia radica en que demuestra que un modelo de solo 110 millones de parametros, entrenado con 2.200 millones de tokens de turco y un tokenizador BPE propio de 32.000 entradas, puede ofrecer una eficiencia de tokenizacion notablemente superior a modelos multilingues mucho mas grandes en tarea turca.

El modelo parte de la base OTAK-3 Uranyum (110M) y se ha ajustado finamente con datos de Python en turco validados mediante AST y ejecucion, incorporando ademas planificacion estructural con etiquetas think. Su contexto maximo es de 1024 tokens, lo que lo limita a interacciones cortas, pero su huella es minima: el GGUF Q8_0 ocupa aproximadamente 113 MB y puede ejecutarse sin conexion en CPU y dispositivos moviles.

La publicacion es muy reciente (diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe considerarse un proyecto experimental de bajo presupuesto mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only, SwiGLU, RoPE), 12 capas, 12 cabezas de atencion, hidden_size=768 |
| Parametros totales | 109.529.856 (~110M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q8_0 GGUF (~113 MB); pesos en bfloat16 en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia Llama, con 12 capas, 12 cabezas de atencion, dimension oculta de 768 y funciones de activacion SwiGLU con embeddings rotatorios (RoPE). Emplea un tokenizador Byte-Level BPE entrenado desde cero especificamente para turco, con un vocabulario de 32.000 entradas, que segun el autor consigue una ratio de 1,50 tokens por palabra, entre un 43% y un 58% mas eficiente que tokenizadores de Llama-3, Qwen 2.5, Mistral, TinyLlama y SmolLM2 en turco.

El preentrenamiento se realizo sobre 2.200 millones de tokens de turco procedentes de Wikipedia en turco y FineWeb-2, en una NVIDIA H100 SXM en bfloat16, con un coste total declarado de 4,24 dolares. Sobre esa base OTAK-3 Uranyum se aplico un ajuste fino con datos de Python en turco verificados mediante AST y ejecucion, junto con planificacion estructural en etiquetas think. No se mencionan en la informacion disponible detalles sobre RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de codigo en Python para instrucciones en turco, con salida en bloques de codigo delimitados.
- Planificacion estructurada previa a la generacion de codigo mediante etiquetas think.
- Generacion de texto general en turco.
- Razonamiento matematico basico (evaluado en GSM8K-TR, con resultados muy bajos).
- Respuestas a preguntas y tareas de tipo QA/RAG en turco.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso fuera del esquema think.
- No se menciona capacidad multimodal (vision, audio).
- Capacidad multilingue limitada al turco; no hay datos de otros idiomas.

## Casos de uso

- Asistente de programacion local sin conexion: el modelo puede ejecutarse en CPU o movil con el GGUF Q8_0 (~113 MB) para generar funciones Python sencillas a partir de instrucciones en turco, lo que resulta util en entornos sin acceso a red o con requisitos de privacidad estrictos.
- Generacion de fragmentos de codigo en pipelines educativos: su tamano reducido y su tokenizador optimizado para turco lo hacen adecuado para entornos de ensenanza de programacion en turco donde se necesita baja latencia y bajo consumo de recursos.
- Prototipado rapido de utilidades Python: para tareas acotadas como filtrar listas, transformar cadenas o escribir funciones auxiliares cortas, el modelo puede servir como borrador que el desarrollador revisa y completa.
- Respuestas a preguntas frecuentes en turco: con una ventana de 1024 tokens, puede gestionar consultas cortas de QA o RAG sobre documentacion tecnica en turco, siempre que las respuestas se validen.
- Pruebas de concepto de planificacion con etiquetas think: util para investigar como modelos pequenos estructuran un plan breve antes de generar codigo, en experimentos academicos o de investigacion sobre razonamiento en SLM.
- Evaluacion de tokenizadores para turco: el modelo y su tokenizador BPE de 32.000 entradas sirven como referencia para medir eficiencia de tokenizacion en tareas de turco (chat, Python, matematicas).
- Despliegue en dispositivos edge: por su huella de memoria, puede integrarse en aplicaciones moviles o embebidas que requieran generacion de texto o codigo en turco sin GPU.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes:

| Modelo | Parametros | GSM8K-TR (500) | Turco QA/RAG (500) | Pureza turca | Velocidad (batch) |
|---|---:|---:|---:|---:|---:|
| OTAK-3 (familia) | 110M | 6,0% | 96,4% | 99,2% | 968,8 tok/s |
| SmolLM2-Instruct | 135M | 4,0% | 63,0% | 95,8% | 631,1 tok/s |
| Qwen 2.5-Instruct | 500M | 5,8% | 34,6% | 98,6% | 615,2 tok/s |
| TinyLlama-Chat | 1,1B | 5,0% | 51,2% | 86,0% | 779,7 tok/s |

Eficiencia del tokenizador (tokens por palabra):

| Modelo | Tokens/palabra | Ahorro de OTAK-3 |
|---|---:|---:|
| OTAK-3 (32k) | 1,50 | Referencia |
| Qwen 2.5 (0,5B-7B) | 2,65 | 43,4% menos |
| TinyLlama (1,1B) | 3,52 | 57,4% menos |
| Mistral v0.3 (7B) | 3,56 | 57,9% menos |
| SmolLM2 (135M) | 3,59 | 58,2% menos |

Benchmark oficial de la Universidad de Koç (CETVEL, `xnli_tr`, limite=200): OTAK-3 Uranyum (110M) obtiene 36,50%, frente a 33,50% de YTÜ COSMOS Turkish-GPT2 124M y 32,00% de SmolLM2 135M.

Nota: los resultados de GSM8K-TR (6,0%) son muy bajos en terminos absolutos y reflejan la limitacion de un modelo de 110M en razonamiento matematico. Los datos de QA/RAG y velocidad provienen del propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (~220 MB de pesos) y aproximadamente 113 MB en GGUF Q8_0; el consumo total depende del runtime y del contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo esta pensado para ejecutarse en CPU y dispositivos moviles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM` y `AutoTokenizer`), llama.cpp / llama-cpp-python con el GGUF Q8_0, y teoricamente cualquier runtime compatible con Llama y GGUF (Ollama, TGI). La model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: el autor reporta 968,8 tokens/s en modo batch para la familia OTAK-3 de 110M, frente a 631,1 tok/s de SmolLM2-Instruct 135M y 615,2 tok/s de Qwen 2.5-Instruct 500M en su propio benchmark. No se especifica el hardware empleado para esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---|---|---|
| OTAK-3 Coder 110M | 110M | 1024 | Apache-2.0 | Turco | Hugging Face (safetensors + GGUF) |
| SmolLM2-Instruct 135M | 135M | No disponible en la informacion | No disponible en la informacion | Multilingue (no detallado) | Hugging Face |
| Qwen 2.5-Instruct 500M | 500M | No disponible en la informacion | No disponible en la informacion | Multilingue | Hugging Face |
| TinyLlama-Chat 1.1B | 1,1B | No disponible en la informacion | No disponible en la informacion | Ingles principalmente | Hugging Face |

En el benchmark del autor, OTAK-3 Coder 110M supera a estos tres modelos en QA/RAG en turco (96,4% frente a 63,0%, 34,6% y 51,2%) y en pureza turca (99,2% frente a 95,8%, 98,6% y 86,0%), con una ventaja menor en GSM8K-TR. Sin embargo, estos resultados proceden del propio autor y no de una evaluacion independiente, por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- Modelo experimental de 110M de parametros: el propio autor advierte que no es alternativa a modelos grandes y que puede cometer errores en preguntas factuales.
- Riesgo alto de alucinacion en tareas de conocimiento general y en razonamiento matematico (GSM8K-TR de solo 6,0%).
- Ventana de contexto muy limitada (1024 tokens), lo que restringe conversaciones multi-turno y documentos largos.
- Entrenado exclusivamente en turco: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye sin garantias y con responsabilidad del usuario sobre las salidas generadas.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: no hay evidencia de uso en produccion ni validacion de la comunidad.
- Los benchmarks publicados son del propio autor y no han sido verificados de forma independiente.
- La especializacion en Python limita su utilidad para otros lenguajes de programacion o tareas generales.
- El ajuste fino con datos verificados por AST y ejecucion no garantiza que el codigo generado sea correcto en todos los casos; se recomienda revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Berk-Bey/OTAK-3-Coder-110M
- Demo web: https://model.ybg13.com
- Desarrollador (YBG13): https://ybg13.com
- No se han encontrado otros enlaces (papers, repositorios o blogs) en la informacion proporcionada.
