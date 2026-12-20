# fjordcoder/printforge-cad-3b-sft

## Resumen

printforge-cad-3b-sft es un ajuste fino (SFT) del modelo Qwen/Qwen2.5-Coder-3B-Instruct, publicado por el usuario fjordcoder en Hugging Face. El nombre del repositorio sugiere una especializacion hacia tareas de CAD e impresion 3D ("printforge-cad"), aunque la model card no documenta el dataset de entrenamiento ni el dominio concreto de especializacion. El modelo se ha entrenado con TRL 1.20.0 mediante Supervised Fine-Tuning sobre hardware a100-large de Hugging Face Jobs.

Con aproximadamente 3.000 millones de parametros y una ventana de contexto heredada de la familia Qwen2.5 (no confirmada en la model card), el modelo esta pensado para despliegue en entornos con recursos limitados, donde un modelo de codigo especializado y ligero puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion. Su relevancia actual es limitada: el repositorio no tiene descargas ni likes, no especifica licencia ni idiomas, y la model card es una plantilla generada automaticamente por TRL sin informacion sobre datos, evaluacion o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | Aproximadamente 3.000 millones (3B, segun el nombre y el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior a traves de llama.cpp, AWQ, GPTQ, etc.) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen2.5-Coder-3B-Instruct, que emplea una arquitectura transformer decoder-only con atencion causal estandar. No se introducen cambios arquitectonicos respecto al modelo base; el ajuste se limita a los pesos. El entrenamiento se realizo con TRL 1.20.0 sobre hardware a100-large de Hugging Face Jobs, con Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales. El unico indicio sobre la especializacion es el nombre del repositorio ("printforge-cad"), que apunta a un ajuste orientado a generacion de codigo o descripciones relacionadas con CAD e impresion 3D, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Qwen2.5-Coder-3B-Instruct, orientado a generacion y comprension de codigo.
- Razonamiento y matematicas: capacidades basicas de razonamiento y resolucion de problemas matematicos heredadas del modelo base.
- Tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling; no se confirma que el ajuste SFT preserve esta capacidad de forma verificada.
- Agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no disponibles; el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste no documenta que idiomas conserva.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio. El nombre sugiere especializacion en CAD/impresion 3D, sin evidencia publicada.

## Casos de uso

- Generacion asistida de scripts de CAD: el modelo puede generar codigo para herramientas de diseno parametrico (OpenSCAD, CadQuery, FreeCAD) si el ajuste SFT se ha orientado a ese dominio, aprovechando su base en Qwen2.5-Coder.
- Automatizacion de pipelines de impresion 3D: generacion de archivos de configuracion, scripts de post-procesado o parametros de laminado en flujos automatizados.
- Asistente de codigo en entornos con recursos limitados: al tener 3B de parametros, puede desplegarse en GPU de consumo para autocompletado y generacion de codigo en IDE.
- Prototipado rapido de herramientas CAD: generacion de plantillas y snippets de codigo para validar ideas de diseno antes de invertir en herramientas comerciales.
- Educacion y documentacion tecnica: generacion de explicaciones y ejemplos de codigo para tutoriales de CAD e impresion 3D, con la cautela de que el modelo puede alucinar APIs.
- Evaluacion de ajustes finos: como caso de estudio de un SFT ligero sobre Qwen2.5-Coder-3B, util para investigadores que comparan tecnicas de fine-tuning con TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16/bf16 para 3B de parametros; aproximadamente 2-3 GB en cuantizacion 4-bit (GGUF Q4_K_M).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; GPUs con 4-8 GB (RTX 3060, RTX 4060) para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas con 4 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), y endpoints compatibles (el tag `endpoints_compatible` esta presente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| printforge-cad-3b-sft | ~3B | No disponible (base: 32K) | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-3B-Instruct | ~3B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 tokens | Licencia propia de DeepSeek | Hugging Face |

El modelo comparado mas directo es su propio modelo base, Qwen2.5-Coder-3B-Instruct, que ofrece licencia Apache 2.0 documentada y un contexto de 32.768 tokens. El ajuste printforge-cad-3b-sft no documenta mejoras medibles sobre el base, por lo que su ventaja solo podria justificarse si el dominio CAD/impresion 3D esta bien cubierto en el dataset de SFT.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste de Qwen2.5-Coder, hereda los sesgos del modelo base y del dataset de SFT, que no se describe.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; en generacion de codigo CAD puede inventar APIs o parametros inexistentes.
- Limitaciones de contexto o idioma: no documentadas; el contexto y los idiomas dependen del modelo base y del ajuste, sin verificacion publicada.
- Restricciones de licencia para uso comercial: la licencia no esta especificada en la model card, lo que impide confirmar si el uso comercial es permitido. Antes de produccion debe consultarse con el autor o verificar la licencia del modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, la model card es una plantilla automatica de TRL sin informacion de evaluacion, y no hay evidencia de calidad del ajuste. No se recomienda su uso en produccion sin una evaluacion propia.
- El campo `licence: license` de la model card es un marcador de plantilla y no constituye una licencia valida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjordcoder/printforge-cad-3b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
