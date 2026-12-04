# linkf-64/sentinel

## Resumen

Sentinel es un asistente de seguridad local y controlado por voz, publicado por el usuario linkf-64 en Hugging Face. Se distribuye como un fine-tune del modelo Qwen3.5 de 9B de parámetros (8.953.803.264 parámetros reales según los pesos safetensors), orientado a tareas de seguridad ofensiva y consulta de notas personales. El modelo base se ejecuta a través de Ollama y el proyecto incluye una aplicación completa que transcribe voz, ejecuta herramientas de Kali Linux en un contenedor aislado y registra cada acción en un log de auditoría.

La relevancia del proyecto reside en su enfoque de seguridad operativa: cada acción de red pasa por un fichero de alcance (`scope.yaml`) y cada operación queda registrada en `logs/audit.jsonl`. El modelo se ofrece en dos variantes GGUF de 5,7 GB cada una: `sentinel-ft` (fine-tune estándar) y `sentinel-ft-heretic` (la misma variante ablacionada mediante la técnica Heretic, que elimina los rechazos del modelo base). Solo la variante Heretic puede usarse en modo Kali, el modo de copiloto de pentesting.

El modelo está pensado para ejecutarse en local, sin conexión, sobre Arch Linux o CachyOS, con un mínimo de 16 GB de RAM y 35 GB de disco libre. No se dispone de información pública sobre la licencia, los idiomas soportados ni los resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 9B, presumiblemente transformer denso) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (ficheros de 5,7 GB, cuantización no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el recuento de parámetros) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La model card indica que se trata de un fine-tune de Qwen3.5 9B, un modelo de lenguaje de 9.000 millones de parámetros, y que se distribuye únicamente en formato GGUF para su uso con Ollama. No se especifican el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es la variante ablacionada mediante Heretic, que elimina los comportamientos de rechazo del modelo base. Esta variante es la única habilitada para el modo Kali, presumiblemente porque las tareas de pentesting requieren que el modelo no rechace peticiones relacionadas con explotación o enumeración de servicios. El proyecto también incorpora un pipeline de voz completo (push-to-talk, transcripción y síntesis) y un sistema de ejecución de herramientas en contenedor Docker aislado.

## Capacidades

- Generación de texto conversacional en modo chat, con soporte para preguntas multi-turno.
- Reconocimiento de voz mediante push-to-talk y síntesis de voz para las respuestas.
- Ejecución de herramientas de seguridad de Kali Linux (escaneo, enumeración, búsqueda de exploits) en un contenedor aislado.
- Búsqueda en notas personales del usuario con citas de las fuentes.
- Búsqueda web en modo regular.
- Modo Kali como copiloto de pentesting, restringido a la variante Heretic.
- Control de alcance mediante `scope.yaml`: toda acción de red debe pasar por el fichero de alcance.
- Registro de auditoría de cada acción en `logs/audit.jsonl`.
- Modos de activación por voz: push-to-talk, wakeword, both y always.
- Comando de parada por voz ("Sentinel, stop") y kill switch instantáneo mediante socket PTT.

## Casos de uso

