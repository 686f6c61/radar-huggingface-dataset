# lylybig8/Marco-Nano-amh-100k-full-ft

## Resumen

Marco-Nano-amh-100k-full-ft es un checkpoint de ajuste fino completo (full fine-tuning) publicado por el usuario lylybig8 sobre el modelo base lylybig8/Marco-Nano-Base. El nombre del repositorio sugiere un entrenamiento orientado a la lengua amárica ("amh") con un volumen de datos del orden de 100 000 ejemplos o tokens, aunque la model card no confirma ninguno de estos extremos. El repositorio contiene los pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando estaban presentes en el directorio de origen.

La etiqueta `qwen3_moe` en Hugging Face indica que la arquitectura subyacente es de tipo transformer con mezcla de expertos (MoE) heredada de la familia Qwen3, y la etiqueta `multilingual` apunta a un entrenamiento multilingüe. Sin embargo, no se publican en la información disponible el número de parámetros totales, parámetros activos, longitud de contexto, licencia ni idiomas concretos, por lo que cualquier cifra al respecto debe considerarse no verificada.

La relevancia de este repositorio es limitada y de carácter técnico: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card propia más allá de una nota de auditoría de ficheros. Resulta útil únicamente como material de estudio de un proceso de fine-tuning sobre un base MoE, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (etiqueta `qwen3_moe`); detalles no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible; etiqueta genérica `multilingual` y posible orientación al amárico por el sufijo "amh" |
| Licencia | no disponible |
| Formato de pesos | safetensors (más estados de entrenador/optimizador en los checkpoints retenidos) |

## Arquitectura y entrenamiento

La única información arquitectónica fiable es la etiqueta `qwen3_moe`, que sitúa el modelo en la familia de transformers con mezcla de expertos de Qwen3. No se especifican el número de expertos, el enrutador, la dimensión oculta, el número de capas ni la estrategia de atención. Tampoco se documenta si el base incorpora innovaciones como decodificación especulativa, atención lineal o modos de razonamiento explícito.

Respecto al entrenamiento, el repositorio se describe como un volcado auditado del directorio del modelo de origen: pesos finales, checkpoints intermedios retenidos y estados de optimizador/trainer "cuando estaban presentes". El manifiesto `UPLOAD_MANIFEST.json` contiene el mapeo exacto de ficheros de origen, y los checkpoints sin ficheros de pesos se conservan tal cual, advirtiendo que no deben asumirse reanudables. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna fase de alineación posterior al fine-tuning supervisado.

## Capacidades

- Generación de texto: capacidad esperable por herencia del base Qwen3 MoE, aunque no verificada en este checkpoint.
- Razonamiento y matemáticas: no documentado para este ajuste.
- Generación de código: no documentado para este ajuste.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la etiqueta `multilingual` sugiere cobertura de varios idiomas; el sufijo "amh" podría indicar énfasis en amárico, sin confirmación.
- Capacidades especiales (visión, audio, modo thinking): no documentadas.

## Casos de uso

- Estudio de procesos de full fine-tuning sobre bases MoE: el repositorio conserva checkpoints intermedios y estados de optimizador, lo que permite analizar curvas de entrenamiento y estabilidad del ajuste.
- Reproducción de experimentos de investigación: el manifiesto de carga permite reconstruir el mapeo entre ficheros de origen y publicados, útil para auditar qué se entrenó y con qué estados.
- Evaluación de adaptación a lenguas de bajos recursos: si el sufijo "amh" corresponde al amárico, el checkpoint serviría para medir la degradación o mejora de un base multilingüe al especializarse.
- Comparación de checkpoints intermedios frente al peso final: útil para estudiar sobreajuste, olvido catastrófico o deriva de distribución durante el fine-tuning.
- Base para experimentos de cuantización: al estar en safetensors, puede servir de punto de partida para generar versiones GGUF o AWQ y medir la pérdida de calidad.
- Docencia y formación técnica: ejemplo real de estructura de repositorio de entrenamiento (pesos, optimizador, manifiesto) para explicar el ciclo de vida de un modelo.

No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni pipelines de agentes, dado que no hay evidencia de calidad, licencia ni evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (32,6 GB) incluye pesos, checkpoints intermedios y estados de optimizador, por lo que no permite derivar el tamaño del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con los datos aportados.
- Opciones de despliegue: al estar en safetensors y con arquitectura `qwen3_moe`, sería desplegable en teoría con vLLM, TGI o transformers si se confirma la arquitectura exacta; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia publicados por el mismo autor con especificaciones verificables, y el modelo base lylybig8/Marco-Nano-Base tampoco aporta datos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre datos, hiperparámetros, evaluación ni uso previsto.
- Licencia no especificada: no puede asumirse uso comercial; cualquier despliegue en producción requiere aclarar la licencia con el autor.
- Recuento de parámetros no verificado: no debe inferirse el tamaño del modelo a partir del tamaño del repositorio.
- Checkpoints posiblemente no reanudables: la propia model card advierte que los directorios sin ficheros de pesos se conservan tal cual.
- Riesgo de alucinación y sesgos: desconocido, al no existir evaluación publicada.
- Idiomas y cobertura reales sin confirmar: la etiqueta `multilingual` es genérica y el alcance del ajuste "amh" no está documentado.
- Configuraciones de adaptadores con rutas de servidor originales: la model card advierte que algunos adaptadores conservan rutas internas y requieren cargar explícitamente el repositorio Base público correspondiente.
- Cero tracción comunitaria (0 descargas, 0 likes): sin validación externa ni reportes de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-amh-100k-full-ft
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
