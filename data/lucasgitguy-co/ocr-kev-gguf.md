# Lucasgitguy-co/OCR-KEV-GGUF

## Resumen

OCR-KEV es un modelo de clasificación de documentos orientado a la detección de vulnerabilidades explotadas conocidas (KEV, Known Exploited Vulnerabilities) en texto extraído por OCR. Lo desarrolla el usuario independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema acotado: dado un documento digitalizado y procesado con OCR, determinar si contiene referencias a vulnerabilidades explotadas, lo que resulta útil en pipelines de seguridad y cumplimiento.

La arquitectura es personalizada, no un transformer estándar de la familia Llama o Mistral, y cuenta con 10.822.656 parámetros totales (unos 10,8 millones), lo que lo sitúa en la categoría de modelos pequeños. No se trata de un modelo generativo: no produce texto libre, sino una clasificación sobre la entrada. El repositorio GGUF contiene los tensores entrenados en un contenedor sin pérdida, con nombres, formas y dtypes originales, y cada tensor incluye su SHA-256 en `parameters.json` para verificación de integridad.

La relevancia actual es limitada pero específica: cubre la necesidad de clasificar documentos a gran escala sin depender de un LLM generativo, con un coste computacional muy bajo y un formato empaquetado reproducible. Al ser una arquitectura propia, requiere el código del proyecto para cargar los pesos, y no es compatible con los runners convencionales de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom), no compatible con llama.cpp, Ollama ni mlx-lm |
| Parametros totales | 10.822.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo GGUF contiene tensores sin pérdida, no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor sin pérdida), con exportación a MLX y PyTorch mediante `tensor_export.py` |

## Arquitectura y entrenamiento

La model card indica explícitamente que la arquitectura es personalizada y que los runners estándar de GGUF (llama.cpp, Ollama, mlx-lm) no pueden ejecutarla directamente. Los pesos se cargan con el script incluido `tensor_export.py`, que expone dos funciones: `load_weights`, que devuelve arrays de MLX, y `torch_state`, que devuelve un state dict de PyTorch para la red original. Esto implica que el modelo se entrena y ejecuta con el código del repositorio GitHub del proyecto, no con infraestructura genérica de inferencia.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; el modelo, por su naturaleza de clasificación, no parece orientado a alineamiento conversacional. La model card remite a `training/` para la descripción del entrenamiento y el fine-tuning, y a `calibration/README.md` para la calibración aplicable, sin que esos contenidos estén incluidos en la información proporcionada. El empaquetado GGUF se presenta como verificación de integridad: cada tensor conserva su SHA-256 y se comprobó tras la escritura.

## Capacidades

- Clasificación de documentos: determina si un documento procesado por OCR contiene referencias a vulnerabilidades explotadas conocidas (KEV).
- Etiquetado de categoría documental: las tags del repositorio incluyen `document-classification` y `ocr`, lo que sugiere uso sobre texto extraído de documentos digitalizados.
- Integración en pipelines de OCR: el modelo opera como etapa de clasificación posterior a la extracción de texto.
- Exportación de pesos: carga en MLX y en PyTorch mediante `tensor_export.py`, lo que permite integrarlo en flujos de ambos ecosistemas.
- Verificación de integridad: cada tensor del GGUF incluye hash SHA-256 comprobado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Triaje de documentos de seguridad: en un pipeline que recibe PDFs escaneados, el modelo clasifica cada documento según la presencia de referencias KEV, permitiendo priorizar la revisión manual de los que contienen vulnerabilidades explotadas.
- Cumplimiento y auditoría: integrado tras un OCR corporativo, permite etiquetar boletines, informes y avisos internos que mencionan CVE explotadas, alimentando registros de cumplimiento sin coste de un LLM generativo.
- Filtrado en ingesta masiva: al tener solo 10,8 millones de parámetros, puede ejecutarse sobre grandes volúmenes de documentos en CPU o GPU modesta, actuando como filtro previo antes de modelos más caros.
- Enriquecimiento de bases de conocimiento: los documentos clasificados como KEV pueden enrutarse a un extractor de entidades posterior para poblar un inventario de vulnerabilidades.
- Monitorización de fuentes OSINT: clasificación de feeds y boletines de seguridad descargados y pasados por OCR, para detectar avisos de explotación activa.
- Investigación reproducible: el empaquetado con hashes por tensor y la exportación a MLX y PyTorch facilitan la reproducción de experimentos de clasificación documental en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 10,8 millones de parámetros, el peso en precisión completa ronda decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni mlx-lm directamente; requiere el código del proyecto y `tensor_export.py` para cargar los pesos en MLX o PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCR-KEV-GGUF | 10.822.656 | no disponible | Clasificación documental KEV | Apache 2.0 | Hugging Face (GGUF, MLX, original) |
| Modelos de clasificación BERT pequeños | no disponible | no disponible | Clasificación de texto genérica | variable | Hugging Face |
| LLMs generativos pequeños para clasificación | variable | variable | Clasificación zero-shot | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de alternativas directamente equivalentes en la información proporcionada; la comparativa anterior es orientativa por categoría y no por resultados medidos.

## Limitaciones y advertencias

- Arquitectura personalizada: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm, lo que limita su adopción a quien integre el código del proyecto.
- Sin datos de sesgo, alucinación o robustez: la model card no documenta evaluación de sesgos ni tasas de error.
- Dependencia del OCR: al operar sobre texto extraído, la calidad de la clasificación dependerá de la calidad del OCR previo.
- Idiomas no declarados: no se especifica qué idiomas cubre, lo que impide asumir soporte multilingüe.
- Contexto no disponible: se desconoce la longitud máxima de entrada, un dato crítico para documentos largos.
- Repositorio sin descargas ni validación comunitaria: 0 descargas y 1 like en el momento de la consulta, sin evidencia externa de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las dependencias del código del proyecto, que no se detallan.
- Fecha de creación futura en los metadatos (2026-12-06), lo que puede indicar datos inconsistentes en el repositorio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Hugging Face (original): https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Repositorio GitHub del proyecto: https://github.com/Gitguy268/ocr-kev
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
