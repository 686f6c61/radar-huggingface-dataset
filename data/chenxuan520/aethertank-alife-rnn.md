# chenxuan520/AetherTank-ALife-RNN

## Resumen

AetherTank-ALife-RNN es un repositorio de investigación sobre vida artificial y neuroevolución publicado por el usuario chenxuan520 en Hugging Face. No es un modelo de lenguaje: es un banco de experimentos que contiene los genomas (pesos de redes neuronales recurrentes) y las trazas de evolución de una simulación de ecosistema ejecutada en PyTorch con CUDA. Cada agente ("criatura") está controlado por una RNN Leaky de 884 parámetros con arquitectura `34 → 16 → 4`, acompañada de seis genes morfológicos continuos y heredables (dieta, tamaño, velocidad, campo de visión, caparazón y color).

El experimento se ejecutó en una GPU Tesla T4 (entorno Colab) a lo largo de tres ecosistemas —`genesis`, `iceage` y `apex`— acumulando 101.000 ticks, más de 150.000 eventos de reproducción y más de 143.000 eventos de caza real, con un máximo de generación alcanzado de Gen 115. La evolución es completamente emergente: según la model card, no hay reglas manuales ni función de recompensa, sino selección natural pura sobre los genomas.

Su relevancia es acotada pero específica: sirve como material reproducible para estudiar dinámicas Lotka-Volterra, especiación, carreras de armamentos (reina roja) y coevolución depredador-presa con agentes neuronales, además de incluir un fixture de paridad numérica entre PyTorch CUDA y un simulador JavaScript en Float32 con error inferior a 1.4e-7.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN Leaky recurrente (`34 → 16 → 4`) por agente; bucle de simulación vectorizado en PyTorch CUDA |
| Parámetros totales | 884 parámetros por cerebro RNN (más 6 genes morfológicos continuos por individuo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana recurrente de 16 unidades ocultas) |
| Tipos de cuantización | No disponible (pesos en punto flotante; se reporta validación cruzada Float32 entre PyTorch CUDA y JS) |
| Idiomas soportados | zh, en (documentación y etiquetas del repositorio) |
| Licencia | MIT |
| Formato de pesos | JSON (snapshots de población en `artifacts/epochs/*.json` y crónicas en `artifacts/chronicle_*.json`) |

## Arquitectura y entrenamiento

El cerebro de cada criatura es una red neuronal recurrente Leaky de 16 unidades ocultas que recibe 34 entradas y produce 4 salidas de control motor. No hay backpropagation ni gradiente: el ajuste de pesos se produce mediante neuroevolución (selección, mutación y herencia) dentro del simulador. Los seis genes morfológicos continuos modulan rasgos físicos y sensoriales (dieta, tamaño, velocidad, campo de visión, caparazón y color) que a su vez condicionan la interacción con el entorno y con otros agentes.

El entrenamiento es implícito: la población se evalúa en un entorno de simulación vectorizado en CUDA, con dinámica de depredación y reproducción. La model card reporta tres ecosistemas con resultados distintos: `genesis` (45.000 pasos, 64.958 reproducciones, 62.164 cazas, Gen 115) con divergencia en dos nichos (herbívoros pequeños con visión amplia de 215° y depredadores un 70% más grandes con visión binocular de largo alcance); `iceage` (28.000 pasos, 24.696 reproducciones, 22.059 cazas, Gen 93) con pulsos de frío de ±68% que seleccionan cuerpos más pequeños y metabólicamente eficientes, y herbívoros con visión telescópica (`fov=0.36`); y `apex` (28.000 pasos, 60.860 reproducciones, 59.141 cazas, Gen 96) con carrera de armamentos tipo reina roja y caparazones cercanos al máximo (0,95–0,96).

Como innovación técnica destacable, el repositorio incluye un fixture de paridad (`artifacts/parity_fixture.json`) que verifica la coincidencia frame a frame entre la implementación PyTorch CUDA y un simulador JavaScript en Float32, con discrepancia máxima inferior a 1.4e-7.

## Capacidades

