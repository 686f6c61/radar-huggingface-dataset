# Nanthasit/sakthai-coder-browser-lora

## Resumen

`sakthai-coder-browser-lora` es un adaptador LoRA desarrollado por Nanthasit que especializa el modelo `Qwen/Qwen2.5-Coder-1.5B-Instruct` como agente de automatizacion de navegador. El adaptador ensena al modelo base a emitir llamadas a herramientas estructuradas (JSON valido) para tareas web: click, scroll, busqueda, extraccion de contenido e interaccion con formularios. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no los pesos del modelo base, por lo que es necesario fusionarlo sobre Qwen2.5-Coder-1.5B-Instruct antes de la inferencia.

El proyecto forma parte de la familia SakThai, un conjunto de modelos y adaptadores centrados en tool calling y agentes web. La relevancia practica del adaptador reside en su huella reducida: el modelo base tiene 1.500 millones de parametros, lo que permite ejecutar el agente fusionado en hardware de consumo e incluso en CPU con cuantizacion GGUF Q4_K_M. El autor declara un resultado de 3/3 en una prueba interna de tool calling con llama.cpp en CPU.

Es importante senalar que la model card marca este repositorio como **archivado y obsoleto**: ha sido sustituido por `sakthai-coder-browser` (version fusionada) y se conserva solo por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 1,5B; el adaptador LoRA r=16 anade una fraccion no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M mencionado en la evaluacion interna; no se enumeran otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros orientado a generacion de codigo. La configuracion LoRA declarada es r=16, alpha=32, dropout=0,05 y rslora=true, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, todas las proyecciones de atencion y de la MLP.

El entrenamiento se realizo con TRL SFT (supervised fine-tuning) sobre dos conjuntos de datos: `Nanthasit/sakthai-coder-browser`, con 247 filas sinteticas de automatizacion de navegador, y `Nanthasit/sakthai-irrelevance-supplement`, un suplemento de preguntas irrelevantes orientado a que el modelo no invoque herramientas cuando no procede. El script de entrenamiento publicado es `scripts/train-sakthai-coder-browser.py`. No se documentan datos sobre numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de llamadas a herramientas (tool calling / function calling) en JSON estructurado para acciones de navegador: click, scroll, busqueda, extraccion e interaccion con formularios.
- Automatizacion web y control de navegador como agente de un solo paso o multi-paso.
- Generacion de codigo heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Modo conversacional con plantilla de chat instruct.
- Discriminacion de irrelevancia: el suplemento de entrenamiento busca evitar llamadas a herramientas ante consultas que no las requieren (el autor reporta 78,8% en preguntas no-call para el modelo hermano de 3B, no para este adaptador).
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de automatizacion web en entornos de测试: el modelo emite llamadas JSON a funciones de click, scroll o extraccion que un orquestador traduce a acciones de Playwright o Selenium, adecuado por su baja huella y su entrenamiento especifico en este dominio.
- Rellenado de formularios y busquedas guiadas: el adaptador genera la secuencia de tool calls para localizar campos, introducir texto y enviar, util en tareas repetitivas de back office.
- Extraccion de datos de paginas: el modelo decide que elemento extraer y devuelve el esquema en JSON, integrable en pipelines de scraping ligero.
- Prototipado rapido de agentes en portatil: con cuantizacion GGUF Q4_K_M corre en CPU segun la prueba interna del autor, lo que permite desarrollar y depurar sin GPU.
- Enrutado de consultas con deteccion de irrelevancia: gracias al suplemento de entrenamiento, puede actuar como primera capa que decide si una peticion requiere herramienta o respuesta directa.
- Evaluacion academica de adaptadores LoRA para tool calling: al publicarse el script de entrenamiento y los datasets, sirve como referencia reproducible para estudiar SFT de bajo coste sobre modelos de codigo.
- Generacion asistida de codigo de automatizacion: el modelo base aporta capacidad de codigo y el adaptador orienta la salida hacia el esquema de herramientas de navegador.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Notas |
|---|---|---|---|---|
| tool-calling | Prueba interna de navegador (`.eval_results/benchmark-20260731_071156.yaml`) | tool-calling-accuracy | 1,0 (100%) | 3/3 ensayos con llama.cpp GGUF Q4_K_M en CPU, 2026-07-31; devolvio llamada a herramienta de navegador, JSON valido y respuesta correcta. El propio autor marca `verified: false` en los resultados del model-index |

La muestra es de tres ensayos sobre una prueba interna no publicada, por lo que el resultado no es comparable con benchmarks externos como BFCL. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado: aproximadamente 3-4 GB en FP16/BF16 para 1,5B de parametros; en torno a 1-1,5 GB con cuantizacion GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente; tambien funciona en CPU con llama.cpp (el autor probo Q4_K_M en CPU).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en GPUs integradas modernas con cuantizacion agresiva.
- Opciones de despliegue: Transformers + PEFT (fusion con `merge_and_unload`), llama.cpp con GGUF, Ollama (el autor advierte que la fusion en runtime del adaptador depende del backend y recomienda el modelo hermano fusionado).
- Latencia y throughput estimados: no disponibles; solo se documenta la ejecucion en CPU con Q4_K_M sin metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| `sakthai-coder-browser-lora` | 1,5B (base) | LoRA adapter | 3/3 en prueba interna | Apache 2.0 | Archivado, sustituido |
| `sakthai-coder-browser` | 1,5B (base) | Fusionado (GGUF/Transformers) | No disponible | Apache 2.0 | Reemplazo recomendado |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B | LoRA adapter | BFCL v3 AST 65,6% | Apache 2.0 | Activo |
| `sakthai-context-3b-merged-v8.1` | 3B | Pesos completos | BFCL v3 AST 86,5% | Apache 2.0 | Activo, flagship |
| `sakthai-context-0.5b-merged-v8` | 0,5B | Pesos completos | BFCL v3 AST 47,6% | Apache 2.0 | Activo, edge |

Dentro de la familia SakThai este adaptador queda por detras del flagship en tool calling general; su nicho es la automatizacion web de tamano minimo. No se dispone de datos de comparacion con modelos externos de tamano similar.

## Limitaciones y advertencias

- **Repositorio archivado y obsoleto**: el autor recomienda usar `sakthai-coder-browser` (fusionado); este repositorio se mantiene solo por reproducibilidad y ha sido retirado de la coleccion de la familia SakThai.
- No incluye los pesos del modelo base: sin fusionarlo sobre Qwen2.5-Coder-1.5B-Instruct no es utilizable de forma directa.
- Entrenamiento con solo 247 filas sinteticas: la cobertura de dominios web y esquemas de herramientas puede ser muy limitada.
- El unico benchmark reportado es una prueba interna de tres ensayos en CPU; no hay validacion externa (BFCL u otros).
- Idioma limitado al ingles segun los metadatos.
- Riesgo de alucinacion en acciones de navegador: el JSON puede ser valido pero referirse a elementos inexistentes; se recomienda un orquestador con verificacion de resultados.
- El modo sin llamada a herramienta (cuando la peticion no requiere accion) no esta cuantificado especificamente para este adaptador.
- No se documentan sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el estado obsoleto desaconseja su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-coder-browser
- Script de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/scripts/train-sakthai-coder-browser.py
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub: https://github.com/beer-sakthai
- Reemplazo recomendado: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Variante 1.5B de herramientas: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
