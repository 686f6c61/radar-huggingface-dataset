# kiel2/Jotex

## Resumen
Jotex (identificado en la model card como Kiel-2-Jotex) es un ajuste fino del modelo Qwen2.5-1.5B-Instruct publicado por el usuario kiel2 en Hugging Face. Se distribuye como un modelo conversacional de generacion de texto de 1.500 millones de parametros, con pesos en formato safetensors y versiones cuantizadas en GGUF (Q8_0 y Q4_K_M), asi como un Modelfile para Ollama. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo hereda la arquitectura Transformer densa de Qwen2.5, con una ventana de contexto de 32.768 tokens segun las especificaciones del modelo base. Su relevancia practica radica en que ofrece una alternativa ligera y desplegable en hardware de consumo, orientada a tareas conversacionales y de generacion de texto con requisitos de VRAM reducidos. La model card no documenta detalles sobre el dataset de ajuste fino ni sobre el proceso de entrenamiento especifico aplicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; safetensors en precision original |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
Jotex se basa en Qwen2.5-1.5B-Instruct, un Transformer denso con atencion por ventanas deslizantes y atencion completa combinadas, normalizacion RMSNorm y activacion SwiGLU, segun la arquitectura publicada de la familia Qwen2.5. El ajuste fino se realizo con Unsloth, segun indica la model card, y posteriormente se convirtio a formato GGUF. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base.

La model card menciona que el entrenamiento fue "2x faster" gracias a Unsloth, pero no detalla hiperparametros, duracion, ni el objetivo del ajuste (por ejemplo, si se trato de un fine-tuning instructivo, de estilo, o de dominio especifico). Tampoco se documentan innovaciones tecnicas propias del autor mas alla del uso de Unsloth para el ajuste y la conversion a GGUF.

## Capacidades
- Generacion de texto conversacional en formato multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en lenguaje natural.
- Generacion de codigo y resolucion de problemas matematicos sencillos, dentro de las capacidades del modelo base de 1.5B.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen2.5-Instruct.
- Capacidades multilingues heredadas del modelo base (Qwen2.5 soporta chino, ingles y otros idiomas), aunque la model card no las enumera.
- Ejecucion local mediante llama.cpp (llama-cli) y Ollama, con soporte de plantilla Jinja (`--jinja`).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso
- Asistente conversacional local en equipos de sobremesa: el modelo puede ejecutarse con llama.cpp u Ollama en GPU de consumo, gestionando conversaciones multi-turno con la ventana de contexto de 32.768 tokens del modelo base.
- Generacion de codigo en entornos con recursos limitados: al heredar el soporte de tool calling de Qwen2.5-Instruct, puede integrarse en editores o scripts de automatizacion para autocompletado y explicacion de codigo.
- Prototipado rapido de chatbots: la disponibilidad de un Modelfile de Ollama y de pesos GGUF Q4_K_M permite desplegar un asistente funcional en minutos sin infraestructura de servidor.
- Clasificacion y extraccion de informacion de textos: el modelo puede usarse para tareas de etiquetado, resumen y extraccion estructurada en pipelines de procesamiento de documentos.
- Educacion y tutoria basica: con 1.5B de parametros y contexto largo, es adecuado para responder preguntas y mantener dialogos de apoyo en aplicaciones educativas desplegadas en local.
- Automatizacion de tareas de oficina: generacion de borradores de correos, resumenes de reuniones y reformulacion de textos en flujos internos donde no se requiere un modelo de gran escala.
- Evaluacion comparativa de ajustes finos: al ser un fine-tuning de Qwen2.5-1.5B-Instruct, sirve como caso de estudio para medir el impacto de ajustes ligeros con Unsloth frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB en GGUF Q4_K_M (pesos de ~0.9 GB mas overhead de contexto), alrededor de 1.7 GB en Q8_0 y aproximadamente 3 GB en safetensors en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones GGUF; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli con `--jinja`), Ollama (Modelfile incluido), transformers con safetensors, y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jotex (kiel2) | 1.5B | 32.768 tokens (heredado) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face / Meta |
| Gemma 2 2B Instruct | 2.6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face / Google |

Jotex es un ajuste fino de Qwen2.5-1.5B-Instruct, por lo que comparte arquitectura, contexto y licencia con el modelo base. Frente a Llama 3.2 1B y Gemma 2 2B, ofrece una licencia Apache 2.0 mas permisiva que las licencias comunitarias de Meta y Google, aunque con menor contexto que Llama 3.2 1B y menor tamano que Gemma 2 2B.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al heredar de Qwen2.5-1.5B-Instruct, es previsible que presente sesgos similares a los del modelo base.
- Riesgo de alucinacion: propio de un modelo de 1.5B de parametros; la precision factica sera inferior a la de modelos de mayor tamano.
- Limitaciones de contexto o idioma: la model card no enumera idiomas soportados; el contexto de 32.768 tokens es el del modelo base y no se ha verificado que el ajuste fino lo preserve completamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- Caveats para produccion: la model card es muy escueta y no documenta el dataset de ajuste, hiperparametros ni evaluaciones; el modelo tiene solo 1 like y 967 descargas, lo que sugiere un uso limitado y poca validacion comunitaria. La referencia a `kieltech-models/Jotex` en los comandos de ejemplo no coincide con el ID del repositorio (`kiel2/Jotex`), lo que puede causar confusion al desplegar. No se recomienda su uso en produccion critica sin evaluacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/kiel2/Jotex
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
