# Chungulus/Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF es una cuantizacion en formato GGUF, en variante IQ4_XS, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin censura de la familia Qwen4 de Alibaba. La publica el usuario Chungulus y esta pensada para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). El pipeline declarado es image-text-to-text, de modo que el modelo conserva capacidad multimodal de entrada de imagen, y la licencia es Apache 2.0.

La nomenclatura del modelo base sugiere una arquitectura de mezcla de expertos (MoE) con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (A3B). Sin embargo, el dato real de parametros disponible en safetensors es de 20.480.458.752, lo que no concuerda con la etiqueta del nombre; esta discrepancia debe tenerse en cuenta al planificar el despliegue. El repositorio ocupa 31,6 GB e incluye un archivo separado para el embedding n-gram propio de Qwen4 y un proyector multimodal (mmproj) en F16 para la entrada de imagenes.

Su relevancia es practica: ofrece una version cuantizada a 4 bits que reduce los requisitos de memoria frente al modelo original y permite ejecutar un modelo multimodal de gran tamano en hardware de consumo o en servidores modestos. Al estar basado en un modelo "uncensored", no incorpora los filtros de seguridad habituales, lo que lo hace adecuado para investigacion sobre alineamiento y generacion libre, pero arriesgado para produccion orientada al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura del modelo base; no confirmado en la informacion disponible |
| Parametros totales | 20.480.458.752 (dato real en safetensors); el nombre indica 35B, no confirmado |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (archivos GGUF); el proyector multimodal en F16; el embedding n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (3 shards) mas archivo separado de embedding n-gram y mmproj F16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre del modelo base (Qwen4, MoE con unos 35B totales y 3B activos). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El prefijo "Uncensored" indica que el modelo base fue ajustado para eliminar o reducir los rechazos y filtros de seguridad, pero no se documenta la metodologia concreta de ese ajuste.

El aspecto tecnico mas destacable de esta publicacion es la cuantizacion: se genero directamente con llama.cpp en formato IQ4_XS, un esquema de cuantizacion de 4 bits con mezcla de tipos que reduce el peso en disco y memoria. El autor separa el embedding n-gram original de Qwen4 en su propio archivo para permitir su colocacion independiente en disco, y proporciona un proyector multimodal F16 para la entrada de imagenes. Se verificaron las codificaciones de tensores, la estructura de archivos y los digests SHA-256 subidos.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en F16.
- Soporte de modo razonamiento conmutable: la invocacion de ejemplo usa `--reasoning off`, lo que implica que el modelo puede activar o desactivar etiquetas think.
- Capacidad multimodal de vision, segun el pipeline declarado.
- Compatibilidad con llama.cpp y ecosistema GGUF (Ollama, LM Studio y similares).
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: al estar cuantizado a IQ4_XS, el modelo puede cargarse en GPUs con memoria limitada o incluso en CPU, permitiendo experimentar con un modelo multimodal de gran tamano sin infraestructura de datacenter.
- Investigacion sobre alineamiento y censura: al derivar de un modelo "uncensored", sirve para estudiar como se comporta un modelo sin filtros de seguridad y compararlo con su contrapartida alineada.
- Procesamiento de documentos con imagenes: el soporte image-text-to-text permite extraer y describir contenido de capturas, diagramas o formularios en un pipeline local.
- Prototipado rapido con llama.cpp: la invocacion mediante `llama-cli` y los shards GGUF facilitan pruebas de concepto sin montar servidores de inferencia complejos.
- Generacion creativa sin restricciones: util para escritura, guiones o contenido donde los filtros de seguridad de modelos alineados resultan limitantes.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, adecuado para experimentacion con informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,6 GB en total, pero la inferencia solo necesita cargar los shards del modelo cuantizado y, opcionalmente, el mmproj F16; el peso efectivo en memoria depende de los shards IQ4_XS, que no se detallan por separado en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repo, se requiere una GPU con bastante memoria o el uso de offloading a CPU/RAM.
- Cabe en GPU de consumo: probablemente si se usa offloading parcial o CPU, dado el esquema de 4 bits, pero no confirmado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IQ4_XS (este) | 20,48B reales (nombre indica 35B) | no disponible | Apache 2.0 | Cuantizacion IQ4_XS, multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache 2.0 (segun este repo) | Modelo base sin cuantizar |
| Qwen4-35B-A3B (original, si existe) | no disponible | no disponible | no disponible | Version alineada de la que deriva el base |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo base es "uncensored": no aplica los filtros de seguridad habituales, por lo que puede generar contenido ofensivo, ilegal o danino; no es apto para produccion orientada al publico general sin moderacion adicional.
- Discrepancia entre el nombre (35B) y los parametros reales (20,48B): conviene verificar la arquitectura real antes de dimensionar la infraestructura.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos ni idiomas soportados.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original, que puede afectar a tareas sensibles.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales que deben evaluarse.
- El repositorio no tiene descargas ni likes, y la fecha de creacion (2026) debe tratarse con cautela; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del modelo base citada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp citada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
