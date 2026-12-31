# mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere es un paquete `.basalt` autocontenido del modelo multimodal Muse Glimmer 1.5 de 30B en su variante "uncensored", repackado por el usuario mmarreir para el motor de inferencia Basalt. Procede de la cuantizacion Q4_K_M GGUF publicada por AtomicChat, que aplico una ablacion de direccion de rechazo de rango 1 con fuerza 1.1 en 105 sitios para eliminar la censura del modelo base `meta-models/Muse-Glimmer-1.5-30B`.

El paquete integra en un unico archivo de 22.3 GiB los pesos, el tokenizador y protocolo de chat, la torre de vision (`mmproj`, en BF16) y el drafter DFlash 2 para decodificacion especulativa. Esta orientado a GPU Ampere (por ejemplo, RTX 3090 con sm_86) y arquitecturas posteriores, y su contexto verificado es de 400.000 tokens, aunque el GGUF original declara 1.048.576 sin que se haya probado aqui. Es relevante porque ofrece un modelo multimodal de 30B sin censura, con vision, contexto muy largo y decodificacion especulativa, en un formato pensado para desplegarse en una sola GPU de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` (modelo multimodal de Meta; texto, imagenes y video) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 400.000 tokens verificados; 1.048.576 declarados en el GGUF de origen (sin probar) |
| Tipos de cuantizacion | Q4_K_M (bloques GGUF conservados tal cual); drafter Q8_0; torre de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (repack con bloques GGUF Q4_K_M en su interior) |

## Arquitectura y entrenamiento
El modelo base es Muse Glimmer 1.5 30B de Meta, una arquitectura denominada `museglimmer` que maneja texto, imagenes y video (pipeline `image-text-to-text`). El paquete incluye tres componentes: los pesos cuantizados en Q4_K_M (15.8 GiB en GGUF de origen), un drafter DFlash 2 de AtomicChat en Q8_0 (2.8 GiB) para decodificacion especulativa y la torre de vision `mmproj` en BF16 (3.6 GiB).

La variante "uncensored" se obtuvo mediante una ablacion de direccion de rechazo de rango 1 aplicada en 105 sitios con fuerza 1.1, integrada en los GGUF de AtomicChat. No se realizo una nueva cuantizacion posterior: los bloques Q4_K_M se conservaron sin cambios y el repack se hizo con el convertidor de Basalt (`tools/convert`, modo GGUF, con drafter y mmproj adjuntos) usando solo numpy. El autor indica que no se auditoraron los bytes GGUF en busca de cargas ocultas ni se verifico que la ablacion sea la unica diferencia respecto al modelo base. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto con contexto muy largo (400.000 tokens verificados).
- Comprension de imagenes y video (pipeline image-text-to-text).
- Razonamiento conversacional multi-turno, con soporte de protocolo de chat embebido.
- Decodificacion especulativa con drafter DFlash 2 (opcion `spec: 16` en la configuracion de ejemplo).
- Modo sin censura (ablacion de rechazo): el modelo no aplica las restricciones de rechazo del modelo base.
- API compatible con OpenAI y Anthropic en el servidor Basalt (`/v1/chat/completions`).
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistencia sobre documentos extensos: con 400.000 tokens de contexto verificado, permite cargar libros tecnicos, expedientes o repositorios completos y hacer preguntas sobre ellos sin fragmentacion.
- Analisis de imagenes y video: la torre de vision BF16 integrada permite describir imagenes, extraer texto (OCR) o resumir contenido audiovisual en una sola llamada.
- Investigacion y redaccion sin filtros: la ablacion de rechazo permite trabajar con temas sensibles (seguridad, medicina, derecho, ficcion adulta) que el modelo base rechazaria, manteniendo la utilidad de un modelo de 30B.
- Despliegue en una RTX 3090: el autor verifico que cabe en una sola RTX 3090 (18.826 MiB en uso, con KV int8 y contexto de 400k), lo que permite servir un modelo multimodal de gran contexto en hardware de consumo.
- Generacion de codigo y respuesta a comandos de usuario: smoke test confirmado (pregunta aritmetica "17 + 25" devuelve "42"); adecuado para tareas de programacion de proposito general en entornos locales.
- Prototipado con API compatible OpenAI: el servidor Basalt expone `/v1/chat/completions`, por lo que se puede enchufar a clientes existentes sin reescribir integraciones.
- Investigacion sobre cuantizacion y ablacion de censura: el paquete incluye el drafter y la torre de vision, lo que permite estudiar el efecto de la cuantizacion Q4_K_M y de la ablacion de rechazo en un pipeline reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento verificable es el smoke test descrito: carga correcta (`loaded: true`), `max_context 400000` y respuesta `42` a "What is 17 + 25? Reply with just the number.". En una RTX 3090, el plan de GPU a 400k con KV int8 indica que cabe: pesos 19.09 GB, KV completo 2.99 GB, uso total 20.07 GB (18.826 MiB en uso real).

## Requisitos de hardware
- VRAM para inferencia Q4_K_M: pesos 19.09 GB; con contexto de 400.000 tokens y KV int8, 20.07 GB totales (18.826 MiB en uso real medido en una RTX 3090).
- GPU recomendadas: RTX 3090 (sm_86, Ampere) verificada; cualquier GPU Ampere o posterior (A100, H100, RTX 4090, etc.). Requiere una build de Basalt con soporte Ampere, como Basalt-Ampere (fork standalone sm_86) o Basalt con soporte sm_86.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB); en RTX 4090 (24 GB) previsiblemente tambien, aunque no verificado en la informacion.
- Opciones de despliegue: Basalt (`basalt serve --config ...`), con configuracion de ejemplo con `vision: "dynamic"`, `kv: "int8"`, `spec: 16`, `max-context: 400000` y `max-running: 1`. Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere | 30B | 400k verificado (1M declarado) | no disponible | Apache-2.0 | Basalt (`.basalt`) |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | no disponible | Apache-2.0 | GGUF (llama.cpp) |

No se dispone de datos de benchmarks ni de otros modelos multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; la ablacion de rechazo puede alterar el comportamiento del modelo tanto en dominios sensibles como, potencialmente, en respuestas de seguridad general.
- Riesgo de alucinacion: inherente a cualquier modelo de 30B cuantizado a Q4_K_M; la cuantizacion de 4 bits introduce perdida adicional respecto a BF16.
- Contexto: 400.000 tokens verificados; el valor de 1.048.576 que declara el GGUF de origen no se ha probado y no debe asumirse operativo.
- Idiomas: no disponible; no se puede garantizar un rendimiento multilingue concreto.
- Licencia: Apache-2.0 permite uso comercial, pero el paquete carece de auditoria: el autor advierte que no verifico que la ablacion sea la unica diferencia respecto al modelo base ni que los bytes GGUF esten libres de payloads ocultos.
- Produccion: verificar el SHA-256 (`DD0AD37BFBEC1A25A0415FE9DB95CC0E184756E35C8FAFC8936923E6409ED830`) antes de ejecutar; el autor recomienda revisar el codigo del convertidor y los archivos fuente antes de confiar en el paquete.
- Dependencia de motor: solo se documenta Basalt (y Basalt-Ampere para sm_86); no hay evidencia de funcionamiento en otros motores.
- El paquete es un repack: los bloques Q4_K_M no se re-cuantizaron, por lo que la precision es la del GGUF de AtomicChat.

## Enlaces
- Hugging Face: https://huggingface.co/mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente GGUF (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repo Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Launcher opcional: https://github.com/MarcelodeFreitas/basalt-launcher
