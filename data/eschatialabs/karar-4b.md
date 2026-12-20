# eschatialabs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por Eschatia Labs, un laboratorio de investigacion en IA open source sin animo de lucro, y afinado a partir de internlm/Intern-Decision-4B. Su proposito no es la generacion de texto libre, sino la toma de decisiones estructurada: recibe un estado (texto de entrada), una pregunta y un conjunto de opciones etiquetadas, y devuelve la opcion mas probable junto con probabilidades calibradas. Esta disenado especificamente para turco, con soporte secundario de ingles, y se orienta a ejecucion local y en dispositivo.

El modelo destaca por incorporar calibracion y prediccion conforme en su salida, lo que lo hace adecuado para enrutamiento de tickets, triaje y clasificacion donde la incertidumbre importa. Segun la model card, alcanza un 96,8 % de precision en un conjunto de prueba turco retenido, con una puntuacion de Brier de 0,058, y una tasa de 19,0 % de "flips" ante instrucciones plantadas. Su licencia Apache 2.0 y su tamano compacto (archivo Q4_K_M de 2,71 GB) lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de internlm/Intern-Decision-4B, etiquetado como qwen3_5 en los tags) |
| Parametros totales | 4B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; pesos completos en safetensors |
| Idiomas soportados | Turco (principal) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos) y GGUF (builds separados) |

## Arquitectura y entrenamiento

Karar-4B es un fine-tuning de internlm/Intern-Decision-4B, un modelo de decision de 4B parametros. La model card lo etiqueta con el tag qwen3_5, lo que sugiere una base de la familia Qwen 3.5, aunque no se detalla la arquitectura interna ni si emplea mecanismos como atencion lineal o decodificacion especulativa. El modelo no esta pensado para generar texto libre, sino para producir una seleccion entre opciones etiquetadas con probabilidades calibradas, manteniendo un formato de "decision-token" que el backend de JevAlt preserva.

El entrenamiento se realizo sobre el dataset mertkayacs/jevalt-data, con un pipeline que genera ejemplos de decision etiquetados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la integracion de calibracion y prediccion conforme (conformal prediction), que permite obtener probabilidades fiables y una opcion "unknown" con abstenccion (abstain) para casos de baja confianza.

## Capacidades

- Clasificacion de texto y enrutamiento entre opciones etiquetadas con probabilidades calibradas.
- Toma de decisiones estructurada a partir de un estado, una pregunta y criterios definidos por el usuario.
- Preguntas de tipo si/no, puntuaciones ordenadas y opcion "unknown" con abstenccion.
- Razonamiento opcional (modo "reasoning" activable o desactivable).
- Soporte de tool calling y function calling a traves de la API Jev (endpoint /v1/systemone).
- Capacidades de agente y razonamiento multi-paso mediante la integracion con localdive, que ofrece al modelo una lista corta de acciones etiquetadas en cada paso.
- Capacidades multilingues limitadas a turco (principal) e ingles.
- Modo de decision con abstenccion para gestionar incertidumbre.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos (facturacion, soporte tecnico, ventas, cuenta) y devuelve el equipo mas probable con probabilidades calibradas, lo que permite automatizar el triaje con umbrales de confianza.
- Clasificacion de correos o mensajes entrantes: se usa para asignar categorias predefinidas a cada mensaje, aprovechando la calibracion para derivar a revision humana los casos con baja confianza.
- Control de calidad y revision: el modelo puede evaluar si una respuesta o accion cumple criterios definidos, devolviendo una decision si/no o una puntuacion ordenada.
- Agentes locales en dispositivo: integrado en localdive, el modelo actua como "modelo de decision" que elige la siguiente accion de una lista etiquetada en un solo paso, habilitando agentes totalmente locales y gratuitos.
- Filtrado y moderacion de contenido: clasificacion de textos en categorias de riesgo o conformidad con criterios predefinidos, con abstenccion ante casos ambiguos.
- Sistemas de triaje en atencion al cliente: gestion de conversaciones multi-turno donde el modelo decide la siguiente accion o el departamento adecuado, con la ventaja de ejecutarse en local sin costes de API.
- Automatizacion de flujos de trabajo con tool calling: el modelo puede elegir entre funciones o herramientas disponibles en un pipeline, integrándose en servidores locales mediante la API Jev.

## Benchmarks y rendimiento

| Metrica | Karar-4B | Kev-4B (comparativa de la model card) |
|---|---|---|
| Precision en turco (held-out) | 96,8 % | 87,1 % |
| Puntuacion de Brier | 0,058 | 0,214 |
| "Planted instruction flips" | 19,0 % | 36,0 % |
| Live test (4 oct 2026) | 113/130 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la model card y de un conjunto de prueba generado por el mismo pipeline que los datos de entrenamiento, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el build Q4_K_M ocupa 2,71 GB en disco y consume 3,03 GB de RAM en contexto de 4k.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070 o superiores, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M (2,71 GB) o pesos completos en GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp (via JevAlt server), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub, Transformers (backend hf de JevAlt), ModelScope y Kaggle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4B | no disponible (pruebas a 4k) | 96,8 % precision turca; Brier 0,058 | Apache 2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 87,1 % precision turca; Brier 0,214 | no disponible | mencionado en la model card |
| Deem-4B | no disponible | no disponible | no disponible | no disponible | mencionado como version para ingles en localdive |
| Wähler-4B | no disponible | no disponible | no disponible | no disponible | mencionado como version para aleman en localdive |

Los modelos comparables son las variantes del mismo proyecto JevAlt para otros idiomas (Deem-4B para ingles, Wähler-4B para aleman) y Kev-4B, que la model card usa como referencia. No se dispone de datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al estar entrenado principalmente en turco, puede tener sesgos derivados de la distribucion del dataset jevalt-data.
- Riesgo de alucinacion: el modelo esta disenado para clasificacion y decision, no para generacion de texto libre; su uso fuera de ese dominio no esta garantizado.
- Limitaciones de contexto o idioma: el soporte se limita a turco e ingles; el contexto maximo no se especifica, aunque las pruebas se realizaron a 4k.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base (internlm/Intern-Decision-4B) y del dataset de entrenamiento.
- Caveats para produccion: los resultados de precision (96,8 %) provienen de un conjunto de prueba generado por el mismo pipeline que los datos de entrenamiento, lo que puede sobreestimar el rendimiento en datos reales; la tasa de "planted instruction flips" del 19,0 % indica vulnerabilidad a instrucciones maliciosas o contradictorias; el recuento de parametros no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Karar-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.info
- Demo Emberwick: https://emberwick.mertkayacs.com
- Guia de ejecucion local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
