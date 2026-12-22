# Kanai2003/shelp

## Resumen

shelp es una familia de modelos GGUF de muy pequeño tamaño (entre 135 y 270 millones de parámetros) afinados específicamente para traducir instrucciones en inglés plano a un único comando de shell, con una etiqueta de seguridad asociada. Lo desarrolla Kanai2003 como componente local del proyecto homónimo shelp, una herramienta de línea de comandos que funciona completamente offline mediante llama.cpp y que se distribuye como paquetes `.deb`, `.pkg` de macOS o mediante `install.sh`.

El modelo por defecto actual es `shelp-g270-v2`, un ajuste fino con LoRA (r=32, alpha=64, una época sobre 2× Kaggle T4) de `google/gemma-3-270m-it`, con 268.098.176 parámetros y pesos cuantizados en Q8_0 de unos 292 MB. El repositorio incluye además dos modelos v1: `shelp-g270` (ajuste fino completo de Gemma 3 270M) y `shelp-s135` (ajuste fino completo de SmolLM2-135M-Instruct, 145 MB, licencia Apache-2.0).

Su relevancia radica en el nicho: no es un asistente generalista, sino un modelo de tarea muy acotada que produce siempre tres líneas (`command:`, `safety:` con valores `safe`/`confirm`/`blocked`, y `explanation:`) y que nunca ejecuta el comando. Es un ejemplo de destilación de una tarea CLI concreta en un modelo sub-300M ejecutable en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/gemma-3-270m-it) |
| Parámetros totales | 268.098.176 (modelo por defecto `shelp-g270-v2`); 135M en `shelp-s135` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (todos los ficheros del repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma Terms of Use (g270 y g270-v2); Apache-2.0 (s135) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Los modelos son ajustes finos de modelos base pequeños: `shelp-g270-v2` parte de `google/gemma-3-270m-it` mediante LoRA con rango 32 y alpha 64 durante una época en 2× Kaggle T4; `shelp-g270` (v1) es un ajuste fino completo del mismo base; `shelp-s135` es un ajuste fino completo de `HuggingFaceTB/SmolLM2-135M-Instruct`. No se especifica en la información disponible la arquitectura interna de Gemma 3 270M más allá de ser un transformer decoder-only, ni el número de tokens de entrenamiento.

El entrenamiento está orientado a una tarea muy concreta: dado un prompt en inglés, emitir un comando de shell junto a una etiqueta de seguridad y una explicación. Los modelos esperan el formato de prompt exacto de shelp (los v1 con system prompt; `g270-v2` sin system prompt), que construye la propia aplicación. El dataset de la v2 incluye contenido derivado de tldr-pages (CC BY 4.0), según `ATTRIBUTION.md`. No hay información sobre RLHF, DPO ni innovaciones técnicas de decodificación.

## Capacidades

- Generación de comandos de shell (bash en Debian/Ubuntu, zsh en macOS) a partir de instrucciones en inglés.
- Clasificación de seguridad integrada en la salida: etiquetas `safe`, `confirm` o `blocked`.
- Explicación breve del comando generado en la tercera línea de la respuesta.
- Salida estructurada y determinista en formato de tres líneas, pensada para ser parseada por la aplicación shelp.
- Ejecución completamente offline mediante llama.cpp.
- No soporta tool calling, ni agentes multi-paso, ni visión, ni audio, ni razonamiento extendido más allá del formato de salida descrito.

## Casos de uso

- Asistente de terminal offline: el usuario escribe "list files by size" y el modelo devuelve un comando `ls`/`du` con etiqueta de seguridad, sin enviar nada a la nube; encaja porque el modelo está entrenado exactamente en ese formato de tres líneas y cabe en 292 MB.
- Automatización de scripts de aprovisionamiento: un pipeline puede invocar shelp para generar comandos de administración de paquetes o red y filtrar por la etiqueta `safety` antes de ejecutarlos, aprovechando que el modelo nunca ejecuta el comando.
- Entornos con restricciones de privacidad (sanidad, defensa, banca): al ser un GGUF de 145–292 MB que corre en llama.cpp, se despliega en máquinas aisladas sin salida a Internet y sin GPU.
- Educación y formación en administración de sistemas: la línea `explanation:` permite mostrar al alumno qué hace el comando y la etiqueta de seguridad enseña a reconocer operaciones destructivas.
- Integración en herramientas de CLI de terceros: el proyecto distribuye binarios `.deb`, `.pkg` e `install.sh`, y el modelo se puede seleccionar con `--model`, `SHELP_MODEL` o `config.toml`, lo que facilita incrustarlo en utilidades existentes.
- Evaluación de la etiqueta de seguridad como filtro previo: con una precisión del 95,4% (v1) y del 83,1% sobre tareas no vistas (v2), el modelo sirve como primera capa antes de un guard más estricto, tal y como hace shelp con sus patrones de riesgo conocidos.

## Benchmarks y rendimiento

| Métrica | `g270` v1 | `s135` v1 | `g270-v2` |
|---|---|---|---|
| Coincidencia exacta de comando (test held-out) | 45,8% | 43,7% | n/a |
| Sondas de regresión (fallos conocidos de v1) | n/a | n/a | 85% |
| Paráfrasis (tarea entrenada, nueva formulación) | 70,7% | 66,8% | 51,1% |
| Tareas no vistas | 4,2% | 5,6% | 9,8% |
| Precisión de etiqueta de seguridad | 95,4% | 94,3% | 83,1% no vistas / 89,0% paráfrasis |
| Filas de riesgo etiquetadas como `safe` (antes del guard) | 6/75 | 9/75 | 126/1500 no vistas / 66/1500 paráfrasis |
| Preguntas de identidad | 97,6% | 95,2% | n/a |
| Entrenamiento | ajuste fino completo | ajuste fino completo | LoRA (r 32, alpha 64), 1 época, Kaggle T4 ×2 |

Nota: v1 y v2 usan particiones de test distintas (v1: 280 filas; v2: ficheros family-held-out de 1.500 filas), por lo que solo son comparables dentro de cada columna. Detalles en `EVALUATION.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: al estar cuantizados en Q8_0, el modelo ocupa aproximadamente 292 MB (`shelp-g270-v2` y `shelp-g270`) o 145 MB (`shelp-s135`); la inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de llama.cpp (RTX 4090, A100, H100) puede cargarlo, aunque es innecesaria.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi y portátiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp (formato nativo), la propia aplicación shelp (`.deb`, `.pkg`, `install.sh`) y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea CLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shelp `g270-v2` | 268M | no disponible | 85% en sondas de regresión; 51,1% paráfrasis; 9,8% tareas no vistas | Gemma Terms of Use | GGUF en Hugging Face |
| shelp `s135` | 135M | no disponible | 43,7% coincidencia exacta; 66,8% paráfrasis; 5,6% tareas no vistas | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-3-270m-it (base) | 268M | no disponible | No entrenado para tarea CLI | Gemma Terms of Use | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct (base) | 135M | no disponible | No entrenado para tarea CLI | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos especializados en generación de comandos de shell.

## Limitaciones y advertencias

- Los modelos pequeños cometen errores, especialmente en tareas no vistas (4,2%–9,8% de acierto), y pueden etiquetar como `safe` un comando peligroso: 126/1500 filas de riesgo en `g270-v2` sobre tareas no vistas y 66/1500 en paráfrasis.
- La aplicación shelp incorpora un guard interno que eleva a `confirm` los patrones de riesgo conocidos; el modelo por sí solo no es suficiente como filtro de seguridad.
- Objetivos declarados: Debian/Ubuntu con bash y macOS con zsh; otros shells o sistemas no están cubiertos.
- Solo inglés como idioma de entrada; no hay soporte multilingüe.
- El formato de prompt es específico de shelp (los v1 requieren system prompt, `g270-v2` no); usarlo fuera de la aplicación exige replicar ese formato.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy para `g270` y `g270-v2`, con obligación de redistribuir `NOTICE`, `GEMMA_TERMS_OF_USE.txt` y `GEMMA_PROHIBITED_USE_POLICY.txt`. `shelp-s135` es Apache-2.0.
- El modelo nunca ejecuta el comando; la responsabilidad de revisarlo antes de lanzarlo es del usuario.
- Riesgo de alucinación en comandos y en explicaciones no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Kanai2003/shelp
- Repositorio GitHub de shelp: https://github.com/Kanai2003/shelp
- Documentación de evaluación: https://github.com/Kanai2003/shelp/blob/main/docs/EVALUATION.md
- Modelo base Gemma 3 270M IT: https://huggingface.co/google/gemma-3-270m-it
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- tldr-pages (atribución de datos): https://github.com/tldr-pages/tldr
