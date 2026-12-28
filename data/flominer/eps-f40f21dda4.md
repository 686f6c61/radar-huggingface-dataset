# FloMiner/eps-f40f21dda4

## Resumen

`FloMiner/eps-f40f21dda4` es un shard de pesos residuales publicado por el usuario FloMiner para la tarea de predicción de beneficios ("earnings forecast") del denominado Connito. No es un modelo completo: el repositorio contiene únicamente el grupo de expertos número 10 y el router residual asociado, entrenados de forma independiente sobre documentos financieros públicos de empresas.

El shard está diseñado para cargarse sobre el modelo base Qwen3.6-35B-A3B del equipo Qwen, cuyo texto de licencia Apache 2.0 se incluye en el repositorio como `BASE-LICENSE.txt`. La carga requiere el modelo base coincidente y la configuración de tarea correspondiente; sin ellos, los tensores no son utilizables.

Su relevancia es limitada y experimental: se trata de un modelo de competición con 0 descargas y 0 likes en el momento de la consulta, con un tamaño de repositorio de 0,3 GB, coherente con un fragmento de pesos y no con un modelo completo. El autor advierte explícitamente de que puede producir predicciones inexactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (shard de grupo de expertos y router residual sobre el modelo base Qwen3.6-35B-A3B) |
| Parametros totales | No disponible (el repositorio contiene solo el grupo de expertos 10; tamaño del repo: 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible para los pesos residuales; el modelo base Qwen3.6-35B-A3B se distribuye bajo Apache License 2.0 (incluida en el repo como `BASE-LICENSE.txt`) |
| Formato de pesos | No disponible (no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del shard. Por la descripción de la model card, se trata de un grupo de expertos ("expert group") entrenado de forma independiente dentro de un esquema de routing residual, lo que sugiere una organización tipo mezcla de expertos (MoE) con un router residual que selecciona o pondera expertos. El grupo incluido es el número 10. El modelo base declarado es Qwen3.6-35B-A3B, aunque no se detallan sus características en la información disponible.

El entrenamiento se realizó sobre documentos financieros públicos de empresas ("public company filings") para la tarea de predicción de beneficios del Connito. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de routing residual.

## Capacidades

- Predicción de beneficios ("earnings forecast") a partir de documentos financieros de empresas públicas, según la tarea declarada por el autor.
- Carga condicionada: requiere el modelo base Qwen3.6-35B-A3B y la configuración de tarea coincidente para funcionar.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües y modos especiales: no disponibles en la información proporcionada.

## Casos de uso

- Predicción experimental de beneficios: el shard está entrenado específicamente para la tarea de earnings forecast del Connito, por lo que su uso previsto es la generación de estimaciones sobre documentos financieros públicos.
- Investigación en routing de expertos: al tratarse de un grupo de expertos independiente con router residual, puede servir para estudiar cómo se comporta un shard aislado dentro de un esquema MoE.
- Reproducción de experimentos de competición: el autor lo describe como modelo de competición experimental, útil para replicar o comparar resultados dentro de ese contexto.
- Evaluación de shards parciales: permite analizar el impacto de cargar un único grupo de expertos sobre el modelo base, siempre que se disponga de la configuración de tarea.
- Análisis de documentación financiera (SEC filings u equivalentes): el entrenamiento sobre "public company filings" lo orienta a este tipo de entradas, aunque sin garantías de precisión.
- Estudio de licencias y trazabilidad de pesos derivados: el repositorio incluye la licencia del modelo base, lo que facilita auditar la cadena de licencias en proyectos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El shard ocupa 0,3 GB en disco, pero requiere cargar el modelo base Qwen3.6-35B-A3B, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; la carga exige el modelo base y la configuración de tarea, sin que se documente un runtime concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (shards de expertos residuales para predicción de beneficios) ni datos de rendimiento que permitan una comparación.

## Limitaciones y advertencias

- Modelo experimental de competición: el propio autor advierte de que puede producir predicciones inexactas.
- Shard incompleto: solo contiene el grupo de expertos 10 y el router residual; no es funcional sin el modelo base Qwen3.6-35B-A3B y la configuración de tarea.
- Licencia de los pesos residuales no especificada: solo se incluye la licencia Apache 2.0 del modelo base como `BASE-LICENSE.txt`; las condiciones de uso comercial de los pesos derivados no están claras.
- Sin datos de idiomas, contexto, cuantización ni formato de pesos, lo que impide evaluar su integración en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la tarea de earnings forecast.
- Riesgo de alucinación en predicciones financieras: al operar sobre documentos de empresas con salidas numéricas o predictivas, los errores pueden ser difíciles de detectar sin validación externa.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento o soporte de la comunidad.
- Sesgos potenciales derivados de los documentos financieros públicos utilizados en el entrenamiento: no se documenta su composición ni cobertura geográfica o sectorial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FloMiner/eps-f40f21dda4
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Licencia del modelo base (referenciada en el repo): BASE-LICENSE.txt
