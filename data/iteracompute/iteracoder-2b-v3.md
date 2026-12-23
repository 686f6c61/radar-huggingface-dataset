# IteraCompute/IteraCoder-2B-v3

## Resumen

IteraCoder-2B-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-2B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo, uso estructurado de herramientas (tool calling) y razonamiento adaptativo. El modelo mantiene la naturaleza multimodal del modelo base (pipeline image-text-to-text) y su cabeza de decodificacion especulativa Multi-Token Prediction (MTP), y aplica un post-entrenamiento en dos etapas: LoRA SFT seguido de ORPO con pares contrastivos de eficiencia de longitud.

Su propuesta principal es reducir el coste de los tokens de razonamiento (etiquetas think) en tareas directas —hasta un 55,6% en el nivel "fast"— sin degradar el razonamiento profundo en tareas de SWE o algoritmia. Segun la model card, el modelo mejora la precision global en un benchmark propio de 36 tareas del 36,1% al 58,3% respecto al modelo base, con una latencia media por peticion 1,33 veces menor.

Es relevante porque demuestra que es posible ajustar un modelo de 2B parametros para uso agente y de codigo preservando intactos los tensores de vision (297 tensores `model.visual.*`) y de MTP (15 tensores `mtp.*`), algo que los flujos estandar de `merge_and_unload().save_pretrained()` suelen eliminar silenciosamente. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (family Qwen3.5), con vision encoder y cabeza MTP de decodificacion especulativa |
| Parametros totales | 2B nominales (segun nombre del modelo y base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (4,24 GiB), NVFP4 (W4A16, checkpoint FP8), OCP MXFP4 (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (632 tensores, 4,24 GiB); GGUF para la variante MXFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit fijado `15852e8c16360a2fea060d615a32b45270f8a8fc`) y conserva su arquitectura completa: backbone de lenguaje transformer, vision encoder (`model.visual.*`, 297 tensores) y cabeza de decodificacion especulativa Multi-Token Prediction (`mtp.*`, 15 tensores). El ajuste se aplica exclusivamente sobre 150 proyecciones del backbone de lenguaje mediante LoRA con rango 16 y alpha 16, y los deltas se fusionan directamente sobre los shards safetensors originales para no perder los tensores de vision ni los de MTP. El resultado son 632 tensores totales en BF16 (4,24 GiB).

El post-entrenamiento es en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: 1445 ventanas de SFT seguidas de 505 pares contrastivos ORPO orientados a eficiencia de longitud. El objetivo del ORPO es penalizar cadenas de razonamiento innecesariamente largas en tareas sencillas manteniendo presupuestos de razonamiento quirurgicos en problemas de SWE y algoritmia. El modelo base emplea una plantilla de chat con `enable_thinking=True` por defecto, y el fine-tune actua sobre el cierre de las etiquetas think para que se emitan de forma adaptativa.

## Capacidades

- Generacion de codigo y resolucion de bugs de SWE con ejecucion de tests unitarios en subproceso.
- Uso estructurado de herramientas con esquema OpenAI (`<tool_call>`), con una precision del 91,7% en las 12 tareas de tool-use del benchmark del autor.
- Razonamiento adaptativo: cierre temprano de las etiquetas think en invocaciones de herramienta de un solo paso y razonamiento extendido en problemas con multiples restricciones.
- Razonamiento matematico y algoritmico cuantitativo (sistemas y algoritmos).
- Capacidad multimodal imagen-texto heredada del modelo base (vision encoder intacto).
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Capacidades de agente multi-paso orientadas a tareas de SWE.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Agente de resolucion de bugs en repositorios: el modelo puede recibir un issue, inspeccionar ficheros mediante tool calling y proponer parches que se validan ejecutando tests unitarios en subproceso, gracias a su entrenamiento especifico en tareas SWE con verificacion ejecutable.
- Asistente de codigo integrado en IDE: con 2B parametros y cuantizacion MXFP4 o NVFP4, puede desplegarse en estaciones de trabajo o en el borde para autocompletado y generacion de funciones con latencia baja (20,95 s de media por peticion en BF16 sobre el benchmark del autor, con margen de mejora al cuantizar).
- Pipeline de CI/CD con function calling: su precision del 91,7% en tool-use con esquema OpenAI permite invocar herramientas de build, lint o despliegue de forma fiable dentro de un flujo automatizado.
- Analisis de capturas y diagramas tecnicos: al conservar el vision encoder, puede procesar imagenes (capturas de error, diagramas de arquitectura) junto con texto para generar diagnosticos o codigo.
- Razonamiento matematico y algoritmico en entornos educativos o de analisis: la mejora de +58,3 puntos porcentuales en tareas de sistemas y algoritmia respecto al base lo hace adecuado para resolver problemas cuantitativos con presupuesto de razonamiento controlado.
- Chat de soporte tecnico multi-turno en ingles o chino: el modelo mantiene conversacion y puede combinar respuestas directas (con etiquetas think cerradas rapidamente) con consultas a herramientas cuando la consulta lo requiere.
- Evaluacion comparativa de modelos en investigacion: al ofrecer variantes BF16, NVFP4 y MXFP4 verificadas con SHA256SUMS, sirve como referencia reproducible para estudiar el impacto de la cuantizacion en modelos pequenos con vision y MTP.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark propio IteraCoder-36-Deterministic-Eval-v1 (36 tareas held-out, `do_sample=False`, `max_new_tokens=512`, `enable_thinking=True`):

| Metrica | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v3 | Cambio |
|---|---:|---:|---:|
| Precision global (36 tareas) | 36,1% | 58,3% | +22,2 pp |
| Tool-use estructurado (12 tareas) | 91,7% | 91,7% | +0,0 pp |
| Python ejecutable y bug-fix SWE (12 tareas) | 16,7% | 25,0% | +8,3 pp |
| Sistemas y algoritmia matematica (12 tareas) | 0,0% | 58,3% | +58,3 pp |
| Media de tokens think (todas las tareas) | 515,8 | 365,3 | -29,2% |
| Media de tokens think (nivel fast) | 394,7 | 175,4 | -55,6% |
| Media de tokens think (nivel deep) | 592,8 | 486,2 | presupuesto quirurgico |
| Latencia media por peticion | 27,95 s | 20,95 s | 1,33x mas rapido |

No se han publicado resultados en benchmarks estandar externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,24 GiB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8 GB de VRAM.
- Variantes cuantizadas: NVFP4 (W4A16, checkpoint FP8) y OCP MXFP4 (GGUF) reducen el peso a aproximadamente 1-2 GB, lo que permite ejecucion en GPUs consumer de gama media.
- GPUs recomendadas: A100, H100 o L40S para BF16 en produccion; RTX 4090 y RTX 3090 para BF16 con holgura; GPUs consumer con 8 GB o menos para las variantes cuantizadas.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores en BF16 y en tarjetas de 4-6 GB con MXFP4/NVFP4.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp u Ollama para la variante GGUF, vLLM o TGI para BF16 en servidor. No se indica compatibilidad explicita con vLLM o TGI en la informacion disponible.
- Latencia y throughput: latencia media por peticion de 20,95 s en BF16 sobre el benchmark del autor, con `max_new_tokens=512` y decodificacion determinista. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-2B-v3 | 2B | no disponible | Apache-2.0 | Fine-tune de Qwen/Qwen3.5-2B con vision y MTP preservados |
| Qwen/Qwen3.5-2B | 2B | no disponible | Apache-2.0 | Modelo base; 36,1% en el benchmark del autor frente a 58,3% |
| IteraCoder-2B-v3-FP8 | 2B | no disponible | Apache-2.0 | Variante NVFP4 W4A16 del mismo modelo |
| IteraCoder-2B-v3-GGUF | 2B | no disponible | Apache-2.0 | Variante OCP MXFP4 en formato GGUF |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, otros fine-tunes de codigo de 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark IteraCoder-36-Deterministic-Eval-v1 es propio del autor y consta de solo 36 tareas; los resultados deben interpretarse con cautela y no sustituyen evaluaciones independientes.
- El modelo solo soporta ingles y chino; no hay garantia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del modelo base sin verificarla.
- Riesgo de alucinacion en generacion de codigo y en tool calling fuera de los esquemas entrenados; conviene validar con ejecucion de tests en produccion.
- La preservacion de los tensores MTP y de vision depende de usar los shards safetensors del repositorio; recargar y reguardar con `merge_and_unload().save_pretrained()` puede eliminarlos.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-2B y del dataset de entrenamiento.
- Al ser un fine-tune sobre un modelo multimodal, el comportamiento en tareas de vision no se ha evaluado en el benchmark publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-v3-FP8
- Variante GGUF MXFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
