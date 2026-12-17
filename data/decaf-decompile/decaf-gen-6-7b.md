# Decaf-Decompile/decaf-gen-6.7b

## Resumen

Decaf-Gen-6.7b es un modelo de lenguaje de 6.740.512.768 parametros (aproximadamente 6.7B) especializado en descompilacion de codigo binario, desarrollado por Decaf-Decompile como parte del pipeline Decaf. El modelo parte del checkpoint base LLM4Binary/llm4decompile-6.7b-v1.6 y ha sido afinado para actuar como generador de candidatos de descompilacion a partir de codigo fuente ya decompilado con Ghidra.

Su funcion dentro del pipeline es producir candidatos de codigo C legible y funcionalmente equivalente al binario original, que posteriormente pueden ser evaluados y reordenados por los modelos ReRanker del mismo proyecto (Decaf-ReRanker-32b-stripped y Decaf-ReRanker-32b-unstripped). El modelo se entrena sobre un corpus combinado de binarios con y sin simbolos (stripped/unstripped) y detiene el entrenamiento en la mitad "stripped", correspondiente a la familia de checkpoints `*_stripped_stop` descrita en el paper de Decaf.

Es relevante porque aborda una tarea de ingenieria inversa tradicionalmente muy costosa (recuperar codigo fuente a partir de ejecutables) mediante un enfoque de generacion con modelos de lenguaje y busqueda/reranking, publicado en un contexto academico (USENIX) con repositorios de evaluacion abiertos (ExeBench, Juliet) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el tag `llama` de los metadatos del Hub) |
| Parametros totales | 6.740.512.768 (aproximadamente 6.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; no se listan variantes GGUF o cuantizadas) |
| Idiomas soportados | Codigo (tag `language: code`); no se declaran idiomas naturales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 13.5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 6.7B parametros de la familia Llama, cargado mediante `AutoModelForCausalLM` y `AutoTokenizer` de la libreria `transformers`. Se trata de un fine-tuning sobre `LLM4Binary/llm4decompile-6.7b-v1.6`, que a su vez es un modelo de la linea LLM4Decompile orientada a descompilacion de binarios.

El entrenamiento se realizo sobre un corpus fusionado de binarios stripped y unstripped, deteniendose en la mitad stripped (familia de checkpoints `*_stripped_stop` del paper de Decaf). No se proporcionan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal no reside en la arquitectura, sino en el uso del modelo como generador dentro de un pipeline de descompilacion con busqueda y reranking (Decaf), donde el modelo produce candidatos a partir de la salida de Ghidra y un modelo ReRanker de 32B selecciona los mejores.

## Capacidades

