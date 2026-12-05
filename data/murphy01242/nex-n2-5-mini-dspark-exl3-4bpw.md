# murphy01242/Nex-N2.5-mini-DSpark-EXL3-4bpw

## Resumen
Nex-N2.5-mini-DSpark-EXL3-4bpw es un modelo borrador (draft model) de decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario murphy01242 y está diseñado para acelerar la inferencia de su modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw (derivado de nex-agi/Nex-N2.5-mini) sobre GPUs NVIDIA GB10 (DGX Spark). Su función es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo la latencia por token.

El modelo se construye sobre una arquitectura Qwen3DSparkModel de 5 capas con 389M parámetros, cuantizada con EXL3 a 4 bits por peso (367,8 MiB en disco, unos 0,37 GiB de VRAM adicional). Se ha entrenado on-policy contra las activaciones ocultas del modelo objetivo y sus logits Top-16, con una cabeza de confianza calibrada mediante Platt scaling de dos parámetros.

Su relevancia es práctica: en cargas de trabajo estructuradas (JSON de acciones de juego, tool calling) multiplica el throughput hasta 2,62× y 2,06× respectivamente, con latencias de 6,95–7,49 ms por token. Está pensado para bucles de agentes y voz en tiempo real donde cada milisegundo cuenta. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3DSparkModel (draft model para decodificacion especulativa, 5 capas) |
| Parametros totales | 192.816.897 (dato de safetensors); la model card indica 389M para el modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso configura 16384 tokens de cache |
| Tipos de cuantizacion | EXL3-4bpw (Real-Hessian, 4 bits por peso en las 36 capas lineales) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento
El modelo es un borrador especulativo de 5 capas que se engancha al modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw tomando sus activaciones ocultas en las capas [3, 11, 19, 27, 35]. Incorpora un mecanismo Markov con markov_rank=256 y block_size=15, además de una cabeza de confianza calibrada con Platt scaling de dos parámetros que permite aplicar umbrales de aceptación (draft_conf_threshold y draft_cum_threshold) para controlar el equilibrio entre velocidad y tasa de aceptación.

El entrenamiento es on-policy, destilado directamente contra el modelo objetivo: se usan las activaciones ocultas del target y sus logits Top-16, con una pérdida combinada KL+CE y autoalimentación Markov. Se inicializa (warm-start) desde el backbone Apache-2.0 openbmb/MiniCPM-V-4.7-35B-A3B-DSpark. La cuantización EXL3-4bpw usa Hessiano real (X^T X) sobre las 36 capas lineales. La model card reporta ganancias de aceptación tras la destilación on-policy: de 1,81 a 3,66 tokens aceptados de media en JSON de juego (+102%) y de 2,42 a 3,08 en scripting Lua (+27%).

## Capacidades
- Decodificación especulativa: propone tokens candidatos para que el modelo objetivo los verifique en paralelo.
- Aceleración de salidas estructuradas: mejor rendimiento relativo en JSON y bucles de tool calling.
- Soporte de tool calling y flujos agénticos (heredado del modelo objetivo).
- Generación de código (Python, Lua, Rust) como carga de trabajo acelerada.
- Planificación en chino e inglés.
- Ajuste fino de la agresividad del borrador mediante umbrales de confianza y número de tokens propuestos (num_draft_tokens=7 recomendado).
- No es un modelo autónomo: requiere el modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw y el runtime exllamav3.

## Casos de uso
- Agentes de voz en tiempo real: con latencias de 6,95–7,49 ms por token en JSON y tool calling, permite que un bucle de control por voz responda de forma casi instantánea; es el escenario para el que se entrenó.
- Tool calling de baja latencia: en pipelines donde el modelo debe emitir llamadas a funciones estructuradas, el borrador eleva el throughput de 64,9 a 133,6 tok/s (2,06×), reduciendo el tiempo hasta la primera acción.
- Control de agentes en videojuegos: la carga "Game JSON Actions" pasa de 54,8 a 143,8 tok/s (2,62×), adecuada para decisiones por turno en tiempo real.
- Asistentes de código interactivos: acelera la generación de Python (de 63,1 a 85,1 tok/s) y Lua (de 64,1 a 91,8 tok/s) en entornos de edición con retroalimentación inmediata.
- Planificación bilingüe en/zh: útil en asistentes que alternan inglés y chino, con una aceleración modesta (1,31×) pero positiva.
- Despliegue en DGX Spark / GB10: con solo 0,37 GiB de VRAM adicional sobre el modelo objetivo, encaja en entornos de un solo dispositivo con memoria limitada.
- Prototipado de latencia en producción: permite comparar configuraciones de umbrales (conf 0,35, cum 0,14, n=7) para ajustar el compromiso velocidad/aceptación.