- Simulación de vida artificial con agentes controlados por RNN Leaky de 884 parámetros y morfología genética de 6 dimensiones.
- Neuroevolución sin función de recompensa ni reglas manuales: selección natural sobre poblaciones.
- Coevolución depredador-presa con dinámica de tipo Lotka-Volterra registrada en las crónicas.
- Registro de linajes y árboles de especies, curvas de evolución de órganos y snapshots de población por época.
- Reproducción numérica entre backends: paridad PyTorch CUDA frente a JavaScript Float32 con error < 1.4e-7.
- Ejecución vectorizada en GPU (probada en Tesla T4).
- No soporta generación de texto, tool calling, agentes de propósito general, visión ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Investigación en vida artificial y neuroevolución: usar los genomas y crónicas como punto de partida reproducible para estudiar especiación y divergencia de nichos en `genesis`, donde se observa la separación entre herbívoros pequeños de visión amplia y depredadores mayores con visión binocular.
- Estudio de dinámicas Lotka-Volterra: analizar las series de población registradas en `artifacts/chronicle_*.json` para validar modelos matemáticos de oscilaciones depredador-presa bajo perturbaciones ambientales como los pulsos de frío de `iceage`.
- Experimentos de selección bajo estrés ambiental: reproducir el escenario `iceage` con pulsos de ±68% para evaluar cómo la presión selectiva reduce tamaño corporal y metabología y reconfigura rasgos sensoriales.
- Análisis de carreras de armamentos (reina roja): emplear el ecosistema `apex` para estudiar la escalada coevolutiva que lleva los genes de caparazón a valores de 0,95–0,96 y a tasas altas de caza y reproducción.
- Validación de motores de simulación: usar `artifacts/parity_fixture.json` como test de regresión numérica al portar el motor entre PyTorch CUDA y otros backends (por ejemplo, JavaScript Float32), exigiendo error < 1.4e-7.
- Docencia y divulgación: el repositorio incluye `docs/methodology.md` con el modelo matemático y el análisis dinámico, lo que permite montar prácticas sobre selección natural computacional sin construir el simulador desde cero.
- Reproducción de experimentos en GPU de consumo: al tratarse de un motor vectorizado en CUDA con redes de 884 parámetros, es viable reejecutar barridos de evolución en una GPU Tesla T4 o equivalente para comparar resultados con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del propio experimento de simulación:

| Ecosistema | Pasos | Reproducciones | Cazas | Generación máxima | Rasgo emergente |
|---|---:|---:|---:|---:|---|
| `genesis` | 45.000 | 64.958 | 62.164 | Gen 115 | Divergencia en dos nichos: herbívoros pequeños con visión de 215° y depredadores +70% de tamaño con visión binocular |
| `iceage` | 28.000 | 24.696 | 22.059 | Gen 93 | Reducción corporal y metabólica bajo pulsos de ±68%; herbívoros con `fov=0.36` |
| `apex` | 28.000 | 60.860 | 59.141 | Gen 96 | Carrera de armamentos; caparazón en 0,95–0,96 |

Métrica adicional: error de paridad PyTorch CUDA frente a JavaScript Float32 inferior a 1.4e-7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el experimento se ejecutó en una GPU Tesla T4 (16 GB) en Colab, y los cerebros individuales son de 884 parámetros, por lo que el coste dominante es el estado de la población vectorizada, no los pesos.
- GPU recomendadas: el autor reporta ejecución en Tesla T4; cualquier GPU NVIDIA con soporte CUDA es candidata, aunque no se publican requisitos mínimos.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras tarjetas consumer; al ser un motor PyTorch CUDA, es razonable esperar que funcione en ellas, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: el repositorio incluye el código del motor en `sim/` (PyTorch CUDA) y un simulador JavaScript Float32 para validación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Solo se reporta el volumen total del experimento (101.000 ticks, 150.000+ reproducciones, 143.000+ cazas) sin cifras de rendimiento por segundo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (bancos de genomas de vida artificial con neuroevolución en RNN) con los que establecer una comparativa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un asistente: no genera texto, no sigue instrucciones y no soporta tool calling, agentes ni razonamiento multi-paso. Su uso previsto es la simulación.
- Los resultados reportados (divergencia de nichos, reducción corporal, escalada de caparazón) proceden de un único conjunto de experimentos en tres ecosistemas; no hay datos de réplicas independientes ni de significación estadística en la información disponible.
- La ausencia de función de recompensa y de reglas manuales es una afirmación del autor en la model card; no se aporta una auditoría externa del código del simulador en la información proporcionada.
- Los pesos están en JSON y dependen del código del simulador para interpretarse; no hay formato estándar de interoperabilidad con frameworks de inferencia convencionales.
- La paridad numérica verificada (< 1.4e-7) se refiere a PyTorch CUDA frente a JavaScript Float32; no se reportan pruebas de paridad con otros backends ni con otras precisiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentación está mayoritariamente en chino; la adopción y el soporte de la comunidad son limitados.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre la idoneidad de los artefactos para producción.
- Riesgo de alucinación: no aplica en el sentido habitual de un LLM; el riesgo relevante es interpretar los resultados de la simulación como evidencia general sobre evolución o inteligencia.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/AetherTank-ALife-RNN
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
