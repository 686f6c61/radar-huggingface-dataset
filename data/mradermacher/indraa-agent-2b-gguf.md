# mradermacher/Indraa-Agent-2B-GGUF

## Resumen

Indraa-Agent-2B es un modelo de lenguaje de 2.000 millones de parametros especializado en tool calling y function calling, desarrollado por Henil1 y distribuido en formato GGUF por mradermacher. Esta construido sobre una base Qwen 3.5 y ajustado mediante LoRA con Unsloth, orientado especificamente a casos de uso agenticos en hindi, hinglish e ingles.

El modelo aborda un nicho concreto: la generacion fiable de llamadas a herramientas en idiomas indicos, un area donde la mayoria de los modelos generalistas tienen un rendimiento limitado. Para ello se entreno con dos datasets: `Henil1/hindi-hinglish-tool-calling` (datos propios en hindi e hinglish) y `Salesforce/xlam-function-calling-60k` (60.000 ejemplos de function calling en ingles).

Su relevancia radica en que ofrece una alternativa ligera y cuantizable (desde 1,1 GB en Q2_K) para desplegar agentes que operen en hindi o hinglish en entornos con recursos limitados, con licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen 3.5, ajuste LoRA con Unsloth) |
| Parametros totales | 2.000 millones (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Hindi (hi), ingles (en); hinglish por los datos de entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen 3.5 y se ajusta mediante LoRA utilizando Unsloth, una tecnica que reduce el coste computacional del fine-tuning. El ajuste se orienta a tareas de tool calling y function calling, con especial enfasis en hindi e hinglish.

El entrenamiento combina dos fuentes de datos: `Henil1/hindi-hinglish-tool-calling`, un dataset propio con ejemplos de llamadas a herramientas en hindi e hinglish, y `Salesforce/xlam-function-calling-60k`, un corpus de 60.000 ejemplos de function calling en ingles. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona la presencia de ficheros mmproj (multi-modal supplement), lo que sugiere soporte para entrada multimodal, aunque no se detalla que modalidades cubre.

## Capacidades

- Generacion de texto en hindi, hinglish e ingles.
- Tool calling y function calling: generacion de llamadas estructuradas a funciones externas, entrenado especificamente para ello.
- Comportamiento agentico: soporte para razonamiento multi-paso orientado a agentes.
- Capacidad multimodal potencial: la presencia de ficheros mmproj en el repositorio GGUF indica soporte para entrada multimodal, aunque no se especifica que modalidades (probablemente vision).
- Conversacional: etiquetado como `conversational` en los tags del repositorio.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.

## Casos de uso

- Atencion al cliente en hindi e hinglish: el modelo puede gestionar conversaciones multi-turno y ejecutar acciones (consultar pedidos, modificar reservas) mediante tool calling, cubriendo un nicho linguistico poco atendido por modelos generalistas.
- Agentes de automatizacion para el mercado indio: integracion en flujos donde el usuario interactua en hindi o hinglish y el agente debe invocar APIs internas (banca, comercio electronico, soporte tecnico).
- Asistentes de voz con function calling: al ser un modelo de 2B cuantizable a 1,1-1,4 GB, puede desplegarse en dispositivos edge o servidores modestos para asistentes que necesitan invocar herramientas en tiempo real.
- Generacion de codigo de integracion con APIs: el modelo puede producir llamadas estructuradas a funciones a partir de descripciones en lenguaje natural, util para prototipado rapido de integraciones.
- Pipelines de agentes en produccion con recursos limitados: su tamano reducido permite ejecutar multiples instancias en una sola GPU consumer, adecuado para entornos de alta concurrencia con presupuesto de VRAM restringido.
- Evaluacion y prototipado de agentes multilingues: util como banco de pruebas para investigar el rendimiento de tool calling en idiomas indicos antes de escalar a modelos mayores.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q2_K y Q3_K_S (1,1 GB) permiten inferencia en CPU con llama.cpp, adecuado para aplicaciones de bajo trafico o pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 4,0 GB (f16) para los pesos; anadir margen para el contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M o superiores con holgura. Para f16 se recomienda al menos 6 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; las cuantizaciones Q2_K a Q4_K_S caben incluso en GPUs integradas o con 2-3 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM (si se convierte a safetensors), TGI, y cualquier runtime compatible con GGUF. El modelo base en safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 2B, se espera una latencia baja en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indraa-Agent-2B | 2B | No disponible | Tool calling en hindi/hinglish/ingles | Apache 2.0 | GGUF (mradermacher), safetensors (Henil1) |
| Qwen 2.5 3B | 3B | 32K (segun version) | Generalista multilingue | Apache 2.0 | Amplia (GGUF, safetensors) |
| Llama 3.2 3B | 3B | 128K | Generalista, tool calling | Llama 3.2 Community License | Amplia |
| Functionary (MeetKai) | 7B | 8K | Function calling en ingles | MIT | GGUF, safetensors |

Indraa-Agent-2B se diferencia de los generalistas por su especializacion en tool calling para idiomas indicos y su tamano reducido. Frente a Functionary, es mas ligero pero con menor contexto y sin datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con datos en hindi/hinglish e ingles, puede tener un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: no cuantificado; como modelo de 2B, el riesgo de generar llamadas a funciones inexistentes o con argumentos incorrectos es relevante y debe validarse en produccion.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto; el soporte se limita a hindi, hinglish e ingles. No hay datos sobre rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el modelo base Qwen 3.5 puede tener sus propias condiciones que deben verificarse.
- Caveats para produccion: no hay benchmarks publicados, lo que dificulta evaluar su fiabilidad frente a alternativas. El recuento de parametros no esta verificado. La presencia de ficheros mmproj sugiere multimodalidad pero no se documenta. Las cuantizaciones Q2_K y Q3_K tienen calidad reducida (segun la propia model card). No se dispone de informacion sobre el proceso de entrenamiento (tokens, RLHF/DPO).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Indraa-Agent-2B-GGUF
- Modelo base: https://huggingface.co/Henil1/Indraa-Agent-2B
- Dataset hindi-hinglish-tool-calling: https://huggingface.co/datasets/Henil1/hindi-hinglish-tool-calling
- Dataset xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Indraa-Agent-2B-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
