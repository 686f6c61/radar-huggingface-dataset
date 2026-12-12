# inclusionAI/Qwen3.8-27B-UBTree

## Resumen

Qwen3.8-27B-UBTree-B16 es un modelo auxiliar de decodificacion especulativa (draft model) desarrollado por inclusionAI, la iniciativa de investigacion en IA open source de Ant Group. No es un modelo generativo autonomo: es un acelerador que se carga junto al modelo objetivo Qwen/Qwen3.8-27B y que propone continuaciones candidatas para que el modelo grande las verifique en paralelo. Su proposito es reducir la latencia de inferencia sin alterar la distribucion de salida del modelo objetivo.

Tecnicamente implementa UBTree, un metodo de tree speculative decoding que combina un borrador paralelo de cinco capas Transformer con un selector entrenable de bigramas. El borrador predice candidatos para varias posiciones futuras en una sola pasada y el selector estima la compatibilidad entre candidatos vecinos para ensamblar un arbol de verificacion. El checkpoint almacena 1.842 millones de parametros en BF16 (sin contar embeddings ni cabeza de salida, que se heredan del modelo objetivo).

Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal para abaratar la inferencia de modelos grandes en produccion, y UBTree reporta incrementos medibles de throughput frente a DFlash2 sobre el mismo modelo objetivo (hasta 1,108x en temperatura 1 y una longitud de aceptacion media de 6,548 tokens en decodificacion greedy). La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3UBTreeModel`: 5 capas Transformer de atencion completa (draft) + selector de bigramas entrenable |
| Parametros totales | 1.841.887.774 (1,842B), excluye embeddings y cabeza de salida del modelo objetivo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K en el perfil de servicio documentado |
| Tipos de cuantizacion | BF16 (pesos del checkpoint); no se documentan otras cuantizaciones |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen3.8-27B |
| Tamano de oculto | 5.120 |
| Cabezas de atencion / KV | 24 / 4 |
| Capas auxiliares del objetivo (zero-based) | 5, 19, 33, 47, 61 |
| Tamano de bloque del draft (B16) | 16, incluido el ancla |
| Top-k de candidatos | 64 por posicion de draft |
| Presupuesto de arbol por defecto | 64 nodos no raiz + 1 ancla (servicio: 32 nodos incluido el ancla) |
| Entrenamiento | Warm start desde DFlash + entrenamiento conjunto de backbone y selector |
| Libreria | sglang |
| Tamano del repo | 3,7 GB |

## Arquitectura y entrenamiento

El componente draft es un Transformer de cinco capas con atencion completa (24 cabezas de atencion y 4 cabezas KV, tamano de oculto 5.120) que consume caracteristicas auxiliares extraidas de las capas 5, 19, 33, 47 y 61 del modelo objetivo. En cada pasada paralela predice candidatos para varias posiciones futuras (top-k de 64 por posicion) y un selector de bigramas, entrenado de forma conjunta con el backbone, puntua la compatibilidad entre candidatos vecinos para construir un arbol de verificacion hasta el presupuesto de nodos solicitado. El modelo objetivo verifica el arbol y los tokens aceptados se anexan a la salida.

El entrenamiento parte de un warm start con DFlash y continua con entrenamiento conjunto del backbone y el selector, usando supervision nativa de arbol segun el paper. El checkpoint no incluye tokenizer, embeddings de tokens ni cabeza de lenguaje: esos componentes se cargan del modelo objetivo, por lo que el draft por si solo no puede prestar servicio de generacion de texto. El sufijo B16 designa el tamano de bloque del draft, que es independiente del presupuesto de arbol configurado en el servicio.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con arbol (tree speculative decoding) sobre Qwen3.8-27B.
- Propuesta paralela de candidatos en multiples posiciones futuras en una sola pasada del draft.
- Seleccion de ramas mediante puntuacion de bigramas entrenable.
- Verificacion exacta por parte del modelo objetivo, que preserva la distribucion de salida del modelo grande.
- Funcionamiento en modos de decodificacion greedy y con temperatura 1 (ambos con datos de benchmark).
- Integracion con SGLang mediante una build especifica del proyecto UBTree.
- Soporte de peticiones con modo de razonamiento xhigh-thinking del modelo objetivo.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades dependen exclusivamente del modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia sobre Qwen3.8-27B: el draft reduce el numero de pasos de decodificacion necesarios al aceptar varios tokens por ronda (longitud de aceptacion media de 6,548 en greedy), lo que se traduce en hasta 845 tok/s agregados en el perfil TP8 medido.
- Razonamiento matematico en produccion: en GSM8K y MATH-500 el modelo alcanza longitudes de aceptacion de 7,562 y 7,133 respectivamente en greedy, adecuado para pipelines que generan cadenas de razonamiento largas donde la latencia por token es critica.
- Generacion de codigo asistida: con HumanEval en 6,666 y MBPP en 6,175 de aceptacion (greedy), el draft acelera tareas de autocompletado y sintesis de codigo donde las continuaciones son predecibles.
- Evaluacion de modelos a gran escala: reduces el coste por problema en suites como AIME 2025 o LiveCodeBench, donde el throughput pasa de 650 a 830 tok/s (greedy) respecto a DFlash2.
- Despliegue multi-GPU con TP8: el perfil documentado (TP8, concurrencia 1, BF16, FA3, CUDA Graphs completas, contexto 16K) encaja en nodos de 8 GPU para servir Qwen3.8-27B con latencia reducida.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar metodos de tree drafting (UBTree frente a DFlash2) sobre un mismo modelo objetivo y mismos ajustes de servicio.
- Reduccion de coste energetico por token generado: al aceptar mas tokens por ronda de verificacion, disminuye el numero de pasadas completas del modelo de 27B, lo que rebaja el coste computacional por respuesta en cargas de trabajo de razonamiento largo.

## Benchmarks y rendimiento

Los resultados comparan UBTree (B16 / 32 nodos) frente a DFlash2 (B8 / 8 nodos) sobre Qwen3.8-27B, con TP8, concurrencia 1, BF16 y modo xhigh thinking. Cada celda muestra longitud de aceptacion efectiva / TPS (tok/s), con limite de salida de 8.192 tokens.

Temperatura = 1:

| Dataset | UBTree | DFlash2 |
|---|---:|---:|
| GSM8K | 6,030 / 719,73 | 4,635 / 623,79 |
| MATH-500 | 5,654 / 706,81 | 4,304 / 615,66 |
| AIME 2025 | 5,056 / 646,05 | 4,045 / 588,20 |
| HumanEval | 4,909 / 626,55 | 4,041 / 581,19 |
| MBPP | 5,289 / 667,28 | 4,237 / 603,54 |
| LiveCodeBench | 4,514 / 576,74 | 3,587 / 521,08 |
| Overall (670 problemas) | 4,943 / 626,90 | 3,931 / 565,67 |

UBTree alcanza 1,108x el throughput de DFlash2 en el agregado.

Decodificacion greedy:

| Dataset | UBTree | DFlash2 |
|---|---:|---:|
| GSM8K | 7,562 / 890,98 | 4,994 / 677,64 |
| MATH-500 | 7,133 / 926,78 | 4,599 / 676,14 |
| AIME 2025 | 6,230 / 830,40 | 4,318 / 650,52 |
| HumanEval | 6,666 / 882,16 | 4,580 / 683,21 |
| MBPP | 6,175 / 804,58 | 4,760 / 695,92 |
| LiveCodeBench | 5,523 / 736,15 | 3,866 / 582,52 |
| Media (6 datasets) | 6,548 / 845,18 | 4,520 / 660,99 |

La longitud de aceptacion se promedia sobre rondas de decodificacion e incluye el token raiz/bonus. Los resultados provienen de una unica ejecucion medida por dataset. No se publican resultados de benchmarks de calidad (MMLU, HumanEval como metrica de correccion, etc.) para el draft, ya que su funcion es acelerar sin alterar la salida del modelo objetivo.

## Requisitos de hardware

- El checkpoint draft ocupa 3,7 GB en BF16, pero debe cargarse junto al modelo objetivo Qwen3.8-27B, que domina los requisitos de memoria.
- Perfil de servicio documentado: TP8 (8 GPU), concurrencia 1, BF16, estados SSM en FP32, FA3, CUDA Graphs completas de decodificacion y contexto de 16K.
- GPU recomendadas: nodos de 8 GPU de clase datacenter (A100, H100 o equivalentes) para el perfil TP8. No se documenta un perfil de una sola GPU.
- No se confirma que quepa en GPU de consumo (RTX 4090 y similares) con el perfil documentado; el modelo objetivo de 27B y el TP8 sugerido apuntan a hardware de servidor.
- Despliegue: SGLang con la build especifica del proyecto UBTree (commit `329c30b65946a51c46c60bb197419cbf3c44ecf6` de la rama `xiaoqiu/ubtree_qwen38_recent`), instalada mediante `python scripts/install.py inference` en un entorno dedicado.
- Lanzamiento: `python scripts/serve.py qwen38-27b --target-model-path ... --draft-model-path ...`; el servidor escucha en `http://127.0.0.1:30000`.
- Throughput medido: hasta 626,90 tok/s de media a temperatura 1 y 845,18 tok/s en greedy (incluye prefill, thinking y respuesta) con TP8 y concurrencia 1.
- No se documentan requisitos de VRAM exactos ni latencia por peticion individual.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (greedy, media) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Qwen3.8-27B-UBTree-B16 | Draft de decodificacion especulativa | 1,842B (draft) | 16K (perfil) | 6,548 aceptacion / 845,18 tok/s | MIT | Hugging Face, requiere SGLang modificado |
| DFlash2 (referencia del paper) | Draft de decodificacion especulativa | no disponible | no disponible | 4,520 aceptacion / 660,99 tok/s | no disponible | no disponible |
| Qwen/Qwen3.8-27B (objetivo, sin draft) | LLM generativo | 27B (nominal) | no disponible | no disponible | no disponible | Hugging Face |