- Generacion de codigo C a partir de codigo decompilado por Ghidra (descompilacion asistida por LLM).
- Generacion de multiples candidatos de descompilacion para un mismo binario, pensada para alimentar un pipeline de busqueda y reranking.
- Razonamiento sobre codigo binario y estructuras de bajo nivel (funciones, control de flujo, llamadas).
- Soporte de generacion de texto autoregresiva estandar mediante `transformers` y compatibilidad con Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`).
- Integracion en el pipeline Decaf mediante vLLM (se mencionan `scripts/inference.py` y configuraciones `configs/post_rebuttal_experiments/ours_base_6.7b/`).
- Capacidades multilingues: no disponibles; el modelo esta orientado exclusivamente a codigo.
- Tool calling / function calling, modo thinking y vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Recuperacion de codigo fuente en ingenieria inversa: dado un binario sin simbolos, se ejecuta Ghidra para obtener una primera descompilacion y Decaf-Gen-6.7b genera candidatos de codigo C mas limpios y funcionalmente equivalentes, que luego se validan con el ReRanker y con conjuntos de prueba como ExeBench.
- Analisis de malware y vulnerabilidades: el modelo puede generar versiones legibles de funciones sospechosas para revision manual; el repositorio Decaf-Juliet-Funceval proporciona entradas de evaluacion de deteccion de vulnerabilidades sobre el benchmark Juliet.
- Auditoria de seguridad de software propietario: en escenarios donde no se dispone del codigo fuente, el pipeline permite reconstruir logica de negocio o rutinas criptograficas para revisiones de cumplimiento.
- Reconstruccion de codigo legado: para sistemas cuyo codigo fuente se ha perdido, el modelo ayuda a regenerar implementaciones equivalentes que sirven como base para reescrituras o documentacion tecnica.
- Generacion de candidatos para busqueda guiada: en el pipeline Decaf se generan varias descompilaciones por funcion y se seleccionan mediante el ReRanker de 32B; el modelo de 6.7B ofrece un equilibrio entre calidad y coste computacional frente a la variante de 22B.
- Investigacion academica en descompilacion: el modelo y sus repositorios asociados (Decaf-Test-Sets, Decaf-Juliet-Funceval) permiten reproducir experimentos de evaluacion sobre ExeBench y Juliet con configuraciones abiertas.
- Integracion en herramientas de analisis estatico: al ser compatible con TGI y vLLM, puede desplegarse como servicio de generacion que alimente pipelines de analisis de binarios en entornos de CI o laboratorios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona conjuntos de evaluacion asociados (Decaf-Test-Sets sobre ExeBench y Decaf-Juliet-Funceval sobre Juliet), pero no incluye cifras de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13.5 GB solo para pesos, mas memoria para el contexto y el runtime (del orden de 16-20 GB en total).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 7-8 GB; con cuantizacion de 4 bits: alrededor de 4-5 GB (estimaciones genericas para un modelo de 6.7B; no se proporcionan variantes cuantizadas oficiales).
- GPU recomendadas para produccion: A100 40GB/80GB, H100 o L40S para servir con vLLM o TGI con lotes concurrentes.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16/bf16 y en tarjetas de 8-12 GB si se cuantiza, aunque no se distribuyen pesos GGUF oficiales en la informacion disponible.
- Opciones de despliegue: `transformers`, vLLM (usado en el pipeline Decaf), Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`). No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decaf-Gen-6.7b | 6.7B | No disponible | Descompilacion (generador) | Apache 2.0 | Hugging Face (Decaf-Decompile/decaf-gen-6.7b) |
| LLM4Binary/llm4decompile-6.7b-v1.6 | 6.7B | No disponible | Descompilacion | No disponible en la informacion | Hugging Face (modelo base) |
| Decaf-Gen-1.3b | 1.3B | No disponible | Descompilacion (generador) | No disponible en la informacion | Hugging Face (decaf-usenix/Decaf-Gen-1.3b) |
| Decaf-Gen-22b | 22B | No disponible | Descompilacion (generador) | No disponible en la informacion | Hugging Face (decaf-usenix/Decaf-Gen-22b) |

La comparativa se limita a los modelos de la misma familia Decaf y al modelo base LLM4Decompile, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con alternativas externas.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en codigo y descompilacion; no debe esperarse un buen rendimiento en tareas generales de lenguaje natural.
- Riesgo de alucinacion en codigo: como todo LLM de generacion de codigo, puede producir funciones sintacticamente validas pero semanticamente incorrectas respecto al binario original; por eso el pipeline Decaf incorpora un ReRanker y evaluacion funcional.
- El entrenamiento se detiene en la mitad stripped del corpus, lo que puede introducir sesgos hacia binarios sin simbolos y un comportamiento suboptimo en binarios con simbolos.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de inferencia sobre funciones o binarios grandes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-16, por lo que no existe validacion comunitaria ni ecosistema de cuantizaciones verificadas.
- La model card original referencia el identificador `decaf-usenix/Decaf-Gen-6.7b` en el ejemplo de uso, mientras que el repositorio consultado es `Decaf-Decompile/decaf-gen-6.7b`; conviene verificar cual es el identificador canonico antes de integrarlo en produccion.
- La licencia declarada es Apache 2.0, permisiva para uso comercial, pero el modelo base LLM4Binary/llm4decompile-6.7b-v1.6 no tiene licencia documentada en la informacion disponible, lo que conviene comprobar antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Decaf-Decompile/decaf-gen-6.7b
- Modelo base: https://huggingface.co/LLM4Binary/llm4decompile-6.7b-v1.6
- Repositorio de release de Decaf (codigo y configuraciones): https://github.com/AlexShypula/decompile_search/tree/open-science
- Repositorios asociados mencionados en la model card: `decaf-usenix/Decaf-Gen-1.3b`, `decaf-usenix/Decaf-Gen-6.7b`, `decaf-usenix/Decaf-Gen-22b`, `decaf-usenix/Decaf-ReRanker-32b-stripped`, `decaf-usenix/Decaf-ReRanker-32b-unstripped`, `decaf-usenix/Decaf-Test-Sets`, `decaf-usenix/Decaf-Juliet-Funceval` (identificadores de Hugging Face; no se proporcionan URL completas en la informacion disponible).
