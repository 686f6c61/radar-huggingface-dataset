# kvsbmstu/DeepSeek-R1-Medical-COT

## Resumen

DeepSeek-R1-Medical-COT es un ajuste fino (fine-tuning) del modelo destilado DeepSeek-R1-Distill-Llama-8B, publicado por el usuario kvsbmstu en Hugging Face. El modelo parte de la version cuantizada en 4 bits de Unsloth (unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit) y se ha entrenado con la libreria Unsloth, que segun el autor permite un entrenamiento el doble de rapido. El nombre sugiere una especializacion en dominios medicos con cadenas de razonamiento (chain of thought, COT), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento empleado.

La relevancia de este modelo es limitada y experimental: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin resultados de evaluacion. Su interes principal radica en servir como ejemplo de ajuste fino de un modelo de razonamiento de 8B parametros sobre datos especializados, no como un modelo listo para produccion.

La arquitectura subyacente es la de Llama (transformer decoder-only) heredada de DeepSeek-R1-Distill-Llama-8B, con aproximadamente 8.000 millones de parametros, licencia Apache 2.0 y soporte declarado unicamente para ingles. El repositorio ocupa 0,7 GB, lo que es coherente con pesos cuantizados o con un conjunto parcial de pesos, no con un modelo completo en precision nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, destilado de DeepSeek-R1) |
| Parametros totales | ~8.000 millones (heredados del modelo base DeepSeek-R1-Distill-Llama-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 131.072 tokens) |
| Tipos de cuantizacion | el modelo base de partida esta en 4 bits (bnb-4bit); el repo contiene safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del destilado DeepSeek-R1-Distill-Llama-8B, que a su vez es un Llama 3.1 8B entrenado por DeepSeek mediante destilacion de las capacidades de razonamiento de DeepSeek-R1. La arquitectura es, por tanto, un transformer decoder-only clasico con atencion multi-cabeza estandar, sin mezcla de expertos ni atencion lineal. El ajuste fino se realizo con Unsloth y TRL, segun las etiquetas del repositorio, partiendo de la version pre-cuantizada en 4 bits de Unsloth.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la tecnica de ajuste (LoRA, QLoRA u otra). La model card se limita a indicar el modelo base, la licencia y la herramienta de entrenamiento. El sufijo "Medical-COT" del nombre sugiere datos medicos con trazas de razonamiento, pero es una inferencia no confirmada por la documentacion. Tampoco se documenta si se preservaron las etiquetas think del modelo base para el razonamiento explicito.

## Capacidades

- Generacion de texto en ingles con estilo de razonamiento paso a paso, heredado del modelo base destilado de DeepSeek-R1.
- Razonamiento multi-paso y cadenas de pensamiento (chain of thought), presumiblemente orientadas a dominios medicos segun el nombre del modelo.
- Generacion de codigo y matematicas basicas, como capacidades residuales del modelo base, aunque no se han evaluado tras el ajuste.
- Soporte de tool calling y function calling: no documentado; el modelo base Llama 3.1 lo soporta, pero no hay confirmacion de que se haya preservado.
- Capacidades de agente y razonamiento multi-turno: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card; el modelo base Llama 3.1 soporta ocho idiomas, pero el ajuste declara solo en.
- Capacidades especiales (vision, audio, modo thinking explicito): no documentadas.

## Casos de uso

- Prototipado de asistentes de razonamiento medico: el modelo puede generar explicaciones paso a paso sobre casos clinicos sinteticos o literatura, util para validar pipelines de razonamiento antes de invertir en modelos mayores. No debe usarse con pacientes reales sin validacion clinica.
- Investigacion sobre ajuste fino con Unsloth: sirve como referencia reproducible de como adaptar un destilado de DeepSeek-R1 de 8B a un dominio concreto con recursos modestos (una sola GPU consumer).
- Generacion de resumenes de articulos cientificos en ingles: el modelo puede condensar abstracts y extraer conclusiones, aprovechando su entrenamiento orientado a razonamiento.
- Educacion y simulacion de preguntas tipo test: util para generar preguntas de examen y explicaciones razonadas en ingles sobre temario biomedico.
- Extraccion de informacion estructurada de historiales clinicos anonimizados: el modelo puede transformar texto libre en campos estructurados, siempre con revision humana.
- Base para experimentos de destilacion adicional: al ser un ajuste de un destilado, puede servir como punto de partida para entrenar modelos mas pequenos con tecnicas de destilacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo parte de 4 bits, lo que permite estudiar la degradacion de calidad frente al modelo base en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion 4 bits (coherente con el tamano de 0,7 GB del repo si contiene pesos parciales o cuantizados); en FP16 serian necesarios unos 16 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 o superiores para FP16; cualquier GPU con 8 GB o mas para 4 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizacion 4 u 8 bits.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI (la etiqueta text-generation-inference esta presente).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Medical-COT | ~8B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Ajuste fino no documentado |
| DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 tokens | MIT (modelo original) | Ampliamente disponible | Modelo base, con benchmarks publicados |
| Llama 3.1 8B Instruct | 8B | 131.072 tokens | Llama 3.1 Community License | Muy extendido | Referencia generalista con tool calling |
| Qwen2.5-7B-Instruct | 7B | 131.072 tokens | apache-2.0 | Muy extendido | Alternativa generalista con buen multilingue |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, evaluacion y procedimiento: no es posible verificar la calidad ni la seguridad del ajuste.
- Riesgo elevado de alucinacion en dominio medico: un modelo de 8B ajustado sin validacion clinica puede generar afirmaciones plausibles pero falsas; no apto para uso clinico.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos demograficos, de genero o culturales.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que puede imponer condiciones adicionales; conviene revisar la cadena completa de licencias.
- Modelo practicamente sin adopcion (0 descargas, 0 likes): sin comunidad que reporte errores ni mejoras.
- El repositorio de 0,7 GB sugiere pesos parciales o cuantizados; verificar la integridad antes de desplegar.
- No se confirma la preservacion de las etiquetas think ni del formato de razonamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvsbmstu/DeepSeek-R1-Medical-COT
- Modelo base en Hugging Face: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo DeepSeek-R1-Distill-Llama-8B original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
