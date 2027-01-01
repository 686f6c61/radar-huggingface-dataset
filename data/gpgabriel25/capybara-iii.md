# Gpgabriel25/Capybara-III

## Resumen

Capybara III es un repositorio publicado por el usuario Gpgabriel25 en Hugging Face que agrupa cinco puntos de control densos de generación de texto, empaquetados bajo nombres propios (Bean, Pup, Mini, Regular y Loaf) con tamaños de 0,6B, 1,7B, 4B, 8B y 14B parámetros respectivamente. El repositorio no introduce pesos nuevos: según la model card, los tensores, el vocabulario y las plantillas de chat son los del checkpoint original, y el paquete se limita a renombrar las clases del modelo y del tokenizador con alias de «Capybara» registrados en Transformers.

El problema práctico que aborda es la distribución y carga de cinco variantes de tamaño distinto desde un único artefacto de 59,5 GB, con un script auxiliar (`capybara_iii.py`) que permite instanciarlas con la API estándar de Transformers sin modificar el código del usuario. Es relevante principalmente como ejemplo de empaquetado multi-tamaño y de reetiquetado de checkpoints, no por aportar capacidades técnicas nuevas.

No se dispone de información sobre arquitectura interna, datos de entrenamiento, contexto, idiomas ni evaluaciones; la model card se limita a instrucciones de descarga y carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla variante ni configuración) |
| Parámetros totales | Cinco variantes: 0,6B (Bean), 1,7B (Pup), 4B (Mini), 8B (Regular), 14B (Loaf) |
| Parámetros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se distribuyen pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de indicar que se trata de cinco checkpoints densos de texto de 0,6B, 1,7B, 4B, 8B y 14B parámetros, y que los tensores, el vocabulario y las plantillas de chat corresponden al checkpoint original sin cambios. El script `capybara_iii.py` registra alias de clase («Capybara») para el modelo y el tokenizador en Transformers y no añade ningún system prompt.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se identifica cuál es el checkpoint original a partir del cual se han renombrado las clases.

## Capacidades

- Generación de texto autoregresiva mediante la API `AutoModelForCausalLM` de Transformers (versión indicada: 4.57.3 con PyTorch y Python 3.12).
- Cinco escalas de tamaño seleccionables mediante la descarga selectiva de una carpeta (`Bean`, `Pup`, `Mini`, `Regular` o `Loaf`).
- Compatibilidad con plantillas de chat heredadas del checkpoint original (no se especifica su formato).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Selección de tamaño según presupuesto de hardware: el repositorio permite descargar solo la carpeta de la variante deseada (por ejemplo `Mini` de 4B) sin bajar los 59,5 GB completos, lo que simplifica el despliegue en entornos con VRAM limitada.
- Evaluación comparativa de escalado: al compartir vocabulario y plantilla de chat, las cinco variantes permiten medir cómo cambia la calidad de generación al pasar de 0,6B a 14B con el mismo pipeline de evaluación.
- Integración en pipelines existentes de Transformers: el script de alias permite cargar los checkpoints con `AutoModelForCausalLM.from_pretrained` y `dtype="auto"` sin reescribir el código de inferencia.
- Prototipado en local con modelos pequeños: las variantes Bean (0,6B) y Pup (1,7B) son candidatas para pruebas rápidas en CPU o GPU de gama media durante el desarrollo de aplicaciones de texto.
- Verificación de integridad en producción: el repositorio incluye `SHA256SUMS`, lo que permite comprobar los hashes de los archivos de pesos antes de desplegar en infraestructura interna.
- Servido con frameworks estándar: al usar pesos safetensors y clases compatibles con Transformers, cualquiera de las variantes puede servirse con vLLM o TGI una vez verificada la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin cuantización, estimación orientativa a partir del número de parámetros en FP16/BF16): aproximadamente 1,2 GB para Bean (0,6B), 3,4 GB para Pup (1,7B), 8 GB para Mini (4B), 16 GB para Regular (8B) y 28 GB para Loaf (14B), más el coste del contexto y del KV cache.
- GPU recomendadas: las variantes Bean y Pup caben en GPU de consumo (RTX 3060 12 GB, RTX 4090 24 GB) incluso en FP16; Mini y Regular requieren GPU profesional (A100 40/80 GB, H100) o cuantización; Loaf en FP16 necesita 28 GB o más, por lo que encaja en A100 40 GB, H100 o RTX 4090 solo con cuantización.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, por lo que el uso en llama.cpp u Ollama requeriría conversión propia.
- Opciones de despliegue: Transformers 4.57.3 con el script `capybara_iii.py` es la vía documentada; vLLM y TGI son compatibles en principio con safetensors, pero no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no identifica el checkpoint original ni publica métricas que permitan comparar con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Capybara III (Bean/Pup/Mini/Regular/Loaf) | 0,6B / 1,7B / 4B / 8B / 14B | No disponible | Apache 2.0 | Hugging Face, safetensors |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación de calidad; no es posible valorar el riesgo de alucinación ni el rendimiento real.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su uso en tareas multilingües o de contexto largo.
- El repositorio es un reempaquetado con renombrado de clases: no hay evidencia en la información disponible de que los pesos hayan sido verificados o modificados por el autor del repositorio, más allá de la lista de hashes `SHA256SUMS`.
- El repositorio registra 0 descargas y 0 «likes» en el momento de la consulta, y no consta que proceda de un laboratorio identificable; conviene extremar la precaución antes de usarlo en producción.
- Aunque la licencia declarada es Apache 2.0, no se indica la procedencia del checkpoint original, por lo que la aplicabilidad de esa licencia a los pesos subyacentes no está confirmada en la documentación.
- El tamaño total del repositorio (59,5 GB) obliga a descargas selectivas por carpeta para evitar consumir cuota de disco o ancho de banda innecesariamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gpgabriel25/Capybara-III
- Licencia: https://huggingface.co/Gpgabriel25/Capybara-III/blob/main/LICENSE
- Hashes de pesos: https://huggingface.co/Gpgabriel25/Capybara-III/blob/main/SHA256SUMS
- Script de carga: https://huggingface.co/Gpgabriel25/Capybara-III/blob/main/capybara_iii.py
