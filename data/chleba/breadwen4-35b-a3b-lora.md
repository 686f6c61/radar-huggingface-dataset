# chleba/breadwen4-35b-a3b-lora

## Resumen

Breadwen4-35B-A3B (`v5.2`) es un adaptador LoRA de tipo PEFT desarrollado por el usuario chleba sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos y una tabla n-gram PLE de capa 2 de 20.000 millones de parametros. El adaptador se ha entrenado en una unica GPU RTX 5090 de 32 GiB de VRAM y esta orientado a tareas de razonamiento, generacion de codigo, tool calling y razonamiento 3D (Three.js, GLSL, Rust, CAD).

El modelo resuelve el problema de mejorar un modelo base MoE grande sin disponer de un cluster de entrenamiento: emplea SFT verificado on-policy con anclaje KL, GRPO on-policy con filtrado por dificultad (960 rollouts sobre 240 tareas), verificadores deterministas para GLSL y Rust, y un modulo JEPA desacoplado de verificacion de pasos de razonamiento (`INTACT-JEPA`) que permite poda temprana de prefijos con un ahorro declarado del 37,2 % en tokens. La relevancia actual radica en que demuestra que un ajuste fino de bajo rango (7,62 millones de parametros, unos 30 MB) puede fusionarse de forma exacta en el modelo base en BF16, GPTQ-Int4, GGUF, MLX o en un empaquetado NVFP4 denominado Basalt, manteniendo intactas las capacidades multimodales de vision.

El repositorio ocupa 0,2 GB e incluye el adaptador LoRA, dos modulos de verificacion JEPA en PyTorch (`intact_reasoning_jepa.pt` de 46 MB y `contrastive_jepa_verifier.pt` de 9,2 MB), codigo de referencia y los informes de evaluacion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion dispersa QSA y tabla n-gram PLE de capa 2; adaptador LoRA heterogeneo sobre expertos compartidos y capas QSA |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 7,62 millones de parametros |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, GPTQ-Int4, NVFP4 (empaquetado Basalt), GGUF, MLX |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (`adapter_model.safetensors`, `adapter_config.json`), mas ficheros `.pt` para los modulos JEPA |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, complementado con una tabla PLE (n-gram) de capa 2 de 20.000 millones de parametros y capas de atencion dispersa QSA. El adaptador LoRA es heterogeneo: rango 8 y alfa 16 sobre las 120 matrices MLP de expertos compartidos en BF16 (`layers.{0..39}.mlp.shared_expert.{gate,up,down}_proj`) y rango 24 y alfa 48 sobre las 40 matrices QSA en BF16 (`layers.{3,7,...,39}.self_attn.{q,k,v,o}_proj`), lo que suma 160 matrices y 7,62 millones de parametros. Segun la model card, la fusion es exacta en las 160 matrices sobre el empaquetado NVFP4 Basalt, y tambien sin perdida sobre BF16 completo, GPTQ-Int4, GGUF y MLX.

El entrenamiento combina SFT verificado on-policy con anclaje KL, GRPO on-policy con doble esfuerzo y filtrado por dificultad (960 rollouts en 240 tareas), y entrenamiento verificable en cuatro pilares (3D, Three.js, Chromium con vision y CAD) con verificadores deterministas para GLSL y Rust. Ademas, el paquete incorpora un verificador desacoplado (`sg(z)`) de capa intermedia que agrupa el pico semantico del modelo base en los bloques 4 a 6 (capas 19, 23 y 27) con regularizacion SIGReg de Epps-Pulley, un operador de razonamiento de 4 ranuras inspirado en `zju3dv/INTACT-JEPA` y una cabeza de reparabilidad de un turno. Este modulo habilita la poda temprana de prefijos Guarded-A, con una reduccion declarada del 37,2 % en tokens y del 44,6 % en tiempo de pared.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento y verificacion de pasos intermedios mediante los modulos JEPA.
- Generacion de codigo en Python, Rust y GLSL, con verificadores deterministas para los dos ultimos.
- Tool calling y function calling, con un resultado declarado de 93,3 % en BFCL.
- Razonamiento 3D y espacial: geometria solida, rotacion espacial, codigo de graficos 3D, Three.js y CAD.
- Capacidades multimodales de vision heredadas del modelo base, declaradas como 100 % intactas tras la fusion del adaptador.
- Contexto largo: resultados declarados de 81,2 % en LongBench v2 y 100 % en RULER.
- Capacidades multilingues: el modelo base las soporta, pero la informacion disponible no detalla la lista de idiomas del adaptador.
- Despliegue en una sola GPU de consumo (RTX 5090, 32 GiB) y fusion sin sobrecoste en tiempo de ejecucion.

