# EikESousA/tiquim

## Resumen

Tiquim 0.2.0 es un modelo de lenguaje de arquitectura propia y carácter experimental publicado por el autor independiente EikESousA bajo licencia MIT. No se trata de un transformer estándar compatible con el ecosistema Transformers: usa un formato de pesos propietario (`.tqm`) y un motor de inferencia escrito en C11, distribuido por separado en un repositorio de GitHub que actualmente es privado. El modelo se entrenó sobre un corpus pequeño en portugués de Brasil y está etiquetado explícitamente como "experimental" y "quantized".

La model card es inusualmente honesta: el propio autor declara que el perfil 0.2.0 fue reprobado para generación general con fuentes en la API, tras producir dos respuestas incoherentes en pruebas reales. El modelo mantiene cierta utilidad para consulta de fragmentos y tareas de diálogo controlado con referencia, pero la generación neural general está deshabilitada por diseño en este perfil. Es, por tanto, más un artefacto de investigación reproducible que un modelo listo para producción.

Con 197.056 parámetros y una ventana de contexto de 1.024 tokens, Tiquim está varios órdenes de magnitud por debajo de los LLM convencionales. Su interés es metodológico: documenta con detalle el proceso de entrenamiento, las particiones de datos, las métricas de regresión y las reprobaciones, incluyendo hashes SHA-256 y ficheros de calidad adjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con posiciones aprendidas, RMSNorm, atención multihead, MLP ReLU y proyección de salida compartida con el embedding |
| Parametros totales | 197.056 (perfil 0.2.0 y referencia 0.1.3); 114.816 en el perfil histórico 0.1.0 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (perfiles 0.1.3 y 0.2.0); 128 símbolos en el perfil 0.1.0 |
| Tipos de cuantizacion | Pesos int8 por fila; activaciones y KV en float32 |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | `.tqm` (formato propio, motor C11); no compatible con safetensors ni GGUF |
| Dimension del modelo | 64 |
| Numero de capas | 3 |
| Cabezas de atencion | 4 |
| Dimension MLP | 128 |
| Vocabulario | 512 tokens BPE (perfiles 0.1.3 y 0.2.0); 123 símbolos en 0.1.0 |
| Tamano del repo | 0,2 GB |
| SHA-256 del perfil | `a03a699e20302e5d686152b0e744b3cf403ea5d8580d540ead9c9251de505760` |

## Arquitectura y entrenamiento

El perfil 0.2.0 es un transformer causal de tres capas con dimensión 64, cuatro cabezas de atención y MLP de 128 unidades con activación ReLU. Emplea RMSNorm, posiciones aprendidas y una proyección de salida compartida con el embedding de entrada. Los pesos se almacenan en int8 por fila mientras que las activaciones y la caché KV permanecen en float32. El vocabulario es de 512 tokens BPE, distinto de los 123 símbolos del alfabeto legado del perfil 0.1.0, y la model card advierte que ambas unidades no son comparables.

El corpus 0.2 contiene 43.367 registros de entrenamiento, 4.149 de desarrollo y 904 de test, con datos de versiones anteriores y ejemplos nuevos. Once páginas pt-BR de la documentación de Python con revisión Git fija aportaron 503/61/78 párrafos tras partición por página. Las tareas de instrucciones y documentos son mayoritariamente autorales o sintéticas. El entrenamiento consistió en tres seeds que ajustaron la misma referencia 0.1.3, con un presupuesto por seed de 1 millón de objetivos de lenguaje, 4 millones mixtos y 2 millones de pulido (21 millones en total), excluyendo el coste de la línea anterior. Las doce exportaciones de los ajustes reprobaron nombres compuestos en desarrollo; el derivado seleccionado combina un 12,5% de la referencia y un 87,5% del pulido 44, sin tokens adicionales ni aumento de red, y se congeló antes de la primera generación sobre el test nuevo. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en portugués de Brasil, con calidad limitada: el perfil 0.2.0 tiene la generación general deshabilitada por reprobación.
- Diálogo controlado con referencia: 552/590 turnos con igualdad exacta y 541/590 con historial propio.
- Respuestas fundamentadas en contextos controlados: 647/708 en el test nuevo.
- Marcadores de cita estructurales: 561/590, aunque la model card aclara que la estructura no demuestra sustentación semántica.
- Consulta de fragmentos y extracción de pasajes de documentos.
- Recuperación y respuesta sobre QA geográfico con código IBGE en la pregunta (28/30).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo: únicamente portugués de Brasil.

## Casos de uso

- Investigación sobre arquitecturas transformer minimalistas: el modelo sirve como banco de pruebas reproducible de un transformer causal de tres capas con cuantización int8 por fila, útil para estudiar el efecto del tamaño y la tokenización en tareas controladas.
- Estudio de metodología de evaluación: los ficheros `research/etapa-0.2.0/qualidade-final.json` y `congelamiento.json` documentan particiones, comandos y reprobaciones, lo que permite replicar el protocolo de congelación antes de test.
- Extracción de fragmentos documentales: la consulta de pasajes sobre documentación de Python (503/61/78 párrafos) demuestra un uso viable como recuperador extractivo en dominios muy acotados.
- Diálogo con referencia en entornos controlados: los 552/590 turnos con igualdad exacta en diálogos con referencia lo hacen apto para prototipos de respuesta guiada donde el contexto se proporciona explícitamente.
- Docencia sobre entrenamiento de modelos pequeños: el desglose de presupuesto por seed (1M + 4M + 2M objetivos) y la partición por página permiten ilustrar buenas prácticas de partición de datos y control de fugas.
- Verificación de pipelines de formato propio: el par de comandos `hf download` más `tiquim.exe --info` sirve para validar la integración del motor C11 con el Hub y comprobar la integridad SHA-256 del perfil.
- Auditoría de licencias y procedencia: al ser MIT con pesos y datos públicos, permite estudiar flujos de publicación de artefactos experimentales con código privado y pesos abiertos.

