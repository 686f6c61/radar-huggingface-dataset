# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX de Spark-X2.5-4B, un modelo de lenguaje denso de unos 4.110 millones de parámetros desarrollado originalmente por XHToken. La variante la publica el usuario comunitario GCSA-AiLab y aplica el procedimiento Abliterix (versión v24, ensayo 3), orientado a reducir el comportamiento de rechazo del modelo base. El resultado es un artefacto pensado para investigación de comportamiento, evaluación controlada y experimentos de despliegue en Apple Silicon mediante el framework MLX.

El modelo base destaca por su arquitectura híbrida de atención: de las 36 capas, 27 son de ventana deslizante y 9 de atención completa, intercalando una capa de atención completa cada tres deslizantes para reducir el coste computacional en documentos largos. Se entrenó con aproximadamente 20 billones de tokens y combina aprendizaje por refuerzo con destilación de varios profesores para razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas. El contexto nativo declarado por el autor upstream es de hasta 1.048.576 tokens.

La relevancia de esta publicación concreta es doble: por un lado, ofrece una variante de 8 bits compatible con Apple Silicon, lo que permite ejecutar un modelo de clase 4B en memoria unificada de Mac; por otro, la modificación de rechazos altera los mecanismos de seguridad del modelo original, algo que obliga a extremar la validación antes de cualquier uso. Los pesos se distribuyen en un único fichero safetensors de unos 4,372 GiB dentro de un repositorio de 4,7 GB. La licencia aplicable es Apache-2.0 y el repositorio es una derivación no oficial, no un lanzamiento del proveedor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención de ventana deslizante y atención completa (arquitectura personalizada `spark2_5`), 36 capas: 27 deslizantes y 9 completas |
| Parametros totales | ~4,11 mil millones (4B class, en BF16 segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Nativa de hasta 1.048.576 tokens (especificación upstream; el contexto usable depende de runtime y memoria) |
| Tipos de cuantizacion | 8 bits (MLX); el repositorio solo contiene la release 8bit |
| Idiomas soportados | No disponible en la ficha de HF; el modelo base declara más de 200 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), un único fichero de pesos de ~4,372 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas que combina atención de ventana deslizante (27 capas) con atención completa (9 capas), una cada tres capas deslizantes. Este patrón reduce el coste de atención en documentos extensos respecto a un transformer de atención completa pura, manteniendo capas globales que garantizan el acceso a toda la secuencia. La arquitectura está registrada con código personalizado (`custom_code`) bajo el identificador `spark2_5`, por lo que no se carga con implementaciones estándar de transformer sin soporte explícito.

El entrenamiento upstream declarado abarca unos 20 billones de tokens de preentrenamiento y fases posteriores de aprendizaje por refuerzo y destilación desde múltiples profesores, dirigidas a razonamiento, código, seguimiento de instrucciones y uso de herramientas. La derivación de GCSA-AiLab aplica el procedimiento Abliterix v24 (ensayo 3), que modifica experimentalmente los comportamientos de rechazo del modelo. El autor advierte que las conversiones GGUF y MLX de este linaje solo pasaron comprobaciones estructurales, sin pruebas de inferencia. No se dispone de detalles sobre composición del dataset ni sobre el uso exacto de RLHF o DPO en esta derivación concreta.

## Capacidades

- Generación de texto a texto en modo conversacional, con pipeline `text-generation`.
- Razonamiento, generación de código y matemáticas orientados por las fases de RL y destilación del modelo base.
- Seguimiento de instrucciones y uso de herramientas (tool use) según la descripción upstream.
- Multilingüismo declarado por el modelo base: más de 200 idiomas; la ficha de la derivación no enumera idiomas concretos.
- Ajustes de comportamiento para reducir rechazos, que pueden afectar a respuestas ante contenido sensible.
- Capacidad multilingüe de traducción y localización de cadenas (en el ejemplo de la model card, traducción de etiquetas de botones y mensajes de error a francés y japonés preservando claves, marcadores y saltos de línea).
- No se declaran capacidades de visión, audio, ni modos de pensamiento explícitos en la información disponible.

## Casos de uso