## Casos de uso

- Generacion de codigo en produccion: el adaptador mejora tareas de programacion verificable (MBPP+ 87,5 %, HumanEval+ 90,2 %) y puede integrarse en pipelines de CI/CD con verificadores deterministas para Rust y GLSL, lo que permite validar automaticamente la salida antes de fusionar cambios.
- Asistentes de agentes con tool calling: con un 93,3 % en BFCL, el modelo es adecuado para agentes que encadenan llamadas a funciones y razonamiento multi-paso sobre APIs externas.
- Razonamiento 3D y generacion de escenas Three.js: el aumento declarado de 7,27 puntos en la suite 3D-55 (100 % en geometria solida, 73,3 % en rotacion espacial) lo hace util para herramientas que generan codigo de escena o CAD a partir de descripciones.
- Shaders GLSL y codigo Rust: los verificadores deterministas integrados permiten generar y validar shaders o modulos Rust en un bucle de auto-reparacion de un turno.
- Analisis de documentos financieros y legales: los resultados declarados en FinQA (67,0 %) y LegalBench (86,5 %) lo orientan a extraccion y razonamiento sobre documentacion profesional.
- Procesamiento de contexto largo: con 81,2 % en LongBench v2 y 100 % en RULER, es apto para resumen y preguntas sobre documentos extensos, siempre que se confirme la ventana de contexto del modelo base.
- Despliegue en una sola GPU de consumo: al caber en 32 GiB con cuantizacion GPTQ-Int4 o NVFP4, sirve para prototipado local y entornos de investigacion con un unico equipo.

## Benchmarks y rendimiento

Los datos provienen de la model card y se refieren a evaluaciones con graduacion determinista y sin juez LLM. La suite Matilda-24 comprende 2.396 tareas emparejadas.

| Benchmark | Base Qwen4-35B-A3B | breadwen4 v5.2 | Delta vs. base |
|---|---|---|---|
| Matilda-24 macro promedio (2.396 tareas) | 80,44 % | 80,61 % | +0,17 % (IC [-1,33, +1,69]) |
| Matilda-24 micro-all | 80,88 % | 81,39 % | +0,51 % (-2,1 % tokens) |
| Code & Tools (5 benchmarks, n=554) | 73,5 % | 77,2 % | +3,7 % |
| MBPP+ | 70,0 % (inferido del +17,5 %) | 87,5 % | +17,5 % |
| HumanEval+ | no disponible | 90,2 % | no disponible |
| BFCL | no disponible | 93,3 % | no disponible |
| Professional (3 benchmarks, n=296) | 81,5 % | 83,2 % | +1,7 % |
| FinQA | 62,0 % (inferido del +5,0 %) | 67,0 % | +5,0 % |
| LegalBench | 84,4 % (inferido del +2,1 %) | 86,5 % | +2,1 % |
| Instructions & Long Context (4 benchmarks) | 89,8 % | 89,9 % | +0,2 % |
| LongBench v2 | 77,0 % (inferido del +4,2 %) | 81,2 % | +4,2 % |
| RULER | no disponible | 100 % | no disponible |
| Maths (5 benchmarks, n=400) | 83,7 % | 83,0 % | -0,7 % |
| MATH-500 | 90,7 % (inferido del +2,0 %) | 92,7 % | +2,0 % |
| MGSM | 90,0 % (inferido del +1,1 %) | 91,1 % | +1,1 % |
| SciBench | 78,0 % (inferido del +4,0 %) | 82,0 % | +4,0 % |
| Reasoning (2 benchmarks, n=172) | 70,0 % | 64,6 % | -5,4 % |
| General-60 (estrictamente held-out) | 75,00 % | 83,33 % | +8,33 % |
| BBH Logic | no disponible | 100 % | no disponible |
| MMLU-Pro | 75 % (inferido del +10 %) | 85 % | +10 % |
| GPQA-Diamond | 50 % (inferido del +15 %) | 65 % | +15 % |
| Suite 5 GLSL+Rust | 67,5 % | 72,50 % | +5,0 % |
| Suite 3D-55 | 60,0 % | 67,27 % | +7,27 % |

