# Nanthasit/sakthai-coder-browser

## Resumen

SakThai Coder Browser es un ajuste fino (SFT) de Qwen2.5-Coder-1.5B-Instruct orientado a la automatizacion de navegador web mediante llamadas a herramientas. Lo desarrolla el usuario Nanthasit dentro de la familia de modelos SakThai, y su proposito es emitir bloques `<tool_call>` en XML/JSON con acciones como `browser_navigate`, `browser_click` o `browser_type` para que un framework de automatizacion ejecute la interaccion con la pagina. Con 1.543.714.304 parametros, es un modelo pequeno pensado para ejecucion en CPU o GPU de gama baja.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles. Su relevancia practica esta condicionada por un aviso critico del propio autor: los pesos fusionados del repositorio estan corruptos por un merge defectuoso de LoRA (los 84 tensores de sesgo en las proyecciones de atencion son distintos de cero cuando Qwen2 los inicializa a cero). Las pruebas internas dieron 0 llamadas a herramienta y 0 JSON valido, por lo que el repositorio se declara no desplegable hasta una nueva fusion y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion completa y sesgos en proyecciones de atencion |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (variante publicada); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 1.5B parametros y sesgos en las proyecciones de atencion inicializados a cero. Sobre esa base se aplico un ajuste fino supervisado (SFT) con datos propios del autor, fusionando despues el adaptador LoRA en los pesos completos. Los datasets declarados en la model card son Nanthasit/sakthai-combined-v8, Nanthasit/sakthai-combined-v11, Nanthasit/sakthai-irrelevance-supplement y Nanthasit/cycle-bench; no se especifica el numero de tokens ni la composicion detallada.

La innovacion tecnica declarada es el formato de salida: el modelo emite etiquetas `tool_call` con un objeto JSON que contiene `name` y `arguments`, disenado para frameworks de automatizacion de navegador. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Segun el autor, el merge de LoRA corrompio los sesgos de las proyecciones de atencion, lo que invalida el comportamiento esperado en inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y comprension de codigo, heredada de la base Qwen2.5-Coder.
- Llamada a herramientas mediante etiquetas `tool_call` con JSON: `browser_navigate`, `browser_click`, `browser_type` y extraccion de contenido.
- Automatizacion de navegador: navegacion multi-paso, clic en elementos por selector, escritura en campos y lectura de contenido.
- Razonamiento multi-paso orientado a agentes web (segun los ejemplos de la model card).
- Capacidad multilingue: no disponible; solo ingles declarado.
- Modo de razonamiento explicito, vision o audio: no disponibles.

## Casos de uso

- Agentes de automatizacion web: el modelo emitiria llamadas `browser_navigate` y `browser_click` que un framework como Playwright o Selenium ejecutaria, permitiendo flujos de navegacion multi-paso. Adecuado por su tamano reducido para entornos con recursos limitados, aunque actualmente bloqueado por los pesos corruptos.
- Extraccion de informacion de paginas: tras navegar a una URL, el modelo generaria acciones de lectura y resumiria el contenido extraido, util para monitorizacion de noticias o precios.
- Rellenado de formularios: mediante `browser_type` sobre selectores concretos, encaja en tareas de registro, busqueda o envio de datos en portales.
- Pruebas end-to-end asistidas: generacion de secuencias de acciones para validar flujos de interfaz en pipelines de QA, con la ventaja de un modelo de 1.5B ejecutable en CPU.
- Asistente de busqueda web: los ejemplos de la model card cubren busquedas en Google y extraccion de condiciones meteorologicas, un caso de uso de bajo coste computacional.
- Prototipado de agentes en edge: al caber en torno a 1 GB en cuantizacion Q4_K_M, sirve para experimentar con agentes web en portatiles o dispositivos sin GPU dedicada, una vez re-fusionado y verificado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (sonda interna del 31 de julio de 2026, llama.cpp GGUF Q4_K_M en CPU):

| Metrica | Valor | Verificado | Notas |
|---|---|---|---|
| tool_call_rate | 0,0 | Si | 3/3 ensayos devolvieron 0 tokens de salida; diagnosticado como pesos fusionados corruptos (sesgos no nulos en proyecciones de atencion) |
| valid_json_rate | 0,0 | Si | Ningun JSON de `tool_call` emitido en ningun ensayo con temperatura <= 0,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) para este modelo en la informacion disponible. La model card menciona puntuaciones BFCL v3 AST para otros modelos de la familia SakThai (74,3 % para el 3B, 61,4 % para el adaptador 1.5B de herramientas, 47,6 % para el 0.5B), pero no para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16/bf16 (1,54B parametros) y en torno a 1 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB.
- Opciones de despliegue: transformers, llama.cpp (variante GGUF), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), Ollama mediante GGUF.
- Latencia y throughput: no disponibles; las pruebas del autor en CPU con Q4_K_M devolvieron 0 tokens de salida por los pesos corruptos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder Browser | 1,5B | no disponible | 0 % tool_call_rate (pesos corruptos) | Apache 2.0 | Publico, no desplegable |
| SakThai Context 1.5B Tools SFT v3 | 1,5B (LoRA) | no disponible | 61,4 % BFCL v3 AST | no disponible | Publico (adaptador) |
| SakThai Context 3B Merged v3 | 3B | no disponible | 74,3 % BFCL v3 AST | no disponible | Publico |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun documentacion publica de Qwen) | no disponible en esta ficha | Apache 2.0 | Publico |

## Limitaciones y advertencias

- Pesos corruptos: el propio autor advierte de que los 84 tensores de sesgo de las proyecciones de atencion son distintos de cero (capa 0, `k_proj.bias` con media absoluta 27,7 y maximo 354), lo que provoca bucles de espacios en blanco y 0 llamadas a herramienta. No desplegar hasta re-fusionar y verificar.
- La variante GGUF se convirtio desde los mismos pesos corruptos y debe re-comprobarse; el adaptador LoRA necesita un merge limpio.
- Riesgo de alucinacion: no evaluado; sin datos de benchmarks estandar.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado tecnico actual impide su uso en produccion.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Variante GGUF: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Evidencia del fallo: https://huggingface.co/Nanthasit/sakthai-coder-browser/blob/main/.eval_results/benchmark-20260731_052122.yaml
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
