# karelnagel/alpamayo2-edge-lat2v

## Resumen

Alpamayo 2 Edge `lat2v` es un ajuste fino del modelo vision-lenguaje-acción (VLA) Alpamayo 2 Edge de NVIDIA, orientado a la conducción autónoma. Lo desarrolla el usuario independiente karelnagel y adapta el modelo original, pensado para el rig de seis cámaras de NVIDIA, a una configuración de solo dos cámaras frontales: una gran angular de 120 grados y una teleobjetivo de 30 grados. El modelo genera trayectorias de conducción directamente a partir de las imágenes, sin mapa ni reglas heurísticas intermedias.

El modelo base es un VLA que combina un modelo de lenguaje y visión con un experto de trayectoria que emplea flow matching y un muestreador de Euler de pocos pasos. El ajuste fino corrige tres defectos del modelo original con entrada de dos cámaras: un sesgo de 0,4 m a la izquierda del centro del carril, un giro insuficiente en curvas y una alta variabilidad entre fotogramas que provocaba oscilación en el carril. Con 2.651.163.378 parámetros y un repositorio de 8,4 GB, está diseñado para ejecutarse en la rama `alpamayo` de openpilot sobre un dispositivo Asius v0 con GPU AMD externa.

Es relevante porque demuestra que un VLA de conducción de NVIDIA puede adaptarse con LoRA a un hardware y una configuración de sensores distintos en menos de cuatro horas de entrenamiento sobre dos GPU de consumo, manteniendo el rendimiento del modelo original de seis cámaras en los clips de NVIDIA (0,11 m de error lateral a 3 s). Aun así, es software de investigación y no un sistema de conducción certificado para seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (modelo de lenguaje y visión con experto de trayectoria por flow matching); detalles internos del transformer no disponibles |
| Parametros totales | 2.651.163.378 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (historial de cinco fotogramas por cámara en -2, -1, -0,5, -0,1 y 0 s) |
| Tipos de cuantizacion | BF16 (checkpoint completo y runtime), FP8 y 4 bits con escalas (runtime openpilot) |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (pesos); Apache-2.0 para el código de NVIDIA; MIT para el runtime de openpilot |
| Formato de pesos | safetensors (`00000.safetensors`, `00001.safetensors`); `weights.bin` + `index.json` en FP8/4 bits; caché de grafos compilados para AMD gfx1200 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del VLA Alpamayo 2 Edge de NVIDIA: un modelo de lenguaje y visión que procesa las imágenes de cámara y el texto de navegación, acoplado a un experto de trayectoria que genera el plan de conducción mediante flow matching con un muestreador de Euler de dos pasos y ruido inicial cero. El ajuste fino aplica LoRA de rango 16 sobre el experto de trayectoria y LoRA de rango 8 sobre las partes de lenguaje y visión del VLM, y después fusiona los pesos en el checkpoint final.

El entrenamiento parte de la revisión `b92b6aa326bd3e2235db28f248ad5a30b5890e64` del modelo base. La función de pérdida combina flow matching, una pérdida sobre el plan que produce el muestreador de dos pasos con ruido cero y una pérdida de error transversal en metros. Los datos son vistas de dos cámaras de clips de `nvidia/PhysicalAI-Autonomous-Vehicles` con la trayectoria humana como objetivo, más unas 5.700 secuencias de un Tesla Model 3 con cámaras Asius v0 cuyos objetivos vuelven al centro del carril en unos 3 s. Se entrenó una época durante 3 h 48 min en dos AMD RX 7900 XTX.

## Capacidades

- Generación de trayectorias de conducción a partir de dos cámaras frontales (120 y 30 grados) a 768x432.
- Procesamiento multimodal de visión e historial temporal: cinco fotogramas por cámara en -2, -1, -0,5, -0,1 y 0 s.
- Condicionamiento por texto de navegación: `Continue straight.` sin ruta y texto de maniobra cuando está a 150 m o menos.
- Razonamiento greedy sobre el estado de la escena para producir el plan.
- Decodificación por flow matching con muestreador de Euler de dos pasos y ruido inicial cero (temperatura 0).
- Integración con el runtime de openpilot en la rama `alpamayo`, con reemplazo del modelo grande de conducción y respaldo del modelo pequeño si no hay plan utilizable.
- Ejecución con pesos FP8 y 4 bits en GPU AMD gfx1200 (RX 9060, RX 9060 XT), con grafos compilados precacheados.
- No soporta tool calling, function calling ni razonamiento multi-paso general: es un modelo especializado de acción.

## Casos de uso

