# mradermacher/IteraCoder-0.8B-Adaptive-i1-GGUF

## Resumen

IteraCoder-0.8B-Adaptive-i1-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-0.8B-Adaptive, desarrollado por IteraCompute y cuantizado por mradermacher. Se trata de un modelo de lenguaje orientado a tareas de programacion y agentes de software (swe-agent), con capacidades declaradas de tool calling, function calling y razonamiento adaptativo. El modelo base se etiqueta como perteneciente a la familia qwen3.5, lo que sugiere una arquitectura derivada de Qwen, aunque la model card no detalla la arquitectura interna.

El modelo se distribuye bajo licencia Apache 2.0 y soporta los idiomas ingles y chino. Esta version concreta es un artefacto de cuantizacion: el repositorio contiene principalmente un fichero imatrix (0.1 GB) para generar cuantizaciones propias, mientras que las cuantizaciones estaticas completas se alojan en un repositorio separado. El modelo base fue ajustado mediante SFT y ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, segun los metadatos disponibles.

La relevancia de esta ficha es limitada en terminos de datos verificables: la model card del repositorio de cuantizacion es esencialmente una plantilla generica de mradermacher y no aporta informacion tecnica sustantiva sobre el modelo. Los datos de parametros disponibles (481.182 en safetensors) no son coherentes con la denominacion "0.8B" del nombre del modelo, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5 / qwen3_5) |
| Parametros totales | 481.182 segun safetensors (incoherente con la denominacion 0.8B; no disponible con certeza) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix en este repo; cuantizaciones estaticas en repo separado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Las etiquetas de la model card indican la familia qwen3.5 (qwen3_5), lo que apunta a una arquitectura transformer derivada de Qwen, pero no se confirma en la documentacion. Las etiquetas incluyen "multimodal" y "mtp" (multi-token prediction, presumiblemente), lo que sugiere capacidades de vision y decodificacion multi-token, aunque no se aportan detalles tecnicos.

En cuanto al entrenamiento, los metadatos indican que el modelo base fue ajustado con SFT y ORPO sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, y que se empleo LoRA (etiqueta "lora"). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineacion. La etiqueta "adaptive-reasoning" sugiere un modo de razonamiento configurable, pero no se documenta su funcionamiento.

## Capacidades

- Generacion de codigo y asistencia a tareas de programacion (etiqueta "coding").
- Agentes de software y resolucion de tareas de ingenieria (etiqueta "swe-agent").
- Tool calling y function calling (etiquetas "tool-use", "function-calling").
- Razonamiento adaptativo (etiqueta "adaptive-reasoning"), sin detalles sobre su implementacion.
- Capacidades multimodales segun etiquetas ("multimodal"), sin confirmacion en la documentacion.
- Soporte multilingue limitado a ingles y chino.
- No se dispone de informacion sobre thinking mode, audio u otras capacidades especiales.

## Casos de uso

- Asistencia a la programacion en editores: el modelo puede generar y completar codigo en ingles y chino, adecuado para entornos de desarrollo con soporte de esos idiomas.
- Automatizacion de tareas de agente de software: las etiquetas de swe-agent y tool-use sugieren su uso en pipelines que requieren invocar herramientas y ejecutar pasos multi-etapa.
- Integracion en pipelines de function calling: puede emplearse para enrutar llamadas a funciones en aplicaciones backend, aunque la falta de documentacion sobre el formato de tool calling limita su adopcion directa.
- Despliegue en entornos con recursos limitados: al ser un modelo pequeno (denominacion 0.8B) y ofrecerse en cuantizaciones de hasta 1 bit, es candidato para inferencia en CPU o GPUs de gama baja.
- Prototipado rapido de asistentes de codigo: su tamano reducido permite iterar rapidamente en local con llama.cpp u Ollama.
- Experimentacion con razonamiento adaptativo: para investigadores que quieran evaluar el comportamiento del modo adaptive-reasoning, aunque sin documentacion oficial de su funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de ~0.8B, las cuantizaciones Q4_K_M ocuparian del orden de 0.5 GB y las Q8 en torno a 1 GB, pero estos calculos son estimaciones generales y no datos confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, asi como en CPU.
- Cabe en GPU consumer: probablemente si, dado el tamano declarado, pero sin confirmacion oficial.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card del repositorio es una plantilla generica de cuantizacion y no documenta el modelo; la informacion tecnica es muy escasa.
- El dato de parametros en safetensors (481.182) es incoherente con la denominacion 0.8B; no debe tomarse como referencia fiable.
- Este repositorio contiene principalmente un fichero imatrix; las cuantizaciones estaticas completas estan en otro repositorio (mradermacher/IteraCoder-0.8B-Adaptive-GGUF).
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no puede descartarse.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: solo ingles y chino; el castellano no esta soportado oficialmente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- Las etiquetas "multimodal" y "mtp" no estan confirmadas ni documentadas; no deben asumirse capacidades de vision sin verificacion.
- Para produccion, la falta de documentacion sobre contexto, tool calling y modo de razonamiento supone un riesgo importante.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-0.8B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-0.8B-Adaptive-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
