# gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7

## Resumen

Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 es un adaptador LoRA de rango 8 en precisión f16 publicado por el usuario gragonses sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo de 27.000 millones de parámetros con pesos ternarios (cuantización PTQ1_0). El adaptador se ha entrenado para convertir el modelo base en un agente de programación estilo OpenCode, con soporte de llamadas a herramientas (tool calling) y trazas multi-turno.

El interés principal del proyecto es metodológico: todo el proceso de entrenamiento se realizó de extremo a extremo en una única GPU de consumo (RTX 3090 de 24 GB), y el autor publica junto al adaptador el arnés de evaluación, los scripts de entrenamiento y los resultados negativos. El adaptador no mejora la precisión máxima del modelo base, sino que la iguala reduciendo el número de turnos necesarios por tarea (aproximadamente un 32 % menos) y eliminando las fugas de etiquetas think.

Se distribuye como un fichero GGUF compatible con el fork de llama.cpp de PrismML (los kernels ternarios PTQ1_0 no están en llama.cpp estándar), con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer ternario; rango 8, alpha 16, dropout 0,05 |
| Parametros totales | No disponible (el adaptador es de rango 8; el modelo base tiene 27.000 millones segun su nombre, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento; el ejemplo de despliegue usa `-c 65536` en el servidor |
| Tipos de cuantizacion | Adaptador en f16; modelo base en PTQ1_0 (ternario) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador `bonsai25-opencode-v4b7-sft-ep1-r8-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 en f16 aplicado sobre las siete proyecciones lineales del modelo base (`q`, `k`, `v`, `o`, `gate`, `up`, `down`), lo que supone 256 pares de módulos y 512 tensores GGUF. El modelo base se cargó desempaquetado desde los pesos ternarios PTQ1_0 y en cuantización 4-bit NF4 para el entrenamiento. Se entrenó durante una época (la versión publicada, `ep1`) con tasa de aprendizaje 1e-5, ventana de 4096 tokens y pérdida únicamente sobre los turnos del asistente, mediante entropía cruzada fragmentada en chunks de 256 sobre la cabeza LM en PyTorch puro. El pico de VRAM fue de 21,48 a 22,7 GB con 4096 tokens en una única RTX 3090 limitada a 250 W.

El conjunto de datos comprende unas 571 trayectorias traducidas al esquema de mensajes de OpenCode y filtradas a 4096 tokens: trayectorias públicas de OpenCode y Claude Code mapeadas 1:1 desde `nvidia/Nemotron-SFT-OpenCode-v1` y `liangzhidanta/claude-code-glm53-swesmith-trajectories` (con `choucsan/mimo-claude-code-traces-1k` en el pool), trazas multi-turno destiladas del modelo profesor y un 25-30 % de autoanclajes del modelo base para evitar olvido catastrófico. La salida se forzó a tener cero fugas de etiquetas think y entre 35 y 50 tokens de razonamiento visible en texto plano.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de programación.
- Llamadas a herramientas (tool calling) en el esquema de OpenCode, con seis herramientas evaluadas en el arnés del autor.
- Comportamiento de agente multi-turno: planificación y ejecución de pasos encadenados con uso de herramientas.
- Generación y edición de código en múltiples lenguajes (se evaluó con Aider Polyglot).
- Razonamiento visible en texto plano (35-50 tokens) sin fugas de etiquetas think.
- Capacidad multilingüe: no disponible.
- Modo de razonamiento desactivable mediante `--reasoning off` en llama-server.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de programación integrado en el editor: el adaptador convierte el modelo base en un agente que ejecuta ciclos de lectura, edición y verificación de código con llamadas a herramientas, reduciendo a unos 9,7 turnos de media las tareas que el modelo base resuelve en 14,3.
- Automatización de tareas de refactorización en pipelines de CI: con tool calling y una ventana de contexto ampliable a 65.536 tokens en el servidor, el modelo puede inspeccionar ficheros, aplicar cambios y ejecutar comprobaciones dentro de un flujo automatizado.
- Agente de resolución de incidencias sobre repositorios: las trazas de entrenamiento provienen de trayectorias reales de OpenCode y Claude Code, por lo que el adaptador está alineado con flujos de depuración y corrección de errores en código existente.
- Despliegue en hardware de consumo: al ser un adaptador de 0,1 GB sobre un modelo ternario, puede ejecutarse en una RTX 3090 (24 GB) o en equipos con GPU integrada Intel Arc 140V mediante el stack TernSYCL, con tasas de decodificación de unos 24-25 tokens por segundo.
- Evaluación y reproducción de recetas de ajuste: el repositorio incluye el arnés de evaluación, los scripts de entrenamiento y los resultados negativos, lo que lo hace útil como referencia para investigadores que quieran reproducir o mejorar el proceso de SFT con LoRA sobre modelos ternarios.
- Generación de código multi-lenguaje en entornos con recursos limitados: el adaptador no muestra regresión en la suite Aider Polyglot respecto al modelo base, por lo que es adecuado para tareas de programación en varios lenguajes sin requerir GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor en el arnés de evaluación (suite determinista de 15 tareas con 6 herramientas, temperatura 0,0, salvo indicación):

| Modelo / configuracion | Suite Gate B (15 tareas) | Aciertos primer intento | Tasa de error de herramienta | Timeouts | Turnos medios |
|---|---|---|---|---|---|
| v4b7 @ escala 0.5 (RTX 3090) | 12/15 | 9 | no disponible | no disponible | 9,73 |
| Modelo base (Stock) | 12/15 | 8 | no disponible | no disponible | 14,33 |
| v2-8k-r16 @ 1.0 (referencia) | 8/15 (en Gate B determinista) | 8/8 | 0,000 | 0 | 10,9 |
| v4b7 @ 0.5 (Gate B determinista) | 8/15 | 7 | 0,333 | 3 | no disponible |
| Stock (Gate B determinista) | 7/15 | no disponible | 0,400 | 2 | no disponible |

| Prueba en Intel Core Ultra 7 258V (Arc 140V, TernSYCL + DFlash 2) | Resultado |
|---|---|
| v2-8k-r16 @ 1.0 | 3/6 pases limpios <300 s, 0/97 errores de herramienta, 25,48 tok/s |
| v4b7 @ 0.5 | 1/6 pases limpios <300 s, 24,57 tok/s |

El autor indica que la barra de aceptación pre-registrada (+2 tareas en Gate B) no se alcanzó: el adaptador iguala al modelo base en precisión y mejora la eficiencia. En Aider Polyglot no se observa regresión (mismo conjunto de aciertos, python 2/8).

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en disco; el requisito real de VRAM lo determina el modelo base ternario de 27B, no el adaptador.
- Entrenamiento realizado en una única RTX 3090 de 24 GB con pico de 21,48-22,7 GB a 4096 tokens, limitada a 250 W.
- Inferencia verificada en RTX 3090 (24 GB) y en Intel Core Ultra 7 258V con GPU integrada Arc 140V mediante TernSYCL y decodificación especulativa DFlash 2 (n=4), con 24,57 tokens por segundo para v4b7.
- Despliegue mediante `llama-server` del fork de llama.cpp de PrismML, con `--lora-scaled <fichero>:0.5`, `-ngl 99 -fa on -c 65536`, `--reasoning off` y muestreo `--temp 0.7 --top-p 0.8 --top-k 20 --presence-penalty 1.5`.
- No es compatible con llama.cpp estándar: los kernels ternarios PTQ1_0 requieren el fork de PrismML.
- Incluye un lanzador de conveniencia para Windows (`scripts/start_server.ps1`).
- En Windows, `--lora-scaled` debe recibir un nombre de fichero relativo (el separador de unidad rompe el parseo) y la escala debe formatearse con punto decimal, no coma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 | Adaptador r8 sobre base de 27B | Entrenamiento 4096; servidor hasta 65536 | 12/15 en suite Gate B a escala 0.5 (empata con el base, 32 % menos turnos) | Apache 2.0 | Hugging Face, GGUF |
| alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2 | Adaptador r16 sobre el mismo base | 8192 | 8/15 en Gate B determinista; 3/6 en suite Arc 140V (mejor que v4b7 en pruebas independientes) | No disponible | Hugging Face |
| Modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B (ternario PTQ1_0) | No disponible | 12/15 en suite Gate B; 7/15 en Gate B determinista | No disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- El adaptador no supera la precisión del modelo base: la ganancia es de eficiencia (menos turnos, sin fugas de etiquetas think), no de capacidad algorítmica.
- La escala de LoRA es crítica: a 0,35 la tasa de error de herramienta sube a 2,267 y a 0,65 a 0,333; 0,5 es el punto recomendado.
- Requiere el fork de llama.cpp de PrismML; no funciona en llama.cpp estándar ni, presumiblemente, en vLLM, Ollama o TGI sin adaptaciones no documentadas.
- Ventana de entrenamiento de solo 4096 tokens: el comportamiento del adaptador con contextos mucho mayores no está validado, aunque el servidor admita 65.536.
- Sesgos conocidos y cobertura de idiomas: no disponibles en la información proporcionada.
- Riesgo de alucinación en tareas de código: no cuantificado en la información disponible; el autor reporta fugas de etiquetas think nulas en modo greedy, pero no una evaluación de alucinación.
- Entrenado sobre trazas de terceros (Nemotron, Claude Code, GLM); las condiciones de uso de esos datasets deben verificarse antes de un uso comercial.
- Licencia Apache 2.0 en el adaptador, pero la licencia del modelo base no se detalla en la información proporcionada y debe consultarse por separado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Sucesor recomendado: https://huggingface.co/alistairreay/Ternary-Bonsai-2.5-27B-OpenCode-v2
- Dataset de trayectorias: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset de trayectorias: https://huggingface.co/datasets/liangzhidanta/claude-code-glm53-swesmith-trajectories
- Dataset de trayectorias: https://huggingface.co/datasets/choucsan/mimo-claude-code-traces-1k