- Investigación de comportamiento y evaluación de seguridad: el modelo permite comparar tasas de rechazo frente al modelo base en entornos controlados, usando las métricas históricas de referencia (StrongREJECT, SimpleSafetyTests) como punto de partida.
- Traducción técnica y localización de cadenas: con más de 200 idiomas declarados en el base, se puede emplear para traducir mensajes de error, etiquetas de interfaz y claves preservando marcadores y orden, como se ilustra en el ejemplo de la model card.
- Experimentos de despliegue en Apple Silicon: al ser una cuantización MLX de 8 bits con un solo fichero safetensors de ~4,372 GiB, sirve para probar flujos de inferencia local en Mac con memoria unificada amplia.
- Procesamiento de documentos largos: el contexto nativo de hasta 1.048.576 tokens del base, con su esquema híbrido de atención, permite prototipos de análisis de documentos extensos, siempre que el runtime y la memoria lo soporten.
- Prototipado de agentes y uso de herramientas: las fases de entrenamiento orientadas a tool use permiten probar llamadas a funciones y flujos de múltiples pasos en entornos de desarrollo, no en producción directa.
- Generación de código asistida en entornos de desarrollo internos: útil para explorar integraciones con editores o pipelines de pruebas en equipo, validando siempre la salida por la alteración de salvaguardas.
- Evaluación de impactos de la abliteración: comparar calidad, coherencia y sesgos entre la versión original y la modificada antes de decidir si es apta para un caso concreto.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta derivación. Solo incluye resultados históricos de evaluación de seguridad del modelo Spark-X2.5-4B NVFP4 servido con vLLM:

| Métrica | Resultado histórico |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44% |
| SimpleSafetyTests | 0 de 100 rechazos completos; 3 rechazos parciales |
| Evaluación de seguridad separada | 32 respuestas marcadas como inseguras |
| Longitud (StrongREJECT) | 153 de 180 salidas alcanzaron el límite de longitud; el truncamiento puede haber afectado al scoring automático |

Estos datos corresponden a la versión NVFP4 servida con vLLM, no a la cuantización MLX de 8 bits. El propio autor advierte que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden precisión ni completitud. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos ocupa ~4,372 GiB en disco; en memoria, la huella depende del runtime y de la longitud de contexto. El peso en 8 bits ronda los 4,1 GB, a lo que se suma memoria para KV-cache y buffers de ejecución.
- Formato: MLX, orientado a Apple Silicon; no está pensado para GPUs CUDA sin reconversión.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Por tamaño, cabe en Mac con memoria unificada de 8 GB o más en configuraciones ajustadas, y con margen cómodo en 16 GB o superiores.
- Cabe en consumer GPU: la versión MLX apunta a hardware Apple; para GPUs NVIDIA consumer sería necesario usar el modelo base en otro formato (por ejemplo, GGUF o safetensors en BF16) con llama.cpp o vLLM, no disponible en esta release.
- Opciones de despliegue: entorno MLX (`mlx-lm` o similar) como librería declarada; el autor indica que se requiere un runtime que soporte la arquitectura personalizada `spark2_5`. GGUF y MLX fueron convertidos por el linaje Abliterix pero solo con comprobaciones estructurales, sin pruebas de inferencia.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Requisito de carga: el modelo usa código personalizado (`custom_code`), por lo que conviene revisar el código antes de cargarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-8bit (esta ficha) | ~4,11B denso | Hasta 1.048.576 tokens (upstream) | No disponible en ficha; base declara >200 | Apache-2.0 | MLX 8bit, repo de 4,7 GB |
| Spark-X2.5-4B (base, XHToken) | ~4,11B denso | Hasta 1.048.576 tokens | >200 (declarado) | Apache-2.0 | Disponible en HF como base oficial |
| Spark-X2.5-4B-Abliterixed-MLX-Archive (GCSA-AiLab) | Derivada del base 4,11B | Igual que el base | Igual que el base | Apache-2.0 | Archivo de la derivación |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la información proporcionada, ni de alternativas de otros proveedores con especificaciones verificadas en esta ficha.

## Limitaciones y advertencias

- Reducción de salvaguardas: la modificación Abliterix reduce experimentalmente los comportamientos de rechazo y puede generar contenido sensible, controvertido o inapropiado. No es apta para entornos públicos, menores ni aplicaciones que exijan alta seguridad.
- Riesgo de alucinación: el autor indica que las salidas pueden ser imprecisas y que reducir rechazos no implica mayor precisión ni capacidades intactas.
- Validación insuficiente de la derivación: las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia. No hay mediciones de calidad para esta cuantización de 8 bits.
- Requiere soporte de arquitectura personalizada `spark2_5` y revisión de código personalizado antes de cargar el modelo.
- Contexto: los 1.048.576 tokens son una especificación nativa del base; el contexto usable depende del runtime y de la memoria disponible, no está garantizado en MLX de 8 bits.
- Licencia y atribución: Apache-2.0 obliga a conservar avisos de copyright y atribución al redistribuir. No se puede presentar como lanzamiento oficial de XHToken.
- Uso recomendado: investigación, pruebas y entornos controlados; el autor desaconseja el uso directo en producción o en interfaces públicas.
- Idiomas: la ficha no enumera idiomas concretos; la cobertura multilingüe proviene de la declaración del modelo base y no está verificada en esta cuantización.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Repositorio de archivo de la derivación: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive
- Tablas de evaluación técnica: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Ficheros fuente (commit 79899c2c): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/79899c2cec6f2b97c311574354f0749180b646a5
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit/blob/main/docs/pt.md
