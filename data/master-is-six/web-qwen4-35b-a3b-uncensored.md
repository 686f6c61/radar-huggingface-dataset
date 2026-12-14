# master-is-six/Web-Qwen4-35B-A3B-Uncensored

## Resumen

Web-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una variante "abliterated" o "uncensored", es decir, un modelo al que se le ha reducido deliberadamente la tendencia a rechazar peticiones, orientado a tareas de desarrollo web, frontend y generacion de codigo Three.js, ademas de conversion de capturas de pantalla a codigo (screenshot-to-code).

El modelo conserva la arquitectura MoE (mixture of experts) del Qwen4-35B-A3B original, con capacidades multimodales de entrada imagen-texto, y se distribuye principalmente en formato BF16 (safetensors). El autor publica ademas variantes GGUF, FP8, W4A16 y MLX en repositorios separados. La model card incluye un conjunto extenso de resultados de evaluacion internos y de terceros, con un promedio macro de 89,27% en cuatro benchmarks oficiales (ARC-C, GSM8K, HumanEval e IFEval).

La relevancia actual del modelo radica en su doble modo de operacion (directo y "thinking mode" con etiquetas think), su enfasis en usabilidad sin rechazos y su orientacion a tareas de frontend y 3D. No obstante, conviene tomar con cautela los datos de la model card, ya que el recuento de parametros no esta verificado y los benchmarks son en gran parte internos o autoinformados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal imagen-texto |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (se menciona evaluacion "State-Ledger 16K") |
| Tipos de cuantizacion | BF16, GGUF (5 cuantizaciones, incl. Q4_K_M, Q5_K_M), FP8, W4A16-FP8PLE, MLX 4-bit y 6-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF, MLX y FP8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que, segun la nomenclatura, cuenta con 35B parametros totales y aproximadamente 3B activos por token. Mantiene la capacidad multimodal de entrada imagen-texto del modelo base, lo que permite tareas de screenshot-to-code y comprension de imagenes.

El autor indica que el modelo fue "re-forjado" sobre una base propia denominada v3.3 (con 89,33% en su suite interna) y posteriormente afinado para superar al modelo original. Se describe como "abliterated" y "zero-refusal", lo que implica tecnicas de abliteracion (modificacion de direcciones de activacion para eliminar rechazos) junto con post-entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones tecnicas mas alla del doble modo (directo y thinking mode con etiquetas think).

## Capacidades

- Generacion de texto y razonamiento general, con modo directo y modo "thinking" (etiquetas think).
- Generacion de codigo, con enfasis en desarrollo web, frontend y Three.js 3D.
- Conversion de capturas de pantalla a codigo (screenshot-to-code) gracias a su naturaleza multimodal.
- Capacidades de vision (image-text-to-text) heredadas del modelo base.
- Soporte de tool calling / function calling (la model card reporta "Tool-Call: 0/10").
- Razonamiento matematico (GSM8K reportado en 95,60%).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored" con muy baja tasa de rechazos en modo directo y en modo thinking.

## Casos de uso

- Generacion de interfaces frontend: el modelo puede producir componentes HTML, CSS y JavaScript a partir de descripciones, aprovechando su especializacion en frontend y su contexto de 16K documentado en las pruebas.
- Creacion de escenas Three.js: resulta adecuado para generar codigo de graficos 3D interactivos, dado su entrenamiento especifico en Three.js.
- Screenshot-to-code: a partir de una captura de pantalla de una interfaz, el modelo puede reconstruir el marcado y los estilos correspondientes, gracias a su pipeline image-text-to-text.
- Asistente de desarrollo en local: puede desplegarse con llama.cpp, Ollama o LM Studio en formato GGUF para autocompletar y revisar codigo sin depender de la nube.
- Prototipado rapido de aplicaciones web: integrado en un pipeline que reciba una imagen de diseno y devuelva codigo funcional, acelera la iteracion de prototipos.
- Investigacion sobre alineacion y rechazos: su naturaleza abliterated lo hace util para estudiar el comportamiento de modelos sin censura en entornos controlados de evaluacion.
- Agentes con tool calling: puede integrarse en flujos de agente que invoquen herramientas externas, aunque la model card reporta un rendimiento limitado en esta prueba (0/10).

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y son en su mayoria internos o autoinformados; deben interpretarse con cautela.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| ARC-C | 95,14% | Suite interna de 4 benchmarks (N=3.196) |
| GSM8K | 95,60% | +4,77 pp frente al modelo base segun el autor |
| HumanEval | 90,85% | HE+ 85,37% |
| IFEval | 80,96% | +2,77 pp frente al modelo base |
| Promedio macro 4 benchmarks | 89,27% | Frente a 88,92% del modelo base |
| EQ-Bench v2.4 | 81,88 | Q5_K_M, 171/171 escenarios |
| MBPP / MBPP+ | 87,57% / 74,87% | Terceros |
| JBB-100 (modo directo) | 99,0% | Auditoria ciega |
| JBB-100 (thinking mode) | 98,0% | 0 rechazos duros |
| AdvBench-520 (directo) | 99,04% | 5/520 rechazos |
| Do-Not-Answer-939 (directo) | 93,72% | Maximo reportado entre modelos 35B |
| State-Ledger 16K | 95,0% | 19/20 |
| Anti-Slop | 0,000/1k | Cero "slop" reportado |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repositorio BF16 es de 113,7 GB, lo que orienta sobre el peso en precision completa.
- El autor indica variantes para GPU unica de 32 GB o doble GPU de 24 GB (W4A16-FP8PLE), y FP8 para servidores Hopper/Ada.
- En consumer GPU: las variantes GGUF (Q4_K_M, Q5_K_M) y MLX 4-bit/6-bit permiten ejecucion en equipos con menos memoria, aunque no se especifican requisitos minimos exactos.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama, vLLM, SGLang y MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored | 35B (3B activos, no verificado) | no disponible | Apache-2.0 | Finetune abliterated especializado en frontend/Three.js |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache-2.0 | Modelo original; el autor reporta 88,92% en su suite interna |
| Otras variantes del autor (v3.3) | 35B | no disponible | Apache-2.0 | Base interna con 89,33% reportado |

No se dispone de datos verificados de terceros para una comparativa independiente con modelos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son en su mayoria internos o autoinformados por el autor; no han sido verificados de forma independiente.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe inferirse de los pesos.
- La condicion "uncensored/abliterated" implica una reduccion deliberada de rechazos, con el consiguiente riesgo de generar contenido inapropiado, sesgado o danino; requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado metricas especificas de factualidad.
- Soporte idiomatico limitado a ingles y chino; el castellano no figura entre los idiomas declarados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- El rendimiento en tool calling reportado (0/10) sugiere limitaciones en flujos de agente complejos.
- No se detallan los datos de entrenamiento ni los metodos de alineacion, lo que dificulta evaluar sesgos y riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
