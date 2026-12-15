# alphaedge-ai/gemma-3-270m-it-slv-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-slv-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario alphaedge-ai y optimizada para esloveno (codigo de idioma `sl`). El recorte se ha realizado mediante reduccion del vocabulario: se ha pasado de 262.144 tokens a 32.768 tokens, lo que reduce el numero total de parametros de 268.098.176 a 121.297.536 (un 54,76% menos) y el tamano del repositorio a unos 0,2 GB.

La tecnica de trimming, documentada por Hugging Face, elimina del vocabulario los tokens poco frecuentes en el idioma objetivo, manteniendo el resto de la arquitectura del modelo base intacta. El resultado es un modelo conversacional muy ligero, adecuado para despliegues con recursos muy limitados, pero que degrada su rendimiento fuera del esloveno porque los tokens eliminados ya no pueden representarse.

Es relevante ahora porque demuestra una via practica de comprimir modelos pequenos para idiomas concretos sin reentrenar, reduciendo huella de memoria y coste de inferencia en entornos edge o de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo `32768` del nombre alude al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (repo en safetensors; el modelo base admite cuantizacion estandar, pero no se detalla) |
| Idiomas soportados | esloveno (`sl`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only conversacional (ajustado con instrucciones). No se ha reentrenado: la unica modificacion es el recorte del vocabulario de 262.144 a 32.768 tokens, lo que elimina las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head) y reduce los parametros totales en un 54,76%.

El proceso de seleccion de tokens se apoya en un dataset de mineria de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, orientado al idioma esloveno. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el ajuste original; la model card solo remite al informe tecnico de Gemma 3 (arXiv:2503.19786) y al blog de introduccion a trimming.

## Capacidades

- Generacion de texto conversacional en esloveno, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del ajuste `-it` del modelo base, aunque limitados por el tamano de 270M.
- Generacion de codigo y matematicas basicas (capacidad residual del modelo base, no verificada en esloveno).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al esloveno; el propio autor advierte que el rendimiento en otros idiomas puede degradarse.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; es un modelo solo de texto.

## Casos de uso

- Asistentes conversacionales en esloveno en dispositivos edge: el modelo cabe en menos de 1 GB en fp32 y en unos cientos de MB cuantizado, por lo que puede ejecutarse en movil, Raspberry Pi o navegador para chat local en esloveno.
- Clasificacion y etiquetado de texto esloveno en pipelines de datos: su vocabulario reducido acelera la tokenizacion y reduce el coste de procesar grandes volumenes de documentos en esloveno.
- Generacion de respuestas cortas en formularios o chatbots de atencion al cliente en esloveno, donde la latencia y el coste importan mas que la profundidad de razonamiento.
- Prototipado rapido de aplicaciones NLP en esloveno: al cargar en transformers con `device_map="auto"` y ocupar 0,2 GB en disco, permite iterar en portatiles sin GPU dedicada.
- Filtrado y resumen extractivo de noticias o contenidos web en esloveno dentro de un pipeline de ingestion.
- Fine-tuning ligero (LoRA) para tareas especificas en esloveno: el modelo pequeno y el vocabulario compacto reducen el coste de adaptacion y el tamano de los adaptadores.
- Educacion e investigacion sobre tecnicas de trimming y compresion de vocabulario, comparando el comportamiento frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en esloveno, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (121M parametros x 4 bytes) mas overhead de activaciones; unos 0,25 GB en fp16/bf16 y menos de 0,15 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM, e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: `transformers` (soporte oficial en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en general cualquier runtime que cargue safetensors; para llama.cpp/Ollama seria necesario convertir a GGUF, no se proporciona ese formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-slv-32768 | 121.297.536 | 32.768 | no disponible | esloveno | Gemma Terms of Use |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible (familia Gemma 3) | multilingue | Gemma Terms of Use |
| Otros modelos trimmed de la misma familia (p. ej. variantes por idioma publicadas por la comunidad) | variable | 32.768 o similar | no disponible | idioma objetivo | Gemma Terms of Use |

Frente al modelo base, la variante trimmed reduce parametros un 54,76% y vocabulario un 87,50%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan analisis especificos para la version recortada.
- Riesgo de alucinacion: elevado por el tamano reducido (121M parametros) y por la falta de evaluacion publicada tras el trimming.
- Limitacion de idioma: el modelo esta pensado solo para esloveno; el autor advierte explicitamente de que puede rendir mal en otros idiomas porque se eliminaron tokens.
- Restricciones de licencia: se rige por los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: no hay benchmarks publicados que validen la degradacion real tras el recorte; conviene evaluar en el dominio concreto antes de desplegar.
- El sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la longitud de contexto; no confundir al configurar la inferencia.
- La model card no especifica la longitud de contexto soportada ni formatos de cuantizacion probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-slv-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
