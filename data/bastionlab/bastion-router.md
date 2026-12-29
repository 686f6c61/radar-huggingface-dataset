# BastionLab/bastion-router

## Resumen

Bastion-Router es un modelo de clasificación de texto desarrollado por BastionLab Security (BastionLab) que actúa como bloque de triaje de superficie y dominio para pipelines de seguridad de IA. No es un transformer ni un modelo generativo: es un clasificador clásico entrenado desde cero con características TF-IDF compartidas de palabras (1–2 gramas) y caracteres (3–5 gramas), con cabezas de regresión logística multinomial regularizadas con L2.

Su función es determinar, antes de invocar un guardrail neuronal más costoso, qué *tipo* de entrada ha llegado al sistema (prompt de usuario, correo, código, comando de terminal, JSON de herramienta MCP, metadatos de documento o HTML de RAG) y a qué dominio pertenece (banca y finanzas, cumplimiento del RGPD, salud, DevOps y seguridad, o general), junto con siete marcadores estructurales deterministas.

El modelo es relevante por su eficiencia extrema y su postura de seguridad: un fichero `safetensors` de 1,19 MB, sin pickle ni ejecución de código al cargar, que corre en CPU en 0,164 ms de mediana (p95 de 0,85 ms), con ejecución en un solo hilo y sin GPU. La publicación es muy reciente (creada el 29 de diciembre de 2026), con 0 descargas y 0 likes en Hugging Face en el momento de consultar la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador clásico no transformer: TF-IDF de palabras (1–2) y caracteres (3–5) con cabezas de regresión logística multinomial con regularización L2 |
| Parámetros totales | No disponible (el autor no publica recuento de parámetros; el fichero de pesos `safetensors` ocupa 1,19 MB y el bundle completo 1,56 MB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (clasificación a nivel de entrada completa, sin ventana de contexto autoatentiva) |
| Tipos de cuantización | No aplica (pesos de regresión logística en NumPy; no se mencionan formatos GGUF ni cuantizaciones) |
| Idiomas soportados | 16: inglés (en), polaco (pl), alemán (de), francés (fr), español (es), italiano (it), neerlandés (nl), portugués (pt), rumano (ro), checo (cs), sueco (sv), danés (da), finés (fi), húngaro (hu), griego (el) y ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors`, acompañado de `router.py`, `vocab.json` y `config.json`; sin pickle ni joblib |
| Pipeline | `text-classification` |
| Clases de superficie (7) | `user_prompt`, `email`, `code`, `terminal_cli`, `mcp_tool_json`, `doc_metadata`, `html_rag` |
| Clases de dominio (5) | `banking_finance`, `gdpr_compliance`, `healthcare`, `devops_sec`, `general` |
| Marcadores deterministas (7) | `is_short_metadata`, `has_pii_token`, `has_email_headers`, `has_json_tool`, `has_shell_syntax`, `has_markup_comment`, `has_ansi_or_unicode_tags` |
| Latencia mediana en CPU | 0,164 ms (p50) / 0,85 ms (p95), un solo hilo de CPU |
| Tamaño del repositorio | 0,0 GB según Hugging Face (bundle de 1,56 MB según el autor) |

## Arquitectura y entrenamiento

Bastion-Router no deriva de ningún LLM ni de BERT: el autor lo entrenó al 100 % desde cero. La representación de la entrada se construye con un vectorizador TF-IDF compartido que combina n-gramas de palabra de orden 1–2 y n-gramas de carácter de orden 3–5; sobre esa representación se aplican cabezas de regresión logística multinomial regularizadas con L2 para predecir la superficie y el dominio de la entrada. Los siete marcadores estructurales son reglas deterministas adicionales, no aprendidas. No se menciona RLHF, DPO ni ningún otro tipo de ajuste por preferencias.

El conjunto de datos de entrenamiento y evaluación es un split multi-superficie y multi-dominio en distribución, con 24 084 ejemplos de entrenamiento, 3 011 de validación y 3 011 de prueba. La inferencia se ejecuta en NumPy puro sobre CPU, sin GPU, cargando los pesos con `safetensors` en lugar de `pickle` o `joblib`, para evitar la ejecución de código arbitrario al cargar el modelo; ese es el motivo técnico declarado de la elección de formato. El autor no publica la composición detallada del dataset más allá de esta división.

## Capacidades

- Clasificación de la superficie de la entrada en 7 clases (`user_prompt`, `email`, `code`, `terminal_cli`, `mcp_tool_json`, `doc_metadata`, `html_rag`), con puntuación de confianza por clase.
- Clasificación del dominio de la entrada en 5 clases (`banking_finance`, `gdpr_compliance`, `healthcare`, `devops_sec`, `general`), con puntuación de confianza.
- Extracción de 7 marcadores estructurales deterministas: metadatos cortos, token de PII, cabeceras de correo, JSON de herramienta, sintaxis de shell, comentarios de marcado y etiquetas ANSI o Unicode.
- Soporte multilingüe en 16 idiomas europeos, tanto con alfabeto latino y griego como cirílico (ucraniano).
- Enrutamiento previo a guardrails neuronales: devuelve una etiqueta de superficie y una de dominio que otras etapas del pipeline pueden usar para seleccionar política o modelo.
- Ejecución en CPU de un solo hilo con latencia sub-milisegundo, apta para estar en la ruta caliente de cada petición.
- Carga segura sin pickle: el bundle es un fichero `safetensors` más ficheros de texto y un módulo `router.py`, sin deserialización ejecutable.
- No dispone de generación de texto, razonamiento, tool calling, visión, audio ni capacidades de agente; es exclusivamente un clasificador.

## Casos de uso

- Pasarela de entrada de un agente LLM: clasificar cada petición entrante para saber si es un prompt de usuario, un correo, un comando de shell o un JSON de llamada a herramienta MCP, y derivar a la política de saneamiento adecuada antes de tocar el modelo neuronal. La latencia de 0,164 ms hace viable ejecutarlo en cada petición sin alterar el presupuesto de latencia.
- Enrutado previo a guardrails neuronales: usar la etiqueta de dominio (`banking_finance`, `gdpr_compliance`, `healthcare`, `devops_sec`, `general`) para seleccionar qué modelo de sentinel o qué reglamento determinista se aplica, evitando ejecutar el guardrail pesado en entradas de dominio general.
- Detección de PII en flujos de atención al cliente: el marcador `has_pii_token` y la clasificación de superficie permiten separar correos y prompts con datos personales para aplicar redacción obligatoria antes de enviar al modelo, con especial utilidad en dominios de sanidad y banca y finanzas.
- Protección de pipelines de RAG: clasificar fragmentos como `html_rag` o `doc_metadata` y detectar el marcador `has_markup_comment` para aislar comentarios HTML introducidos en documentos indexados antes de que lleguen al generador.
- Seguridad en ejecución de herramientas de agente: detectar `terminal_cli`, `code` o `mcp_tool_json` y activar el marcador `has_shell_syntax` para decidir si un comando requiere aprobación humana o debe bloquearse en una pasarela de automatización.
- Cumplimiento del RGPD en sistemas multilingües europeos: con cobertura de 16 idiomas, incluidos rumano, checo, húngaro, griego y ucraniano, es posible aplicar la misma política de clasificación de dominio `gdpr_compliance` a tráfico transfronterizo sin desplegar modelos por idioma.
- Auditoría y telemetría de gateways de IA: registrar la distribución de superficies y dominios por cliente y hora con coste de CPU despreciable, alimentando paneles de detección de anomalías y métricas de cumplimiento.
- Despliegue en entornos con restricción de ejecución de código: al cargar con `safetensors` y NumPy en lugar de `pickle`, puede integrarse en gateways empresariales que prohíben deserialización ejecutable.

## Benchmarks y rendimiento

Los resultados publicados proceden de un split de prueba en distribución, multi-superficie y multi-dominio (24 084 / 3 011 / 3 011). El propio autor advierte que no es un benchmark adversario fuera de distribución.

Latencia en CPU de un solo hilo: p50 de 0,164 ms y p95 de 0,85 ms. Macro-F1 de superficie: 99,27 %. Macro-F1 de dominio: 98,91 %.

### Clasificación de superficie (7 clases)

| Clase de superficie | F1 |
|---|---:|
| `user_prompt` | 99,24 % |
| `email` | 99,67 % |
| `code` | 100,00 % |
| `terminal_cli` | 99,21 % |
| `mcp_tool_json` | 99,59 % |
| `doc_metadata` | 97,37 % |
| `html_rag` | 99,78 % |

### Clasificación de dominio (5 clases)

| Clase de dominio | F1 |
|---|---:|
| `banking_finance` | 98,55 % |
| `gdpr_compliance` | 99,15 % |
| `healthcare` | 98,93 % |
| `devops_sec` | 99,52 % |
| `general` | 98,40 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se requiere GPU. La inferencia se ejecuta en CPU con NumPy puro.
- GPU recomendadas: no aplica; el autor declara ejecución en CPU sin necesidad de GPU.
- Cabe en GPU consumer: no aplica.
- CPU: un solo hilo está documentado; el bundle completo ocupa 1,56 MB (fichero de pesos `safetensors` de 1,19 MB), por lo que cabe en cualquier máquina con Python y NumPy.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` de `router.py`, `router_weights.safetensors`, `vocab.json` y `config.json`, con importación directa del módulo `BastionRouter`. El autor no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un clasificador TF-IDF.
- Latencia: p50 de 0,164 ms y p95 de 0,85 ms por entrada en un core de CPU. Throughput no publicado, aunque a esa latencia el límite práctico es el coste de lectura y preprocesado por variable en Python.

## Comparativa con modelos similares

No hay en la información disponible una comparativa publicada por el autor frente a alternativas concretas. Como referencia de categoría (clasificadores de intención/dominio ligeros para enrutado), las alternativas habituales serían clasificadores basados en transformers pequeños (familia BERT/DistilBERT) o soluciones de guardrails neuronales, pero no se dispone de datos de rendimiento comparables en la documentación encontrada.

| Modelo comparable | Parámetros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| BastionLab/bastion-router | No disponible (1,19 MB de pesos) | No disponible (entrada completa) | Apache 2.0 | Hugging Face, 0 descargas al momento de la consulta | Macro-F1 99,27 % superficie, 98,91 % dominio; p50 0,164 ms en CPU |
| Bastion-Sentinel (BastionLab) | No disponible | No disponible | No disponible | Hugging Face (referenciado por el autor como etapa posterior) | No disponible |
| Otros clasificadores ligeros de enrutado | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Enruta, no bloquea: Bastion-Router clasifica la forma y el dominio de la entrada y no decide por sí solo si un prompt es seguro o malicioso. El autor indica expresamente que debe combinarse con Bastion-Sentinel y con políticas deterministas.
- Evaluación en distribución: las métricas de 99 % de macro-F1 proceden de un split en distribución; no hay benchmark adversario fuera de distribución, por lo que el rendimiento frente a ataques de evasión no está respaldado por los datos publicados.
- Casos límite multilingües cortos: los scripts no latinos poco frecuentes o el texto muy ofuscado tienden por defecto a `user_prompt` y `general`, delegando la decisión en la capa neuronal posterior.
- Clase de menor rendimiento: `doc_metadata` es la superficie con F1 más bajo (97,37 %), seguida de `general` en dominio (98,40 %); son los puntos a vigilar si el tráfico de esa naturaleza es alto.
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones habituales de atribución y aviso de licencia; no hay cláusula de uso restringido que impida su integración en producto.
- Sin ventana de contexto: no está diseñado para entradas muy largas con dependencias posicionales; la clasificación depende de las características TF-IDF agregadas.
- Carga remota: el módulo `router.py` se distribuye como fichero de código Python que el usuario debe importar; aunque evita `pickle`, conviene revisar ese fichero antes de integrarlo en un gateway de seguridad, ya que su ejecución queda fuera de la garantía de "zero-pickle".
- 0 descargas y 0 likes al momento de consultar: sin adopción pública ni auditorías de terceros documentadas; el modelo carece de historial de uso en producción.
- No se documenta la composición del dataset de entrenamiento más allá del tamaño de los splits, por lo que no es posible evaluar riesgos de sesgo de dominio o de idioma a partir de la información publicada.

## Enlaces

- Hugging Face: https://huggingface.co/BastionLab/bastion-router
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/BastionLab/bastion-sentinel-demo
- Bastion-Sentinel (modelo complementario): https://huggingface.co/BastionLab/bastion-sentinel
- BastionLab Security: https://bastionlabsecurity.com