## Benchmarks y rendimiento
Resultados reportados en la model card sobre NVIDIA GB10, temperatura 0,0, n=7, umbral de confianza 0,35 y umbral acumulado 0,14.

| Carga de trabajo | Baseline (tok/s) | Baseline (ms/tok) | Con DSpark (tok/s) | Con DSpark (ms/tok) | Aceleracion | TTFT | Aceptados/Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Game JSON Actions | 54,8 | 18,2 | 143,8 | 6,95 | 2,62× | 172,4 ms | 74/90 |
| Tool Calling | 64,9 | 15,4 | 133,6 | 7,49 | 2,06× | 114,7 ms | 177/220 |
| Lua Scripting | 64,1 | 15,6 | 91,8 | 10,9 | 1,43× | 135,1 ms | 128/220 |
| Python Coding | 63,1 | 15,8 | 85,1 | 11,8 | 1,35× | 117,3 ms | 116/220 |
| Chinese Planning | 63,0 | 15,9 | 82,6 | 12,1 | 1,31× | 135,1 ms | 105/220 |
| Media 5 tareas | 62,8 | 15,9 | 97,8 | 10,2 | 1,56× | 134,9 ms | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM adicional para el borrador: aproximadamente 0,37 GiB (367,8 MiB en disco) sobre el modelo objetivo.
- GPU de referencia: NVIDIA GB10 (DGX Spark), plataforma sobre la que se midieron los resultados.
- No cabe ni está pensado para GPUs de consumo convencionales de forma aislada: requiere ejecutar junto al modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw, cuyo consumo de VRAM no se detalla en la información disponible.
- Runtime: exllamav3 (librería exllamav3), con CacheLayer_quant y cache configurada a 16384 tokens, batch 1, historial 16.
- Configuración recomendada de latencia: num_draft_tokens=7, draft_conf_threshold=0,35, draft_cum_threshold=0,14, max_draft_steps=7.
- Throughput y latencia medidos: 97,8 tok/s de media (10,2 ms/token) y TTFT medio de 134,9 ms en GB10.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato EXL3; requiere exllamav3.

## Comparativa con modelos similares
No se dispone de información sobre otros borradores especulativos comparables en la documentación proporcionada. Como referencia, el propio modelo cita el backbone del que parte:

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-DSpark-EXL3-4bpw | 192,8M (safetensors) / 389M (model card) | no disponible | Draft especulativo | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM-V-4.7-35B-A3B-DSpark | no disponible | no disponible | Backbone de warm-start | Apache-2.0 | Hugging Face |
| nex-agi/Nex-N2.5-mini | no disponible | no disponible | Modelo objetivo (base) | no disponible | Hugging Face |

No disponible para el resto de alternativas de la misma categoría.

## Limitaciones y advertencias
- No es un modelo generativo autónomo: solo funciona como borrador acoplado al modelo objetivo Nex-N2.5-mini-EXL3-4.14bpw y al runtime exllamav3.
- Dependencia fuerte del target: los puntos de enganche de capas [3, 11, 19, 27, 35] y la destilación están calibrados para ese modelo concreto; no es portable a otros modelos sin reentrenamiento.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- La aceleración es desigual: excelente en JSON y tool calling (2,62× y 2,06×), pero modesta en planificación en chino (1,31×) y en código Python (1,35×).
- Riesgo de alucinación heredado del modelo objetivo; el borrador no corrige errores del target, solo propone tokens que este verifica.
- Los umbrales de confianza afectan al equilibrio velocidad/aceptación: configuraciones demasiado agresivas pueden degradar la tasa de aceptación y anular la ganancia.
- Los parámetros reportados difieren entre fuentes (192,8M en safetensors frente a 389M en la model card); conviene verificar antes de dimensionar recursos.
- Aunque la licencia es Apache-2.0, el uso comercial está sujeto también a las condiciones del modelo objetivo y del backbone.
- Descargas y likes a cero en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/murphy01242/Nex-N2.5-mini-DSpark-EXL3-4bpw
- Modelo objetivo: https://huggingface.co/murphy01242/Nex-N2.5-mini-EXL3-4.14bpw
- Modelo base nex-agi/Nex-N2.5-mini: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Backbone de warm-start: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Modelo Drama-3-EXL3-4.14bpw citado en la model card: https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