## Benchmarks y rendimiento

| Ensayo | Resultado | Interpretación |
|---|---:|---|
| Test nuevo, turnos con referencia | 552/590 | Igualdad exacta en diálogos controlados |
| Test nuevo, turnos con historial propio | 541/590 | Incluye propagación de errores |
| Test nuevo, respuestas fundamentadas | 647/708 | Contextos controlados; no prueba uso general |
| Test nuevo, marcadores de cita | 561/590 | Estructura no equivale a sustentación semántica |
| Regresión antigua, documentos | 392/400 | Reserva ya expuesta |
| Regresión QA repetidas | 95/100 | Sin independencia nueva |
| Regresión QA geográficos reservados | 28/30 | Código IBGE en la pregunta; conjunto ahora expuesto |
| Pesos estándar en legado | 92/121 | Mide el perfil 0.1.0 preservado |

Precisión de las aceptadas: 91,38%; cobertura y rechazo correcto: 100% según el detector textual y las etiquetas declaradas (no son probabilidades de verdad). Pérdida en texto natural reservado: 4,073787 frente a 4,959311 de la referencia en la misma evaluación C. En la API con materiales más naturales, la habilitación solo en el medidor produjo dos generaciones incoherentes, siete retornos a fragmentos y cuatro rechazos; con decisión real negativa, nueve fragmentos y cuatro rechazos sin generación neural. Las 63 evaluaciones técnicas ratificadas por Eike usan muestra determinista y proyectos correlacionados, sin estimar aprobación poblacional. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos int8 del perfil 0.2.0 (210.956 bytes por fichero); las activaciones y la caché KV en float32 con contexto de 1.024 tokens también son marginales.
- GPU recomendadas: cualquier GPU con soporte de cómputo float32 es suficiente; no requiere aceleradores de datacenter.
- Cabe holgadamente en GPU de consumo, incluida cualquier RTX o iGPU moderna; también en CPU.
- El servidor del candidato registró un pico Release de 10.428.416 bytes, dentro de un límite de 32 MiB.
- Opciones de despliegue: exclusivamente el motor C11 propio (`tiquim.exe`) con formato `.tqm`. No hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad de inferencia.
- El código C, los tests y los ejecutables están en un repositorio de GitHub actualmente privado y requieren acceso concedido por el responsable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|
| Tiquim 0.2.0 | 197.056 | 1.024 tokens | MIT | `.tqm` propio | Pesos públicos; código privado |
| Tiquim 0.1.3 (referencia) | 197.056 | 1.024 tokens | MIT | `.tqm` propio | Pesos públicos; código privado |
| Tiquim 0.1.0 (histórico) | 114.816 | 128 símbolos | MIT | `.tqm` propio | Pesos públicos; código privado |
| Modelos transformer pequeños convencionales (p. ej. GPT-2 small, 124M) | 124.000.000 | 1.024 tokens | MIT / Apache-2.0 | safetensors, GGUF | Ecosistema Transformers, llama.cpp |

No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada. La diferencia fundamental frente a alternativas convencionales es el formato propietario y la ausencia de integración con el ecosistema estándar, no el rendimiento.

## Limitaciones y advertencias

- Generación general reprobada: el perfil 0.2.0 produjo dos respuestas incoherentes en pruebas con la API y la model card indica que seleccionar el modo experimental puede generar errores.
- Sesgos conocidos: no documentados explícitamente; el corpus es mayoritariamente autoral y sintético, con once páginas de documentación de Python, lo que limita la diversidad de dominios y registros.
- Riesgo de alucinación: la propia model card advierte que los marcadores de cita no demuestran sustentación semántica; la estructura no garantiza veracidad.
- Limitación de idioma: solo portugués de Brasil; no hay soporte multilingüe.
- Limitación de contexto: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: MIT permite uso comercial, pero el código de inferencia está en un repositorio privado con acceso restringido, lo que limita la explotación práctica.
- Compatibilidad: formato `.tqm` propietario, sin integración con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Integridad de publicación: el CI de publicación en GitHub no se inició por límites de facturación de la cuenta; el test en Windows sin herramientas instaladas fue dispensado por el autor y no se presenta como ejecutado.
- Métricas correlacionadas: las 63 evaluaciones ratificadas usan muestra determinista y proyectos correlacionados; no estiman aprobación poblacional. La precisión del 91,38% y la cobertura del 100% dependen de un detector textual y etiquetas declaradas, no de verdad objetiva.
- Procedencia: la evaluación se presenta como "automatizada ratificada por Eike", sin ejecución manual ni evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/EikESousA/tiquim
- Dataset: https://huggingface.co/datasets/EikESousA/tiquim-dados
- GitHub (privado, requiere acceso): https://github.com/EikESousA/tiquim
- Ficheros de investigación citados en la model card: `research/etapa-0.2.0/qualidade-final.json`, `research/etapa-0.2.0/congelamiento.json` (dentro del repositorio del proyecto)
- Tag de la revisión: `v0.2.0`
