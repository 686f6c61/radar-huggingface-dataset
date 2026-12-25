# eignalabs/eigna-personal-local

## Resumen

Eigna Personal Local es un modelo multimodal de 4B (etiquetado como v1.0.0 por el autor) distribuido en formato GGUF cuantizado por eignalabs, orientado a ejecución local privada en macOS, Linux y Windows dentro del ecosistema Eigna Bots. El pipeline declarado es any-to-any y cubre texto, visión, audio y acciones locales del ordenador, con una ventana de contexto de 8192 tokens.

El modelo se presenta como una alternativa de coste cero en GPU en la nube para profesionales individuales, desarrolladores en solitario y equipos que evalúan IA local. Su relevancia radica en empaquetar pesos cuantizados Q4_K_M junto con un proyector multimodal en F16, un manifiesto con checksums SHA-256 y plantillas de ejecución para llama.cpp, Ollama, vLLM, MLX y LM Studio.

La información pública disponible es escasa: la model card no detalla arquitectura base, datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio acumula 384 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal con proyector vision/audio, segun los ficheros publicados) |
| Parametros totales | 7.518.069.290 (metadatos del Hub; el autor etiqueta el modelo como 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q4_K_M para pesos; F16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | other (licencia propia denominada eigna-personal-local) |
| Formato de pesos | GGUF (pesos Q4_K_M y mmproj F16), mas manifest.json, SHA256SUMS y Modelfile |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el tokenizador, el número de capas ni el esquema de atención. Los artefactos publicados indican un modelo multimodal con dos componentes GGUF: un fichero de pesos cuantizado en Q4_K_M (5,0 GB) y un proyector multimodal en F16 (945 MB) que cubre visión y audio, compatible con el flujo habitual de mmproj en llama.cpp.

No hay datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. Los metadatos del Hub reportan 7.518.069.290 parámetros en los pesos, cifra que no concuerda con la denominación "4B" empleada en la model card; esa discrepancia no está explicada por el autor.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de 8192 tokens.
- Entrada de visión mediante proyector multimodal en F16.
- Entrada de audio mediante el mismo proyector multimodal.
- Acciones locales del ordenador ("local computer actions"), según la model card.
- Pipeline declarado any-to-any, con salida multimodal según los tags del repositorio.
- Ejecución local mediante llama.cpp (llama-server), Ollama, vLLM, MLX o LM Studio.
- Compatibilidad con endpoints declarada en los tags del Hub (endpoints_compatible).
- Soporte de tool calling, agentes, modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente de escritorio privado: el modelo se ejecuta con llama-server o Ollama en la máquina del usuario y gestiona conversaciones de hasta 8192 tokens sin enviar datos a la nube, lo que encaja en perfiles con requisitos de confidencialidad.
- Análisis de documentos con imágenes: el proyector de visión permite pasar capturas o páginas escaneadas junto con texto para extraer y resumir contenido en local.
- Transcripción y resumen de audio: el proyector de audio habilita el tratamiento de notas de voz o reuniones grabadas dentro del mismo binario GGUF, sin un pipeline separado de STT.
- Automatización de tareas en el escritorio: la capacidad declarada de "local computer actions" permite encadenar acciones del sistema a partir de instrucciones en lenguaje natural.
- Evaluación de IA local para equipos: el paquete incluye manifiesto, checksums SHA-256 y Modelfile, lo que facilita desplegar una instancia reproducible en macOS, Linux y Windows para comparar latencia y calidad frente a APIs en la nube.
- Integración en Eigna Bots: el modelo se importa desde la propia aplicación con verificación automática de checksums y selección de runtime (Auto, llama.cpp, Ollama, vLLM, MLX, LM Studio).
- Prototipado de aplicaciones any-to-any: al exponer un único endpoint compatible con OpenAI/llama.cpp, sirve para validar flujos que combinan texto, imagen y audio antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: 6,3 GB de repositorio; 5,0 GB de pesos Q4_K_M más 945 MB de proyector F16.
- VRAM estimada para inferencia: aproximadamente 6-8 GB en Q4_K_M con el proyector F16 cargado; no disponible una cifra oficial del autor.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en 6 GB requeriría reducir contexto o descargar el proyector.
- GPU de datacenter recomendadas: no disponibles; el modelo está orientado a ejecución local, no a servidores A100/H100.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (incluye Modelfile), vLLM, MLX y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eigna Personal Local | 7.518.069.290 en pesos (etiquetado 4B) | 8192 | Texto, visión, audio, acciones locales | other (eigna-personal-local) | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información verificada sobre modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- La licencia es "other" con nombre propio (eigna-personal-local); no se publican los términos de uso comercial, por lo que es necesario revisar el texto de la licencia antes de desplegar en producción.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- No hay benchmarks publicados: no es posible estimar la calidad frente a modelos de tamaño similar.
- Existe una discrepancia no explicada entre la denominación "4B" de la model card y los 7.518.069.290 parámetros reportados por el Hub; conviene verificar el tamaño real antes de planificar recursos.
- Riesgo de alucinación no evaluado; no hay información sobre datos de alineación ni sobre mitigaciones.
- La ventana de contexto de 8192 tokens limita tareas de razonamiento de largo alcance o análisis de documentos extensos.
- El repositorio tiene 384 descargas y 0 likes, con creación el 21 de diciembre de 2026: es un modelo muy reciente y con poca validación comunitaria.
- "Local computer actions" implica permisos de ejecución sobre el sistema del usuario; debe aislarse en un entorno controlado.
- No se detallan sesgos conocidos ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/eignalabs/eigna-personal-local
- Eigna Bots: https://bots.eigna.ai
