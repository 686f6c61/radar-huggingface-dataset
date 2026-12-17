# MINIISPICtm/WAI-Lite-Basic-1.5b

## Resumen

WAI-Lite-Basic-1.5b es un ajuste fino (finetune) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por MINIISPIC GROUP TM (usuario MINIISPICtm en Hugging Face). Se trata de un modelo de generacion de texto de 1.500 millones de parametros, orientado a inferencia local en dispositivos con recursos limitados, con soporte para ruso e ingles y capacidad para tareas de dialogo, generacion de texto y codigo sencillo.

El modelo hereda la arquitectura Qwen2.5 y se distribuye principalmente en formato GGUF con cuantizacion imatrix, lo que facilita su ejecucion con llama.cpp y Ollama. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se mantenga la atribucion a Alibaba Cloud como titular de los derechos del modelo base.

Su relevancia actual reside en ofrecer una alternativa ligera y de codigo abierto para despliegues en entornos con poca VRAM o CPU, con soporte nativo para ruso, un idioma menos cubierto por los modelos pequenos habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) |
| Parametros totales | 1.777.088.000 (1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (otras cuantizaciones no disponibles) |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.777 millones de parametros con atencion por cabezas agrupadas (GQA) y tokenizador BPE multilingue. El proceso de entrenamiento del modelo base incluye preentrenamiento masivo y ajuste con instrucciones y preferencias (RLHF/DPO), segun la documentacion publica de Qwen2.5.

WAI-Lite-Basic-1.5b es un finetune adicional sobre ese modelo base, orientado a tareas conversacionales y generacion de texto en ruso e ingles. No se han publicado detalles sobre el dataset de ajuste, el numero de tokens adicionales, ni si se aplico RLHF o DPO en esta fase de finetune. La cuantizacion GGUF con imatrix sugiere un proceso de cuantizacion calibrada para preservar la calidad en tamanos reducidos.

## Capacidades

- Generacion de texto en ruso e ingles.
- Conversacion multi-turno (pipeline conversational).
- Generacion de codigo sencillo.
- Ajuste a instrucciones heredado del modelo base Qwen2.5-1.5B-Instruct.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Inferencia local en dispositivos con recursos limitados.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno en ruso e ingles, adecuado para negocios que atienden a usuarios rusoparlantes en entornos con poca infraestructura, ejecutandose en CPU o GPU de gama baja.
- Asistente de escritorio offline: al distribuirse en GGUF y ser ejecutable con Ollama o llama.cpp, permite integrar un asistente conversacional local sin conexion a internet ni costes de API.
- Prototipado rapido de chatbots: su tamano de 1,5 B y su licencia Apache 2.0 facilitan pruebas de concepto y desarrollo iterativo en equipos con presupuesto reducido.
- Generacion de codigo auxiliar: puede asistir en tareas de codigo sencillo, como snippets o scripts basicos, dentro de editores o pipelines de desarrollo en local.
- Clasificacion y resumen de texto en ruso: util para procesar documentos o mensajes en ruso en entornos donde no se dispone de GPU dedicada.
- Educacion y experimentacion: adecuado para investigadores que necesitan un modelo pequeno, abierto y facil de ejecutar para estudiar tecnicas de finetune o cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en cuantizacion Q4, 2-3 GB en cuantizacion de mayor precision o en fp16 (estimacion basada en el numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien ejecutable en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/MINIISPICtm/WAI-Lite-Basic-1.5b`), llama.cpp (`llama-cli -hf MINIISPICtm/WAI-Lite-Basic-1.5b`), y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WAI-Lite-Basic-1.5b | 1,5 B | no disponible | ru, en | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | 32 K (segun documentacion de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | multilingue | Llama 3.2 Community | safetensors, GGUF |
| Gemma 2 2B | 2,6 B | 8 K | multilingue | Gemma Terms | safetensors, GGUF |

WAI-Lite-Basic-1.5b se diferencia de su modelo base por el finetune orientado a ruso e ingles y la distribucion en GGUF con imatrix. Frente a Llama 3.2 1B y Gemma 2 2B, es un modelo mas pequeno y con licencia Apache 2.0 mas permisiva que las licencias comunitarias de Meta y Google.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 1,5 B, la probabilidad de generar informacion incorrecta o inventada es alta, especialmente en tareas factuales o de razonamiento complejo.
- Sesgos conocidos: no se han documentado sesgos especificos; hereda los del modelo base Qwen2.5-1.5B-Instruct, que pueden incluir sesgos de genero, culturales o linguisticos.
- Limitaciones de idioma: solo se declaran ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la ficha del modelo; se desconoce si mantiene los 32 K del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribucion a Alibaba Cloud (Qwen2.5-1.5B-Instruct) y conservar los archivos LICENSE y NOTICE.
- Caveats para produccion: no se han publicado benchmarks ni evaluaciones de calidad; el modelo tiene muy pocas descargas (330) y un solo like, lo que indica una validacion comunitaria minima. No se recomienda su uso en produccion critica sin evaluacion previa.
- El finetune no documenta el dataset utilizado, lo que dificulta evaluar posibles sesgos o problemas de calidad introducidos en el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MINIISPICtm/WAI-Lite-Basic-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sitio del autor: https://miniispic.site
