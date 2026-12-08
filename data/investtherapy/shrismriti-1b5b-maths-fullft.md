# investtherapy/shrismriti-1b5b-maths-fullft

## Resumen

Shrismriti-1b5b-maths-fullft es un ajuste fino (fine-tuning) supervisado del modelo Qwen2.5-Math-1.5B-Instruct, desarrollado por el usuario investtherapy y publicado en Hugging Face. Se trata de un modelo de generacion de texto especializado en matematicas, entrenado con la libreria TRL mediante SFT (supervised fine-tuning) sobre el checkpoint instructivo de Qwen2.5-Math, que ya de por si esta orientado a la resolucion de problemas matematicos. El resultado es un modelo de 1.543.714.304 parametros (~1,5B) con arquitectura transformer decoder-only de la familia Qwen2.

El modelo hereda la base de Qwen2.5-Math-1.5B-Instruct, un modelo compacto disenado para razonamiento matematico y generacion de cadenas de pensamiento. El ajuste fino adicional busca adaptar ese comportamiento base a un dataset concreto de problemas matematicos (el nombre "soup_maths_output_fullft" sugiere un entrenamiento sobre una mezcla de datos de matematicas). Es relevante para quienes necesitan un modelo pequeno, desplegable en hardware modesto, especializado en tareas matematicas y con capacidad de generacion conversacional.

La ficha publica es muy escasa: no se detallan datos de entrenamiento, hiperparametros, licencia ni idiomas. El repositorio pesa 55,6 GB, lo que incluye pesos en safetensors y posiblemente checkpoints intermedios. Al ser un modelo derivado de Qwen2.5, hereda las capacidades y limitaciones de esa familia, pero el ajuste fino puede haber alterado su comportamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Math-1.5B-Instruct, tipicamente 32k en la familia Qwen2.5, pero no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,5B parametros, derivado de Qwen2.5-Math-1.5B-Instruct. La arquitectura Qwen2 emplea atencion con RoPE, normalizacion RMSNorm y sesgos QKV, y en la variante Math incorpora un entrenamiento orientado a razonamiento matematico con cadenas de pensamiento (chain-of-thought). El ajuste fino se realizo con TRL 0.29.1 sobre Transformers 5.26.0, PyTorch 2.15.0 y Datasets 5.2.0, mediante SFT (supervised fine-tuning) con el tag "sft" y "conversational".

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO adicional. El nombre del modelo ("soup_maths_output_fullft") sugiere un entrenamiento sobre una mezcla ("soup") de datos de salida matematica con fine-tuning completo (fullft, es decir, todos los parametros actualizados, no LoRA). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato de chat (roles user/assistant), segun el ejemplo de la model card.
- Razonamiento matematico y resolucion de problemas, heredado de Qwen2.5-Math-1.5B-Instruct.
- Generacion de cadenas de pensamiento (chain-of-thought) para problemas matematicos, si el ajuste fino lo preserva.
- Soporte de tool calling / function calling: no confirmado en esta ficha (la base Qwen2.5 lo soporta, pero el ajuste fino puede haberlo alterado).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles (la base Qwen2.5 es multilingue, pero no se documenta para este ajuste).
- Capacidad especial de "thinking mode": no documentada.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas paso a paso y explicar el razonamiento, adecuado para plataformas educativas que necesitan un modelo ligero y desplegable en GPU consumer.
- Generacion de problemas y soluciones matematicas: util para crear datasets sinteticos de entrenamiento o bancos de ejercicios con solucion razonada.
- Asistente de estudio en chat: al ser conversacional, puede mantener dialogos multi-turno sobre dudas matematicas, aunque la ventana de contexto efectiva no esta confirmada.
- Verificacion de pasos intermedios: puede emplearse para comprobar la coherencia de derivaciones matematicas en pipelines de evaluacion automatica.
- Prototipado rapido en investigación: su tamano (1,5B) permite experimentar con fine-tuning adicional o evaluacion en una sola GPU, sin necesidad de infraestructura grande.
- Integracion en entornos con recursos limitados: al caber en GPU consumer (ver seccion de hardware), es apto para demos locales, notebooks o entornos edge con requisitos de privacidad.
- Generacion de contenido educativo en castellano: solo si el modelo conserva capacidades multilingues de la base, lo cual no esta documentado; se recomienda validar antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~3,1 GB solo para pesos (1,54B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: ~1,6 GB para pesos; en 4 bits: ~0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para cuantizacion 4/8 bits, basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y similares; tambien en GPUs integradas o CPU con cuantizacion agresiva.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama (requiere conversion a GGUF, no publicada), TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera baja latencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shrismriti-1b5b-maths-fullft | 1,54B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-Math-1.5B-Instruct (base) | 1,54B | 32k (familia Qwen2.5) | Apache-2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Apache-2.0 | Hugging Face |
| DeepSeek-Math-1.3B | 1,3B | 4k | MIT (segun DeepSeek) | Hugging Face |

El modelo comparado mas directo es su base Qwen2.5-Math-1.5B-Instruct, que cuenta con licencia Apache-2.0 y documentacion completa. El ajuste fino no aporta informacion sobre mejoras medibles, por lo que la comparacion de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen2.5, puede heredar sesgos de los datos de preentrenamiento de esa familia.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos matematicos incorrectos o pasos invalidos, especialmente fuera de la distribucion del dataset de ajuste.
- Limitaciones de contexto e idioma: no confirmadas; el ajuste fino puede haber reducido la ventana de contexto efectiva o el multilingusimo de la base.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. Se recomienda contactar con el autor antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- El ejemplo de la model card usa `model="None"`, lo que indica una plantilla incompleta; la integracion real requiere indicar el ID del modelo.
- No se publican cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en llama.cpp/Ollama sin conversion manual.
- El peso del repositorio (55,6 GB) es desproporcionado para 1,5B parametros, lo que sugiere checkpoints intermedios o artefactos de entrenamiento; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/investtherapy/shrismriti-1b5b-maths-fullft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Documentacion de Qwen2.5: no disponible en la informacion proporcionada
- Paper de Qwen2.5-Math: no disponible en la informacion proporcionada