La comparacion relevante es frente a DFlash2 sobre el mismo modelo objetivo y mismos ajustes de servicio: UBTree mejora la longitud de aceptacion en todos los datasets medidos y el throughput agregado en 1,108x a temperatura 1. No se dispone de datos de otros metodos de decodificacion especulativa (EAGLE, Medusa, lookahead) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen3.8-27B no puede generar texto, ya que carece de tokenizer, embeddings y cabeza de lenguaje.
- Requiere una build especifica de SGLang del proyecto UBTree; no funciona con SGLang estandar ni con vLLM, llama.cpp, Ollama o TGI segun la documentacion disponible.
- El perfil de servicio documentado usa TP8 y concurrencia 1, lo que limita el despliegue a nodos multi-GPU y no aprovecha el batching concurrente.
- Solo se declaran idiomas zh y en; el rendimiento de aceptacion en otros idiomas no esta medido y podria degradarse.
- Los benchmarks provienen de una unica ejecucion por dataset, sin intervalos de confianza ni repeticiones.
- El contexto del perfil esta limitado a 16K; no se documenta comportamiento con ventanas mayores.
- Riesgo de sesgos y alucinacion: heredado del modelo objetivo, no del draft, que no altera la distribucion de salida si la verificacion es correcta.
- La licencia MIT del draft no exime de verificar la licencia y condiciones de uso del modelo objetivo Qwen3.8-27B para uso comercial.
- El repositorio incluye una imagen (`assets/ubtree_pipeline.png`) y el paper esta referenciado con arXiv:2609.39972; conviene validar la version final del paper antes de citar resultados en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Qwen3.8-27B-UBTree
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del proyecto UBTree: https://www.inclusion-ai.org/ubtree
- Paper UBTree: https://www.inclusion-ai.org/ubtree/UBTree.pdf
- Paper en arXiv: https://arxiv.org/abs/2609.39972
- Codigo: https://github.com/inclusionAI/ubtree
- Guia de instalacion: https://github.com/inclusionAI/ubtree/blob/main/docs/installation.md
- Build de SGLang utilizada: https://github.com/AsaHIXx/sglang/tree/xiaoqiu/ubtree_qwen38_recent
- Web de inclusionAI: https://www.inclusion-ai.org/
- GitHub de inclusionAI: https://github.com/inclusionAI
- Perfil de inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
