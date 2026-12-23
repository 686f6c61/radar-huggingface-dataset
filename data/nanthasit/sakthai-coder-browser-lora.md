# Nanthasit/sakthai-coder-browser-lora

## Resumen

`sakthai-coder-browser-lora` es un adaptador LoRA (PEFT) que especializa el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` para actuar como agente de automatizacion de navegador. Desarrollado por el usuario Nanthasit dentro de la familia SakThai, ensena al modelo a emitir llamadas estructuradas a herramientas (tool calling) orientadas a tareas web: clic, scroll, busqueda, extraccion de contenido e interaccion con formularios.

El adaptador se distribuye como pesos safetensors de tipo LoRA (0,3 GB) y no incluye los pesos del modelo base, por lo que debe fusionarse con `Qwen2.5-Coder-1.5B-Instruct` antes de la inferencia. Su interes practico radica en que permite obtener un agente web funcional con un modelo de 1.500 millones de parametros, ejecutable en hardware de consumo.

El repositorio esta marcado como archivado y deprecado por el autor, sustituido por la variante fusionada `sakthai-coder-browser`. Se conserva unicamente por reproducibilidad y ha sido retirado de la coleccion oficial de la familia SakThai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-Coder-1.5B-Instruct); adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base Qwen2.5 admite cuantizacion GGUF (no especificada aqui) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05, rslora=true |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Libreria | peft |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros de la familia Qwen2.5 desarrollada por Alibaba. Sobre el se aplica un adaptador LoRA de rango 16 con alpha 32 y dropout 0,05, con `rslora=true` (variante de LoRA con escalado por rango) que afecta a las proyecciones de atencion y de las capas MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj).

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL. Los conjuntos de datos empleados son `sakthai-combined-v8`, `sakthai-combined-v11`, `sakthai-irrelevance-supplement` y `cycle-bench`. La model card indica que el objetivo es ensenar al modelo a emitir llamadas estructuradas a herramientas para tareas de automatizacion web (click, scroll, search, extract y formularios). No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y codigo sobre el modelo base Qwen2.5-Coder-1.5B-Instruct.
- Tool calling y function calling orientados a la automatizacion de navegador.
- Emision de llamadas estructuradas para acciones web: clic, scroll, busqueda, extraccion de contenido e interaccion con formularios.
- Comportamiento de agente web en tareas de navegacion multi-paso.
- Capacidad conversacional (el modelo base esta ajustado como instruct).
- Capacidad multilingue limitada: la model card declara unicamente ingles (en).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas web repetitivas: el adaptador puede emitir llamadas de clic, scroll y extraccion para recorrer paginas y recopilar datos, integrándose en un orquestador que ejecute las acciones en un navegador headless (por ejemplo Playwright o Selenium).
- Extraccion de contenido estructurado: dado un comando como extraer todos los encabezados H2 de una URL, el modelo genera la llamada de herramienta correspondiente y el orquestador devuelve el resultado.
- Rellenado de formularios: el modelo puede secuenciar llamadas de escritura y clic sobre campos de formulario en flujos de registro o consulta.
- Agente de busqueda web: genera llamadas de busqueda y seleccion de resultados para tareas de recuperacion de informacion.
- Prototipado de agentes en local: al ejecutarse sobre un modelo de 1.500 millones de parametros, permite experimentar con agentes web en GPU de consumo sin coste de API.
- Formacion e investigacion: las configuraciones LoRA y los datasets publicados permiten reproducir y extender el ajuste para estudiar tecnicas de SFT en tool calling.
- Integracion en pipelines de codigo: al estar construido sobre Qwen2.5-Coder, el modelo base conserva capacidad de generacion de codigo, util para generar scripts de automatizacion.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor en la model card:

| Tarea | Dataset | Metrica | Valor | Verificado | Fecha |
|---|---|---|---|---|---|
| tool-calling | cycle-bench | tool-calling-accuracy | 1,0 | true | 2026-08-01 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible. La cifra de 1,0 corresponde al conjunto cycle-bench del propio autor y debe interpretarse con cautela, ya que no procede de una evaluacion externa independiente.

La model card referencia, como contexto de familia, resultados externos de BFCL v3 Non-Live AST (1.240 filas) para otros modelos SakThai: 77,3 % para el 3B fusionado v6, 65,6 % para el adaptador 1.5B tools SFT v7 y 47,6 % para el 0.5B fusionado v8. No se proporciona la puntuacion BFCL de este adaptador concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3-4 GB para el modelo base de 1.500 millones de parametros mas el adaptador LoRA (que anade una fraccion minima).
- Con cuantizacion GGUF de 4 bits del modelo base fusionado: aproximadamente 1-1,5 GB de VRAM, apto para GPU de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM en FP16 (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 son sobredimensionadas para este tamano pero compatibles.
- Cabe en GPU de consumo: si, incluidas GPUs de gama media y modelos con 4-6 GB de VRAM.
- Opciones de despliegue: Transformers con PEFT (fusionar el adaptador con `merge_and_unload()`), llama.cpp y Ollama con el modelo base fusionado. La model card advierte que el soporte de fusion en tiempo de ejecucion del adaptador depende del backend y recomienda usar la variante fusionada para Ollama. Tambien se menciona Hugging Face InferenceClient con la variante fusionada `Nanthasit/sakthai-coder-browser`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Benchmark declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-coder-browser-lora (este) | 1,5B (base) + LoRA | Adaptador PEFT | No disponible | cycle-bench tool-calling accuracy 1,0 | Apache 2.0 | Archivado/deprecado |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | No disponible | BFCL v3 AST 65,6 % | No disponible en la informacion | Activo (recomendado por el autor) |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | No disponible | BFCL v3 AST 77,3 % | No disponible en la informacion | Activo (flagship de la familia) |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | No disponible | BFCL v3 AST 47,6 % | No disponible en la informacion | Activo |

El autor recomienda la variante fusionada `sakthai-coder-browser` como sustituta directa de este adaptador. No se dispone de datos de benchmarks comparables con modelos de otras familias (por ejemplo, otros agentes web basados en modelos de 1,5B) en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio archivado y deprecado: el autor lo marca como no mantenido y lo sustituye por `sakthai-coder-browser` (fusionado). No debe usarse en produccion nueva.
- No incluye los pesos del modelo base: es imprescindible descargar `Qwen/Qwen2.5-Coder-1.5B-Instruct` y fusionar el adaptador antes de la inferencia.
- Soporte idiomatico limitado: la model card declara unicamente ingles, lo que restringe su uso en castellano u otros idiomas.
- Riesgo de alucinacion: como modelo de 1.500 millones de parametros ajustado por SFT, puede generar llamadas a herramientas inexistentes o argumentos mal formados; se recomienda validacion estricta de esquemas en el orquestador.
- La unica metrica publicada (1,0 en cycle-bench) procede de un conjunto del propio autor y no ha sido verificada por terceros; no es representativa del rendimiento general.
- El despliegue en Ollama o llama.cpp requiere la variante fusionada, ya que el soporte de fusion dinamica de adaptadores LoRA varia segun el backend.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base Qwen2.5 conviene revisar tambien los terminos de la licencia del modelo base.
- No se documentan la longitud de contexto, el numero de tokens de entrenamiento ni la composicion exacta de los datasets, lo que dificulta evaluar su robustez fuera del dominio de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Variante fusionada sustituta: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Perfil del autor en GitHub: https://github.com/beer-sakthai
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset cycle-bench: https://huggingface.co/datasets/Nanthasit/cycle-bench
- Dataset sakthai-combined-v8: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v8
- Dataset sakthai-combined-v11: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v11
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
