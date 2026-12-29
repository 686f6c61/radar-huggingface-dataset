# Nanthasit/sakthai-coder-browser-lora

## Resumen

`sakthai-coder-browser-lora` es un adaptador LoRA publicado por Nanthasit (House of Sak) que convierte a `Qwen/Qwen2.5-Coder-1.5B-Instruct` en un agente de automatizacion de navegador. El adaptador ensena al modelo base a emitir llamadas a herramientas estructuradas para tareas web: hacer clic, desplazarse, buscar, extraer contenido e interactuar con formularios, con salida en JSON valido.

El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no el modelo base, por lo que es necesario fusionarlo con Qwen2.5-Coder-1.5B-Instruct antes de la inferencia. Se entreno con TRL SFT sobre 247 filas sinteticas del dataset `sakthai-coder-browser` mas un suplemento de irrelevancia. Por su tamano (1.500 millones de parametros en el modelo base) es una opcion de bajo coste para agentes web en CPU o GPU de consumo.

Es relevante ahora por su perfil de despliegue: el autor reporta una precision de tool calling del 100% en una sonda interna de tres ensayos con un GGUF cuantizado Q4_K_M sobre CPU. No obstante, el propio repositorio esta marcado como archivado y obsoleto, sustituido por la version fusionada `sakthai-coder-browser`, por lo que solo se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1,5B en el modelo base; rango LoRA r=16 sobre 7 modulos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF, usado en la sonda del autor); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en el hermano fusionado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre el transformer causal `Qwen2.5-Coder-1.5B-Instruct`, de 1.500 millones de parametros. La configuracion del adaptador es r=16, alpha=32, dropout=0,05 y rsLoRA activado, aplicado a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con TRL SFT a partir del script publicado `train-sakthai-coder-browser.py`.

Los datos de entrenamiento se componen de dos conjuntos publicados: `Nanthasit/sakthai-coder-browser` (247 filas sinteticas de automatizacion de navegador) y el suplemento `Nanthasit/sakthai-irrelevance-supplement`, destinado a que el modelo aprenda cuando no debe invocar una herramienta. No se documenta el numero de tokens de entrenamiento, la mezcla de datos ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna tecnica de atencion lineal, decodificacion especulativa u otra innovacion de inferencia.

## Capacidades

- Emision de llamadas a herramientas estructuradas para automatizacion de navegador (click, scroll, search, extract, interaccion con formularios).
- Generacion de JSON valido como formato de las llamadas a herramientas.
- Tool calling y function calling orientados a agentes web.
- Razonamiento multi-paso para encadenar acciones de navegacion en tareas de agente.
- Capacidad conversacional heredada del modelo base Instruct.
- Generacion de codigo, gracias a la base Qwen2.5-Coder-1.5B-Instruct.
- Deteccion de irrelevancia (aprendida con el suplemento) para evitar invocaciones espurias de herramientas.
- Manejo de contexto largo: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente web en CPU local: desplegado como GGUF Q4_K_M via llama.cpp u Ollama, el modelo puede ejecutar tareas de extraccion y navegacion sin GPU, con 1,5B parametros y 0,3 GB de adaptador.
- Automatizacion de pruebas de interfaz: el modelo emite llamadas JSON de click, form y extract integrables en un pipeline de pruebas end-to-end con Playwright o Selenium como ejecutor.
- Extraccion de datos estructurados de paginas: el modelo puede emitir llamadas de `extract` ante una URL o fragmento de DOM, devolviendo JSON util para un proceso posterior.
- Prototipado de chatops de navegacion: el modelo puede servir de backend conversacional para un asistente que traduzca instrucciones en lenguaje natural a acciones de navegador.
- Agente de bajo coste en entornos con restricciones de memoria: con un modelo base de 1,5B, puede convivir con otros servicios en una misma GPU de consumo o en una instancia CPU intensiva.
- Reproduccion de experimentos: por su licencia Apache 2.0 y publicacion de datasets y script de entrenamiento, es util como punto de partida reproducible para entrenar adaptadores LoRA de tool calling.
- Filtro de relevancia previo a invocar herramientas: el suplemento de irrelevancia permite usar el adaptador en un paso previo para descartar consultas que no requieren accion de navegador.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index:

| Tarea | Dataset | Metrica | Valor | Verificado | Fecha |
|---|---|---|---|---|---|
| tool-calling | Sonda interna de navegador (benchmark-20260731_071156.yaml) | tool-calling-accuracy | 1,0 (3/3 ensayos) | No (en el model-index de la ficha de informacion figura `verified: false`; en la model card aparece como `true`) | 2026-07-31 |

La sonda consistio en tres ensayos sobre llama.cpp con cuantizacion GGUF Q4_K_M en CPU; en los tres casos el modelo devolvio una llamada a herramienta de navegador, JSON valido y la respuesta correcta. No se han publicado resultados de benchmarks en la informacion disponible mas alla de este dato interno. No hay cifras de MMLU, HumanEval, GSM8K ni BFCL para este adaptador concreto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en FP16 para el modelo base de 1,5B mas los pesos del adaptador (0,3 GB en safetensors); el GGUF Q4_K_M reduce el pie a menos de 1 GB.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM para FP16; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100 (estos ultimos sobrados).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT (fusion del adaptador), llama.cpp con GGUF, Ollama (recomendado el hermano fusionado `nanthasit/sakthai-coder-browser-gguf`), vLLM (requiere fusionar antes).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor valida ejecucion en CPU con llama.cpp Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `Nanthasit/sakthai-coder-browser-lora` | 1,5B (base) | Adaptador LoRA | No disponible | Tool-calling 1,0 en sonda interna (3 ensayos, Q4_K_M CPU) | Apache 2.0 |
| `Nanthasit/sakthai-coder-browser` | 1,5B (base) | Fusionado GGUF / Transformers | No disponible | Sustituto oficial del adaptador; sin cifras en la informacion disponible | Apache 2.0 |
| `Nanthasit/sakthai-context-1.5b-tools-sft-v7` | 1,5B | LoRA | No disponible | BFCL v3 AST 65,6%; bench-v2 selection 90,6% | No disponible en la informacion proporcionada |
| `Nanthasit/sakthai-context-3b-merged-v8.1` | 3B | Pesos completos | No disponible | BFCL v3 AST 86,5%; bench-v2 selection 86,0% | No disponible en la informacion proporcionada |
| `Nanthasit/sakthai-context-0.5b-merged-v8` | 0,5B | Pesos completos | No disponible | BFCL v3 AST 47,6%; bench-v2 selection 84,4% | No disponible en la informacion proporcionada |

El adaptador es el mas pequeno de la familia en calidad de broker y esta marcado como archivado; los modelos hermanos (en especial `sakthai-context-1.5b-tools-sft-v7` y `sakthai-coder-browser` fusionado) son las alternativas recomendadas por el propio autor.

## Limitaciones y advertencias

- Repositorio archivado y obsoleto: los propios autores indican que ya no se mantiene y que ha sido sustituido por `sakthai-coder-browser` fusionado; se conserva solo por reproducibilidad.
- No incluye los pesos del modelo base: hay que fusionar el adaptador con `Qwen/Qwen2.5-Coder-1.5B-Instruct` antes de inferir.
- El entrenamiento se hizo sobre solo 247 filas sinteticas mas un suplemento de irrelevancia, lo que limita la generalizacion a dominios web no vistos.
- El benchmark publicado por el autor es una sonda interna de tres ensayos, sin verificacion externa; no hay cifras en benchmarks estandar como BFCL, MMLU o HumanEval.
- Unico idioma soportado: ingles. El castellano u otros idiomas no estan documentados.
- Longitud de contexto no documentada: cualquier tarea que requiera ventanas grandes (DOM extenso, historicos largos) debe validarse empiricamente.
- Riesgo de alucinacion en llamadas a herramientas: aunque el suplemento de irrelevancia lo mitiga, no se documentan tasas de falsos positivos en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion; no obstante, el estado archivado desaconseja su uso en produccion frente al modelo fusionado.
- No procede presumir todo el contexto de Qwen2.5-Coder-1.5B-Instruct en este adaptador sin datos explicitos del autor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-coder-browser
- Dataset suplementario: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Script de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/scripts/train-sakthai-coder-browser.py
- Coleccion SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor: https://huggingface.co/Nanthasit
- Repositorio GitHub: https://github.com/beer-sakthai
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- GGUF recomendado: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Sustituto fusionado: https://huggingface.co/Nanthasit/sakthai-coder-browser
