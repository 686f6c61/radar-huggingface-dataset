# latentport/latentport-4-27b-research-preview

## Resumen

LatentPort-4-27B Research Preview es un puente de transferencia de estado entre dos modelos Qwen: Qwen3.5-4B (origen) y Qwen3.8-27B (destino). No es un modelo de lenguaje independiente, sino un conjunto de artefactos de pesos (un "bridge") que permite capturar el estado interno del modelo pequeño tras procesar el prompt completo y transferirlo al modelo grande, de modo que este ultimo genera la respuesta sin procesar ni un solo token del prompt. Lo desarrolla Simon P. Villani bajo el proyecto LatentPort.

El problema que resuelve es el coste de prefill (TTFT) en modelos grandes: en lugar de que el 27B procese prompts largos, el 4B hace el prefill y el puente traduce atencion, estado recurrente, convolucion y estado oculto terminal al espacio del 27B. En la evaluacion publicada, el compuesto mejora el exito estricto de tareas del 4B nativo en 18,75 puntos porcentuales (confirmacion B: 23/64 frente a 11/64) y reduce el TTFT mediano hasta 2,19x en prompts de ~16K tokens, aunque el 27B nativo sigue siendo superior en calidad (29/64).

Es una "research preview" archivada, ligada a un par exacto de checkpoints y a un runtime fijado (NF4/BF16 sobre RTX 5090). El autor recomienda usar el repositorio canonico LPBridge-Qwen3.5-4b-Qwen3.8-27b para aplicaciones nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bridge de transferencia de estado (attention, recurrent, convolution y hidden state terminal) entre Qwen3.5-4B y Qwen3.8-27B; no es un modelo autonomo |
| Parametros totales | No disponible (el repo pesa 2,6 GB; los modelos base son 4B y 27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado con prompts de hasta ~16K tokens |
| Tipos de cuantizacion | Runtime de investigacion NF4/BF16; existe un companion GGUF nativo (no compatible con loaders GGUF estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para los pesos del bridge; los modelos base y dependencias nativas conservan sus licencias |
| Formato de pesos | Safetensors (bundle de ~2,6 GB con manifiestos y artefactos del bridge) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer nuevo: es un puente ("LPBridge") que opera sobre dos modelos Qwen preentrenados. El flujo es: el modelo fuente (Qwen3.5-4B) procesa el prompt completo, incluida la pregunta, y captura su estado interno; el puente traduce ese estado (atencion, estado recurrente, convolucion y estado oculto terminal) al espacio del modelo destino (Qwen3.8-27B); el destino instala el estado traducido y decodifica la respuesta sin haber procesado ningun token del prompt.

No se dispone de datos sobre el procedimiento de entrenamiento del puente (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones adicionales como decodificacion especulativa. La innovacion principal documentada es la propia transferencia de estado entre modelos de distinta escala para reducir el coste de prefill y el TTFT.

## Capacidades

- Generacion de texto en ingles mediante el modelo destino (Qwen3.8-27B) condicionada al estado transferido desde el modelo fuente.
- Transferencia de estado entre modelos de distinta escala (4B a 27B) para evitar el prefill en el modelo grande.
- Reduccion de TTFT en prompts largos (hasta 2,19x en ~16K tokens segun la evaluacion publicada).
- Soporte de modo "thinking" en la API actual del paquete (parametro `thinking=False` en el ejemplo de uso).
- Soporte de sesiones multi-turno mediante `port.target.session(transferred)` y `session.ask(...)`.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Investigacion en transferencia de estado entre modelos: reproducir la evaluacion publicada con el runtime fijado (Windows x64, Python 3.11, CUDA 13.0, RTX 5090) para estudiar como se comporta la traduccion de estado entre un 4B y un 27B.
- Reduccion de latencia en pipelines de inferencia con prompts largos: usar el 4B para prefill y el 27B para decodificar, aprovechando la mejora de TTFT de hasta 2,19x en ~16K tokens documentada en la evaluacion.
- Experimentos de memoria y KV-cache: el puente transfiere estado de atencion y recurrente, lo que permite estudiar el coste de memoria de mantener dos modelos residentes frente a uno solo.
- Evaluacion comparativa de calidad: usar el compuesto como linea base en estudios que midan la brecha de calidad entre un modelo pequeno con estado transferido y el modelo grande nativo (23/64 frente a 29/64 en confirmacion B).
- Prototipado de APIs de sesion: el paquete LatentPort expone `capture`, `translate` y `session`, util para construir demos de conversaciones multi-turno donde el estado se reutiliza entre turnos.
- Analisis de compatibilidad de checkpoints: el bundle incluye manifiestos y recibos SHA-256 que permiten verificar la correspondencia exacta entre pesos y revisiones, util en auditorias de reproducibilidad.

## Benchmarks y rendimiento

| Tarea completada | 4B nativo | LatentPort-4+27B | 27B nativo |
|---|---:|---:|---:|
| Panel A (64 tareas) | 9 / 64 | 26 / 64 | 29 / 64 |
| Confirmacion independiente B (64 tareas) | 11 / 64 | 23 / 64 | 29 / 64 |

Mejora de exito estricto en confirmacion B: +18,75 puntos porcentuales sobre el 4B nativo (intervalo de confianza pareado del 95%: +0,74 a +33,92 puntos). El 27B nativo sigue siendo superior en conjunto. Son tareas publicas adaptadas y propias, no puntuaciones oficiales de leaderboard.

| Longitud del prompt | Mediana TTFT 27B nativo | Mediana TTFT compuesto | Speedup TTFT pareado (IC 95%) |
|---|---:|---:|---:|
| Corto | 0,603 s | 0,513 s | 1,06x (0,87–1,29) |
| ~2K | 2,148 s | 1,295 s | 1,65x (1,61–1,69) |
| ~8K | 8,871 s | 4,459 s | 2,01x (1,96–2,05) |
| ~16K | 24,663 s | 11,087 s | 2,19x (2,15–2,23) |

Speedup TTFT pareado global en 32 peticiones: 1,67x (IC 95%: 1,49–1,86). Ocho peticiones independientes por longitud, tres repeticiones pareadas por peticion. Configuracion: RTX 5090, runtime NF4/BF16 fijado, modelos y puente residentes. El TTFT incluye prefill del fuente, traduccion de estado, instalacion y primer token emitido; excluye carga en frio. El primer token puede ser un token de razonamiento/control, no texto de respuesta util. No se establece una mejora en respuestas completas ni en throughput de decodificacion. No hay puntuaciones de calidad re-establecidas para el runtime GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el runtime de investigacion usa NF4/BF16 con ambos modelos residentes, lo que implica mantener en memoria un 4B y un 27B cuantizados.
- GPU recomendada segun la evaluacion: NVIDIA RTX 5090.
- Compatibilidad: la preview esta ligada a Windows x64, Python 3.11 y CUDA 13.0; no se debe inferir compatibilidad con checkpoints arbitrarios ni con loaders GGUF estandar.
- Cabe en GPU de consumo: si, segun la evaluacion publicada en una RTX 5090.
- Opciones de despliegue: paquete Python `latentport` (PyPI) con API `lp.load(...)`, backend `nf4`; bundle descargable con `hf download` y verificador `bundle.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediano del compuesto de 0,513 s (prompt corto) a 11,087 s (~16K tokens) en la configuracion evaluada; no se documenta throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (confirmacion B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentPort-4+27B (compuesto) | 4B + 27B + bridge | No disponible (~16K evaluado) | 23 / 64 | Apache-2.0 (bridge) | Hugging Face, preview archivada |
| Qwen3.5-4B nativo | 4B | No disponible | 11 / 64 | Licencia del modelo base | Modelo base en Hugging Face |
| Qwen3.8-27B nativo | 27B | No disponible | 29 / 64 | Licencia del modelo base | Modelo base en Hugging Face |

No se dispone de comparativas con otros puentes de transferencia de estado en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de la preview aplican solo al checkpoint y configuracion evaluados; las puntuaciones NF4/BF16 no son puntuaciones de calidad GGUF y no describen el puente canonico actual.
- El TTFT en caliente excluye la carga en frio y no establece mejoras en la velocidad de respuesta completa.
- El primer token emitido puede ser de razonamiento/control, no texto de respuesta util.
- La evaluacion de prosa fue con calificacion por IA con identidad oculta; las diferencias de plantilla y los juicios ambiguos limitan la generalizacion.
- La preview esta ligada a un par exacto de checkpoints y a un runtime fijado; no se debe inferir compatibilidad con checkpoints arbitrarios ni con loaders GGUF estandar.
- Solo soporta ingles.
- El 27B nativo sigue siendo superior en calidad global (29/64 frente a 23/64).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: los pesos del bridge son Apache-2.0, pero los modelos base y las dependencias nativas conservan sus licencias respectivas; verificar antes de uso comercial.
- No es un modelo de lenguaje autonomo; requiere el runtime y los modelos base para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/latentport-4-27b-research-preview
- Repositorio canonico LPBridge: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Resultados compuestos: COMPOSITE_RESULTS.json (incluido en el repositorio de Hugging Face)
