# labos-halo/gemma-4-26b-a4b-lab-os-lora

## Resumen

Lab OS Gemma (f3w2rftr6 u50) es un adaptador LoRA publicado por labos-halo sobre el modelo base google/gemma-4-26B-A4B-it, la variante instruction-tuned de la familia Gemma 4 de Google. El adaptador está entrenado para operar un laboratorio simulado: leer el estado de los instrumentos, comprobar límites, ejecutar acciones mediante llamadas a herramientas y verificar las lecturas de retorno. Se desarrolló con el framework Halo para la competición White Circle Halo, en la categoría ft-gemma.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, según la nomenclatura A4B del identificador. El adaptador hereda la ventana de contexto y las capacidades del modelo base, aunque la model card no detalla estos valores de forma explícita. El repositorio contiene únicamente los pesos LoRA en safetensors (aproximadamente 1 GB); el checkpoint fusionado en BF16 se publica por separado.

Su relevancia es acotada y muy específica: demuestra que un ajuste fino LoRA ligero puede transformar un modelo generalista en un agente de control de instrumentación dentro de un entorno simulado. La mejora reportada frente al modelo base es sustancial en ese dominio concreto (media de 0,0147 a 0,6559 en seis suites simuladas), pero no hay evidencia de que se transfiera a hardware físico ni a tareas fuera de la simulación. Es un modelo de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); el adaptador es LoRA sobre atención y proyecciones del base |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de aproximadamente 974,7 MB |
| Parametros activos | Aproximadamente 4.000 millones por token (MoE, según nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el fusionado en BF16) |
| Idiomas soportados | Inglés (etiqueta `en`; el modelo base puede soportar más idiomas, no detallado) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); checkpoint fusionado BF16 en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it en la revisión exacta `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. El modelo base es un transformer con arquitectura Mixture of Experts de 26.000 millones de parámetros totales y unos 4.000 millones activos, en la línea de las variantes eficientes de la familia Gemma. El adaptador LoRA se carga con PEFT y modifica las proyecciones del modelo base; no se especifican en la model card los rangos, módulos objetivo ni hiperparámetros del LoRA.

El entrenamiento es un ajuste fino por imitación sobre episodios de laboratorio simulados. La secuencia de linaje es W-PP-4000, R6d-B step 100, F3 u300, F3r u80, F3e u100, F3ePot u100 y finalmente f3w2rftr6 u50, con 50 actualizaciones adicionales sobre una mezcla de entrenamiento compartida de 400 filas (generación `1796789780203921`). El prefijo del checkpoint registra 124 exposiciones objetivo y 276 de replay. Los datos provienen íntegramente de un simulador, generados por profesores programados y por un adaptador anterior del modelo base; no se usó ningún dato de instrumentos reales. No se menciona RLHF ni DPO.

## Capacidades

- Control de instrumentación simulada mediante llamadas a herramientas: lectura de estado, comprobación de límites, ejecución de acciones y verificación de lecturas de retorno.
- Razonamiento multi-paso orientado a agentes: el modelo encadena observación, decisión y comprobación dentro de un episodio.
- Soporte de tool calling / function calling, requisito implícito para operar el simulador.
- Generación de texto en inglés.
- Capacidad de operar seis suites simuladas distintas: HPLC, PPMS, potenciostato, CSTR, Manual2Driver y ScreenCheck.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.
- Capacidad multilingüe: no documentada; la etiqueta de idioma es solo `en`.

## Casos de uso

- Automatización de experimentos en simulador: el modelo puede ejecutar ciclos completos de lectura de estado, ajuste de parámetros y verificación en entornos simulados de HPLC o potenciostato, lo que permite validar protocolos antes de tocar hardware real.
- Generación de scripts de control de instrumentos: a partir de una descripción de protocolo, el adaptador produce secuencias de llamadas a herramientas coherentes con las APIs del simulador, útil como punto de partida para integraciones reales.
- Formación y evaluación de agentes científicos: sirve como referencia de comportamiento en benchmarks de control de laboratorio, ya que la model card incluye un arnés de evaluación reproducible con semillas fijas.
- Pruebas de pipelines de tool calling en CI: al ser un adaptador ligero sobre un base MoE, se puede integrar en un pipeline de pruebas que valide el formato de llamadas y la verificación de lecturas sin coste de hardware.
- Investigación sobre ajuste fino por imitación: el linaje documentado y los hashes de los checkpoints permiten reproducir el entrenamiento y estudiar cómo evoluciona la capacidad de control a lo largo de las etapas.
- Prototipado de asistentes de laboratorio en entornos educativos: el modelo puede guiar a un usuario simulado en la operación de equipos, siempre que se acepte que no controla instrumentos físicos.
- Comparación de estrategias de post-entrenamiento: la diferencia medida frente al modelo base (0,0147 frente a 0,6559 de media) ofrece una referencia cuantitativa para evaluar otras técnicas de ajuste en dominios de control.

## Benchmarks y rendimiento

Los resultados publicados son puntuaciones de tarea de 0 a 1 sobre seis suites de instrumentos simulados, media aritmética de las seis. La ejecución fresca con tres semillas emparejadas (`20261209T111352Z-42f36f3f`) compara el modelo base y el ajustado sobre los mismos casos.

| Suite | Base (fresca) | f3w2rftr6 u50 (fresca) | Delta |
|---|---:|---:|---:|
| HPLC | 0,0801 | 0,9484 | +0,8683 |
| PPMS | 0,0080 | 0,5709 | +0,5629 |
| Potenciostato | 0 | 0,6624 | +0,6624 |
| CSTR | 0 | 0,8367 | +0,8367 |
| Manual2Driver | 0 | 0 | 0,0000 |
| ScreenCheck | 0 | 0,9167 | +0,9167 |
| Media equiponderada | 0,014690 | 0,655857 | +0,641167 |

Medias por semilla en la ejecución fresca: semilla 1, 0,020044 frente a 0,670352; semilla 2, 0,010977 frente a 0,671465; semilla 3, 0,013050 frente a 0,625753. Una pantalla adicional del equipo (COMPASS, n=4) sobre casos de entrenamiento simulados arroja medias de 0,66422, 0,67721, 0,67544 y 0,67403. Manual2Driver es cero en todas las ejecuciones. Tiempos de pared: 677,0 s para el base y 485,2 s para el ajustado. Estas cifras son medidas del equipo, no una puntuación de juez, y no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 974,7 MB y requiere cargar el modelo base completo de 26.000 millones de parámetros (unos 4.000 millones activos por token).
- En BF16, el modelo base completo necesita del orden de 52 GB de VRAM solo para pesos, más memoria para caché KV y activaciones; se recomienda un mínimo de 80 GB.
- GPUs recomendadas para el modelo fusionado en BF16: A100 80 GB, H100 80 GB o H200. Para cuantización en 8 bits o 4 bits, una RTX 4090 de 24 GB puede ser insuficiente para el modelo completo; conviene verificar la viabilidad con cuantización agresiva y offloading.
- El adaptador por sí solo no reduce los requisitos del base: no cabe en GPUs de consumo sin cuantización del modelo base.
- Despliegue: el arnés de evaluación de la model card usa vLLM con el checkpoint fusionado (`labos-halo/gemma-4-26b-a4b-lab-os-merged`), con ocho workers y decodificación greedy. Para el adaptador, la carga documentada es transformers más PEFT. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras por token; solo tiempos de pared de la suite completa (485,2 s para el ajustado con ocho workers y cuatro casos por suite).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones directas con otros adaptadores de control de instrumentos en la información proporcionada. La comparación más relevante es con su propio modelo base, que se incluye en la tabla de benchmarks. Frente a alternativas genéricas de la misma categoría (otros adaptadores LoRA sobre Gemma 4 o sobre modelos MoE de tamaño similar), no hay resultados publicados que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento en suites simuladas | Licencia |
|---|---|---|---|---|
| labos-halo/gemma-4-26b-a4b-lab-os-lora | 26B totales, ~4B activos (base) | No disponible | Media 0,6559 (fresca) | Apache 2.0 |
| google/gemma-4-26B-A4B-it (base) | 26B totales, ~4B activos | No disponible | Media 0,0147 (fresca) | Licencia Gemma 4 |
| Otros adaptadores de control de laboratorio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los instrumentos, datos y repeticiones son simulados; ninguna puntuación indica comportamiento sobre hardware físico.
- Manual2Driver obtiene 0 en todas las ejecuciones: el checkpoint no resuelve esa suite.
- El adaptador debe usarse únicamente con la revisión exacta del modelo base `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`; otras revisiones pueden romper la compatibilidad.
- Las puntuaciones son medidas del equipo con un arnés propio, no una puntuación de juez independiente; la pantalla COMPASS usa casos de entrenamiento y no es una comparación emparejada.
- Persiste una advertencia de procedencia (WARN) heredada del checkpoint Pot c191, según la model card.
- Riesgo de alucinación en la interpretación de estados de instrumentos y en la generación de llamadas a herramientas fuera de la distribución simulada.
- Idiomas: solo se declara inglés; no hay evaluación multilingüe.
- Licencia Apache 2.0 para el adaptador, pero el modelo base se rige por la licencia de Gemma 4 de Google, con posibles restricciones de uso comercial que deben revisarse antes de desplegar.
- No apto para producción en control real de instrumentación sin validación exhaustiva y salvaguardas externas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora
- Checkpoint fusionado BF16: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Página del proyecto: https://labos-halo-lab-os.static.hf.space/
- Framework Halo: https://github.com/whitecircle/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
