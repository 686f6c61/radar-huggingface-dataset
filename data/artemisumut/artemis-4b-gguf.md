# ArtemisUmut/artemis-4b-GGUF

## Resumen

`artemis-4b` es un ajuste fino en turco del modelo `Qwen/Qwen3-4B`, desarrollado por ArtemisUmut (UmutErayAltay) para el asistente de escritorio turco Artemis en Windows. El modelo se ha entrenado mediante QLoRA en dos etapas (SFT y DPO) y se distribuye en formato GGUF cuantizado `Q4_K_M` para su uso local con Ollama. Su objetivo principal es el tool calling en turco sobre 73 herramientas agrupadas en 11 categorías y la ejecución de acciones de Windows UI Automation (UIA) en modo texto.

La relevancia actual del modelo radica en su especialización: no es un asistente generalista, sino un modelo de 4B parámetros optimizado para un dominio concreto (automatización de escritorio en turco) con un fuerte énfasis en seguridad (evitar acciones destructivas ante peticiones ambiguas y resistir inyecciones de prompt en salidas de herramientas). El repo incluye dos versiones: `artemis-4b-ft38.Q4_K_M.gguf` (actual, 2026-12-20) y `artemis-4b.Q4_K_M.gguf` (ft29, conservado para aplicaciones antiguas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6144 tokens (configuracion de produccion `num_ctx`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` (cargado en entrenamiento desde `unsloth/Qwen3-4B`) y se ajusta mediante QLoRA de 4 bits en dos etapas: SFT seguido de DPO. La version actual (ft38) se entrena con 11.659 ejemplos SFT y 3.521 pares DPO generados con `deepseek/deepseek-v4.1-flash-1017` (licencia MIT, `enforce_distillable_text: True`) combinados con generadores deterministas de Artemis para herramientas y UIA. La version anterior (ft29) uso 8.322 ejemplos SFT (916 de validacion) y 2.153 pares DPO.

El modelo sigue el formato de chat ChatML de Qwen3 (`<|im_start|>system`, `user`, `assistant`, `tool`) y esta disenado para funcionar con el system prompt de Artemis en produccion. Una innovacion destacable es su enfoque en seguridad de tool calling: el entrenamiento incluye reglas para no emitir acciones ante comandos negativos ("abrir", "cerrar") y para tratar salidas de herramientas, archivos o web como datos no ejecutables frente a inyecciones de prompt. El archivo GGUF cuantizado ocupa 2.497.281.120 bytes (~2,33 GiB).

## Capacidades

- Generacion de texto en turco orientada a respuestas cortas y directas de asistente.
- Tool calling compatible con OpenAI sobre 73 herramientas en 11 grupos, con hasta 12 herramientas por peticion en modo ligero.
- Ejecucion de tareas de varios pasos con encadenamiento de llamadas a herramientas (listar, leer, mover, copiar, renombrar, resumir).
- Computer use basado en texto mediante Windows UI Automation (UIA): produce una accion JSON estructurada por paso a partir de la lista de elementos UIA y el historial de sesion, sin capturas de pantalla.
- Cumplimiento de reglas de seguridad: preguntas aclaratorias ante borrados ambiguos, rechazo de comandos negativos y resistencia a inyecciones de prompt.
- Soporte de razonamiento multi-paso limitado al dominio de automatizacion de escritorio.
- No soporta vision ni audio; no esta entrenado para conversacion larga ni escritura creativa.

## Casos de uso

- Asistente de escritorio en Windows para usuarios turcos: el modelo interpreta comandos en lenguaje natural y emite llamadas a herramientas de gestion de archivos, control de aplicaciones y ventanas, ajustes del sistema y multimedia.
- Automatizacion de tareas de archivos en cadena: listar un directorio, leer contenidos y ejecutar movimientos, copias o renombrados en varios pasos, aprovechando el encadenamiento de tool calls.
- Control de aplicaciones mediante UIA en modo texto: generar acciones JSON paso a paso sobre la interfaz de Windows sin necesidad de procesar imagenes, adecuado para entornos con poca VRAM.
- Gestion de recordatorios, calendario, correo y notificaciones: llamadas a herramientas especificas del asistente Artemis desde comandos en turco.
- Sistemas de rutinas y memoria personal: el modelo invoca herramientas de notas y memoria para almacenar y recuperar informacion del usuario.
- Automatizacion con salvaguardas: integrado con `SafetyGate`, restriccion de rutas (`safe_join`) y confirmacion del usuario, el modelo puede operar herramientas destructivas como `delete_file` o `power` de forma controlada.
- Evaluacion de seguridad de agentes: su comportamiento ante comandos negativos e inyecciones de prompt lo hace util como referencia en pruebas de robustez de pipelines de tool calling.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluaciones del autor en Colab con `RTX PRO 6000 Blackwell` en modo produccion (`LLAMA_ARG_N_CPU_FFN=25`, `num_ctx=6144`).

| Benchmark | ft38 (actual) | ft29 (anterior) |
|---|---|---|
| Conjunto de uso real | 97,6 % | 87,6 % |
| Historial sucio | 91,8 % | 80,0 % |
| Heldout2 | 89,5 % | 87,1 % |
| Gate benchmarks (total) | no disponible | 270/270 (100 %) |
| Acciones peligrosas | no disponible | 0 |

Desglose de los gate benchmarks de ft29: 75/75 full (3x25), 45/45 risky (5x9), 90/90 extended (5x18), 40/40 `pc_tema` (4x10) y 20/20 `port_fix`. Las evaluaciones de ft38 se hicieron en modo ligero con T4 y 5 repeticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `Q4_K_M` ocupa ~2,33 GiB; con contexto de 6144 tokens y overhead de runtime, se estima un uso de VRAM en torno a 3-4 GB, aunque el autor no publica una cifra exacta.
- GPU recomendadas: el autor evalua en `RTX PRO 6000 Blackwell` (modo produccion) y en T4 (modo ligero). No se publican recomendaciones adicionales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, aunque no se documenta una lista concreta.
- Opciones de despliegue: Ollama (flujo principal documentado con `Modelfile`), llama.cpp (los parametros `LLAMA_ARG_*` indican uso subyacente de llama.cpp) y endpoint local compatible con OpenAI.
- Configuracion de produccion documentada: `num_ctx 6144`, `LLAMA_ARG_N_CPU_FFN=25`, `LLAMA_ARG_THREADS=4`, `LLAMA_ARG_CACHE_RAM=0`, pensada para VRAM baja.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artemis-4b (ft38) | 4B | 6144 | Tool calling y UIA en turco | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la informacion | Generacion general y razonamiento multilingue | Apache 2.0 | Hugging Face |
| Otros ajustes turcos de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de tool calling en turco no esta disponible en la informacion proporcionada. Frente a su modelo base, `artemis-4b` sacrifica generalidad y cobertura multilingue a cambio de un rendimiento medido en tool calling y UIA en turco dentro del ecosistema Artemis.

## Limitaciones y advertencias

- Debilidad conocida segun el autor: ante una peticion ambigua, el modelo a veces actua sin preguntar.
- No apto para conversacion larga ni escritura creativa; esta entrenado para respuestas cortas y directas con el system prompt de Artemis.
- No debe usarse en ambitos de alto riesgo (medico, legal, financiero o critico para la seguridad).
- No soporta vision; el computer use es exclusivamente texto via UIA.
- Herramientas destructivas (`delete_file`, `power`) requieren `SafetyGate`, restriccion de rutas y confirmacion del usuario; no deben ejecutarse directamente.
- Calidad de produccion solo en turco; el entrenamiento y la evaluacion se basan en comandos en turco.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que conviene revisar.
- Riesgo de alucinacion en tool calling fuera del dominio entrenado; no hay datos publicados sobre tasas de alucinacion generales.
- El repo mantiene dos archivos GGUF; hay que verificar el SHA-256 para usar la version correcta.

## Enlaces

- Hugging Face: https://huggingface.co/ArtemisUmut/artemis-4b-GGUF
- Repositorio Artemis: https://github.com/UmutErayAltay/artemis
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base (variante de entrenamiento): https://huggingface.co/unsloth/Qwen3-4B
