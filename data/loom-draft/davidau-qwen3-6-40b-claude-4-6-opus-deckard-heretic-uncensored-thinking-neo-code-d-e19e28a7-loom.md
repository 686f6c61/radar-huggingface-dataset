# loom-draft/DavidAU-Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-D-e19e28a7-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de ejecución en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.6-40B-Deck-Opus-NEO-CODE-HERE-2T-OT-Q4_K_M.gguf` del autor DavidAU. El modelo subyacente es un fine-tune de Qwen3.6 de 40.000 millones de parámetros, orientado a razonamiento con etiquetas think, generación de código y uso "uncensored" (sin filtros de rechazo), cuantizado en Q4_K_M con matriz de importancia IMatrix. El paquete lo publica la cuenta `loom-draft` y está pensado para ejecutarse en GPUs AMD Strix Halo (gfx1151) mediante el runtime hrx-loom.

La relevancia de esta publicación es doble: por un lado, sirve como ejemplo de portabilidad de GGUF a un runtime alternativo a llama.cpp; por otro, advierte explícitamente de que se trata de un "draft runtime" generado contra un commit concreto de ROCm/hrx-system y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas. El repositorio tiene 0 descargas, 0 likes y un tamaño declarado de 0,0 GB, lo que sugiere un paquete incompleto o de borrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6; detalles concretos no disponibles) |
| Parámetros totales | 40.000 millones (según el nombre del checkpoint base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantización | Q4_K_M (GGUF, con IMatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` (`weights.loom`) más `tokenizer.json`, `llm_config.json` y `model.json` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | hrx-loom / loom-serve (commit 2f95d7bbcc de loom-port) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de que deriva de Qwen3.6 y del nombre del checkpoint (`NEO-CODE`, `Deckard`, `Opus`), que sugiere un fine-tune orientado a código y razonamiento. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La cuantización Q4_K_M con IMatrix es una técnica estándar de llama.cpp que asigna bits de forma no uniforme según la importancia de cada tensor, reduciendo el tamaño sin degradar en exceso la perplejidad.

La innovación técnica de este repositorio no está en el modelo sino en el empaquetado: `loom-port` traduce el GGUF a programas `.loom` que el runtime hrx-loom compila y ejecuta sobre ROCm. El paquete fija el commit exacto del runtime (`4804a0259e` de ROCm/hrx-system más backports) y verifica los ficheros fuente con sha256 mediante `loom-fetch`. La model card indica que el modelo upstream tiene capacidad de entrada de imagen, pero Loom no la soporta; el soporte de tool calling, razonamiento y muestreo aparece como "no determinado" en la tabla de características.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI.
- Razonamiento con etiquetas think: el nombre del modelo lo declara, pero la model card marca el soporte como "no determinado" en Loom.
- Generación de código: el checkpoint base incluye `NEO-CODE` en su denominación.
- Tool calling: no determinado en este paquete.
- Agentes y razonamiento multi-paso: no determinado; existe una puerta de validación (`agent`) sin mediciones registradas.
- Capacidades multilingües: no disponibles.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Audio: no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Ejecución local en AMD Strix Halo: el paquete está diseñado específicamente para Ryzen AI Max+ 395 (gfx1151), de modo que un equipo con esa APU puede servir el modelo de 40B en Q4_K_M sin GPU discreta, usando `loom-serve` con `--pool_backing=fixed`.
- Evaluación de runtimes alternativos a llama.cpp: investigadores que comparan el rendimiento y la corrección de hrx-loom frente a llama.cpp pueden usar este paquete junto con las puertas `golden`, `compare` y `kl` de loom-benchmark.
- Integración en Lemonade: el flujo `lemonade pull` permite desplegar el modelo como servidor local compatible con OpenAI para aplicaciones de escritorio, aunque la model card advierte de que la versión publicada de Lemonade aún no sirve estos programas.
- Asistencia de código en local: el checkpoint base está orientado a código (`NEO-CODE`) y el contexto de 40.960 tokens permite pegar módulos completos o varios ficheros en una misma petición.
- Experimentación con modelos sin filtros de rechazo: el sufijo `Uncensored` indica que el fine-tune elimina parte de los rechazos del modelo original, útil para investigación sobre seguridad y alineamiento, siempre con las cautelas legales correspondientes.
- Prototipado de agentes con tool calling: una vez que las puertas `agent` y `agent_think_off` estén medidas, el paquete podría emplearse en bucles multi-turno con herramientas, aunque hoy no hay evidencia registrada de que funcione.
- Docencia y reproducción: el repositorio documenta el commit exacto del runtime y las comprobaciones sha256, lo que facilita reproducir el entorno en un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones para Strix Halo "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, un modelo de 40B en Q4_K_M ocupa del orden de 22-25 GB de pesos, más overhead de contexto y pool; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único dispositivo mencionado en la documentación.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el runtime hrx-loom está construido sobre ROCm.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit de loom-port) y Lemonade (`lemonade pull`), aunque la model card advierte de que la versión publicada de Lemonade no puede servir estos programas todavía.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp en Strix Halo aún no se han repetido.
- Ajuste recomendado: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de finalizaciones GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (loom-draft, Qwen3.6-40B fine-tune) | 40B | 40.960 tokens (preset Loom) | Loom (`.loom`) | MIT | 0 descargas, borrador |
| DavidAU/Qwen3.6-40B-...-Di-IMatrix-MAX-GGUF (base) | 40B | no disponible | GGUF | MIT (según el paquete) | público en HF |
| Qwen3.6-40B original | 40B | no disponible | safetensors/GGUF | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete se generó contra un commit concreto de loom-port y hrx-loom; las versiones publicadas (0.3.0 y Lemonade) no pueden servirlo. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: ninguna de las puertas de loom-benchmark tiene mediciones registradas para Strix Halo; no hay garantía de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento con etiquetas think y muestreo figuran como "no determinado".
- Sin soporte de imagen: el modelo upstream acepta imágenes, pero Loom no.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens.
- Modelo "uncensored": el fine-tune elimina parte de los rechazos del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad ni de sesgos.
- Idiomas: no se documenta qué idiomas soporta.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del checkpoint base de DavidAU y la del modelo original Qwen3.6 antes de uso comercial.
- Tamaño del repositorio declarado como 0,0 GB, lo que sugiere que los pesos pueden no estar completos o que el paquete es un esqueleto.
- La búsqueda web no ha devuelto información sobre este repositorio; los resultados se refieren a productos homónimos (Loom de grabación de vídeo, Loom de moda).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-D-e19e28a7-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
