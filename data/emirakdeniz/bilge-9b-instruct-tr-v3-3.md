# emirakdeniz/Bilge-9B-Instruct-TR-v3.3

## Resumen

Bilge-9B-Instruct-TR-v3.3 es un adaptador LoRA publicado por el usuario emirakdeniz sobre el modelo base BILGEM-AI/Bilge-9B-base, orientado a generación de texto en turco (el sufijo "TR" del identificador sugiere ese idioma, aunque no se declara explícitamente). El repositorio contiene únicamente los pesos del adaptador PEFT (4,9 GB en formato safetensors), no un modelo completo, y se distribuye bajo la librería `peft` con pipeline `text-generation`.

La relevancia de esta ficha es limitada: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]", cero descargas y cero likes en el momento de la consulta. No hay información pública sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. Cualquier uso en producción debería tratarse como experimental hasta que el autor publique documentación.

El tamaño nominal de 9B parámetros corresponde al modelo base, no al adaptador; el adaptador LoRA debe combinarse con BILGEM-AI/Bilge-9B-base para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Bilge-9B; detalles no disponibles) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador está en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | no disponibles (el identificador sugiere turco, sin confirmación en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con PEFT 0.21.2, según los metadatos del repositorio. La arquitectura subyacente es la del modelo base BILGEM-AI/Bilge-9B-base, del que no se dispone de detalles en la información proporcionada: ni tipo de transformer, ni número de capas, ni dimensión de atención, ni función de activación.

No hay información sobre el conjunto de datos de instrucción utilizado, el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT supervisado. Tampoco se documentan hiperparámetros de LoRA (rango, alpha, módulos objetivo) ni la precisión de entrenamiento. El nombre "Instruct-TR-v3.3" sugiere una tercera iteración de un ajuste por instrucciones en turco, pero es una inferencia a partir del identificador, no un dato confirmado.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Ajuste por instrucciones según el nombre del modelo, sin documentación que lo verifique.
- Capacidad multilingüe: no disponible; el sufijo "TR" apunta a turco como idioma principal, pero no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Generación de texto en turco: el adaptador, combinado con Bilge-9B-base, puede emplearse para completar o redactar texto en turco si se confirma el idioma objetivo; adecuado solo tras validar la calidad con evaluaciones propias.
- Prototipado de asistentes conversacionales en turco: útil para experimentar con ajuste por instrucciones en un idioma de recursos medios, siempre que se acepte la ausencia de benchmarks publicados.
- Investigación sobre adaptadores LoRA: el repositorio sirve como ejemplo de adaptador PEFT sobre un modelo base de 9B, útil para estudiar el formato de pesos y la carga con `peft`.
- Evaluación comparativa de ajustes por instrucciones: permite comparar el comportamiento del adaptador frente al modelo base en tareas de generación en turco.
- Fine-tuning posterior: al ser un adaptador LoRA, puede fusionarse con el modelo base o combinarse con otros adaptadores para experimentos de composición.
- Docencia y formación: ejemplo práctico de cómo se publica un adaptador PEFT en Hugging Face y de los riesgos de publicar sin model card completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Bilge-9B. En fp16, un modelo de 9B requiere aproximadamente 18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (del orden de cientos de MB).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado o para cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 en fp16 o 8 bits; en 4 bits puede ejecutarse en GPUs de 8 GB como RTX 3070/4060, con rendimiento degradado.
- Opciones de despliegue: vLLM y TGI para el modelo base fusionado con el adaptador; llama.cpp u Ollama requieren convertir el modelo base fusionado a GGUF, ya que el adaptador PEFT no se carga directamente en esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| emirakdeniz/Bilge-9B-Instruct-TR-v3.3 | 9B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos de 9B en turco | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para una comparativa rigurosa con alternativas de la misma categoría; los datos de rendimiento, contexto y licencia del modelo base tampoco están documentados en la información proporcionada.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos están marcados como "[More Information Needed]", por lo que no hay garantía documentada sobre datos de entrenamiento, evaluación ni uso previsto.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor o al modelo base antes de cualquier despliegue productivo.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no hay evidencia de la fiabilidad del modelo en tareas factuales.
- Sesgos desconocidos: no se documenta el dataset de instrucción ni posibles sesgos lingüísticos o culturales.
- Idioma: el soporte de turco es una inferencia del identificador; no hay confirmación oficial ni evaluación de calidad.
- Dependencia del modelo base: el adaptador no es autónomo; requiere BILGEM-AI/Bilge-9B-base, cuyas condiciones y disponibilidad deben verificarse por separado.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-15 según metadatos): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/emirakdeniz/Bilge-9B-Instruct-TR-v3.3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
