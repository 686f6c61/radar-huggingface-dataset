# kantesti/insight-2-95b

## Resumen

Kantesti Insight 2 · 95B es un adaptador LoRA publicado por Kantesti Ltd (Reino Unido) sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos. El adaptador especializa el modelo para explicar informes de laboratorio y analíticas de sangre a lectores no expertos en lenguaje llano, devolviendo una estructura JSON fija con nivel de urgencia, motivo, hallazgos anómalos, resumen y siguientes pasos.

Forma parte de la familia abierta Kantesti Insight y se distribuye como adaptador PEFT (repo de 0,1 GB) que requiere cargar el modelo base con código remoto. El entrenamiento se realizó sobre 819 informes sintéticos en siete idiomas (inglés, alemán, portugués, italiano, francés, árabe y hebreo) extraídos de un conjunto mayor de 16.500 informes. La relevancia actual radica en que ofrece una receta reproducible y multilingüe para una tarea sanitaria sensible, con evaluación pendiente en el benchmark LabReportBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral 5 Nano Preview) con adaptador LoRA en proyecciones de atención |
| Parametros totales | 95,2B (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parametros activos | 6,7B (modelo base MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantización según el runtime) |
| Idiomas soportados | Inglés, alemán, portugués, italiano, francés, árabe y hebreo (entrenados); el base soporta ~49 idiomas |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base requiere conversión HF del formato propietario de Mistral |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las proyecciones de atención del modelo de lenguaje (q_proj, k_proj, v_proj, o_proj) en las capas 30 a 39, con los pesos del base congelados y carga mediante código remoto. Se entrenó durante una época con tasa de aprendizaje 0,0002 y decaimiento coseno, rango LoRA r=16, alpha=32, batch efectivo de 16, longitud máxima de 2048 tokens, máscara de pérdida solo sobre la respuesta del asistente y semilla 42. Se completaron 52 de 52 pasos y la pérdida por token descendió de 1,079 a 0,691.

Los datos proceden de 819 informes sintéticos muestreados de forma estratificada por idioma (117 por idioma) y por clase de urgencia, con etiquetas generadas por reglas (`synthetic_rule_v1`). Antes del muestreo se eliminaron los informes solapados con el conjunto de test de LabReportBench (0 eliminados de 678 comprobados). El entrenamiento se ejecutó en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 144 minutos.

## Capacidades

- Generación de explicaciones en lenguaje llano de informes de laboratorio y analíticas de sangre.
- Salida estructurada en JSON con nivel de urgencia, justificación, hallazgos anómalos, resumen y siguientes pasos.
- Clasificación de urgencia alineada con etiquetas basadas en reglas.
- Capacidad multilingüe en siete idiomas (en, de, pt, it, fr, ar, he).
- Conversación de un solo turno orientada a la explicación de resultados; no se documenta soporte de tool calling ni de agentes multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido documentadas.

## Casos de uso

- Explicación de analíticas a pacientes: el modelo transforma un informe con valores fuera de rango en un JSON con nivel de urgencia y siguientes pasos, pensado para integrarse en portales de salud junto a una capa de seguridad basada en reglas.
- Atención al cliente en laboratorios: permite responder consultas sobre resultados en el idioma del paciente (siete idiomas entrenados) con una estructura predecible que facilita el enrutamiento a personal clínico cuando la urgencia es alta.
- Triage preliminar de urgencias: la clasificación de urgencia en el JSON puede alimentar reglas de escalado para marcar casos urgentes o de emergencia antes de la revisión humana.
- Aplicaciones multilingües para comunidades migrantes: el soporte de árabe y hebreo, poco común en modelos médicos abiertos, facilita explicaciones en la lengua materna del paciente.
- Investigación y desarrollo de herramientas clínicas: sirve como punto de partida para equipos que construyen funciones de explicación de informes, con un adaptador ligero (0,1 GB) fácil de sustituir o reentrenar.
- Generación de borradores para profesionales: el resumen estructurado puede usarse como borrador que un clínico revisa y edita antes de comunicárselo al paciente.
- Evaluación comparativa de modelos médicos: al publicarse junto a LabReportBench y su modelo base, permite medir el efecto del ajuste fino en tareas de interpretación de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una prueba de humo sobre 7 informes sintéticos retenidos (1 por idioma) con decodificación greedy, que no constituye evidencia de precisión clínica:

| Modelo | Tasa de JSON válido | Urgencia coincide con etiqueta | Respuesta en el idioma del informe |
|---|---|---|---|
| Modelo base | 0,86 | 0,57 | 0,86 |
| Este modelo (con adaptador) | 1,00 | 1,00 | 0,86 |

Los resultados de LabReportBench están pendientes de la próxima ronda de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el adaptador ocupa 0,1 GB y el base tiene 95,2B parámetros totales con 6,7B activos, por lo que la huella depende de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell Server Edition; para inferencia del base MoE se requiere hardware de clase servidor (A100, H100 o similar) salvo cuantización agresiva.
- GPU de consumo: no hay datos que confirmen que el modelo base quepa en GPU de consumo; el adaptador por sí solo no es ejecutable sin el base.
- Opciones de despliegue: carga mediante PEFT con código remoto del base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 · 95B | 95,2B totales / 6,7B activos (base) + LoRA | No disponible | Prueba de humo: JSON 1,00, urgencia 1,00 (7 casos) | Mistral 5 Ecosystem Open-Weight | Hugging Face (adaptador PEFT) |
| Kantesti Insight 2 · 422B | 422,1B totales / 24,1B activos (base Mistral 5 Flash) | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Kantesti Insight 2 · 35B | Base Qwen3.6-35B-A3B | No disponible | No disponible | Apache-2.0 | Hugging Face, 40 idiomas |
| Kantesti Insight 1 · 26B | No disponible | No disponible | No disponible | No disponible | Hugging Face (incluye capa de seguridad basada en reglas) |

## Limitaciones y advertencias

- El modelo base es una versión preview de Mistral 5 Nano; su comportamiento puede cambiar en versiones posteriores.
- Los pesos del base provienen de una conversión comunitaria a formato Hugging Face, no oficial de Mistral; los resultados pueden variar cuando exista una publicación oficial.
- Los datos de entrenamiento son sintéticos y las etiquetas de urgencia son basadas en reglas; los informes reales son más ruidosos (escaneos, unidades, rangos de referencia locales) y la evaluación etiquetada por médicos está pendiente.
- No es un dispositivo médico: no diagnostica, no trata ni sustituye a un clínico; la salida es información general.
- Solo cubre siete idiomas entrenados, aunque el base soporta alrededor de 49.
- Riesgo de alucinación no cuantificado; se recomienda usar junto a una capa de seguridad basada en reglas y revisión humana.
- La licencia heredada (Mistral 5 Ecosystem Open-Weight) impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un lanzamiento preview de 2026-12-18.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión HF del base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Benchmark LabReportBench: https://huggingface.co/datasets/kantesti/LabReportBench
- Modelo relacionado (422B): https://huggingface.co/kantesti/insight-2-422b
- Modelo relacionado (35B): https://huggingface.co/kantesti/insight-2-35b
- Modelo relacionado (Insight 1 · 26B): https://huggingface.co/kantesti/insight-1-26b
- Página del modelo: https://www.kantesti.net/open-source/kantesti-95b/
- Artículo técnico: https://www.kantesti.net/open-source/kantesti-insight-2-mistral-5/
- Sitio de Kantesti: https://www.kantesti.net
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
