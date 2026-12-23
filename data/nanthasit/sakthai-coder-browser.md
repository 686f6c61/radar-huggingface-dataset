# Nanthasit/sakthai-coder-browser

## Resumen

SakThai Coder Browser es un ajuste fino (SFT) de Qwen2.5-Coder-1.5B-Instruct orientado a la automatizacion de navegador: el modelo emite llamadas a herramientas en XML (etiquetas `tool_call`) con JSON interno para acciones como `browser_navigate`, `browser_click`, `browser_type` y extraccion de contenido. Lo desarrolla el usuario Nanthasit dentro de su familia de modelos SakThai, y esta pensado para integrarse en frameworks de automatizacion web como capa de decision del agente.

El modelo tiene 1.543.714.304 parametros (1,5B, denso, no MoE) y se distribuye en safetensors con licencia Apache 2.0. Su relevancia practica es limitada en el estado actual: la propia model card marca el repositorio como **roto y no desplegable** (a fecha de 2026-07-31) por un merge de LoRA defectuoso que dejo sesgos no nulos en las 84 proyecciones de atencion, lo que provoca bucles de espacios en blanco y una tasa de llamadas a herramienta del 0 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF (variante Q4_K_M mencionada en las pruebas); otros no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 6,2 GB); existe variante GGUF separada |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct y se entrena mediante SFT con datos propios del autor: `Nanthasit/sakthai-combined-v8`, `Nanthasit/sakthai-combined-v11`, `Nanthasit/sakthai-irrelevance-supplement` y `Nanthasit/cycle-bench`. El resultado se publica como pesos fusionados (merged) en safetensors, con una variante LoRA separada (`sakthai-coder-browser-lora`) y una conversion a GGUF (`sakthai-coder-browser-gguf`).

La innovacion tecnica declarada es el formato de salida: el modelo debe generar XML con etiquetas `tool_call` que contienen un objeto JSON con `name` y `arguments`, lo que permite a un orquestador externo ejecutar acciones de navegador de forma estructurada. Sin embargo, el merge de LoRA se realizo de forma incorrecta: los 84 tensores de sesgo de las proyecciones de atencion quedaron con valores no nulos cuando Qwen2 los inicializa a cero (por ejemplo, `k_proj.bias` de la capa 0 con media absoluta de 27,7 y maximo de 354). El autor atribuye el fallo a los pesos y no a la conversion GGUF ni al formato de prompt, y recomienda un re-merge limpio antes de cualquier uso.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la base Qwen2.5-Coder-1.5B-Instruct.
- Generacion de codigo (capacidad de la base, no verificada en este ajuste).
- Llamada a herramientas mediante XML con etiquetas `tool_call` y JSON interno para acciones de navegador: `browser_navigate`, `browser_click`, `browser_type` y extraccion de contenido.
- Soporte declarado de function calling y tool use como objetivo del ajuste.
- Razonamiento multi-paso orientado a tareas web (navegar, buscar, hacer clic, extraer).
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Navegacion automatizada de sitios web: el modelo recibe el estado de la pagina y emite llamadas `browser_navigate` o `browser_click` que un framework (Playwright, Selenium) ejecuta, siempre que los pesos se re-mergeen correctamente.
- Extraccion de contenido tras una busqueda: encadenar `browser_navigate` a un buscador, `browser_type` con la consulta y una accion de extraccion para resumir el resultado.
- Rellenado de formularios: usar `browser_type` con selectores CSS para completar campos en flujos repetitivos de back office.
- Agente de monitorizacion de paginas: ciclos periodicos de navegacion y lectura de elementos concretos para detectar cambios de contenido.
- Prototipado de agentes web en entornos de investigacion: al ser un modelo de 1,5B con licencia Apache 2.0, es adecuado para experimentar con formatos de tool calling en hardware modesto.
- Integracion en pipelines de pruebas E2E: generar secuencias de acciones a partir de instrucciones en lenguaje natural para tests de interfaz.
- Asistente de documentacion tecnica: dado un objetivo, proponer la secuencia de acciones de navegador necesaria para llegar a la pagina relevante.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (sonda interna del 2026-07-31, no verificados de forma independiente):

| Tarea | Metrica | Valor | Notas |
|---|---|---|---|
| Browser Tool Calling (diagnostic) | tool_call_rate | 0,0 | Sonda con llama.cpp GGUF Q4_K_M en CPU, 2026-07-31 05:21 UTC; 3/3 intentos devolvieron 0 tokens de salida; diagnosticado como pesos fusionados corruptos (sesgos no nulos en proyecciones de atencion) |
| Browser Tool Calling (diagnostic) | valid_json_rate | 0,0 | No se emitio JSON con etiquetas `tool_call` en ningun intento con temperatura <= 0,7 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB en FP16 para 1,5B de parametros; aproximadamente 1 GB con cuantizacion Q4_K_M en GGUF.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien cabe en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers, llama.cpp (variante GGUF), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles; las pruebas del autor se hicieron en CPU con llama.cpp y Q4_K_M, pero no se publicaron cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Coder Browser | 1,5B | no disponible | tool_call_rate 0,0 en sonda interna (pesos corruptos) | Apache 2.0 | No desplegable segun el autor |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | no disponible | Apache 2.0 | Disponible y estable |
| SakThai Context 1.5B Tools SFT v7 (mismo autor) | 1,5B | no disponible | BFCL v3 AST 65,6 % (segun el autor) | no disponible en la informacion | Adapter LoRA, recomendado por el autor como mejor 1.5B de la familia |
| SakThai Context 0.5B Merged v8 (mismo autor) | 0,5B | no disponible | BFCL v3 AST 47,6 % (segun el autor) | no disponible en la informacion | Pesos completos, alrededor de 1 GB |

## Limitaciones y advertencias

- **Repositorio roto**: el autor advierte explicitamente que los pesos fusionados estan corruptos por un merge de LoRA defectuoso y que el modelo no es desplegable hasta un re-merge limpio y una nueva verificacion.
- La variante GGUF se convirtio desde los mismos pesos corruptos y debe revisarse; el adapter LoRA necesita un re-merge limpio.
- Riesgo alto de alucinacion y de salidas degeneradas: en las pruebas se observaron bucles de espacios en blanco con 0 tokens utiles.
- Solo soporta ingles; no hay soporte multilingue declarado.
- No hay datos publicados de contexto maximo, sesgos ni evaluaciones independientes.
- Aunque la licencia Apache 2.0 permite uso comercial, el estado actual de los pesos desaconseja cualquier despliegue en produccion.
- El modelo base Qwen2.5-Coder-1.5B-Instruct tiene sus propias limitaciones de conocimiento y de razonamiento, amplificadas aqui por el ajuste defectuoso.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Variante GGUF: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Adapter LoRA: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Evidencia del fallo: https://huggingface.co/Nanthasit/sakthai-coder-browser/blob/main/.eval_results/benchmark-20260731_052122.yaml
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
