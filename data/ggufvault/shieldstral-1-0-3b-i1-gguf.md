# ggufvault/Shieldstral-1.0-3B-i1-GGUF

## Resumen

Shieldstral-1.0-3B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo mistralai/Shieldstral-1.0-3B, publicado por ggufvault. No es un modelo nuevo, sino una distribucion optimizada para inferencia local del modelo base de Mistral AI, generada con llama.cpp y perfiles de cuantizacion no lineal IQ* con proteccion de tensores de salida y embeddings en Q8_0. El modelo base deriva de mistralai/Ministral-3-3B-Base-2512 y se distribuye bajo arquitectura Mistral3ForConditionalGeneration.

El interes practico de esta ficha es que permite ejecutar un modelo de 3.429.006.336 parametros (3,85B segun la model card) en hardware de consumo, con soporte para Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y con plantilla de chat Mistral preparada para tool calling. La cuantizacion emplea un corpus de calibracion hibrido (bartowski_v6) que mezcla chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo.

La licencia Apache 2.0 y el soporte de ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino) lo convierten en una opcion razonable para prototipado y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer, familia Mistral 3) |
| Parametros totales | 3.429.006.336 (3,85B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors via mistralai/Shieldstral-1.0-3B) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral 3, etiquetada en los metadatos como Mistral3ForConditionalGeneration, lo que indica una implementacion de transformer con soporte para entradas multimodales en la clase de generacion condicional. El modelo base es mistralai/Shieldstral-1.0-3B, cuya ascendencia declarada es mistralai/Ministral-3-3B-Base-2512. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Esta distribucion concreta no anade entrenamiento: aplica cuantizacion GGUF con llama.cpp usando cuantizaciones no lineales IQ* y proteccion de tensores criticos (salida y embeddings en Q8_0) bajo el perfil sota_protect. La calibracion se realizo con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de preservar calidad en chat multi-turno, tool calling, razonamiento matematico y generacion de codigo. La plantilla de chat es la de Mistral (13.222 caracteres, compatible con --jinja) e incluye soporte para etiquetas think y para bloques de imagen ([IMG]) segun la plantilla Jinja embebida.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Mistral.
- Soporte de tool calling / function calling mediante el bloque [AVAILABLE_TOOLS] y [TOOL_CALLS].
- Razonamiento y matematicas, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions_18k_alpaca en la calibracion.
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Soporte de modo thinking mediante etiquetas think en la plantilla de chat.
- Soporte de bloques de imagen en la plantilla (tipo image/image_url), aunque no se detalla la capacidad multimodal efectiva del modelo base.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con motores vLLM y mistral-common.

## Casos de uso

- Asistente local de atencion al cliente: el modelo puede gestionar conversaciones multi-turno con system prompt y tool calling, integrado en Ollama o LM Studio, para entornos donde no se quiere enviar datos a la nube.
- Generacion de codigo en estaciones de trabajo: con cuantizacion IQ4_NL o IQ4_XS ocupa pocos GB y puede ejecutarse en una GPU de consumo, sirviendo como autocompletado o generador de scripts en editores con extension tipo Continue o similar.
- Agentes con llamadas a herramientas: la plantilla Mistral con [AVAILABLE_TOOLS] permite construir agentes que invocan funciones (busqueda, calculo, APIs internas) en flujos de varios pasos.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso en espanol, aprovechando el entrenamiento de calibracion con gsm8k.
- Traduccion y soporte multilingue: cubre ocho idiomas, adecuado para equipos que trabajan con documentacion en frances, aleman, italiano, portugues, neerlandes o chino.
- Prototipado de pipelines de IA en CI/CD: el formato GGUF y la compatibilidad con llama.cpp permiten pruebas reproducibles en contenedores sin GPU dedicada.
- Despliegue en portatiles o equipos sin GPU: las variantes IQ3_M reducen el peso lo suficiente para inferencia en CPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,1 GB en total, por lo que cada archivo GGUF individual sera sustancialmente menor. Como referencia orientativa para un modelo de ~3,4B parametros, las cuantizaciones IQ4 rondarian los 2 GB y las IQ3 alrededor de 1,5-2 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card.
- Cabe en GPU de consumo: si, al tratarse de un modelo de ~3,4B en GGUF con cuantizaciones IQ3/IQ4; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (tag vllm) y transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Shieldstral-1.0-3B-i1-GGUF | 3,429B | no disponible | apache-2.0 | GGUF (IQ*) | Cuantizacion iMatrix con proteccion de tensores |
| ggufvault/Shieldstral-1.0-3B-GGUF | 3,429B | no disponible | apache-2.0 | GGUF (K-quants) | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| mistralai/Shieldstral-1.0-3B | 3,429B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| mistralai/Ministral-3-3B-Base-2512 | ~3B | no disponible | no disponible | safetensors | Modelo base de la ascendencia declarada |

## Limitaciones y advertencias

- Al tratarse de una cuantizacion IQ3/IQ4, puede haber perdida de precision frente al modelo base en tareas sensibles (matematicas complejas, codigo largo).
- No se han publicado benchmarks especificos de estas cuantizaciones; el rendimiento real depende del perfil y del hardware.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de ~3B parametros; conviene validar salidas en produccion.
- La plantilla de chat incluye soporte de bloques de imagen, pero no se confirma la capacidad multimodal efectiva del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas aqui; conviene revisar la model card de mistralai/Shieldstral-1.0-3B.
- El repositorio tiene 0 likes y 1049 descargas en el momento de la consulta; es una publicacion reciente (creada el 2026-12-21) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Ascendencia declarada: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