- **Pentesting guiado por voz en laboratorio**: el usuario dicta órdenes como "Scan the lab web server" o "Enumerate DVWA" y el modelo las traduce en ejecuciones de herramientas Kali contra objetivos del laboratorio, con el alcance limitado por `scope.yaml`. Es adecuado porque combina reconocimiento de voz con ejecución controlada de herramientas.
- **Consulta de notas de seguridad con citas**: el usuario pregunta "What did my notes say about Kerberoasting?" y el modelo busca en el índice de notas personales y responde citando las fuentes. Útil para investigadores que acumulan documentación técnica y necesitan recuperarla rápidamente sin salir del entorno local.
- **Búsqueda de exploits**: peticiones como "Search exploits for vsftpd 2.3.4" se resuelven consultando las fuentes disponibles. Adecuado para tareas de reconocimiento durante un ejercicio de seguridad autorizado.
- **Asistente general offline**: en modo regular, el modelo actúa como asistente conversacional con búsqueda web y de notas, sin acceso a herramientas de Kali. Útil para entornos con requisitos de privacidad donde no se permite enviar datos a servicios en la nube.
- **Auditoría de acciones de seguridad**: cada operación queda registrada en `logs/audit.jsonl`, lo que permite reconstruir qué se ejecutó, cuándo y contra qué objetivo. Adecuado para equipos que necesitan trazabilidad en ejercicios de pentesting.
- **Formación en ciberseguridad**: el laboratorio incluye imágenes de objetivos (DVWA y otros) y un contenedor Kali aislado en la red `172.30.0.5`, lo que permite practicar técnicas de enumeración y explotación en un entorno controlado sin montar una VM de Kali completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **RAM mínima**: 16 GB.
- **Disco libre**: 35 GB (dos modelos de 11,4 GB, imagen Kali de 5,7 GB, imágenes del laboratorio de 4 GB, voz de 0,4 GB y espacio para la descarga de un modelo).
- **VRAM estimada**: no disponible. Los ficheros GGUF de 5,7 GB sugieren que la inferencia puede ejecutarse parcial o totalmente en GPU con al menos 8 GB de VRAM, pero no se confirma en la documentación.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no confirmada. El requisito documentado es RAM del sistema, lo que sugiere que el proyecto está pensado para ejecución en CPU o con offloading parcial.
- **Sistema operativo**: Arch Linux o CachyOS (el script de instalación usa `pacman`).
- **Opciones de despliegue**: Ollama (método documentado), con ficheros `Modelfile` incluidos en `data/ollama/`. No se mencionan vLLM, llama.cpp directo ni TGI.
- **Latencia y throughput**: no disponibles.
- **Audio**: micrófono y auriculares; se advierte que sin auriculares el micrófono puede captar la propia voz del asistente.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo es un fine-tune de Qwen3.5 9B, por lo que la comparación natural sería con el modelo base Qwen3.5 9B y con otros fine-tunes de 9B orientados a seguridad, pero no se han publicado datos de rendimiento que permitan contrastarlos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sentinel (sentinel-ft) | 8.953.803.264 | no disponible | no disponible | GGUF en Hugging Face |
| Sentinel (sentinel-ft-heretic) | 8.953.803.264 | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3.5 9B (base) | ~9B | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- **Licencia no especificada**: no se indica la licencia del modelo ni del proyecto, lo que impide evaluar su uso comercial. Es un riesgo importante para producción.
- **Idiomas no documentados**: no se especifica qué idiomas soporta el modelo; la model card está en inglés y los ejemplos de uso también.
- **Contexto no documentado**: se desconoce la longitud de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar respuestas incorrectas, especialmente en la búsqueda de exploits o en la interpretación de resultados de herramientas.
- **Variante ablacionada**: la variante Heretic elimina los rechazos del modelo base, lo que aumenta el riesgo de respuestas dañinas si se usa fuera del entorno controlado previsto.
- **Dependencia de Arch Linux/CachyOS**: el script de instalación usa `pacman`, por lo que el despliegue en otras distribuciones requiere instalación manual.
- **Requisitos de audio**: el modo de voz requiere micrófono y auriculares; sin auriculares, el micrófono puede captar la voz del asistente y crear bucles.
- **Alcance limitado por configuración**: la seguridad del sistema depende de que `scope.yaml` esté correctamente configurado; una configuración laxa permitiría acciones de red no deseadas.
- **Sin benchmarks**: no hay datos de rendimiento que permitan comparar con alternativas o estimar la calidad de las respuestas.
- **Proyecto con cero descargas y cero likes**: no hay evidencia de uso por parte de la comunidad ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkf-64/sentinel
- Fichero GGUF estándar: https://huggingface.co/linkf-64/sentinel/blob/main/gguf/sentinel-ft.gguf
- Fichero GGUF ablacionado: https://huggingface.co/linkf-64/sentinel/blob/main/gguf/sentinel-ft-heretic.gguf