Los valores marcados como "inferido" se han calculado restando el delta declarado en la model card al resultado de v5.2, ya que la cifra del modelo base no aparece de forma explicita en todos los casos. La model card tambien declara un AUROC de verificador zero-shot de 0,9060 y un AUROC de margen tangente contrastivo de 0,8860.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 requiere del orden de 70 GB o mas; en GPTQ-Int4 o NVFP4 Basalt cabe en 32 GiB. El adaptador LoRA anade unos 30 MB y los modulos JEPA unos 55 MB adicionales.
- GPU recomendadas: RTX 5090 (32 GiB) para el empaquetado cuantizado, que es el entorno de entrenamiento declarado; para BF16 completo se necesitan GPU de clase A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 5090 con cuantizacion. En tarjetas de 24 GiB no hay datos en la informacion disponible.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre el modelo base; la model card menciona fusion en BF16, GPTQ-Int4, GGUF, MLX y NVFP4 Basalt, lo que habilita llama.cpp y Ollama para GGUF, y vLLM o TGI para los formatos de precision completa o cuantizacion GPU.
- Latencia y throughput: 260 tokens por segundo declarados en el empaquetado Basalt NVFP4 sobre RTX 5090. La poda Guarded-A reduce el tiempo de pared un 44,6 % y los tokens un 37,2 % segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| breadwen4-35B-A3B v5.2 (LoRA) | 35B totales / 3B activos + LoRA 7,62M | no disponible | Matilda-24 80,61 %; General-60 83,33 % | Apache 2.0 | Hugging Face (107 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Matilda-24 80,44 %; General-60 75,00 % | no disponible | Hugging Face |
| breadwen4-35B-A3B v5.1 (tag anterior) | 35B totales / 3B activos + LoRA | no disponible | Matilda-24 80,75 %; GPQA-D 83,3 %; ZebraLogic 88,8 % | Apache 2.0 | mismo repositorio, tag `v5.1` |
| breadwen4-35B-A3B v4.1 (tag anterior) | 35B totales / 3B activos + LoRA | no disponible | no disponible | Apache 2.0 | mismo repositorio, tag `v4.1` |

No se dispone de datos de otros modelos de la misma categoria fuera del ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en la categoria de razonamiento cae 5,4 puntos respecto al modelo base (64,6 % frente a 70,0 % en 172 tareas); la model card lo senala como foco de la proxima version v5.3.
- Las categorias de matematicas y ciencia tambien retroceden ligeramente frente al modelo base (-0,7 % y -1,2 % respectivamente).
- El resultado global en Matilda-24 tiene un intervalo de confianza de [-1,33, +1,69], por lo que la mejora de +0,17 % no es estadisticamente concluyente.
- El adaptador depende del modelo base `Qwen/Qwen4-35B-A3B`; no es un modelo autonomo y requiere cargar el base o fusionar los pesos.
- Los modulos JEPA (`intact_reasoning_jepa.pt` y `contrastive_jepa_verifier.pt`) son componentes adicionales en PyTorch que no forman parte del adaptador PEFT y requieren codigo de integracion propio.
- La model card no detalla la lista de idiomas soportados ni la longitud de contexto, datos criticos para produccion.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; se heredan los del modelo base.
- Las cifras de benchmarks son autoinformadas por el autor y no se han verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B, que no aparece en la informacion proporcionada.
- El repositorio tiene 107 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio INTACT-JEPA citado en la model card: https://github.com/zju3dv/INTACT-JEPA
- Articulo referenciado en los tags: arXiv:2607.26056
- Informe de evaluacion Matilda-24 v5.2 (ruta dentro del repositorio): `results/MATILDA24_FULL_V5_2_REPORT.md`
- Manifiesto de publicacion (ruta dentro del repositorio): `release_manifest.json`