- Conducción asistida experimental en openpilot: el modelo sustituye al modelo grande de conducción en la rama `alpamayo` y genera el plan directamente desde dos cámaras, manteniendo el carril en recta como el modelo estándar de openpilot según la prueba en carretera del 24 de noviembre de 2026.
- Adaptación de un VLA de NVIDIA a un rig reducido de dos cámaras: sirve como referencia de ajuste fino con LoRA para quien quiera reutilizar Alpamayo 2 Edge con menos sensores y corregir sesgos sistemáticos de planificación.
- Investigación en planificación end-to-end: el modelo permite estudiar cómo un VLM condicionado por texto de navegación produce trayectorias y cómo afectan el ruido inicial y el número de pasos de difusión al plan.
- Despliegue en hardware de consumo con GPU AMD: los pesos FP8 y 4 bits y la caché de grafos para gfx1200 permiten ejecutar el modelo en RX 9060 y RX 9060 XT, útil para prototipos de bajo coste.
- Evaluación comparativa de ajustes finos: sus métricas offline (posición en carril, ruido del plan, oscilación, ratio de giro) permiten comparar variantes de ajuste sobre el mismo modelo base con un protocolo reproducible.
- Docencia y demostraciones de VLA para automoción: al ser software de investigación con licencia abierta, se puede usar en entornos académicos para ilustrar el pipeline visión-lenguaje-acción en conducción.
- Validación de pérdidas específicas de dominio: la combinación de flow matching, pérdida del plan muestreado y pérdida transversal en metros sirve de ejemplo para diseñar funciones de pérdida en planificación de trayectorias.

## Benchmarks y rendimiento

Resultados offline del autor frente al modelo original con la misma entrada de dos cámaras:

| Metrica | Original | lat2v |
|---|---|---|
| Posición en carril donde se estabiliza el plan (izquierda negativa) | -0,48 m | +0,07 m |
| Ruido del plan a 40 m (desviación típica) | 0,095 m | 0,047 m |
| Oscilación simulada en el carril (pico a pico) | 1,00 m | 0,32 m |
| Ratio de giro a 3 s en el coche de prueba (1 = giro conducido) | 0,75 | 0,93 |
| Error lateral a 3 s en clips de NVIDIA | no disponible | 0,11 m (original de seis cámaras: 0,11 m) |

Los pesos FP8 del runtime de openpilot dan las mismas puntuaciones con una tolerancia de 0,02 m. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 2,65 mil millones de parámetros, el checkpoint BF16 ocupa unos 5,3 GB y el repositorio completo 8,4 GB, por lo que la inferencia en BF16 requiere del orden de 6-8 GB de VRAM; en FP8 y 4 bits baja sustancialmente.
- GPU recomendadas: AMD RX 9060 y RX 9060 XT (gfx1200) con la caché de grafos incluida; el entrenamiento se hizo en dos AMD RX 7900 XTX.
- Cabe en GPU de consumo: sí, en la familia AMD gfx1200 indicada; no se documenta soporte para NVIDIA en esta ficha.
- Opciones de despliegue: runtime de la rama `alpamayo` de asiusai/openpilot, que descarga los ficheros de `openpilot/` y verifica cada SHA-256; el código de NVIDIA (`alpamayo2-edge`) permite cargar el checkpoint completo en BF16 para entrenamiento posterior.
- Latencia y throughput: no disponibles; la caché de grafos evita unos 30 minutos de compilación en el primer arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karelnagel/alpamayo2-edge-lat2v | 2,65 mil millones | no disponible | Error lateral 0,11 m a 3 s en clips NVIDIA; posición en carril +0,07 m | openmdw-1.1 | Hugging Face |
| nvidia/Alpamayo2-Edge (base) | no disponible en la información | no disponible | Posición en carril -0,48 m con dos cámaras; 0,11 m de error lateral con seis cámaras | openmdw-1.1 | Hugging Face |
| openpilot estándar (modelo grande de conducción) | no disponible | no disponible | Referencia de comportamiento en carretera citada por el autor | MIT (runtime) | Repositorio openpilot |

No se dispone de datos de otros VLA de conducción comparables en la información proporcionada.

## Limitaciones y advertencias

- Es software de investigación, no un sistema de conducción certificado para seguridad; el conductor debe supervisar en todo momento.
- Los datos de vista real provienen de un solo coche, un solo montaje de cámara y una sola región, lo que limita la generalización.
- En curvas el modelo empieza a girar demasiado pronto, según la prueba en carretera del 24 de noviembre de 2026.
- No se han probado condiciones de noche, lluvia, nieve ni tráfico denso.
- Solo se entrenaron y probaron los ajustes indicados (dos cámaras, ruido cero, dos pasos de Euler, razonamiento greedy); con ruido aleatorio y 10 pasos los planes difieren.
- Riesgo de alucinación y de planes no utilizables: en la rama de openpilot, si el plan no es válido, conduce el modelo pequeño de respaldo.
- Idioma limitado al inglés para el texto de navegación.
- La licencia OpenMDW-1.1 de los pesos impone condiciones que deben revisarse antes de un uso comercial; el código de NVIDIA es Apache-2.0 y el runtime de openpilot es MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karelnagel/alpamayo2-edge-lat2v
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Rama de openpilot: https://github.com/asiusai/openpilot/tree/alpamayo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
